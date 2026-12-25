#!/usr/bin/env python3
"""
Guard saved-search safety invariants in savedsearches.conf.j2.

Replaces test_cutover_gate.py, retired 2026-08-23 when the staged
disabled-by-default cutover gate it enforced was lifted (operator decision:
enable every detector at once and tune from real firing data instead of
staging one at a time). That test's invariant is gone by design -- deleting
it outright would have left this file enforcing NOTHING about these stanzas,
and the same audit that lifted the gate found several detectors pointed at
indexes with zero events ever. This test keeps the invariants that audit
actually verified true for all 33 detectors it touched:

1. Every scheduled alert (enableSched = 1 and alert.track = 1) throttles its own notification
   rate with `alert.suppress = 1` plus a non-empty `alert.suppress.period`.
   Without it, a detector on a `*/5 * * * *` cron over a noisy or
   structurally-empty index is a pager storm, not a signal.
2. Every by_host splunk_docker_silence_detectors entry declares `disabled`
   explicitly rather than relying on the `| default(0)` in the template, so
   intent is never ambiguous from reading the list alone. Scoped to by_host
   entries only: a non-by_host entry's `disabled` field is not read by
   index_gap_detector at all (it feeds only `index` and `threshold_minutes`
   into that search's case() expression), so requiring it there would
   assert a guarantee the code does not provide.
3. Every alert at the page severity carries its own hub delivery.
4. Every alert that posts to the hub sends summarised rows, never raw events.

Run from repo root:
  python3 tests/templates/test_savedsearch_invariants.py
"""

import re
import sys
from pathlib import Path

from _defaults_loader import load_defaults

from _render_env import ansible_env

try:
    from jinja2 import Environment, FileSystemLoader
except ImportError:
    print("ERROR: jinja2 not installed. Run: pip install jinja2")
    sys.exit(1)

ROOT = Path(__file__).parent.parent.parent
DEFAULTS = load_defaults(ROOT)

# Same stanza-block extraction as the other savedsearches tests.
STANZA_RE = re.compile(r"^\[(\S+)\]$(.*?)(?=^\[|\Z)", re.M | re.S)
ENABLED_RE = re.compile(r"^enableSched\s*=\s*1\s*$", re.M)
TRACKED_ALERT_RE = re.compile(r"^alert\.track\s*=\s*1\s*$", re.M)
SUPPRESS_ON_RE = re.compile(r"^alert\.suppress\s*=\s*1\s*$", re.M)
SUPPRESS_PERIOD_RE = re.compile(r"^alert\.suppress\.period\s*=\s*\S+\s*$", re.M)
SUMMARY_RE = re.compile(r"^search = .*\|\s*(?:stats|tstats|mstats|table|rest|inputlookup)\b", re.M)

env = ansible_env(ROOT / "roles/splunk_docker/templates")
template = env.get_template("savedsearches.conf.j2")
rendered = template.render(
    splunk_docker_ansible_converge_host_count=DEFAULTS["splunk_docker_ansible_converge_host_count"],
    splunk_docker_silence_detectors=DEFAULTS["splunk_docker_silence_detectors"],
    splunk_docker_silence_exemptions=DEFAULTS["splunk_docker_silence_exemptions"],
    splunk_docker_silence_lookback_multiplier=DEFAULTS["splunk_docker_silence_lookback_multiplier"],
    splunk_docker_os_emitter_roster=DEFAULTS["splunk_docker_os_emitter_roster"],
    splunk_docker_indexes_core=DEFAULTS["splunk_docker_indexes_core"],
    splunk_docker_indexes_extra=DEFAULTS["splunk_docker_indexes_extra"],
    splunk_docker_openbao_raft_expected_voters=DEFAULTS["splunk_docker_openbao_raft_expected_voters"],
    splunk_docker_openbao_latency_tail_multiplier=DEFAULTS["splunk_docker_openbao_latency_tail_multiplier"],
    splunk_docker_openbao_latency_tail_floor_ms=DEFAULTS["splunk_docker_openbao_latency_tail_floor_ms"],
    splunk_docker_openbao_latency_tail_min_minutes=DEFAULTS["splunk_docker_openbao_latency_tail_min_minutes"],
    splunk_docker_openbao_raft_commit_sustained_ms=DEFAULTS["splunk_docker_openbao_raft_commit_sustained_ms"],
    splunk_docker_openbao_raft_commit_spike_ms=DEFAULTS["splunk_docker_openbao_raft_commit_spike_ms"],
    splunk_docker_openbao_follower_heartbeat_ms=DEFAULTS["splunk_docker_openbao_follower_heartbeat_ms"],
    splunk_docker_openbao_leader_io_wait_s=DEFAULTS["splunk_docker_openbao_leader_io_wait_s"],
    splunk_docker_openbao_voter_io_wait_s=DEFAULTS["splunk_docker_openbao_voter_io_wait_s"],
    splunk_docker_alert_ntfy_url=None,
)

errors = []

for name, body in ((m.group(1), m.group(2)) for m in STANZA_RE.finditer(rendered)):
    if not ENABLED_RE.search(body) or not TRACKED_ALERT_RE.search(body):
        continue
    if not SUPPRESS_ON_RE.search(body):
        errors.append(f"FAIL: [{name}] is scheduled but has no alert.suppress = 1")
    elif not SUPPRESS_PERIOD_RE.search(body):
        errors.append(f"FAIL: [{name}] has alert.suppress = 1 but no alert.suppress.period")

# 3. Delivery is rendered into each scheduled stanza, never into [default]:
#    the app exports to the system namespace, so a [default] action would
#    fire on every other app's scheduled searches too. Below the page
#    threshold (splunk_docker_alert_page_min_severity) a scheduled stanza is
#    delivered by the alert_digest_12h digest instead of its own webhook, so
#    it is exempt from the webhook requirement -- anything at or above the
#    threshold must still carry the page.
PAGE_MIN_SEVERITY = DEFAULTS.get("splunk_docker_alert_page_min_severity", 5)
delivered = template.render(
    splunk_docker_ansible_converge_host_count=DEFAULTS["splunk_docker_ansible_converge_host_count"],
    splunk_docker_silence_detectors=DEFAULTS["splunk_docker_silence_detectors"],
    splunk_docker_silence_exemptions=DEFAULTS["splunk_docker_silence_exemptions"],
    splunk_docker_silence_lookback_multiplier=DEFAULTS["splunk_docker_silence_lookback_multiplier"],
    splunk_docker_os_emitter_roster=DEFAULTS["splunk_docker_os_emitter_roster"],
    splunk_docker_indexes_core=DEFAULTS["splunk_docker_indexes_core"],
    splunk_docker_indexes_extra=DEFAULTS["splunk_docker_indexes_extra"],
    splunk_docker_openbao_raft_expected_voters=DEFAULTS["splunk_docker_openbao_raft_expected_voters"],
    splunk_docker_openbao_latency_tail_multiplier=DEFAULTS["splunk_docker_openbao_latency_tail_multiplier"],
    splunk_docker_openbao_latency_tail_floor_ms=DEFAULTS["splunk_docker_openbao_latency_tail_floor_ms"],
    splunk_docker_openbao_latency_tail_min_minutes=DEFAULTS["splunk_docker_openbao_latency_tail_min_minutes"],
    splunk_docker_openbao_raft_commit_sustained_ms=DEFAULTS["splunk_docker_openbao_raft_commit_sustained_ms"],
    splunk_docker_openbao_raft_commit_spike_ms=DEFAULTS["splunk_docker_openbao_raft_commit_spike_ms"],
    splunk_docker_openbao_follower_heartbeat_ms=DEFAULTS["splunk_docker_openbao_follower_heartbeat_ms"],
    splunk_docker_openbao_leader_io_wait_s=DEFAULTS["splunk_docker_openbao_leader_io_wait_s"],
    splunk_docker_openbao_voter_io_wait_s=DEFAULTS["splunk_docker_openbao_voter_io_wait_s"],
    splunk_docker_alert_ntfy_url="https://ntfy.example.test/keystone",
    splunk_docker_alert_ntfy_query=DEFAULTS["splunk_docker_alert_ntfy_query"],
)
if re.search(r"^\[default\]$", delivered, re.M):
    errors.append("FAIL: a [default] stanza is rendered; it would export actions to every app")
severity_re = re.compile(r"^alert\.severity\s*=\s*(\d+)\s*$", re.M)
for name, body in ((m.group(1), m.group(2)) for m in STANZA_RE.finditer(delivered)):
    scheduled_tracked = ENABLED_RE.search(body) and TRACKED_ALERT_RE.search(body)
    if scheduled_tracked and not re.search(r"^action\.webhook = 1$", body, re.M):
        severity = severity_re.search(body)
        if severity is None or int(severity.group(1)) >= PAGE_MIN_SEVERITY:
            errors.append(
                f"FAIL: [{name}] is scheduled at or above page severity {PAGE_MIN_SEVERITY} "
                "but carries no action.webhook delivery"
            )
    elif scheduled_tracked and "&tpl=yes&t=" not in body:
        errors.append(f"FAIL: [{name}] hub URL lacks the ntfy title/message templates")
    # 4. The hub refuses a large body, and a webhook carries every field of its first result.
    if re.search(r"^action\.webhook = 1$", body, re.M) and not SUMMARY_RE.search(body):
        errors.append(f"FAIL: [{name}] sends raw events to the hub; end its search with stats or table")

for det in DEFAULTS["splunk_docker_silence_detectors"]:
    if det.get("by_host") and "disabled" not in det:
        errors.append(
            f"FAIL: splunk_docker_silence_detectors entry '{det.get('name', '?')}' is "
            "by_host and has no explicit 'disabled' key (relies on the template's "
            "implicit default)"
        )

if errors:
    for err in errors:
        print(err)
    sys.exit(1)

print(
    "PASS: every scheduled alert suppresses its own notification rate "
    "(alert.suppress = 1 with a period) and every page-threshold alert carries its "
    "own hub delivery (below-threshold alerts are digest-delivered), "
    "no [default] stanza is rendered, and every by_host silence-detector "
    "list entry declares 'disabled' explicitly"
)
print("\nAll tests passed.")
