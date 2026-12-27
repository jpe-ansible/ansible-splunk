#!/usr/bin/env python3
"""Guard gateway transitions, sustained failures and the exemption report."""

import re
import sys
from pathlib import Path

from _defaults_loader import load_defaults

from _render_env import ansible_env

ROOT = Path(__file__).parent.parent.parent
DEFAULTS = load_defaults(ROOT)
NTFY = "https://ntfy.example.test/keystone"
ALERT = NTFY.rsplit("/", 1)[0] + "/alert"

env = ansible_env(ROOT / "roles/splunk_docker/templates")
env.filters["regex_escape"] = re.escape
env.filters["comment"] = lambda text: f"# {text}"
rendered = env.get_template("savedsearches.conf.j2").render(
    DEFAULTS, splunk_docker_alert_ntfy_url=NTFY,
)
actions = env.get_template("alert_actions.conf.j2").render(
    ansible_managed="test",
    splunk_docker_alert_ntfy_url=NTFY,
    splunk_docker_alert_topics=DEFAULTS["splunk_docker_alert_topics"],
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


def test_index_gap_exempt_report_uses_info_delivery():
    report = stanzas.get("index_gap_exempt_report")
    assert report is not None, "[index_gap_exempt_report] not rendered"

    urls = re.findall(r"^action\.webhook\.param\.url = (.*)$", report, re.M)
    assert len(urls) == 1, (
        f"exempt report has {len(urls)} webhook URL keys, expected exactly one"
    )
    url = urls[0]
    info_topic = NTFY.rsplit("/", 1)[0] + "/info"
    assert url.startswith(info_topic), f"exempt report is not on the info topic: {url[:80]}"
    assert "/info" in url
    assert "tpl=yes" in url, "exempt report URL is missing the ntfy template query parameter tpl=yes"
    # Splunk drops a webhook to an unlisted URL without an error.
    assert any(re.match(p, url) for p in allowlist), "the info topic URL is not admitted by the webhook allowlist"


errors = []

t = stanzas.get("unifi_wan_transition")
if t is None:
    errors.append("FAIL: [unifi_wan_transition] not rendered")
else:
    if "/info?" not in (value(t, "action.webhook.param.url") or ""):
        errors.append("FAIL: transitions must use info")
    if value(t, "alert.digest_mode") != "0":
        errors.append("FAIL: transitions must be recorded per event (alert.digest_mode = 0)")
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
    if not url.startswith(ALERT + "?"):
        errors.append(f"FAIL: WAN-down state does not use the alert topic: {url[:80]}")
    search = value(d, "search") or ""
    if 'latest(cef_id) as state_id' not in search or 'where state_id="100"' not in search:
        errors.append("FAIL: WAN-down state is not the latest Down/Restored event per WAN")

# The keystone URL itself must still be admitted, and nothing else.
if not any(re.match(p, NTFY + "?priority=high") for p in allowlist):
    errors.append("FAIL: the keystone URL is no longer admitted by the allowlist")
if not any(re.match(p, ALERT + "?") for p in allowlist):
    errors.append("FAIL: the alert URL is not admitted by the allowlist")
if any(re.match(p, "https://ntfy.example.test/other?x=1") for p in allowlist):
    errors.append("FAIL: the allowlist admits an unrelated topic")

if errors:
    for err in errors:
        print(err)
    sys.exit(1)

if __name__ == "__main__":
    test_index_gap_exempt_report_uses_info_delivery()

print("PASS: gateway transitions and exemptions use info, persistent outages use alert")
