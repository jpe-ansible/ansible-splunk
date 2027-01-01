#!/usr/bin/env python3
"""The Splunkbase sync speaks the documented v2 API: request paths, response shape, metadata."""

import re
import sys

from _splunkbase_v2_fixtures import DETAIL_SAMPLE, PLAYBOOK, ROOT, TASKS, by_name, env, sync_play
from _splunkbase_v2_helpers import _pythonize, render, render_fact, render_vars, render_when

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
if "archive_status" not in fields or fields["archive_status"] is not None:
    errors.append("FAIL: an archive_status the detail lacks must be recorded as null, not omitted")
if fields.get("tier") != "developer":
    errors.append(
        f"FAIL: support={DETAIL_SAMPLE['support']!r} with is_splunk_built="
        f"{DETAIL_SAMPLE['is_splunk_built']!r} must derive the developer tier, got {fields.get('tier')!r}"
    )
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
if "loop" in compute:
    errors.append("FAIL: desired versions must be computed in one set_fact expression")
resolved = render_fact(env, compute,
                       {"splunkbase_app_details": [{**entry, **fields}]},
                       "splunkbase_desired_all")
if resolved[0]["desired_version"] != current["release_name"]:
    errors.append("FAIL: an unpinned entry tracks the resolved latest version")
pinned_out = render_fact(env, compute,
                         {"splunkbase_app_details": [{**pinned, **pinned_fields}]},
                         "splunkbase_desired_all")
if pinned_out[0]["desired_version"] != pinned["pin_version"]:
    errors.append("FAIL: a pin overrides the resolved version")
failed = render_fact(env, compute,
                     {"splunkbase_app_details": [dict(entry)]},
                     "splunkbase_desired_all")
if failed[0]["desired_version"] != "":
    errors.append("FAIL: an unresolved entry yields an empty desired version")

# --- the history catalogue reads v2 release objects --------------------------
catalog = by_name["Add every listed Splunkbase release to the history catalogue"]
if "loop" in catalog:
    errors.append("FAIL: release history candidates must be built in one set_fact expression")
candidate = render_fact(env, catalog,
                        {"splunkbase_app_details": [{**entry, **fields}]},
                        "release_history_candidates")
first_release = DETAIL_SAMPLE["releases"][0]
if candidate[0].get("version") != first_release["release_name"]:
    errors.append("FAIL: history candidates must record the v2 release name")
if candidate[0].get("download_path") != first_release["path"]:
    errors.append("FAIL: history candidates must record the v2 release path")
if V1_DOWNLOAD_PATH.search(candidate[0].get("download_path", "")):
    errors.append("FAIL: history downloads must never request the retired v1 download path")
if not V2_DOWNLOAD_PATH.match(candidate[0].get("download_path", "")):
    errors.append("FAIL: history downloads must request the documented v2 release download path")

# --- the bearer token comes from the documented login response ----------------
login_response = {"json": {"status_code": 200, "data": {"token": "sample-token", "user": {}}}}
token = render_fact(env, by_name["Extract the Splunkbase bearer token"],
                    {"splunkbase_login": login_response}, "splunkbase_token")
if token != "sample-token":
    errors.append(f"FAIL: the token must be read from the login response's data, got {token!r}")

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
if "follow_redirects" in download:
    errors.append("FAIL: get_url follows redirects by itself and refuses a follow_redirects option")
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
expected_keys = {"version", "filename", "support", "is_splunk_built", "download_count",
                 "rating", "archive_status", "tier"}
if set(with_meta[entry["app_dir"]]) != expected_keys:
    errors.append(
        f"FAIL: a resolved entry publishes version, filename, the tier, and the metadata fields, "
        f"got {sorted(with_meta[entry['app_dir']])}"
    )
if with_meta[entry["app_dir"]]["download_count"] != DETAIL_SAMPLE["download_count"]:
    errors.append("FAIL: the manifest must carry the v2 download count unchanged")
if with_meta[entry["app_dir"]]["archive_status"] is not None:
    errors.append("FAIL: the manifest must carry a missing archive_status as null")
if with_meta[entry["app_dir"]]["tier"] != "developer":
    errors.append("FAIL: the manifest must carry the derived support tier")
bare = _pythonize(render(env, manifest_expr, {
    "splunkbase_manifest": {},
    "item": {"app_dir": "manual_app", "desired_version": "1.0", "filename": "manual.tar"},
}))
if set(bare["manual_app"]) != {"version", "filename"}:
    errors.append("FAIL: entries without API metadata publish version and filename only")

if errors:
    print("\n".join(errors))
    sys.exit(1)

print("OK: the sync reads the v2 API request paths and records the app metadata")
