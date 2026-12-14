#!/usr/bin/env python3
"""Guard the rendered object-store write quorum alert contract.

The object store (RustFS) logs ``write quorum unavailable`` to the OS syslog
index for every write it refuses after losing quorum. The alert fires when
more than ``splunk_docker_object_store_quorum_min_events`` of those lines land
in the lookback window -- the state an infrastructure run that publishes to
the store walks into. The store refusing writes blocks every infrastructure
run, so the alert is severity 5 and pages: with the two tiers on it delivers
to the page topic through the ``alert_delivery`` macro and nothing else (a
second webhook would deliver the alert twice), and with the tiers off -- the
rollback -- the macro's elif branch delivers to the plain alert URL.
"""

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
QUERY = DEFAULTS["splunk_docker_alert_ntfy_query"]


def rendered(two_tiers_enabled=True):
    values = {
        **DEFAULTS,
        "splunk_docker_alert_ntfy_url": NTFY,
        "splunk_docker_alert_two_tiers_enabled": two_tiers_enabled,
    }
    return ansible_env(TEMPLATES).get_template("savedsearches.conf.j2").render(**values)


def stanza_body(configuration):
    # The stanza name carries spaces, so the usual STANZA_RE (\\S+) cannot
    # match its header. Pin the exact name in the regex.
    match = re.search(rf"^\[{re.escape(ALERT)}\]$(.*?)(?=^\[|\Z)", configuration, re.M | re.S)
    return match.group(1) if match else None


errors = []
for two_tiers_enabled in (True, False):
    tier = "two tiers on" if two_tiers_enabled else "two tiers off"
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
        "alert.severity": "5",
        "alert.suppress": "1",
        # The paging floor (24h) applies only with the two tiers on; the
        # macro hands the declared period back untouched on rollback.
        "alert.suppress.period": "24h" if two_tiers_enabled else "1h",
        "alert.digest_mode": "0",
        "alert.track": "1",
        "counttype": "number of events",
        "relation": "greater than",
        "quantity": "0",
        "action.webhook": "1",
    }
    for key, expected_value in expected.items():
        if value(key) != expected_value:
            errors.append(f"FAIL: ({tier}) {key} expected {expected_value!r}, got {value(key)!r}")

    expected_search = (
        'index=os sourcetype=syslog "write quorum unavailable" '
        f"| stats count | where count > {MIN_EVENTS}"
    )
    if value("search") != expected_search:
        errors.append(f"FAIL: ({tier}) search expected {expected_search!r}, got {value('search')!r}")
    if re.search(r"\bhost(?:name)?\b", value("search") or "", re.I):
        errors.append("FAIL: search must not filter or group by a host name")

    if value("description") is None:
        errors.append("FAIL: alert has no description")
    if "{{" in (value("search") or "") or "}}" in (value("search") or ""):
        errors.append("FAIL: search contains an unrendered placeholder")

    # Exactly one webhook, to exactly one topic: a stanza that carried its own
    # action.webhook beside the macro's would deliver the alert twice.
    urls = re.findall(r"^action\.webhook\.param\.url = (.*)$", body, re.M)
    if two_tiers_enabled:
        if urls != [PAGE + QUERY]:
            errors.append(
                f"FAIL: with two tiers on the alert must deliver exactly once to the "
                f"page topic {PAGE + QUERY!r}, got {urls!r}"
            )
    else:
        if urls != [NTFY + QUERY]:
            errors.append(
                f"FAIL: with two tiers off the alert must deliver exactly once to the "
                f"plain alert URL {NTFY + QUERY!r}, got {urls!r}"
            )

if errors:
    print("\n".join(errors))
    sys.exit(1)
print(
    "PASS: object store write quorum alert renders at severity 5, paging the "
    "critical topic with the two tiers on and the plain alert URL with them off"
)
