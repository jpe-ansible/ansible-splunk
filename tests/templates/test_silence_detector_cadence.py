#!/usr/bin/env python3
"""
Guard the two generic silence-detector bugs fixed here:

1. Lookback bug: dispatch.earliest_time was a flat -7d shared by every
   detector regardless of its threshold_minutes. A host silent longer than
   the window has no row for tstats to return at all, so a host silent
   longer than 7 days was invisible to its own detector — exactly the case
   it exists to catch. Fixed by deriving the lookback from each detector's
   own threshold_minutes (guards against it silently reverting to any flat
   constant, not just the old one). Applies to by_host entries, which still
   render their own stanza.

2. Flat-threshold bug: a by_host detector applied ONE threshold_minutes to
   every host on the index regardless of that host's normal logging cadence,
   so a naturally-quiet host fires continuously. Fixed by deriving each
   host's effective threshold from the 95th percentile of its own gaps
   between non-empty 10-minute bins (floored at threshold_minutes), with a
   host_overrides escape hatch.

A non-by_host entry no longer renders its own stanza -- index_gap_detector
replaces the flat per-index stanzas with one report; this
test checks instead that its threshold_minutes reaches index_gap_detector's
case() expression unchanged, so a bad merge or a typo'd index name in that
expression is still caught here rather than only by a full render diff.

Exempt entries (splunk_docker_silence_exemptions) carry the SAME
threshold_minutes into that case() as any other entry -- exemption is a
separate boolean gate (`eval exempt=if(in(index, ...), 1, 0) | where
exempt=0 AND ...`), not a raised threshold. An earlier version of this
search raised an exempt entry's case() threshold instead, which is a no-op
for a never-ingested index: its age_min enters through the synthetic
zero-row append at roughly "since epoch", which exceeds any finite
threshold regardless of how high it is raised. This test checks the boolean
gate, not a threshold substitution.

Run from repo root:
  python3 tests/templates/test_silence_detector_cadence.py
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
DETECTORS = DEFAULTS["splunk_docker_silence_detectors"]
EXEMPTIONS = DEFAULTS["splunk_docker_silence_exemptions"]
MULTIPLIER = DEFAULTS["splunk_docker_silence_lookback_multiplier"]
CADENCE_MULTIPLIER = DEFAULTS["splunk_docker_silence_cadence_multiplier"]
env = ansible_env(ROOT / "roles/splunk_docker/templates")
rendered = env.get_template("savedsearches.conf.j2").render(
    splunk_docker_silence_detectors=DETECTORS,
    splunk_docker_silence_exemptions=EXEMPTIONS,
    splunk_docker_silence_lookback_multiplier=MULTIPLIER,
    splunk_docker_silence_cadence_multiplier=CADENCE_MULTIPLIER,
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
by_name = {}
for stanza in re.finditer(r"^\[(\S+)\]$(.*?)(?=^\[|\Z)", rendered, re.M | re.S):
    by_name[stanza.group(1)] = stanza.group(2)

gap_detector_body = by_name.get("index_gap_detector")
if gap_detector_body is None:
    errors.append("FAIL: [index_gap_detector] not found in rendered output")
gap_detector_search = (
    re.search(r"^search = (.*)$", gap_detector_body, re.M).group(1)
    if gap_detector_body
    else ""
)

# --- every non-by_host entry (detector or exemption) reaches the case() ----
for det in DETECTORS + EXEMPTIONS:
    if det.get("by_host"):
        continue
    if det.get("exempt") and not det.get("exempt_reason"):
        errors.append(f"FAIL: entry '{det['name']}' is exempt but has no exempt_reason")
    # Fixed enum, not free text: the specifics behind an exemption belong in
    # its tracking task, not this public repo (see 11-silence-detectors.yml's
    # field doc).
    if det.get("exempt") and det.get("exempt_reason") not in (
        None,
        "never-ingested",
        "pipeline-unconfirmed",
        "retired",
        "low-volume",
    ):
        errors.append(
            f"FAIL: entry '{det['name']}' has exempt_reason "
            f"{det.get('exempt_reason')!r}, not one of the fixed enum values"
        )
    expected_branch = f'index="{det["index"]}", {det["threshold_minutes"]}'
    if expected_branch not in gap_detector_search:
        errors.append(
            f"FAIL: index_gap_detector's case() is missing "
            f"{expected_branch!r} for entry '{det['name']}'"
        )

# --- every exempt entry's index is named in the boolean exempt gate -------
exempt_indexes = [det["index"] for det in DETECTORS + EXEMPTIONS if det.get("exempt")]
for idx in exempt_indexes:
    expected_membership = f'"{idx}"'
    if "in(index" not in gap_detector_search:
        errors.append(
            "FAIL: index_gap_detector has exempt entries but no "
            "'in(index, ...)' boolean exempt gate in its search"
        )
        break
    if (
        expected_membership
        not in gap_detector_search.split("in(index", 1)[1].split(")", 1)[0]
    ):
        errors.append(
            f"FAIL: exempt index {idx!r} is not named in index_gap_detector's "
            "in(index, ...) exempt gate"
        )
if (
    exempt_indexes
    and "where exempt=0 AND age_min > threshold_minutes" not in gap_detector_search
):
    errors.append(
        "FAIL: index_gap_detector does not gate firing on exempt=0 -- an "
        "exempt index's case() threshold alone cannot suppress it, since a "
        "never-ingested index's age_min already exceeds any finite threshold"
    )

# --- by_host entries: unchanged behaviour -----------------------------------
for det in DETECTORS:
    if not det.get("by_host"):
        continue

    name = f"{det['name']}_silence_detector"
    body = by_name.get(name)
    if body is None:
        errors.append(f"FAIL: [{name}] not found in rendered output")
        continue

    # 1. Lookback must derive from THIS detector's own threshold, not a flat
    # constant. Assert the exact expected value so a regression to any other
    # hardcoded number (old or new) is caught, not just the specific one fixed.
    expected_lookback = f"-{det.get('lookback_minutes', det['threshold_minutes'] * MULTIPLIER)}m"
    m = re.search(r"^dispatch\.earliest_time = (\S+)$", body, re.M)
    if not m or m.group(1) != expected_lookback:
        errors.append(
            f"FAIL: [{name}] dispatch.earliest_time = {m.group(1) if m else 'MISSING'}, "
            f"expected {expected_lookback} (lookback_minutes, else threshold_minutes x lookback multiplier)"
        )

    # 2. by_host detectors must compare against a computed per-host threshold,
    # not the flat threshold_minutes directly.
    if "where minutes_silent > host_threshold_minutes" not in body:
        errors.append(
            f"FAIL: [{name}] is by_host but does not gate on host_threshold_minutes"
        )
    if "perc95(gap_minutes) as p95_gap_minutes by host" not in body:
        errors.append(
            f"FAIL: [{name}] is by_host but computes no per-host cadence baseline"
        )
    # 3. The baseline is the p95 of gaps between time bins, not an average
    # over raw events: an average understates a bursty emitter's real gap
    # and fires on it between bursts.
    if "avg_gap_minutes" in body or "by host _time span=10m" not in body:
        errors.append(
            f"FAIL: [{name}] baseline is not the per-host p95 gap between 10m bins"
        )
    # 4. The min-history filter must not drop the empty-index sentinel row.
    if "where coalesce(active_bins, " not in body:
        errors.append(
            f"FAIL: [{name}] min_active_bins filter would drop the empty-index sentinel"
        )
    # 6. One notification per silent host, suppressed per host: each host
    # pages once per suppress period, and a newly silent host pages at once,
    # so a host joining or leaving the set does not re-page the others.
    # silent_hosts stays on every row so each notification still names the
    # full set.
    if det.get("digest"):
        errors.append(
            f"FAIL: [{name}] sets digest on its defaults entry, which the "
            "template no longer reads -- per-host suppression owns the paging"
        )
    pages_correctly = (
        re.search(r"^alert\.digest_mode = 0$", body, re.M)
        and re.search(r"^alert\.suppress\.fields = host$", body, re.M)
    )
    if 'eventstats values(host) as silent_hosts' not in body or not pages_correctly:
        errors.append(f"FAIL: [{name}] does not page correctly for its silent-host set")
    # 5. An event-driven host (p95 gap above max_baseline_minutes) is skipped.
    if "max_baseline_minutes" in det and (
        f"coalesce(p95_gap_minutes, 0) <= {det['max_baseline_minutes']}" not in body
    ):
        errors.append(f"FAIL: [{name}] ignores its max_baseline_minutes filter")

if errors:
    for err in errors:
        print(err)
    sys.exit(1)

by_host_count = sum(1 for det in DETECTORS if det.get("by_host"))
non_by_host_count = len(DETECTORS) - by_host_count + len(EXEMPTIONS)
print(
    f"PASS: {by_host_count} by_host silence detector(s) have a threshold-derived lookback and "
    f"gate on a cadence-derived per-host threshold; the remaining "
    f"{non_by_host_count} entries reach index_gap_detector's case() with their own "
    f"threshold_minutes, and {len(exempt_indexes)} of them are excluded from firing by "
    f"the separate exempt=0 boolean gate"
)
print("\nAll tests passed.")
