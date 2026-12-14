#!/usr/bin/env python3
"""Guard the rendered object-store write-quorum alert contract."""

import re
import sys
from pathlib import Path

from _defaults_loader import load_defaults
from _render_env import ansible_env

ROOT = Path(__file__).parent.parent.parent
DEFAULTS = load_defaults(ROOT)
TEMPLATES = ROOT / "roles/splunk_docker/templates"
NTFY = "https://ntfy.example.test/keystone"
PAGE = NTFY.rsplit("/", 1)[0] + "/" + DEFAULTS["splunk_docker_alert_ntfy_page_topic"]
ALERT = "Object store write quorum lost"

MIN_EVENTS = DEFAULTS["splunk_docker_object_store_quorum_min_events"]
LOOKBACK_MINUTES = DEFAULTS["splunk_docker_object_store_quorum_lookback_minutes"]


def rendered(two_tiers_enabled=True):
    values = {
        **DEFAULTS,
        "splunk_docker_alert_ntfy_url": NTFY,
        "splunk_docker_alert_two_tiers_enabled": two_tiers_enabled,
    }
    return ansible_env(TEMPLATES).get_template("savedsearches.conf.j2").render(**values)


def stanza_body(configuration):
    match = re.search(rf"^\[{re.escape(ALERT)}\]$(.*?)(?=^\[|\Z)", configuration, re.M | re.S)
    return match.group(1) if match else None


errors = []
for two_tiers_enabled in (True, False):
    body = stanza_body(rendered(two_tiers_enabled))
    if body is None:
        errors.append("FAIL: [Object store write quorum lost] was not rendered")
        continue

    def value(key):
        found = re.search(rf"^{re.escape(key)} = (.*)$", body, re.M)
        return found.group(1) if found else None

    expected = {
        "cron_schedule": "7-59/15 * * * *",
        "dispatch.earliest_time": f"-{LOOKBACK_MINUTES}m",
        "dispatch.latest_time": "now",
        "disabled": "0",
        "alert.severity": "4",
        "alert.suppress": "1",
        "alert.suppress.period": "1h",
        "alert.digest_mode": "0",
        "alert.track": "1",
        "counttype": "number of events",
        "relation": "greater than",
        "quantity": "0",
    }
    for key, expected_value in expected.items():
        if value(key) != expected_value:
            errors.append(f"FAIL: {key} expected {expected_value!r}, got {value(key)!r}")

    expected_search = (
        'index=os sourcetype=syslog "write quorum unavailable" '
        f"| stats count | where count > {MIN_EVENTS}"
    )
    if value("search") != expected_search:
        errors.append(f"FAIL: search expected {expected_search!r}, got {value('search')!r}")
    if re.search(r"\bhost(?:name)?\b", value("search") or "", re.I):
        errors.append("FAIL: search must not filter or group by a host name")

    urls = re.findall(r"^action\.webhook\.param\.url = (.*)$", body, re.M)
    expected_url = f"{NTFY}{DEFAULTS['splunk_docker_alert_ntfy_query']}"
    if urls != [expected_url]:
        errors.append(f"FAIL: alert must deliver once to the alerts topic, got {urls!r}")
    if urls and urls[0].startswith(PAGE):
        errors.append("FAIL: severity 4 alert must not deliver to the page topic")

if errors:
    print("\n".join(errors))
    sys.exit(1)
print("PASS: object-store write-quorum alert renders on the alerts topic with severity 4")
