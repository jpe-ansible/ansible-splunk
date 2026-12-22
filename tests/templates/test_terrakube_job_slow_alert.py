#!/usr/bin/env python3
"""Guard the rendered Terrakube slow-job alert contract."""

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

render_values = {**DEFAULTS, "splunk_docker_alert_ntfy_url": NTFY}
rendered = ansible_env(TEMPLATES).get_template("savedsearches.conf.j2").render(**render_values)
match = re.search(r"^\[terrakube_job_slow\]$(.*?)(?=^\[|\Z)", rendered, re.M | re.S)
errors = []

if not match:
    errors.append("FAIL: [terrakube_job_slow] was not rendered")
else:
    body = match.group(1)

    def value(key):
        found = re.search(rf"^{re.escape(key)} = (.*)$", body, re.M)
        return found.group(1) if found else None

    seconds = int(DEFAULTS["splunk_docker_terrakube_job_slow_minutes"]) * 60
    expected = {
        "cron_schedule": "1-59/3 * * * *",
        "disabled": "0",
        "alert.severity": "5",
        "alert.suppress": "1",
        "alert.suppress.period": "24h",
        "alert.suppress.fields": "backlog",
        "action.webhook": "1",
    }
    for key, expected_value in expected.items():
        if value(key) != expected_value:
            errors.append(f"FAIL: {key} expected {expected_value!r}, got {value(key)!r}")
    if not (value("action.webhook.param.url") or "").startswith(PAGE):
        errors.append("FAIL: critical alert must deliver to the alert hub webhook")
    search = value("search") or ""
    for fragment in (
        '"Updating last status for workspace"',
        'status IN ("pending","queue","running")',
        "info_max_time-job_last<600",
        f"info_max_time-since>={seconds}",
        "eventstats min(job) as backlog by backlog_number",
    ):
        if fragment not in search:
            errors.append(f"FAIL: search is missing {fragment!r}")

if errors:
    print("\n".join(errors))
    sys.exit(1)
print("PASS: terrakube_job_slow renders as a paging alert")
