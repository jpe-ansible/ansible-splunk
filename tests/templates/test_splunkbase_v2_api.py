#!/usr/bin/env python3
"""The Splunkbase sync speaks the documented v2 API: shape, metadata, capped 429 backoff."""

import json
import re
import sys
from pathlib import Path

import yaml

from _splunkbase_v2_helpers import create_env, _pythonize, render, render_fact, render_vars, render_when

ROOT = Path(__file__).resolve().parents[2]
TASKS = ROOT / "playbooks/tasks/sync-splunkbase"
PLAYBOOK = ROOT / "playbooks/sync-splunkbase.yml"
FIXTURES = Path(__file__).parent / "fixtures"
DETAIL_SAMPLE = json.loads((FIXTURES / "splunkbase_v2_app_detail.json").read_text())
THROTTLED_SAMPLE = json.loads((FIXTURES / "splunkbase_v2_rate_limited.json").read_text())
V2_BASE = "https://api.splunkbase.splunk.com/api/v2"
# The retired v1 download URL shape and the documented v2 release download
# path (GET /api/v2/apps/{app_id}/releases/{release_id}/download/).
V1_DOWNLOAD_PATH = re.compile(r"/app/\d+/release/[^/]+/download/")
V2_DOWNLOAD_PATH = re.compile(re.escape(V2_BASE) + r"/apps/\d+/releases/[^/]+/download/$")
SYNC_FILES = [
    PLAYBOOK,
    TASKS / "resolve-and-sync.yml",
    TASKS / "resolve-app-detail.yml",
    TASKS / "resolve-app-detail-retry.yml",
    TASKS / "sync-and-publish.yml",
    TASKS / "preflight.yml",
    TASKS / "prepare-run.yml",
    TASKS / "verify-manifest.yml",
]
# Fragments of the retired endpoints and its auth header; none may survive.
LEGACY_MARKERS = ("api/v1", "account:login", "X-Auth-Token", "/app/")

errors = []

env = create_env()


resolve = yaml.safe_load((TASKS / "resolve-and-sync.yml").read_text())
detail = yaml.safe_load((TASKS / "resolve-app-detail.yml").read_text())
retry = yaml.safe_load((TASKS / "resolve-app-detail-retry.yml").read_text())
publish = yaml.safe_load((TASKS / "sync-and-publish.yml").read_text())
by_name = {task["name"]: task for task in resolve + detail + retry + publish}
retry_by_name = {task["name"]: task for task in retry}

plays = yaml.safe_load(PLAYBOOK.read_text())
sync_play = next(play for play in plays
                 if play.get("name") == "Mirror latest Splunkbase add-ons into object storage")

# --- the recorded samples must exercise what the sync records ---------------
for field in ("support", "is_splunk_built", "download_count", "rating"):
    if field not in DETAIL_SAMPLE:
        errors.append(f"FAIL: the recorded app detail must carry the {field} metadata field")
current_release = DETAIL_SAMPLE.get("release", {})
if not current_release.get("release_name"):
    errors.append("FAIL: the recorded app detail must carry a current release name")
recorded_paths = [current_release.get("path", "")]
recorded_paths += [r.get("path", "") for r in DETAIL_SAMPLE.get("releases", [])]
if not recorded_paths or not all(recorded_paths):
    errors.append("FAIL: the recorded app detail must carry a download path for the current release and every listed release")
for recorded_path in recorded_paths:
    if V1_DOWNLOAD_PATH.search(recorded_path):
        errors.append(f"FAIL: the recorded release must not use the retired v1 download path {recorded_path!r}")
    elif not V2_DOWNLOAD_PATH.match(recorded_path):
        errors.append(
            "FAIL: recorded release downloads must use the documented v2 path "
            f"/apps/{{id}}/releases/{{release_id}}/download/, got {recorded_path!r}"
        )
if THROTTLED_SAMPLE.get("status") != 429 or "Retry-After" not in THROTTLED_SAMPLE.get("headers", {}):
    errors.append("FAIL: the recorded throttled sample must be a 429 with a Retry-After header")

# --- the v2 base URL is the default, and no legacy endpoint remains ---------
base = sync_play["vars"]["splunkbase_api"]
if base != f"{{{{ splunkbase_api_url | default('{V2_BASE}') }}}}":
    errors.append(f"FAIL: the sync base URL must default to the v2 API root, got {base!r}")
for path in SYNC_FILES:
    text = path.read_text()
    for marker in LEGACY_MARKERS:
        if marker in text:
            errors.append(f"FAIL: legacy API marker {marker!r} still present in {path.relative_to(ROOT)}")

# --- the v2 app-detail request shape ----------------------------------------
fetch_task = by_name["Fetch the Splunkbase app detail (v2)"]
fetch = fetch_task["ansible.builtin.uri"]
if fetch["url"] != "{{ splunkbase_api }}/apps/{{ splunkbase_entry.splunkbase_id }}/":
    errors.append(f"FAIL: the app detail must be read from /apps/{{id}}/, got {fetch['url']!r}")
if fetch["method"] != "GET":
    errors.append("FAIL: the app detail is a GET")
if fetch.get("status_code") != [200, 429]:
    errors.append("FAIL: the fetch must accept 200 and treat 429 as retryable, not fatal")
if fetch_task.get("check_mode") is not False:
    errors.append("FAIL: the app-detail fetch is a read-only probe and must run in check mode")
if fetch_task.get("failed_when") is not False:
    errors.append("FAIL: a delisted app (404) or 5xx must register fail-soft, not abort the entry loop")

# --- the 429 backoff: bounded retries honoring Retry-After -------------------
retry_include = by_name["Retry rate-limited app-detail fetches after their Retry-After delay"]
retry_loop = retry_include.get("loop", "")
if "range(0," not in retry_loop or "splunkbase_api_max_retries" not in retry_loop:
    errors.append("FAIL: rate-limit retries must run inside a range() loop bounded by a tunable")
if "| default(" not in retry_loop:
    errors.append("FAIL: the retry cap must stay bounded even when the tunable is unset")
if retry_include.get("when") != "(splunkbase_app_detail.status | default(0)) == 429":
    errors.append("FAIL: retries must run only while the last fetch reported 429")

max_retries = sync_play["vars"].get("splunkbase_api_max_retries")
floor = sync_play["vars"].get("splunkbase_api_retry_floor_seconds")
wait_cap = sync_play["vars"].get("splunkbase_api_retry_max_wait_seconds")
total_cap = sync_play["vars"].get("splunkbase_api_retry_total_cap_seconds")
if not isinstance(max_retries, int) or max_retries < 1:
    errors.append("FAIL: the retry cap must default to a positive integer")
if not isinstance(floor, int) or floor <= 0:
    errors.append("FAIL: the retry floor must default to a positive number of seconds")
if not isinstance(wait_cap, int) or wait_cap <= 0:
    errors.append("FAIL: the per-wait cap must default to a positive number of seconds")
if not isinstance(total_cap, int) or total_cap <= 0:
    errors.append("FAIL: the total-wait cap must default to a positive number of seconds")

reset_budget = by_name["Reset the per-app retry wait budget"]
if reset_budget["ansible.builtin.set_fact"]["splunkbase_retry_wait_total"] != 0:
    errors.append("FAIL: the per-app retry wait budget must reset for every entry")

compute_wait = retry_by_name["Compute the capped Retry-After wait for this attempt"]
wait_expr = compute_wait["ansible.builtin.set_fact"]["splunkbase_retry_wait_seconds"]
throttled = {"status": 429, "retry_after": THROTTLED_SAMPLE["headers"]["Retry-After"]}
wait_context = {
    "splunkbase_api_retry_floor_seconds": floor,
    "splunkbase_api_retry_max_wait_seconds": wait_cap,
}
seconds = _pythonize(render(env, wait_expr, {
    "splunkbase_app_detail": throttled,
    **wait_context,
}))
if seconds != int(THROTTLED_SAMPLE["headers"]["Retry-After"]):
    errors.append(f"FAIL: the wait must honor the recorded Retry-After delay, got {seconds!r}")
unheadered = _pythonize(render(env, wait_expr, {
    "splunkbase_app_detail": {"status": 429},
    **wait_context,
}))
if unheadered != floor:
    errors.append(f"FAIL: a 429 without Retry-After must wait the floor, got {unheadered!r}")
capped = _pythonize(render(env, wait_expr, {
    "splunkbase_app_detail": {"status": 429, "retry_after": wait_cap * 60},
    **wait_context,
}))
if capped != wait_cap:
    errors.append(f"FAIL: a Retry-After above the cap must wait only the cap, got {capped!r}")

budget_guard = retry_by_name["Fail the app when the total retry wait would exceed its bound"]
over_budget = render_when(env, budget_guard, {
    "splunkbase_app_detail": {"status": 429},
    "splunkbase_retry_wait_total": total_cap - floor + 1,
    "splunkbase_retry_wait_seconds": floor,
    "splunkbase_api_retry_total_cap_seconds": total_cap,
})
if over_budget != [True, True]:
    errors.append(f"FAIL: a wait that would exceed the total budget must fail the app, got {over_budget}")
within_budget = render_when(env, budget_guard, {
    "splunkbase_app_detail": {"status": 429},
    "splunkbase_retry_wait_total": total_cap - 2 * floor,
    "splunkbase_retry_wait_seconds": floor,
    "splunkbase_api_retry_total_cap_seconds": total_cap,
})
if within_budget != [True, False]:
    errors.append(f"FAIL: a wait within the total budget must not fail the app, got {within_budget}")
if render_when(env, budget_guard, {
    "splunkbase_app_detail": {"status": 200},
    "splunkbase_retry_wait_total": total_cap,
    "splunkbase_retry_wait_seconds": floor,
    "splunkbase_api_retry_total_cap_seconds": total_cap,
})[0] is not False:
    errors.append("FAIL: a resolved fetch must never hit the total-budget guard")

accumulate = retry_by_name["Accumulate the total retry wait for this app"]
total = render_fact(env, accumulate, {
    "splunkbase_retry_wait_total": floor,
    "splunkbase_retry_wait_seconds": floor,
}, "splunkbase_retry_wait_total")
if total != 2 * floor:
    errors.append(f"FAIL: each wait must add to the per-app total, got {total!r}")

pause_task = retry_by_name["Honor the Retry-After delay from the rate-limited response"]
if render_when(env, pause_task, {"splunkbase_app_detail": {"status": 200}}) != [False]:
    errors.append("FAIL: once the fetch resolves, later retry attempts must not wait again")
paused = _pythonize(render(env,
    pause_task["ansible.builtin.pause"]["seconds"],
    {"splunkbase_retry_wait_seconds": wait_cap}))
if paused != wait_cap:
    errors.append(f"FAIL: the pause must wait the capped computed delay, got {paused!r}")

refetch = by_name["Re-fetch the rate-limited app detail"]
if refetch["ansible.builtin.uri"]["url"] != fetch["url"]:
    errors.append("FAIL: the retry must re-request the same v2 app-detail URL")
if refetch["ansible.builtin.uri"].get("status_code") != [200, 429]:
    errors.append("FAIL: the retry re-fetch must also accept 429 as retryable")
if render_when(env, refetch, {"splunkbase_app_detail": {"status": 429}}) != [True]:
    errors.append("FAIL: a 429 must trigger the capped re-fetch")
if render_when(env, refetch, {"splunkbase_app_detail": {"status": 200}}) != [False]:
    errors.append("FAIL: a successful fetch must stop the retry loop")
if refetch.get("check_mode") is not False:
    errors.append("FAIL: the re-fetch is a read-only probe and must run in check mode")
if refetch.get("failed_when") is not False:
    errors.append("FAIL: the re-fetch must register fail-soft like the initial fetch")

if fetch_task.get("register") != "_splunkbase_fetch_result":
    errors.append("FAIL: the fetch must register into a scratch var consumed by a set_fact carry")
carry = by_name["Carry the fetched app detail for the tasks below"]
if carry["ansible.builtin.set_fact"]["splunkbase_app_detail"] != "{{ _splunkbase_fetch_result }}":
    errors.append("FAIL: the fetched detail must travel as a plain host var (looped-include registers aggregate)")
refetch_task = retry_by_name["Re-fetch the rate-limited app detail"]
if refetch_task.get("register") != "_splunkbase_refetch_result":
    errors.append("FAIL: the re-fetch must register into a scratch var consumed by a set_fact carry")
carry_refetch = retry_by_name["Carry the re-fetched app detail forward"]
if carry_refetch["ansible.builtin.set_fact"]["splunkbase_app_detail"] != "{{ _splunkbase_refetch_result }}":
    errors.append("FAIL: the re-fetched detail must travel as a plain host var")
if render_when(env, carry_refetch, {"_splunkbase_refetch_result": {"skipped": True}}) != [False]:
    errors.append("FAIL: a skipped re-fetch must not clobber the carried detail")
if render_when(env, carry_refetch, {"_splunkbase_refetch_result": {"status": 200}}) != [True]:
    errors.append("FAIL: an executed re-fetch must replace the carried detail")

# --- the recorded app detail resolves through the playbook's expressions ----
entry = {
    "filename": "unifi-cloud-add-on-for-splunk.tar",
    "app_dir": "TA-unifi-cloud",
    "splunkbase_id": 7494,
}
record = by_name["Record the resolved app detail with the registry entry"]
ok = render_when(env, record, {
    "splunkbase_entry": entry,
    "splunkbase_app_detail": {"status": 200, "json": DETAIL_SAMPLE},
})
if ok != [True, True, True]:
    errors.append(f"FAIL: a 200 mapping response must be recorded as resolved, got {ok}")
record_context = render_vars(env, record, {
    "splunkbase_entry": entry,
    "splunkbase_app_detail": {"status": 200, "json": DETAIL_SAMPLE},
})
fields = record_context["_resolved_fields"]
current = DETAIL_SAMPLE["release"]
if fields.get("resolved_version") != current["release_name"]:
    errors.append("FAIL: the latest release must resolve from the v2 detail's current release")
if fields.get("download_path") != current["path"]:
    errors.append("FAIL: the download must use the release path the v2 detail provides")
for field in ("support", "is_splunk_built", "download_count", "rating"):
    if fields.get(field) != DETAIL_SAMPLE[field]:
        errors.append(f"FAIL: the {field} metadata must be recorded from the v2 detail")
if "releases" not in fields:
    errors.append("FAIL: the visible release list must be carried for the history catalogue")

pinned = dict(entry, pin_version="1.2.0+fa48791")
pinned_fields = render_vars(env, record, {
    "splunkbase_entry": pinned,
    "splunkbase_app_detail": {"status": 200, "json": DETAIL_SAMPLE},
})["_resolved_fields"]
pinned_release = next(r for r in DETAIL_SAMPLE["releases"] if r["release_name"] == pinned["pin_version"])
if pinned_fields.get("resolved_version") != pinned_release["release_name"]:
    errors.append("FAIL: a known pin must resolve to the pinned release")
if pinned_fields.get("download_path") != pinned_release["path"]:
    errors.append("FAIL: a known pin must download from the pinned release's path")

unknown = render_vars(env, record, {
    "splunkbase_entry": dict(entry, pin_version="9.9.9"),
    "splunkbase_app_detail": {"status": 200, "json": DETAIL_SAMPLE},
})["_resolved_fields"]
if "resolved_version" in unknown or "download_path" in unknown:
    errors.append("FAIL: a pin matching no visible release must stay unresolved, not fall back to latest")

unresolved_when = render_when(env, record, {
    "splunkbase_entry": entry,
    "splunkbase_app_detail": {"status": 404},
})
if unresolved_when != [False, False, False]:
    errors.append(f"FAIL: a non-200 response must not be recorded as resolved, got {unresolved_when}")
failure_record = by_name["Record entries whose app detail could not be resolved"]
if render_when(env, failure_record, {"splunkbase_entry": entry, "splunkbase_app_detail": {"status": 404}}) != [True]:
    errors.append("FAIL: a non-200 response must keep the entry so it is reported and skipped")
if render_when(env, failure_record, {
    "splunkbase_entry": entry,
    "splunkbase_app_detail": {"status": 200, "json": DETAIL_SAMPLE},
}) != [False]:
    errors.append("FAIL: a resolved entry must not also be recorded as unresolved")

compute = by_name["Compute every resolved release's desired version"]
resolved = _pythonize(render(env,
    compute["ansible.builtin.set_fact"]["splunkbase_desired_all"],
    {"splunkbase_desired_all": [], "item": {**entry, **fields}},
))
if resolved[0]["desired_version"] != current["release_name"]:
    errors.append("FAIL: an unpinned entry tracks the resolved latest version")
pinned_out = _pythonize(render(env,
    compute["ansible.builtin.set_fact"]["splunkbase_desired_all"],
    {"splunkbase_desired_all": [], "item": {**pinned, **pinned_fields}},
))
if pinned_out[0]["desired_version"] != pinned["pin_version"]:
    errors.append("FAIL: a pin overrides the resolved version")
failed = _pythonize(render(env,
    compute["ansible.builtin.set_fact"]["splunkbase_desired_all"],
    {"splunkbase_desired_all": [], "item": dict(entry)},
))
if failed[0]["desired_version"] != "":
    errors.append("FAIL: an unresolved entry yields an empty desired version")

# --- the history catalogue reads v2 release objects --------------------------
catalog = by_name["Add every listed Splunkbase release to the history catalogue"]
pairs = _pythonize(render(env, catalog["loop"], {"splunkbase_app_details": [{**entry, **fields}]}))
candidate = _pythonize(render(env,
    catalog["ansible.builtin.set_fact"]["release_history_candidates"],
    {"release_history_candidates": [], "item": pairs[0]},
))
first_release = DETAIL_SAMPLE["releases"][0]
if candidate[0].get("version") != first_release["release_name"]:
    errors.append("FAIL: history candidates must record the v2 release name")
if candidate[0].get("download_path") != first_release["path"]:
    errors.append("FAIL: history candidates must record the v2 release path")
if V1_DOWNLOAD_PATH.search(candidate[0].get("download_path", "")):
    errors.append("FAIL: history downloads must never request the retired v1 download path")
if not V2_DOWNLOAD_PATH.match(candidate[0].get("download_path", "")):
    errors.append("FAIL: history downloads must request the documented v2 release download path")

# --- downloads follow the release path the v2 API provides ------------------
download = by_name["Download drifted entries from Splunkbase"]["ansible.builtin.get_url"]
if download["url"] != "{{ item.download_path }}":
    errors.append(f"FAIL: latest downloads must follow the release path, got {download['url']!r}")
for label, resolved_fields in (("latest", fields), ("pinned", pinned_fields)):
    requested = resolved_fields.get("download_path", "")
    if V1_DOWNLOAD_PATH.search(requested):
        errors.append(f"FAIL: the {label} download must never request the retired v1 download path")
    if not V2_DOWNLOAD_PATH.match(requested):
        errors.append(
            f"FAIL: the {label} download must request the documented v2 release download path, "
            f"got {requested!r}"
        )
if download["headers"] != {"Authorization": "Bearer {{ splunkbase_token }}"}:
    errors.append("FAIL: downloads must carry the token as a bearer Authorization header")
if download.get("follow_redirects") != "all":
    errors.append("FAIL: the v2 download path redirects to the file and must be followed")
history_download = by_name["Download missing versioned Splunkbase and GitHub releases"]["ansible.builtin.uri"]
if "item.download_path" not in history_download["url"]:
    errors.append("FAIL: versioned history downloads must follow the release path")
if "'Bearer ' ~ splunkbase_token" not in str(history_download.get("headers", "")):
    errors.append("FAIL: versioned history downloads must carry the bearer Authorization header")

# --- the manifest records the metadata as optional fields --------------------
manifest = by_name["Build manifest (app_dir → {version, filename, optional app metadata})"]
manifest_expr = manifest["ansible.builtin.set_fact"]["splunkbase_manifest"]
with_meta = _pythonize(render(env, manifest_expr, {
    "splunkbase_manifest": {},
    "item": {**entry, **fields, "desired_version": current["release_name"]},
}))
expected_keys = {"version", "filename", "support", "is_splunk_built", "download_count", "rating"}
if set(with_meta[entry["app_dir"]]) != expected_keys:
    errors.append(
        f"FAIL: a resolved entry publishes version, filename, and the four metadata fields, "
        f"got {sorted(with_meta[entry['app_dir']])}"
    )
if with_meta[entry["app_dir"]]["download_count"] != DETAIL_SAMPLE["download_count"]:
    errors.append("FAIL: the manifest must carry the v2 download count unchanged")
bare = _pythonize(render(env, manifest_expr, {
    "splunkbase_manifest": {},
    "item": {"app_dir": "manual_app", "desired_version": "1.0", "filename": "manual.tar"},
}))
if set(bare["manual_app"]) != {"version", "filename"}:
    errors.append("FAIL: entries without API metadata publish version and filename only")

if errors:
    print("\n".join(errors))
    sys.exit(1)

print("OK: the sync reads the v2 API, backs off capped on 429, and records the app metadata")
