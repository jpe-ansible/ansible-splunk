#!/usr/bin/env python3
"""Keep object tags and the published manifest idempotent between syncs."""

import ast
import json
import sys
from pathlib import Path

import jinja2
import yaml

ROOT = Path(__file__).resolve().parents[2]
TASKS = ROOT / "playbooks/tasks/sync-splunkbase/resolve-and-sync.yml"
REGISTRY = ROOT / "roles/splunk_docker/vars/addons.yml"
PLAYBOOK = ROOT / "playbooks/sync-splunkbase.yml"
# The resolve/sync flow spans two task files (resolve-and-sync.yml imports
# sync-and-publish.yml); Ansible resolves tasks across that boundary, so the
# lookups below do too.
all_tasks = yaml.safe_load(TASKS.read_text()) + yaml.safe_load(
    (TASKS.parent / "sync-and-publish.yml").read_text()
)
by_name = {task["name"]: task for task in all_tasks}
verify_tasks = yaml.safe_load((TASKS.parent / "verify-manifest.yml").read_text())
verify_by_name = {task["name"]: task for task in verify_tasks}
errors = []

expression_env = jinja2.Environment()
expression_env.filters["combine"] = lambda base, extra: {**base, **extra}
expression_env.filters["from_json"] = json.loads
expression_env.filters["items2dict"] = lambda rows, key_name, value_name: {
    row[key_name]: row[value_name] for row in rows
}


def assert_conditions(task, context):
    context = dict(context)
    for name, expression in (task.get("vars") or {}).items():
        rendered = expression_env.from_string(expression).render(**context)
        context[name] = ast.literal_eval(rendered.strip())
    return [
        expression_env.from_string("{{ " + condition + " }}")
        .render(**context) == "True"
        for condition in task["ansible.builtin.assert"]["that"]
    ]


def conditions(task):
    when = task.get("when", [])
    return [when] if isinstance(when, str) else when


def has_history_gate(task):
    return "splunkbase_sync_release_history | bool" in conditions(task)


def passes_history_gate(task, enabled):
    return enabled if has_history_gate(task) else True


sync_play = next(
    play for play in yaml.safe_load(PLAYBOOK.read_text())
    if play.get("name") == "Mirror latest Splunkbase add-ons into object storage"
)
if sync_play["vars"].get("splunkbase_sync_release_history") is not False:
    errors.append("FAIL: the release-history backfill must be disabled by default")

history_task_names = [
    "Add every listed Splunkbase release to the history catalogue",
    "Add every GitHub release asset to the history catalogue",
    "Build versioned release object keys",
    "Keep one plan entry per versioned object key",
    "Check whether each versioned release object already exists",
    "Validate versioned-object probes only report missing keys",
    "Add missing versioned release objects to the upload plan",
    "Ensure temporary history download directory exists",
    "Download missing versioned Splunkbase and GitHub releases",
    "Log unavailable versioned releases and continue",
    "Upload available versioned releases",
    "Remove temporary versioned release downloads",
    "Query versioned object keys for every mirrored app",
    "Validate versioned object-key listings",
    "Initialize the versioned key and release manifest indexes",
    "Record versioned object keys for each app directory",
    "Derive versions from versioned keys in object storage",
    "Add version lists to the manifest",
]
for name in history_task_names:
    if not has_history_gate(by_name[name]):
        errors.append(f"FAIL: history-only task must be gated by the opt-in ({name})")

history_verification = next(
    task for task in yaml.safe_load(
        (TASKS.parent / "verify-manifest.yml").read_text()
    ) if task["name"] == "Verify published manifest contains every stored release version"
)
if not has_history_gate(history_verification):
    errors.append("FAIL: history manifest verification must be gated by the opt-in")
if history_verification.get("loop") != "{{ splunkbase_history_versions_by_app | default([]) }}":
    errors.append("FAIL: disabled history verification must retain an empty-list loop default")

history_tasks = [by_name[name] for name in history_task_names] + [history_verification]
if any(passes_history_gate(task, False) for task in history_tasks):
    errors.append("FAIL: disabled history tasks must not run")
if not all(passes_history_gate(task, True) for task in history_tasks):
    errors.append("FAIL: history tasks must remain enabled when the opt-in is true")

candidate_init = by_name["Initialize the release history catalogue"]["ansible.builtin.set_fact"]
history_plan_init = by_name["Initialize versioned release object plan"]["ansible.builtin.set_fact"]
if candidate_init.get("release_history_candidates") != []:
    errors.append("FAIL: the disabled history candidate list must initialize empty")
if (
    history_plan_init.get("versioned_history_objects") != []
    or history_plan_init.get("release_history_to_upload") != []
):
    errors.append("FAIL: disabled versioned-object and upload plans must initialize empty")

expected_unifi_apps = {
    9831: "TA_unifi_ng",
    9856: "unifi_app_for_splunk",
    10216: "TA-unifi_security",
    10217: "unifi_security",
}
registry_entries = yaml.safe_load(REGISTRY.read_text())["splunk_docker_addons"]
registry_by_id = {
    int(entry["splunkbase_id"]): entry
    for entry in registry_entries
    if "splunkbase_id" in entry
}
for app_id, app_dir in expected_unifi_apps.items():
    entry = registry_by_id.get(app_id)
    if entry is None:
        errors.append(f"FAIL: Splunkbase app {app_id} is missing from the registry")
        continue
    if entry.get("app_dir") != app_dir or entry.get("install") is not False:
        errors.append(f"FAIL: Splunkbase app {app_id} must parse with app_dir={app_dir} and install=false")
    if "." in Path(entry["filename"]).stem:
        errors.append(f"FAIL: Splunkbase app {app_id} filename must not contain a version")

key_builder = by_name["Build versioned release object keys"]
key_template = key_builder.get("vars", {}).get("versioned_history_key", "")
rendered_key = jinja2.Template(key_template).render(
    item={"app_dir": "sample_addon", "version": "1.2.3", "filename": "package.tar"}
)
if rendered_key != "sample_addon/1.2.3/package.tar":
    errors.append(f"FAIL: versioned object key rendered as {rendered_key!r}")

history_download = by_name["Download missing versioned Splunkbase and GitHub releases"]
if history_download.get("loop") != "{{ release_history_to_upload }}":
    errors.append("FAIL: enabled history downloads must keep the resolved upload plan")
history_upload = by_name["Upload available versioned releases"]
if (
    history_upload.get("loop")
    != "{{ release_history_to_upload | zip(release_history_download_results.results | default([])) | list }}"
    or "s3://{{ object_storage_bucket }}/{{ item.0.history_key }}"
    not in history_upload["ansible.builtin.command"]["argv"]
):
    errors.append("FAIL: enabled history uploads must retain their versioned S3 keys")
history_manifest = by_name["Derive versions from versioned keys in object storage"]
if (
    history_manifest.get("loop")
    != "{{ versioned_history_key_queries.results | default([]) }}"
    or "unique | sort | list"
    not in history_manifest["ansible.builtin.set_fact"]["splunkbase_history_versions_by_app"]
):
    errors.append("FAIL: enabled history manifests must retain sorted release versions")

nvidia_entries = [
    entry for entry in yaml.safe_load(REGISTRY.read_text())["splunk_docker_addons"]
    if str(entry.get("splunkbase_id")) == "10131"
]
if len(nvidia_entries) != 1:
    errors.append("FAIL: TA-Nvidia must have one Splunkbase registry entry")
elif (
    nvidia_entries[0].get("app_dir") != "TA-Nvidia"
    or nvidia_entries[0].get("install") is not False
    or "pin_version" in nvidia_entries[0]
):
    errors.append("FAIL: TA-Nvidia must be mirrored at latest (no pin) with install: false")

query = by_name["Query current object-storage version tag for each entry"]
if query["ansible.builtin.command"]["argv"][-3:] != ["TagSet", "--output", "json"]:
    errors.append("FAIL: the tag probe must return the complete TagSet as JSON")
if query.get("check_mode") is not False:
    errors.append("FAIL: the complete tag probe must still run in check mode")
if query.get("loop") != "{{ splunkbase_desired }}":
    errors.append("FAIL: the initial complete-tag probe must read each desired object once")

decisions = by_name["Compute sync decisions (bucket tag vs resolved latest)"]
decision_expression = decisions["ansible.builtin.set_fact"]["splunkbase_plan"]
if "items2dict(key_name='Key', value_name='Value')" not in decision_expression:
    errors.append("FAIL: current tags must be compared as a key/value mapping")
if "needs_tag" not in decision_expression:
    errors.append("FAIL: sync decisions must mark only objects with mismatched tags")
if any(key not in decision_expression for key in ("channel", "version", "splunkbase_id")):
    errors.append("FAIL: desired tags must include channel, version, and Splunkbase ID")
if "loop" in decisions:
    errors.append("FAIL: sync decisions must be computed in one set_fact expression")

final_query = verify_by_name["Query final object-storage tags for changed entries"]
if final_query.get("loop") != "{{ splunkbase_manifest_ready | default([]) | selectattr('needs_tag', 'equalto', true) | list }}":
    errors.append("FAIL: final full-tag reads must run only for changed objects")
if final_query["ansible.builtin.command"]["argv"][-3:] != ["TagSet", "--output", "json"]:
    errors.append("FAIL: one final full-tag read must serve version and channel checks")
if final_query.get("check_mode") is False:
    errors.append("FAIL: changed-object verification reads must honor check mode")

unchanged_verify = verify_by_name["Verify unchanged object-storage tags from the initial read"]
if unchanged_verify.get("loop") != "{{ splunkbase_manifest_ready | default([]) | rejectattr('needs_tag', 'equalto', true) | list }}":
    errors.append("FAIL: unchanged entries must use their initial full-tag result")
manifest_ready = by_name["Build the verified latest manifest plan"]["ansible.builtin.set_fact"]["splunkbase_manifest_ready"]
if manifest_ready != "{{ splunkbase_plan }}":
    errors.append("FAIL: only successfully synced plan entries must be manifest-ready with their tag decision")
changed_verify = verify_by_name["Verify changed object-storage tags match resolved Splunkbase versions"]
valid_final_result = {
    "rc": 0,
    "stdout": json.dumps([
        {"Key": "version", "Value": "1.0"},
        {"Key": "channel", "Value": "latest"},
    ]),
    "item": {"filename": "app.tgz", "desired_version": "1.0"},
}
wrong_final_result = {
    "rc": 0,
    "stdout": json.dumps([
        {"Key": "version", "Value": "0.9"},
        {"Key": "channel", "Value": "latest"},
    ]),
    "item": valid_final_result["item"],
}
if not all(assert_conditions(changed_verify, {"item": valid_final_result})):
    errors.append("FAIL: the final-tag assertion must accept the resolved version and latest channel")
if all(assert_conditions(changed_verify, {"item": wrong_final_result})):
    errors.append("FAIL: a wrong final version tag must fail verification")

tag = by_name["Tag object-storage objects as the current latest release"]
if tag.get("loop") != "{{ splunkbase_plan }}" or tag.get("when") != "item.needs_tag":
    errors.append("FAIL: tag writes must be limited to plan entries with changed tags")
if tag.get("changed_when") != "item.needs_tag":
    errors.append("FAIL: tag writes must report change only when their tags differ")

latest_download = by_name["Download drifted entries from Splunkbase"]
if "ansible.builtin.get_url" not in latest_download:
    errors.append("FAIL: the current package download must keep its existing get_url behavior")
latest_upload = by_name["Upload synced archives to object storage"]
if latest_upload.get("loop") != "{{ splunkbase_to_sync }}":
    errors.append("FAIL: current packages must continue to upload to their stable keys")

manifest_read = by_name["Read existing manifest for scoped updates and change detection"]
if manifest_read.get("when") != "splunkbase_manifest_work_required | bool":
    errors.append("FAIL: one published-manifest read must serve latest and history updates")
if manifest_read.get("changed_when") is not False or manifest_read.get("no_log") is not True:
    errors.append("FAIL: the published-manifest read must remain read-only and quiet")

publish_decision = by_name["Decide whether the published manifest needs an update"]
expression = publish_decision["ansible.builtin.set_fact"]["splunkbase_manifest_needs_publish"]
if "splunkbase_published_manifest != splunkbase_manifest" not in expression:
    errors.append("FAIL: manifest publication must compare parsed JSON values")
if "splunkbase_published_manifest_readable" not in expression:
    errors.append("FAIL: an absent or unreadable manifest must be republished")
parse_manifest = by_name["Parse published manifest when readable"]
if not parse_manifest.get("rescue"):
    errors.append("FAIL: an unreadable published manifest must fall through to a publish")

publish = by_name["Publish manifest.json to object storage"]
if publish.get("changed_when") != "splunkbase_manifest_needs_publish | bool":
    errors.append("FAIL: manifest publication must report its actual update decision")
if not any("splunkbase_manifest_needs_publish" in condition
           for condition in publish.get("when", [])):
    errors.append("FAIL: an unchanged manifest must skip its S3 publish")
if "splunkbase_manifest_work_required | bool" not in publish.get("when", []):
    errors.append("FAIL: manifest publication must run for release-history updates")


def desired_tags(version, splunkbase_id):
    return {
        "channel": "latest",
        "version": version,
        "splunkbase_id": splunkbase_id,
    }


def sync_actions(entries, current_tags, current_manifest):
    """Model the task contract for two resolved entries."""
    tags_to_write = []
    versions_to_upload = []
    next_manifest = {}
    for entry in entries:
        desired = desired_tags(entry["version"], entry["id"])
        existing = current_tags.get(entry["filename"], {})
        if existing.get("version", "") != entry["version"]:
            versions_to_upload.append(entry["filename"])
        if existing != desired:
            tags_to_write.append(entry["filename"])
        next_manifest[entry["app_dir"]] = {
            "version": entry["version"],
            "filename": entry["filename"],
        }
    return {
        "uploads": versions_to_upload,
        "tags": tags_to_write,
        "publish": current_manifest != next_manifest,
    }


entries = [
    {"app_dir": "app_one", "filename": "one.tgz", "id": "101", "version": "1.0"},
    {"app_dir": "app_two", "filename": "two.tgz", "id": "202", "version": "2.0"},
]
unchanged_tags = {entry["filename"]: desired_tags(entry["version"], entry["id"])
                  for entry in entries}
unchanged_manifest = {entry["app_dir"]: {
    "version": entry["version"], "filename": entry["filename"]
} for entry in entries}
if sync_actions(entries, unchanged_tags, unchanged_manifest) != {
    "uploads": [], "tags": [], "publish": False,
}:
    errors.append("FAIL: an unchanged run must skip uploads, tag writes, and manifest publish")
unchanged = sync_actions(entries, unchanged_tags, unchanged_manifest)
unchanged_query_plan = [
    {"filename": entry["filename"], "needs_tag": False}
    for entry in entries
]
initial_query_items = ast.literal_eval(
    expression_env.from_string(query["loop"])
    .render(splunkbase_desired=unchanged_query_plan)
    .strip()
)
final_query_items = ast.literal_eval(
    expression_env.from_string(final_query["loop"])
    .render(splunkbase_manifest_ready=unchanged_query_plan)
    .strip()
)
query_counts = {
    entry["filename"]: sum(
        queried["filename"] == entry["filename"]
        for queried in initial_query_items + final_query_items
    )
    for entry in unchanged_query_plan
}
if query_counts != {entry["filename"]: 1 for entry in unchanged_query_plan}:
    errors.append("FAIL: each unchanged object must be queried exactly once")

changed_entries = [dict(entry) for entry in entries]
changed_entries[1]["version"] = "2.1"
changed = sync_actions(changed_entries, unchanged_tags, unchanged_manifest)
if changed != {"uploads": ["two.tgz"], "tags": ["two.tgz"], "publish": True}:
    errors.append("FAIL: one version change must upload and tag only its object and publish once")

if errors:
    print("\n".join(errors))
    sys.exit(1)

print("OK: unchanged syncs skip tag writes and publish; one changed version affects one object")
