#!/usr/bin/env python3
"""Guard the rendered object-store write quorum alert contract.

The object store (RustFS) logs ``write quorum unavailable`` to the OS syslog
index for every write it refuses after losing quorum. The alert fires when
more than ``splunk_docker_object_store_quorum_min_events`` of those lines land
in the lookback window -- the state an infrastructure run that publishes to
the store walks into. Severity 4: it is tracked and reported by
``[alert_digest_12h]``; it does not page.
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

render_values = {**DEFAULTS, "splunk_docker_alert_ntfy_url": NTFY}
rendered = ansible_env(TEMPLATES).get_template("savedsearches.conf.j2").render(**render_values)
# The stanza name carries spaces, so the usual STANZA_RE (\\S+) cannot match
# its header. Pin the exact name in the regex.
match = re.search(
    r"^\[Object store write quorum lost\]$(.*?)(?=^\[|\Z)",
    rendered,
    re.M | re.S,
)
errors = []

if not match:
    errors.append("FAIL: [Object store write quorum lost] was not rendered")
else:
    body = match.group(1)

    def value(key):
        found = re.search(rf"^{re.escape(key)} = (.*)$", body, re.M)
        return found.group(1) if found else None

    lookback = int(DEFAULTS["splunk_docker_object_store_quorum_lookback_minutes"])
    min_events = int(DEFAULTS["splunk_docker_object_store_quorum_min_events"])
    for key, expected in {
        "dispatch.earliest_time": f"-{lookback}m",
        "dispatch.latest_time": "now",
        "cron_schedule": "7-59/15 * * * *",
        "disabled": "0",
        "alert.severity": "4",
        "alert.suppress": "1",
        "alert.suppress.period": "1h",
        "alert.track": "1",
        "counttype": "number of events",
        "relation": "greater than",
        "quantity": "0",
    }.items():
        if value(key) != expected:
            errors.append(f"FAIL: {key} expected {expected!r}, got {value(key)!r}")

    search = value("search") or ""
    for fragment in (
        "index=os",
        "sourcetype=syslog",
        '"write quorum unavailable"',
        "| stats count",
        f"where count > {min_events}",
    ):
        if fragment not in search:
            errors.append(f"FAIL: search is missing {fragment!r}")
    if "host=" in search:
        errors.append("FAIL: search pins a hostname; the brief forbids it (use index/sourcetype only)")

    if value("description") is None:
        errors.append("FAIL: alert has no description")
    if value("action.webhook.param.url") is not None:
        errors.append(
            "FAIL: alert still renders a webhook; below the page threshold it is digest-delivered instead"
        )
    if value("alert.track") != "1":
        errors.append("FAIL: alert is not tracked, so alert_digest_12h cannot count its firings")
    if "{{" in search or "}}" in search:
        errors.append("FAIL: search contains an unrendered placeholder")

if errors:
    print("\n".join(errors))
    sys.exit(1)
print(
    "PASS: object store write quorum alert renders with the 15-minute window, "
    "7-59/15 cron, count>20 trigger, 1-hour throttle, severity 4 and digest delivery"
)
