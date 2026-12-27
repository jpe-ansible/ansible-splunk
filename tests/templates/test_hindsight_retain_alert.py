#!/usr/bin/env python3
"""Guard the rendered Hindsight retain self-audit alert contract."""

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
match = re.search(r"^\[hindsight_retain_consecutive_failure\]$(.*?)(?=^\[|\Z)", rendered, re.M | re.S)
errors = []

if not match:
    errors.append("FAIL: [hindsight_retain_consecutive_failure] was not rendered")
else:
    body = match.group(1)

    def value(key):
        found = re.search(rf"^{re.escape(key)} = (.*)$", body, re.M)
        return found.group(1) if found else None

    search = value("search") or ""
    expected = {
        "dispatch.earliest_time": f"-{DEFAULTS['splunk_docker_hindsight_retain_lookback_minutes']}m",
        "dispatch.latest_time": "now",
        "cron_schedule": "*/5 * * * *",
        "disabled": "0",
        "alert.severity": "3",
        "alert.suppress": "1",
        "alert.suppress.period": "24h",
        "alert.suppress.fields": "host,source",
        "alert.track": "1",
    }
    for key, expected_value in expected.items():
        if value(key) != expected_value:
            errors.append(f"FAIL: {key} expected {expected_value!r}, got {value(key)!r}")

    for fragment in (
        "index=hermes",
        "sourcetype=hermes:agent",
        '"Hindsight retain failed"',
        '"hindsight_retain failed"',
        '"Hindsight flush-on-switch failed"',
        '"Hindsight flush-on-shutdown failed"',
        "stats count AS failure_count by host source",
        f"where failure_count >= {DEFAULTS['splunk_docker_hindsight_retain_consecutive_failures']}",
        "table host source failure_count",
    ):
        if fragment not in search:
            errors.append(f"FAIL: search is missing {fragment!r}")
    if "{{" in search or "}}" in search:
        errors.append("FAIL: search contains an unrendered placeholder")
    if value("description") is None:
        errors.append("FAIL: alert has no description")
    if "/alert?" not in (value("action.webhook.param.url") or ""):
        errors.append("FAIL: expected delivery to alert")
    if value("alert.track") != "1":
        errors.append("FAIL: alert is not tracked")

if errors:
    print("\n".join(errors))
    sys.exit(1)

print("PASS: rendered retain failure alert has its source fields, consecutive-failure test, schedule, throttle and notification destination")
