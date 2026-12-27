#!/usr/bin/env python3
"""Guard the rendered Terrakube state-version HTTP 5xx alert contract."""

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
match = re.search(r"^\[terrakube_state_version_5xx\]$(.*?)(?=^\[|\Z)", rendered, re.M | re.S)
errors = []

if not match:
    errors.append("FAIL: [terrakube_state_version_5xx] was not rendered")
else:
    body = match.group(1)

    def value(key):
        found = re.search(rf"^{re.escape(key)} = (.*)$", body, re.M)
        return found.group(1) if found else None

    search = value("search") or ""
    for key, expected in {
        "dispatch.earliest_time": f"-{DEFAULTS['splunk_docker_terrakube_state_5xx_lookback_minutes']}m",
        "dispatch.latest_time": "now",
        "cron_schedule": "*/5 * * * *",
        "disabled": "0",
        "alert.severity": "3",
        "alert.suppress": "1",
        "alert.suppress.period": "24h",
        "alert.suppress.fields": "host",
        "alert.track": "1",
    }.items():
        if value(key) != expected:
            errors.append(f"FAIL: {key} expected {expected!r}, got {value(key)!r}")

    for fragment in (
        "index=proxy",
        "sourcetype=traefik:syslog",
        "current-state-version",
        "state-version",
        "status_5xx",
        "host",
        f"where status_5xx >= {DEFAULTS['splunk_docker_terrakube_state_5xx_min_events']}",
        f"tonumber(http_status) >= {DEFAULTS['splunk_docker_terrakube_state_5xx_status_threshold']}",
    ):
        if fragment not in search:
            errors.append(f"FAIL: search is missing {fragment!r}")
    request_status_rex = (
        r'rex field=_raw "\"[A-Z]+ [^\"]+ HTTP/[0-9.]+\" '
        r'(?<http_status>[0-9]{3}) (?<response_bytes>[0-9]+)"'
    )
    if request_status_rex not in search:
        errors.append("FAIL: search does not extract status after the quoted HTTP request line")
    if "match(message," in search:
        errors.append("FAIL: search still matches standalone status-like numbers in the message")
    sample = '"GET /remote/tfe/v2/workspaces/example/current-state-version HTTP/2.0" 200 512 "-" "-" 500'
    parsed_sample = re.search(
        r'"[A-Z]+ [^"]+ HTTP/[0-9.]+" (?P<http_status>[0-9]{3}) (?P<response_bytes>[0-9]+)',
        sample,
    )
    if not parsed_sample or (
        parsed_sample.group("http_status") != "200"
        or parsed_sample.group("response_bytes") != "512"
        or int(parsed_sample.group("http_status"))
        >= DEFAULTS["splunk_docker_terrakube_state_5xx_status_threshold"]
    ):
        errors.append("FAIL: a 200 response with 512 bytes is not separated from later numbers")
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

print("PASS: rendered state-version 5xx alert has its source fields, threshold, cadence, throttle and notification destination")
