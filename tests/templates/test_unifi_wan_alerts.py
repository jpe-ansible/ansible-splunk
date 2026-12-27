#!/usr/bin/env python3
"""
Guard index_gap_exempt_report (informational daily report):

1. It has one webhook URL
   on the status topic with the ntfy message template query.

Run from repo root:
  python3 tests/templates/test_unifi_wan_alerts.py
"""

import re
import sys
from pathlib import Path

from _defaults_loader import load_defaults

from _render_env import ansible_env

ROOT = Path(__file__).parent.parent.parent
DEFAULTS = load_defaults(ROOT)
NTFY = "https://ntfy.example.test/keystone"
BASE = NTFY.rsplit("/", 1)[0]
PAGE = BASE + "/" + DEFAULTS["splunk_docker_alert_ntfy_page_topic"]

env = ansible_env(ROOT / "roles/splunk_docker/templates")
env.filters["regex_escape"] = re.escape
env.filters["comment"] = lambda text: f"# {text}"
rendered = env.get_template("savedsearches.conf.j2").render(
    splunk_docker_ansible_converge_host_count=DEFAULTS["splunk_docker_ansible_converge_host_count"],
    splunk_docker_silence_detectors=DEFAULTS["splunk_docker_silence_detectors"],
    splunk_docker_silence_exemptions=DEFAULTS["splunk_docker_silence_exemptions"],
    splunk_docker_silence_lookback_multiplier=DEFAULTS["splunk_docker_silence_lookback_multiplier"],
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
    splunk_docker_alert_ntfy_url=NTFY,
    splunk_docker_alert_ntfy_query=DEFAULTS["splunk_docker_alert_ntfy_query"],
    splunk_docker_alert_ntfy_page_topic=DEFAULTS["splunk_docker_alert_ntfy_page_topic"],
    splunk_docker_alert_slack_webhook=None,
)
allowlist = re.compile(env.from_string(DEFAULTS["splunk_docker_alert_webhook_allowlist"]).render(
    splunk_docker_alert_ntfy_base=BASE,
))
stanzas = {
    m.group(1): m.group(2)
    for m in re.finditer(r"^\[(\S+)\]$(.*?)(?=^\[|\Z)", rendered, re.M | re.S)
}


def test_index_gap_exempt_report_uses_status_delivery():
    report = stanzas.get("index_gap_exempt_report")
    assert report is not None, "[index_gap_exempt_report] not rendered"

    urls = re.findall(r"^action\.webhook\.param\.url = (.*)$", report, re.M)
    assert len(urls) == 1, (
        f"exempt report has {len(urls)} webhook URL keys, expected exactly one"
    )
    url = urls[0]
    status_topic = BASE + "/status"
    assert url.startswith(status_topic), f"exempt report is not on the status topic: {url[:80]}"
    assert "/status" in url
    assert "tpl=yes" in url, "exempt report URL is missing the ntfy template query parameter tpl=yes"
    # Splunk drops a webhook to an unlisted URL without an error.
    assert allowlist.match(url), "the status topic URL is not admitted by the webhook allowlist"


errors = []

if not allowlist.match(NTFY + "?priority=high"):
    errors.append("FAIL: the keystone URL is no longer admitted by the allowlist")
if not allowlist.match(PAGE + "?priority=high"):
    errors.append("FAIL: the critical page URL is not admitted by the allowlist")
if allowlist.match("https://ntfy.example.test/other?x=1"):
    errors.append("FAIL: the allowlist admits an unrelated topic")

if allowlist.match(BASE + ".other/critical"):
    errors.append("FAIL: the allowlist admits a longer host name")

if errors:
    for err in errors:
        print(err)
    sys.exit(1)

if __name__ == "__main__":
    test_index_gap_exempt_report_uses_status_delivery()

print(
    "PASS: index_gap_exempt_report uses status delivery and the webhook "
    "allowlist admits only configured topics"
)
print("\nAll tests passed.")
