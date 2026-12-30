#!/usr/bin/env python3
"""The sync records a support tier and a popularity rank for every mirrored app."""

import copy
import json
import sys

from _splunkbase_v2_fixtures import DETAIL_SAMPLE, by_name, env
from _splunkbase_v2_helpers import _pythonize, render, render_fact, render_vars

errors = []

ENTRY = {"filename": "app-one.tar", "app_dir": "TA-app-one", "splunkbase_id": 1234}
RECORD = by_name["Record the resolved app detail with the registry entry"]


def resolve_detail(overrides=None, drops=()):
    """Resolve ENTRY against the recorded detail with test-only edits."""
    detail = copy.deepcopy(DETAIL_SAMPLE)
    for key in drops:
        detail.pop(key, None)
    detail.update(overrides or {})
    return render_vars(env, RECORD, {
        "splunkbase_entry": ENTRY,
        "splunkbase_app_detail": {"status": 200, "json": detail},
    })["_resolved_fields"]


# --- the tier maps every documented support value onto one of four values ---
tier_cases = [
    ({"is_splunk_built": True}, (), "splunk"),
    ({"is_splunk_built": False, "support": "cisco"}, (), "splunk"),
    ({"is_splunk_built": False, "support": "CISCO"}, (), "splunk"),
    ({"is_splunk_built": False, "support": "splunk"}, (), "splunk"),
    ({"is_splunk_built": False, "support": "SPLUNK"}, (), "splunk"),
    ({"is_splunk_built": False, "support": "premium"}, (), "splunk"),
    ({"is_splunk_built": False, "support": "PREMIUM"}, (), "splunk"),
    ({"is_splunk_built": False, "support": "developer"}, (), "developer"),
    ({"is_splunk_built": False, "support": "community"}, (), "community"),
    ({"is_splunk_built": False, "support": "not_supported"}, (), "community"),
    ({"is_splunk_built": False, "support": "Not_Supported"}, (), "community"),
    ({"is_splunk_built": False, "support": "vendor"}, (), "community"),
    ({"is_splunk_built": False, "support": "unsupported"}, (), "community"),
    ({"is_splunk_built": False}, ("support",), "unknown"),
    ({}, ("support", "is_splunk_built"), "unknown"),
]
for overrides, drops, expected in tier_cases:
    tier = resolve_detail(overrides, drops).get("tier")
    if tier != expected:
        errors.append(
            f"FAIL: support={overrides.get('support')!r} "
            f"is_splunk_built={overrides.get('is_splunk_built')!r} "
            f"(drops={drops}) must derive the {expected} tier, got {tier!r}"
        )

# --- the raw source fields stay beside the tier, null when the API lacks them
splunk_built_without_support = resolve_detail({"is_splunk_built": True}, drops=("support",))
if splunk_built_without_support.get("support") is not None:
    errors.append("FAIL: a missing support field must be recorded as null beside the tier")
if splunk_built_without_support.get("is_splunk_built") is not True:
    errors.append("FAIL: the raw is_splunk_built field must be kept unchanged beside the tier")

sparse = resolve_detail({}, drops=("rating", "archive_status", "download_count"))
for field in ("support", "is_splunk_built", "download_count", "rating", "archive_status"):
    if field not in sparse:
        errors.append(f"FAIL: a resolved entry must carry {field} even when the API lacks it")
if sparse.get("rating") is not None or sparse.get("archive_status") is not None \
        or sparse.get("download_count") is not None:
    errors.append("FAIL: fields the API response lacks must be recorded as null, not dropped")
if sparse.get("support") != DETAIL_SAMPLE["support"]:
    errors.append("FAIL: fields the API provides must be recorded unchanged")

recorded_archive_status = resolve_detail({"archive_status": "approved"})
if recorded_archive_status.get("archive_status") != "approved":
    errors.append("FAIL: an archive_status the API provides must be recorded unchanged")

# --- the manifest carries the tier and the metadata as one record -----------
manifest_task = by_name["Build manifest (app_dir → {version, filename, optional app metadata})"]
manifest_entry = _pythonize(render(env,
    manifest_task["ansible.builtin.set_fact"]["splunkbase_manifest"],
    {"splunkbase_manifest": {}, "item": {**ENTRY, **sparse, "desired_version": "1.0"}},
))[ENTRY["app_dir"]]
expected_keys = {"version", "filename", "tier", "support", "is_splunk_built",
                 "download_count", "rating", "archive_status"}
if set(manifest_entry) != expected_keys:
    errors.append(
        f"FAIL: a sparse detail must publish version, filename, the tier, and null-filled "
        f"metadata, got {sorted(manifest_entry)}"
    )
if manifest_entry.get("tier") != "developer" or manifest_entry.get("archive_status") is not None:
    errors.append("FAIL: the manifest tier and null metadata must survive manifest building")

# --- the tier is an object tag and a desired tag beside the existing ones ---
decisions = by_name["Compute sync decisions (bucket tag vs resolved latest)"]
env.filters["from_json"] = json.loads
env.filters["items2dict"] = lambda rows, key_name, value_name: {
    row[key_name]: row[value_name] for row in rows
}


def plan_for(entry):
    tags = {
        "channel": "latest",
        "version": entry["desired_version"],
        "splunkbase_id": str(entry["splunkbase_id"]),
        "tier": entry.get("tier", "community"),
    }
    result = {
        "rc": 0,
        "item": entry,
        "stdout": json.dumps([
            {"Key": key, "Value": value} for key, value in tags.items()
        ]),
    }
    return render_fact(
        env,
        decisions,
        {"object_storage_tag_query": {"results": [result]}},
        "splunkbase_plan",
    )[0]


desired = plan_for({"filename": "app-one.tar", "desired_version": "2.0", "splunkbase_id": 1234, "tier": "splunk"})
if desired.get("needs_tag") is not False:
    errors.append("FAIL: desired tags must include the resolved tier beside channel, version, and ID")
untiered = plan_for({"filename": "app-one.tar", "desired_version": "2.0", "splunkbase_id": 1234})
if untiered.get("needs_tag") is not False or untiered.get("current_tags", {}).get("tier") != "community":
    errors.append("FAIL: a desired tag without a resolved tier must fall back to community")

tagging = by_name["Tag object-storage objects as the current latest release"]["ansible.builtin.command"]["argv"][-1]
if "'Key': 'tier'" not in tagging:
    errors.append("FAIL: object writes must tag the tier beside channel, version, and splunkbase_id")
if "item.tier | default('community', true)" not in tagging:
    errors.append("FAIL: the tier tag must use the same value expression as the desired tags")

# --- popularity ranks within each tier, 1 = most downloads -----------------
# download_count is the string the v2 API returns; "many" is a non-digit
# value that must rank as unknown.
manifest = {
    "splunk_top": {"version": "1.0", "filename": "top.tar", "tier": "splunk", "download_count": "500"},
    "splunk_tie": {"version": "1.0", "filename": "tie.tar", "tier": "splunk", "download_count": "500"},
    "splunk_mid": {"version": "1.0", "filename": "mid.tar", "tier": "splunk", "download_count": "100"},
    "dev_top": {"version": "1.0", "filename": "dev.tar", "tier": "developer", "download_count": "300"},
    "dev_low": {"version": "1.0", "filename": "devlow.tar", "tier": "developer", "download_count": "10"},
    "comm_low": {"version": "1.0", "filename": "com.tar", "tier": "community", "download_count": "20"},
    "comm_unknown": {"version": "1.0", "filename": "unknown.tar", "tier": "community", "download_count": None},
    "comm_bad": {"version": "1.0", "filename": "bad.tar", "tier": "community", "download_count": "many"},
    "legacy_entry": {"version": "1.0", "filename": "legacy.tar"},
}
collect = by_name["Collect manifest apps for popularity ranking"]
rank = by_name["Record popularity rank in the manifest (1 = most downloads within its tier)"]
for task in (collect, rank):
    if task.get("when") != "splunkbase_manifest_work_required | bool":
        errors.append(f"FAIL: ranking must be gated on manifest work ({task['name']})")
    if task.get("changed_when") is not False:
        errors.append(f"FAIL: ranking must not report changes ({task['name']})")

apps = []
collect_expr = collect["ansible.builtin.set_fact"]["splunkbase_popularity_apps"]
for key in manifest:
    apps = _pythonize(render(env, collect_expr, {
        "splunkbase_popularity_apps": apps,
        "splunkbase_manifest": manifest,
        "item": key,
    }))
by_dir = {app["app_dir"]: app for app in apps}
if (by_dir["comm_unknown"]["downloads"] != -1 or by_dir["legacy_entry"]["downloads"] != -1
        or by_dir["comm_bad"]["downloads"] != -1):
    errors.append("FAIL: apps without a counted download count must rank behind counted apps")

rank_expr = rank["ansible.builtin.set_fact"]["splunkbase_manifest"]
for app in apps:
    manifest = _pythonize(render(env, rank_expr, {
        "splunkbase_manifest": manifest,
        "splunkbase_popularity_apps": apps,
        "item": app,
    }))
expected_ranks = {
    "splunk_top": 1, "splunk_tie": 1, "splunk_mid": 3,
    "dev_top": 1, "dev_low": 2,
    "comm_low": 1, "comm_unknown": 2, "comm_bad": 2,
    "legacy_entry": 1,
}
for app_dir, expected in expected_ranks.items():
    actual = manifest[app_dir].get("popularity_rank")
    if actual != expected:
        errors.append(
            f"FAIL: {app_dir} must rank {expected} within its tier "
            f"(1 = most downloads, ties share a rank), got {actual}"
        )
# The rank is per tier: the top developer app outranks nothing outside it even
# though a splunk-tier app has more downloads overall.
if manifest["dev_top"]["popularity_rank"] != 1 or manifest["splunk_top"]["popularity_rank"] != 1:
    errors.append("FAIL: ranks must be computed within each tier, not across the whole manifest")

if errors:
    print("\n".join(errors))
    sys.exit(1)

print("OK: the sync records the support tier, null-safe metadata, the tier tag, and per-tier popularity ranks")
