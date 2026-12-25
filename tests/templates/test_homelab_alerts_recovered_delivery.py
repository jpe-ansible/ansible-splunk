#!/usr/bin/env python3
"""
Guard the recovered-report delivery of the packaged splunk-homelab-alerts app.

The app's two homelab_alert_recovered reports post one row per recovered
alert and must reach the message hub instead of being silenced with the other
scheduled reports: the plain one to the hub's base topic, the _critical one to
the critical topic, both with splunk_docker_alert_ntfy_recovered_query and its
white_check_mark tag, each stanza rendered exactly once. This test proves
that split, that the recovered query's title is still the title the alert
itself was sent with -- the receiver closes the matching entry on that title
and the tag -- and that the webhook allowlist admits exactly the URLs the
overlay rendered, including the empty-URL case where both stanzas opt out.

Run from repo root:
  python3 tests/templates/test_homelab_alerts_recovered_delivery.py
"""

import re
import sys
from pathlib import Path
from urllib.parse import parse_qs

from _defaults_loader import load_defaults
from _render_env import ansible_env

ROOT = Path(__file__).parent.parent.parent
TEMPLATES = ROOT / "roles/splunk_docker/templates"
TEMPLATE_FILE = "homelab_alerts_app_delivery.conf.j2"
NTFY = "https://ntfy.example.test/keystone"
PLAIN = "homelab_alert_recovered"
CRITICAL = "homelab_alert_recovered_critical"

# The overlay parses the installed app config with Ansible's regex filters;
# register Python-re equivalents so the bare-Jinja test environment renders
# the template with the same expressions Ansible will run.
env = ansible_env(TEMPLATES)
env.filters["comment"] = lambda text: f"# {text}"
env.filters["regex_escape"] = re.escape
env.filters["regex_findall"] = lambda value, pattern: re.findall(pattern, value)
env.filters["regex_search"] = lambda value, pattern: re.search(pattern, value)

DEFAULTS = load_defaults(ROOT)
QUERY = DEFAULTS["splunk_docker_alert_ntfy_query"]
RECOVERED_QUERY = DEFAULTS["splunk_docker_alert_ntfy_recovered_query"]
PAGE_TOPIC = DEFAULTS["splunk_docker_alert_ntfy_page_topic"]
HUB_BASE = NTFY.rsplit("/", 1)[0]

# Shaped like the app's default/savedsearches.conf: a [default] stanza
# enabling Zammad for everything, one detector inheriting it, and the two
# recovered reports, which ship as reports -- action.zammad = 0 -- and so
# would be silenced by the report branch if they were not matched first.
FIXTURE_APP_CONF = (
    "# Delivery defaults for every saved search in THIS app.\n"
    "[default]\n"
    "enableSched = 1\n"
    "alert.track = 1\n"
    "action.zammad = 1\n"
    "\n"
    "[HomelabAlert - hermes errors]\n"
    "search = index=hermes ...\n"
    "disabled = 0\n"
    "\n"
    "# Reports, not detectors: action.zammad = 0, like the other reports.\n"
    f"[{PLAIN}]\n"
    "search = `homelab_recovered_alerts(keystone)`\n"
    "cron_schedule = 4-59/10 * * * *\n"
    "disabled = 0\n"
    "action.zammad = 0\n"
    "\n"
    f"[{CRITICAL}]\n"
    "search = `homelab_recovered_alerts(critical)`\n"
    "cron_schedule = 7-59/10 * * * *\n"
    "disabled = 0\n"
    "action.zammad = 0\n"
)

errors = []


def render(url):
    return env.get_template(TEMPLATE_FILE).render(
        splunk_docker_homelab_alerts_app_conf=FIXTURE_APP_CONF,
        splunk_docker_alert_ntfy_url=url,
        splunk_docker_alert_ntfy_query=QUERY,
        splunk_docker_alert_ntfy_recovered_query=RECOVERED_QUERY,
        splunk_docker_alert_ntfy_page_topic=PAGE_TOPIC,
        splunk_docker_alert_page_min_severity=DEFAULTS["splunk_docker_alert_page_min_severity"],
        splunk_docker_alert_two_tiers_enabled=DEFAULTS["splunk_docker_alert_two_tiers_enabled"],
    )


def stanza_body(text, name):
    found = re.search(rf"^\[{re.escape(name)}\]$(.*?)(?=^\[|\Z)", text, re.M | re.S)
    return found.group(1) if found else None


def value(body, key):
    found = re.search(rf"^{re.escape(key)} = (.*)$", body or "", re.M)
    return found.group(1) if found else None


rendered = render(NTFY)

# Each recovered report gets exactly one overlay stanza: a second copy of the
# same stanza name would let the last one win silently, and none at all would
# leave the report inheriting [default] and posting the alert query.
EXPECTED_URL = {
    PLAIN: NTFY + RECOVERED_QUERY,
    CRITICAL: HUB_BASE + "/" + PAGE_TOPIC + RECOVERED_QUERY,
}
ALLOWLIST_KEY = {PLAIN: "ntfy", CRITICAL: "ntfy_page"}
rendered_url = {}

for name in (PLAIN, CRITICAL):
    if len(re.findall(rf"^\[{re.escape(name)}\]$", rendered, re.M)) != 1:
        errors.append(f"FAIL: [{name}] overlay stanza is emitted more than once or not at all")
    body = stanza_body(rendered, name)
    if body is None:
        errors.append(f"FAIL: [{name}] overlay stanza did not render")
        continue
    rendered_url[name] = value(body, "action.webhook.param.url")
    if value(body, "action.webhook") != "1":
        errors.append(f"FAIL: [{name}] must enable the hub webhook (got {value(body, 'action.webhook')!r})")
    if rendered_url[name] != EXPECTED_URL[name]:
        errors.append(
            f"FAIL: [{name}] URL must be its hub topic + the recovered query "
            f"(got {rendered_url[name]!r})"
        )

# The resolved mark only closes an entry the receiver still holds under the
# title the alert was sent with, so the two titles may not drift apart: the
# alert query titles from .search_name, the recovered row from the field the
# report carries for it. A row with ticket_for adds it to the alert's title; the report's field holds both parts.
TICKET_PART = "{{if .result}}{{if .result.ticket_for}} - {{.result.ticket_for}}{{end}}{{end}}"
alert_title = parse_qs(QUERY.lstrip("?"))["t"][0]
recovered_title = parse_qs(RECOVERED_QUERY.lstrip("?"))["t"][0]
if alert_title != "Splunk: {{.search_name}}" + TICKET_PART:
    errors.append(f"FAIL: an alert without ticket_for no longer keeps its title (template {alert_title!r})")
if recovered_title != "Splunk: {{.result.savedsearch_name}}":
    errors.append(f"FAIL: recovered title {recovered_title!r} drifted from the alert title {alert_title!r}")
if "tags=white_check_mark" not in RECOVERED_QUERY:
    errors.append("FAIL: the recovered query lost the white_check_mark tag the receiver closes on")

# The message names the rule that was met, so "no hit for 24 hours" is never
# read as three healthy checks.
recovered_message = parse_qs(RECOVERED_QUERY.lstrip("?"))["m"][0]
if "{{if .result.proof}}{{.result.proof}}{{else}}three healthy checks in a row{{end}}" not in recovered_message:
    errors.append(f"FAIL: the recovered message {recovered_message!r} does not name the proof the report carries")

# Splunk 9+ gates the webhook action behind an allowlist, so a URL the
# overlay renders and the allowlist does not admit fails silently. The
# subject here is the rendered overlay, not a rebuilt URL: this proves the
# two files agree with each other.
actions = env.get_template("alert_actions.conf.j2").render(
    ansible_managed="test",
    splunk_docker_alert_ntfy_url=NTFY,
    splunk_docker_alert_ntfy_page_topic=PAGE_TOPIC,
)
for name, key in ALLOWLIST_KEY.items():
    if name not in rendered_url:
        continue
    entry = re.search(rf"^allowlist\.{re.escape(key)} = (.*)$", actions, re.M)
    if entry is None:
        errors.append(f"FAIL: alert_actions.conf lost allowlist.{key}")
    elif not re.match(entry.group(1), rendered_url[name]):
        errors.append(f"FAIL: allowlist.{key} does not admit the rendered [{name}] URL")

# No hub URL means no delivery anywhere: the stanzas must still be written,
# as an explicit opt-out, and must not carry half a URL.
empty = render("")
for name in (PLAIN, CRITICAL):
    body = stanza_body(empty, name)
    if body is None:
        errors.append(f"FAIL: empty-URL render lost the [{name}] opt-out stanza")
        continue
    if value(body, "action.webhook.param.url") is not None:
        errors.append(f"FAIL: empty splunk_docker_alert_ntfy_url still renders a webhook URL for [{name}]")
    if value(body, "action.webhook") != "0":
        errors.append(f"FAIL: [{name}] must disable the webhook when the hub URL is empty")

if errors:
    for err in errors:
        print(err)
    sys.exit(1)

print("PASS: the two homelab_alert_recovered reports deliver to their own hub topics with the "
      "recovered query, once each, titled like the alert they close and carrying the "
      "white_check_mark tag, the webhook allowlist admits both rendered URLs, and an empty hub "
      "URL opts both stanzas out")
print("\nAll tests passed.")
