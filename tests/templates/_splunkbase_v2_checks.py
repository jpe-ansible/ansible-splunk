#!/usr/bin/env python3
"""Shared checks for Splunkbase v2 API test modules.

Provides validation functions for app detail resolution, retry logic,
and manifest building used by the Splunkbase sync test suite.
"""

from _splunkbase_v2_helpers import _pythonize, render, render_fact, render_vars, render_when


def check_app_detail_resolution(env, by_name, DETAIL_SAMPLE, errors):
    """Validate that the recorded app detail resolves through the playbook's expressions."""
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

    return entry, fields, pinned, pinned_fields, current