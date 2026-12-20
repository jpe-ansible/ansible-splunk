#!/usr/bin/env python3
"""
Guard the gateway WAN alerts (savedsearches/19-unifi-wan.j2):

1. unifi_wan_transition publishes to the hub's status topic (informational,
   not the alert channel), per result, for the Down / Restored / failover CEF
   signatures, and the webhook allowlist in alert_actions.conf admits that URL
   (Splunk drops a webhook to an unlisted URL without an error).
2. unifi_wan_down pages the critical topic and fires
   only on a WAN whose latest Down/Restored event is Down.
3. index_gap_exempt_report (informational daily report) has one webhook URL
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
PAGE = NTFY.rsplit("/", 1)[0] + "/" + DEFAULTS["splunk_docker_alert_ntfy_page_topic"]
YOUTRACK = NTFY.rsplit("/", 1)[0] + "/youtrack"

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
    splunk_docker_web_base_url="https://splunk.example.test",
)
actions = env.get_template("alert_actions.conf.j2").render(
    ansible_managed="test",
    splunk_docker_alert_ntfy_url=NTFY,
    splunk_docker_alert_ntfy_page_topic=DEFAULTS["splunk_docker_alert_ntfy_page_topic"],
    splunk_docker_alert_slack_webhook=None,
)
stanzas = {
    m.group(1): m.group(2)
    for m in re.finditer(r"^\[(\S+)\]$(.*?)(?=^\[|\Z)", rendered, re.M | re.S)
}
allowlist = re.findall(r"^allowlist\.\S+ = (.*)$", actions, re.M)


def value(body, key):
    m = re.search(rf"^{re.escape(key)} = (.*)$", body, re.M)
    return m.group(1) if m else None


def test_index_gap_exempt_report_uses_status_delivery():
    report = stanzas.get("index_gap_exempt_report")
    assert report is not None, "[index_gap_exempt_report] not rendered"

    urls = re.findall(r"^action\.webhook\.param\.url = (.*)$", report, re.M)
    assert len(urls) == 1, (
        f"exempt report has {len(urls)} webhook URL keys, expected exactly one"
    )
    url = urls[0]
    status_topic = NTFY.rsplit("/", 1)[0] + "/status"
    assert url.startswith(status_topic), f"exempt report is not on the status topic: {url[:80]}"
    assert "/status" in url
    assert "tpl=yes" in url, "exempt report URL is missing the ntfy template query parameter tpl=yes"


def test_agent_eval_report_uses_youtrack_delivery():
    report = stanzas.get("agent_evals_daily_report")
    assert report is not None, "[agent_evals_daily_report] not rendered"
    url = value(report, "action.webhook.param.url") or ""
    assert url.startswith(YOUTRACK + "?priority=default&tpl=yes&t="), (
        f"agent eval report is not on the youtrack topic: {url[:80]}"
    )
    assert url.endswith("&m=%7B%7B.result.message%7D%7D"), (
        "agent eval report does not deliver the formatted message field directly"
    )
    assert any(re.match(pattern, YOUTRACK + "?priority=default&tpl=yes") for pattern in allowlist), (
        "the youtrack topic URL is not admitted by the webhook allowlist"
    )


errors = []

t = stanzas.get("unifi_wan_transition")
if t is None:
    errors.append("FAIL: [unifi_wan_transition] not rendered")
else:
    url = value(t, "action.webhook.param.url") or ""
    if not url.startswith("https://ntfy.example.test/status?priority=default&tpl=yes&t="):
        errors.append(f"FAIL: transition delivery is not the status topic: {url[:80]}")
    if not any(re.match(p, url) for p in allowlist):
        errors.append("FAIL: the status topic URL is not admitted by the webhook allowlist")
    if value(t, "alert.digest_mode") != "0":
        errors.append("FAIL: transitions must notify per event (alert.digest_mode = 0)")
    search = value(t, "search") or ""
    if "cef_id IN (100, 101, 105, 106, 107)" not in search:
        errors.append("FAIL: transition search lost its CEF signature filter")
    # Index-time bounds only scope the base search; after a pipe they are
    # plain search terms that match nothing.
    base = search.split("|", 1)[0]
    if "_index_earliest=-3m@m" not in base or "_index_latest=-1m@m" not in base:
        errors.append("FAIL: transition index-time slice is not in the base search")

d = stanzas.get("unifi_wan_down")
if d is None:
    errors.append("FAIL: [unifi_wan_down] not rendered")
else:
    url = value(d, "action.webhook.param.url") or ""
    if not url.startswith(PAGE + "?priority=high"):
        errors.append(f"FAIL: WAN-down state does not page the critical topic: {url[:80]}")
    search = value(d, "search") or ""
    if 'latest(cef_id) as state_id' not in search or 'where state_id="100"' not in search:
        errors.append("FAIL: WAN-down state is not the latest Down/Restored event per WAN")

# The keystone URL itself must still be admitted, and nothing else.
if not any(re.match(p, NTFY + "?priority=high") for p in allowlist):
    errors.append("FAIL: the keystone URL is no longer admitted by the allowlist")
if not any(re.match(p, PAGE + "?priority=high") for p in allowlist):
    errors.append("FAIL: the critical page URL is not admitted by the allowlist")
if any(re.match(p, "https://ntfy.example.test/other?x=1") for p in allowlist):
    errors.append("FAIL: the allowlist admits an unrelated topic")

if errors:
    for err in errors:
        print(err)
    sys.exit(1)

if __name__ == "__main__":
    test_index_gap_exempt_report_uses_status_delivery()
    test_agent_eval_report_uses_youtrack_delivery()

print(
    "PASS: unifi_wan_transition publishes to the status topic, the exemption "
    "report uses status delivery, and unifi_wan_down pages the critical topic"
)
print("\nAll tests passed.")
