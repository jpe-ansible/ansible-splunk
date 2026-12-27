#!/usr/bin/env python3
"""
Guard OpenBao privileged-use paging and its daily digest.

Audit _time is the record's own time, so a replayed backlog lands hours in
the past. Both privileged-use stanzas classify on index time: the base
search is bounded by _index_earliest/_index_latest (classify once, on
arrival) with an earliest_time wide enough to reach those late records.

Privileged use inside the open admin window by the window's own identity
(AppRole ai-admin-session) is routine and must not page. openbao_privileged_use
keeps only privileged use under any other identity, throttled by caller and
policies for 24h (one page per identity and policy set per day), and
openbao_window_privileged_use_digest records the in-window events once a day
on the alert topic. The paging and digest stanzas render one shared selection
pipeline, so their coverage can neither overlap nor skip an event.

Run from repo root:
  python3 tests/templates/test_openbao_privileged_use.py
"""

import re
import sys

from _openbao_privileged_use import render_savedsearches, search_text, setting

rendered = render_savedsearches()

WINDOW_ROLE = "ai-admin-session"
SELECTED_CLAUSE = f"| where 'auth.metadata.role_name'=\"{WINDOW_ROLE}\""
EXCLUDED_CLAUSE = f"| where NOT ('auth.metadata.role_name'=\"{WINDOW_ROLE}\")"

m = re.search(r"^\[openbao_privileged_use\]$(.*?)(?=^\[|\Z)", rendered, re.M | re.S)
dm = re.search(r"^\[openbao_window_privileged_use_digest\]$(.*?)(?=^\[|\Z)", rendered, re.M | re.S)

errors = []
if not m:
    errors.append("FAIL: [openbao_privileged_use] not found in rendered output")
if not dm:
    errors.append("FAIL: [openbao_window_privileged_use_digest] not found in rendered output")

stanza = m.group(1) if m else ""


def shared_pipeline(search_text):
    """The selection pipeline both stanzas render: everything between the
    base search's index-time bound and the stanza's own window branch."""
    _, _, tail = search_text.partition("_index_latest=now ")
    return tail.split(EXCLUDED_CLAUSE, 1)[0].split(SELECTED_CLAUSE, 1)[0]


search = search_text(stanza)
full_search = search
base = search.split("|", 1)[0] if search else ""
earliest = re.search(r"^dispatch\.earliest_time = -(\d+)h$", stanza, re.M)

if "_index_earliest=-6m" not in base or "_index_latest=now" not in base:
    errors.append("FAIL: base search is not bounded by _index_earliest=-6m/_index_latest=now")
if not earliest or int(earliest.group(1)) < 24:
    errors.append("FAIL: dispatch.earliest_time must reach at least -24h of record time")

privileged_predicates = (
    "'auth.metadata.role_name'=\"github-admin-claude\"",
    'token_type="root"',
    'like(policies, "%root%")',
    'like(policies, "%ai-admin%")',
    'like(\'request.path\', "sys/generate-root%")',
    'like(\'request.path\', "sys/rekey%")',
    'like(\'request.path\', "sys/policies/%")',
    'like(\'request.path\', "sys/audit%")',
    'like(\'request.path\', "sys/mounts%")',
    'like(\'request.path\', "sys/auth%")',
    'like(\'request.path\', "auth/approle/role/%")',
    "'request.operation'=\"create\"",
    "'request.operation'=\"update\"",
    "'request.operation'=\"delete\"",
    'in(caller, "approle-issuer", "approle-secret-id-rotate", "approle-secret-id-rotate-scheduled", "secret-age-audit", "splunk-mcp-rotate", "ai-rotate", "apps-rotate", "rustfs-rotate")',
)
pipeline = shared_pipeline(search)
for predicate in privileged_predicates:
    if predicate not in pipeline:
        errors.append(f"FAIL: privileged-use selection lost predicate {predicate}")

reason_case = re.search(r'eval reason=case\((.*true\(\), "privileged path access"\))', pipeline)
if not reason_case:
    errors.append("FAIL: reason classification is missing from the shared selection pipeline")
else:
    reason = reason_case.group(1)
    ordered_reasons = (
        'token_type="root"',
        'like(policies, "%root%")',
        'like(policies, "%ai-admin%")',
        'like(\'request.path\', "sys/generate-root%")',
        'like(\'request.path\', "sys/rekey%")',
        'like(\'request.path\', "auth/approle/role/%")',
        '"sensitive management operation"',
        'role_name\'="github-admin-claude"',
    )
    positions = [reason.find(marker) for marker in ordered_reasons]
    if any(position < 0 for position in positions):
        errors.append("FAIL: root, sensitive-operation, or role reason is missing")
    elif positions != sorted(positions):
        errors.append("FAIL: generic github-admin-claude reason masks a specific privileged reason")

# The paging stanza drops in-window use AFTER the privileged selection and
# BEFORE the table: nothing in-window reaches its results, so nothing
# in-window reaches its Slack action.
if EXCLUDED_CLAUSE not in search:
    errors.append("FAIL: paging search does not exclude in-window privileged use")
elif f"'auth.metadata.role_name'!=\"{WINDOW_ROLE}\"" in search:
    errors.append(
        "FAIL: paging search excludes with field!=\"value\", which Splunk reads as "
        "null != value and silently drops privileged use by identities with no role_name"
    )
else:
    if not search.index(EXCLUDED_CLAUSE) > search.index("spath input=j"):
        errors.append("FAIL: in-window exclusion runs before the privileged selection")
    if not search.index(EXCLUDED_CLAUSE) < search.index("| table"):
        errors.append("FAIL: in-window exclusion runs after the alert result table")

table_fields = full_search.rsplit("| table ", 1)[-1].split()
for field in ("caller", "policies"):
    if field not in table_fields:
        errors.append(f"FAIL: suppression key {field} is not kept in the alert's result table")

period = re.fullmatch(r"24h", setting(stanza, "alert.suppress.period") or "")
if setting(stanza, "alert.suppress") != "1" or not period:
    errors.append("FAIL: paging alert suppression must be exactly 24h")
if setting(stanza, "alert.suppress.fields") != "caller,policies":
    errors.append("FAIL: paging alert does not throttle by caller and policies")
if setting(stanza, "alert.digest_mode") is not None:
    errors.append("FAIL: paging alert digest mode changed without verified delivery semantics")


def alerts(rows, fields, seen):
    """Splunk field suppression: a row alerts only if its key is unseen."""
    fired = 0
    for row in rows:
        key = tuple(row.get(f) for f in fields)
        if key not in seen:
            seen.add(key)
            fired += 1
    return fired


fields = (setting(stanza, "alert.suppress.fields") or "").split(",")
seen = set()
first = alerts([{"caller": "deploy", "policies": "ai-admin"}], fields, seen)
replayed = alerts([{"caller": "deploy", "policies": "ai-admin"}], fields, seen)
new_identity = alerts([{"caller": "breakglass", "policies": "ai-admin"}], fields, seen)
new_policy = alerts([{"caller": "deploy", "policies": "root"}], fields, seen)
if (first, replayed, new_identity, new_policy) != (1, 0, 1, 1):
    errors.append(
        f"FAIL: suppression on {fields} gave first/replayed/new-identity/new-policy="
        f"{first}/{replayed}/{new_identity}/{new_policy}, want 1/0/1/1"
    )


def rows_surviving_window_filter(rows, search_text):
    """Apply the stanza's window filter to rows that already passed the
    privileged selection. Splunk's NOT(field="value") keeps a row whose field
    is null, unlike field!="value"."""
    found = re.search(
        r"\| where NOT \('auth\.metadata\.role_name'=\"" + re.escape(WINDOW_ROLE) + r"\"\)",
        search_text,
    )
    if not found:
        return None
    return [row for row in rows if row.get("role_name") != WINDOW_ROLE]


privileged_rows = [
    {"role_name": WINDOW_ROLE},
    {"role_name": None},
    {"role_name": "github-admin-claude"},
]
survivors = rows_surviving_window_filter(privileged_rows, search)
if survivors is None:
    errors.append("FAIL: paging search carries no in-window exclusion to simulate")
elif [row.get("role_name") for row in survivors] != [None, "github-admin-claude"]:
    errors.append(
        "FAIL: in-window rows survived to the paging alert, or a null role_name "
        f"was dropped: {[row.get('role_name') for row in survivors]}"
    )

# The digest is the complement: same selection pipeline, the in-window branch,
# one deduplicated line per event, delivered off the paging path.
if dm:
    digest_body = dm.group(1)
    digest_search = search_text(digest_body)
    digest_base = digest_search.split("|", 1)[0] if digest_search else ""
    digest_earliest = re.search(r"^dispatch\.earliest_time = -(\d+)h$", digest_body, re.M)
    if "_index_earliest=-24h" not in digest_base or "_index_latest=now" not in digest_base:
        errors.append("FAIL: digest base search is not bounded by _index_earliest=-24h/_index_latest=now")
    if not digest_earliest or int(digest_earliest.group(1)) < 24:
        errors.append("FAIL: digest dispatch.earliest_time must reach at least -24h of record time")
    if SELECTED_CLAUSE not in digest_search:
        errors.append("FAIL: digest search does not select in-window privileged use")
    elif digest_search.index(SELECTED_CLAUSE) < digest_search.index("spath input=j"):
        errors.append("FAIL: digest in-window selection runs before the privileged selection")
    if shared_pipeline(digest_search) != pipeline:
        errors.append("FAIL: digest selection pipeline drifted from the paging alert's")
    if "| eval request_id='request.id' | dedup request_id" not in digest_search:
        errors.append("FAIL: digest does not dedup replayed copies on the record's request id")
    for fragment in (
        "eventstats values(caller) as callers",
        "paths=mvjoin(mvsort(paths), \",\")",
    ):
        if fragment not in digest_search:
            errors.append(f"FAIL: digest does not aggregate its per-row list ({fragment})")
    for key, want in (
        ("alert.digest_mode", "1"),
        ("alert.suppress", "1"),
        ("alert.suppress.period", "24h"),
        ("alert.track", "0"),
    ):
        if setting(digest_body, key) != want:
            errors.append(f"FAIL: digest {key} is {setting(digest_body, key)!r}, want {want!r}")
    if setting(digest_body, "alert.suppress.fields") is not None:
        errors.append("FAIL: digest sets alert.suppress.fields and splits the daily list")

delivered = render_savedsearches(alert_ntfy_url="https://ntfy.example.test/keystone")
delivered_stanzas = {
    name: body
    for name, body in (
        (mm.group(1), mm.group(2))
        for mm in re.finditer(r"^\[(\S+)\]$(.*?)(?=^\[|\Z)", delivered, re.M | re.S)
    )
}
paging_url = setting(delivered_stanzas.get("openbao_privileged_use", ""), "action.webhook.param.url") or ""
digest_url = setting(delivered_stanzas.get("openbao_window_privileged_use_digest", ""), "action.webhook.param.url") or ""
if "/alert?" not in paging_url or digest_url != paging_url:
    errors.append("FAIL: privileged use and its window digest must both reach alert")
if setting(delivered_stanzas.get("openbao_privileged_use", ""), "alert.track") != "1":
    errors.append("FAIL: privileged-use alert lost tracking")

for err in errors:
    print(err)
if errors:
    sys.exit(1)
print("PASS: privileged use and the daily window digest share the alert topic")
