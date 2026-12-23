#!/usr/bin/env python3
"""
Guard the delivery overlay for the packaged splunk-homelab-alerts app.

The app ships default/savedsearches.conf with a [default] stanza that turns
action.zammad on for all of its detectors. No Zammad alert action is
configured on this instance -- Zammad and Slack are reached only through the
ntfy hub webhook -- so as shipped those detectors deliver nowhere. The role
renders a same-app local/savedsearches.conf that switches the [default]
delivery to the hub webhook and, for the app's own scheduled reports (the
stanzas whose body sets action.zammad = 0), turns the inherited webhook back
off -- a report with no alert condition would otherwise post to the hub on
every scheduled run. The agent-evals report is excluded from that list and
gets its own YouTrack webhook override. The app's two homelab_alert_recovered
reports are excluded from it too and instead deliver one row per recovered
alert to the hub -- the _critical one to the critical topic -- with the
recovered query: the title the original alert was sent with, plus the
white_check_mark tag the receiver closes the matching entry on. The report
list is parsed from the installed file at converge time, so this test runs
the same parse over a fixture that copies the app's file shape. It also pins
the wiring: the include
lives in tasks/main.yml directly after the "Install apps and add-ons" include (which
deletes the whole app directory on every version upgrade, wiping an overlay
rendered earlier), and the slurp and render tasks live in the included
tasks/homelab_alerts_delivery.yml with the deployment contract below.

Run from repo root:
  python3 tests/templates/test_homelab_alerts_hub_delivery.py
"""

import re
import sys
from pathlib import Path
from urllib.parse import parse_qs

import yaml

from _defaults_loader import load_defaults
from _render_env import ansible_env

ROOT = Path(__file__).parent.parent.parent
TEMPLATES = ROOT / "roles/splunk_docker/templates"
MAIN_TASKS = ROOT / "roles/splunk_docker/tasks/main.yml"
DELIVERY_TASKS = ROOT / "roles/splunk_docker/tasks/homelab_alerts_delivery.yml"
DELIVERY_INCLUDE = "Deliver splunk-homelab-alerts detectors through the hub webhook"
TEMPLATE_FILE = "homelab_alerts_app_delivery.conf.j2"
MACRO_TEMPLATE_FILE = "homelab_alerts_app_macros.conf.j2"
OVERLAY_DEST_SUFFIX = "apps/splunk-homelab-alerts/local/savedsearches.conf"
MACRO_DEST_SUFFIX = "apps/splunk-homelab-alerts/local/macros.conf"
NTFY = "https://ntfy.example.test/keystone"
WEB_BASE = "https://splunk.example.test"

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

# Shaped like the app's default/savedsearches.conf: a [default] stanza
# enabling Zammad for everything, one detector inheriting it, scheduled
# reports opting out with explicit action.zammad = 0, and the app's two
# homelab_alert_recovered reports.
FIXTURE_APP_CONF = (
    "# Delivery defaults for every saved search in THIS app.\n"
    "#\n"
    "[default]\n"
    "enableSched = 1\n"
    "alert.track = 1\n"
    "action.zammad = 1\n"
    "action.zammad.param.group = Homelab Infrastructure\n"
    "action.zammad.param.correlation_key = $name$\n"
    "\n"
    "[HomelabAlert - hermes errors]\n"
    "search = index=hermes ...\n"
    "disabled = 0\n"
    "\n"
    "[HomelabAlert - job runs too long]\n"
    "search = index=semaphore ...\n"
    "alert.severity = 5\n"
    "disabled = 0\n"
    "\n"
    "[hermes_cron_delivered_run_rate]\n"
    "action.zammad = 0\n"
    "cron_schedule = 5 * * * *\n"
    "disabled = 0\n"
    "\n"
    "[homelab_alert_recovered]\n"
    "action.zammad = 0\n"
    "alert.severity = 2\n"
    "disabled = 0\n"
    "\n"
    "[homelab_alert_recovered_critical]\n"
    "action.zammad = 0\n"
    "alert.severity = 2\n"
    "disabled = 0\n"
    "\n"
    "[agent_evals_daily_report]\n"
    "action.webhook = 0\n"
    "action.webhook.param.url =\n"
    "action.zammad = 0\n"
)

errors = []


def render(url):
    return env.get_template(TEMPLATE_FILE).render(
        splunk_docker_homelab_alerts_app_conf=FIXTURE_APP_CONF,
        splunk_docker_alert_ntfy_url=url,
        splunk_docker_alert_ntfy_query=QUERY,
        splunk_docker_alert_ntfy_recovered_query=RECOVERED_QUERY,
        splunk_docker_alert_ntfy_page_topic=DEFAULTS["splunk_docker_alert_ntfy_page_topic"],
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
default_body = stanza_body(rendered, "default")

# The packaged detectors must stop pointing at a Zammad action this
# instance never configured, and start delivering to the hub instead.
if value(default_body, "action.zammad") != "0":
    errors.append(f"FAIL: [default] must disable the packaged Zammad action (got {value(default_body, 'action.zammad')!r})")
if value(default_body, "action.webhook") != "1":
    errors.append(f"FAIL: [default] must enable the hub webhook (got {value(default_body, 'action.webhook')!r})")
if value(default_body, "action.webhook.param.url") != NTFY + QUERY:
    errors.append(
        "FAIL: [default] hub URL must be splunk_docker_alert_ntfy_url + "
        f"splunk_docker_alert_ntfy_query (got {value(default_body, 'action.webhook.param.url')!r})"
    )

# The scheduled report opted out of Zammad explicitly; it must not inherit
# the webhook from [default] either. The detector that never opted out gets
# no per-stanza entry at all.
report_body = stanza_body(rendered, "hermes_cron_delivered_run_rate")
if report_body is None:
    errors.append("FAIL: the fixture's action.zammad = 0 report got no overlay stanza")
elif value(report_body, "action.webhook") != "0":
    errors.append(f"FAIL: the report must disable the webhook (got {value(report_body, 'action.webhook')!r})")
if stanza_body(rendered, "HomelabAlert - hermes errors") is not None:
    errors.append("FAIL: a detector without action.zammad = 0 got a per-stanza overlay entry")

# A detector at the page severity goes to the critical topic, still through the hub.
page_url = NTFY.rsplit("/", 1)[0] + "/" + DEFAULTS["splunk_docker_alert_ntfy_page_topic"] + QUERY
if value(stanza_body(rendered, "HomelabAlert - job runs too long"), "action.webhook.param.url") != page_url:
    errors.append("FAIL: a severity 5 detector is not delivered to the critical topic")

# The app-owned agent-evals search has a packaged no-webhook default. Its
# same-app local stanza enables exactly one webhook and derives the youtrack
# topic URL from the same variables as the deployment alert URL.
agent_body = stanza_body(rendered, "agent_evals_daily_report")
youtrack_query = QUERY.replace("priority=high", "priority=default").rsplit("&m=", 1)[0]
expected_youtrack_url = NTFY.rsplit("/", 1)[0] + "/youtrack" + youtrack_query + "&m=%7B%7B.result.message%7D%7D"
if agent_body is None:
    errors.append("FAIL: [agent_evals_daily_report] local override did not render")
else:
    if value(agent_body, "action.webhook") != "1":
        errors.append("FAIL: [agent_evals_daily_report] local override does not enable the webhook")
    if value(agent_body, "action.webhook.param.url") != expected_youtrack_url:
        errors.append(
            "FAIL: [agent_evals_daily_report] local URL is not derived from the hub variables "
            f"(got {value(agent_body, 'action.webhook.param.url')!r})"
        )
    if len(re.findall(r"^action\.webhook(?:\.param\.url)? =", agent_body, re.M)) != 2:
        errors.append("FAIL: [agent_evals_daily_report] has duplicate or incomplete webhook keys")
    if len(re.findall(r"^\[agent_evals_daily_report\]$", rendered, re.M)) != 1:
        errors.append("FAIL: [agent_evals_daily_report] local stanza is emitted more than once")

# The two recovered reports each post one row per recovered alert to the hub:
# the plain report to the base topic, the _critical report to the critical
# topic, both with the recovered query. The receiver finds the open entry by
# the title -- the one the alert itself was sent with -- and closes it on the
# white_check_mark tag.
recovered_url = NTFY + RECOVERED_QUERY
recovered_page_url = NTFY.rsplit("/", 1)[0] + "/" + DEFAULTS["splunk_docker_alert_ntfy_page_topic"] + RECOVERED_QUERY
for recovered_name, expected_recovered_url in (
    ("homelab_alert_recovered", recovered_url),
    ("homelab_alert_recovered_critical", recovered_page_url),
):
    if len(re.findall(rf"^\[{re.escape(recovered_name)}\]$", rendered, re.M)) != 1:
        errors.append(f"FAIL: [{recovered_name}] overlay stanza is emitted more than once or not at all")
    recovered_body = stanza_body(rendered, recovered_name)
    if recovered_body is None:
        errors.append(f"FAIL: [{recovered_name}] overlay stanza did not render")
        continue
    if value(recovered_body, "action.webhook") != "1":
        errors.append(f"FAIL: [{recovered_name}] must enable the hub webhook (got {value(recovered_body, 'action.webhook')!r})")
    if value(recovered_body, "action.webhook.param.url") != expected_recovered_url:
        errors.append(
            f"FAIL: [{recovered_name}] URL must be its hub topic + the recovered query "
            f"(got {value(recovered_body, 'action.webhook.param.url')!r})"
        )

# The recovered title is the alert's own title template, so the two can never
# drift apart: decoded, it must equal the alert query's title with the result
# field standing in for the search name.
recovered_title = parse_qs(RECOVERED_QUERY.lstrip("?"))["t"][0]
alert_title = parse_qs(QUERY.lstrip("?"))["t"][0].replace(".search_name", ".result.savedsearch_name")
if recovered_title != alert_title:
    errors.append(f"FAIL: recovered title {recovered_title!r} drifted from the alert title {alert_title!r}")
if "tags=white_check_mark" not in RECOVERED_QUERY:
    errors.append("FAIL: the recovered query lost the white_check_mark tag the receiver closes on")

macro_rendered = env.get_template(MACRO_TEMPLATE_FILE).render(splunk_docker_web_base_url=WEB_BASE)
macro_body = stanza_body(macro_rendered, "agent_evals_web_base")
if macro_body is None:
    errors.append("FAIL: [agent_evals_web_base] local macro override did not render")
elif value(macro_body, "definition") != f'"{WEB_BASE}"':
    errors.append("FAIL: [agent_evals_web_base] definition is not the supplied Splunk Web base URL")

# Hostnames are supplied as variables. Template/default sources must not carry
# this fixture or another concrete Splunk hostname.
defaults_source = (ROOT / "roles/splunk_docker/defaults/main/00-docker-container.yml").read_text()
delivery_source = (TEMPLATES / TEMPLATE_FILE).read_text()
macro_source = (TEMPLATES / MACRO_TEMPLATE_FILE).read_text()
if "PROXMOX_SUBDOMAIN" not in defaults_source or "splunk_docker_web_base_url" not in defaults_source:
    errors.append("FAIL: Splunk Web base URL is not derived from PROXMOX_SUBDOMAIN")
for source_name, source in (("delivery", delivery_source), ("macro", macro_source), ("defaults", defaults_source)):
    if WEB_BASE in source or NTFY in source:
        errors.append(f"FAIL: {source_name} source contains a concrete hostname/URL literal")
literal_hosts = re.findall(
    r"https?://(?:[a-z0-9-]+\.)+[a-z0-9-]+",
    "\n".join((delivery_source, macro_source, defaults_source)),
    re.IGNORECASE,
)
if literal_hosts:
    errors.append(f"FAIL: app override sources contain hostname literals: {literal_hosts!r}")
if "splunk_docker_web_base_url" not in macro_source:
    errors.append("FAIL: macros.conf template does not use splunk_docker_web_base_url")

actions = env.get_template("alert_actions.conf.j2").render(
    ansible_managed="test",
    splunk_docker_alert_ntfy_url=NTFY,
    splunk_docker_alert_ntfy_page_topic=DEFAULTS["splunk_docker_alert_ntfy_page_topic"],
    splunk_docker_alert_slack_webhook=None,
)
youtrack_allowlist = re.search(r"^allowlist\.ntfy_youtrack = (.*)$", actions, re.M)
if youtrack_allowlist is None:
    errors.append("FAIL: alert_actions.conf lost allowlist.ntfy_youtrack")
elif not re.match(youtrack_allowlist.group(1), expected_youtrack_url):
    errors.append("FAIL: allowlist.ntfy_youtrack does not admit the rendered agent-evals URL")

# The recovered deliveries ride the same two allowlisted topics as the alerts.
ntfy_allowlist = re.search(r"^allowlist\.ntfy = (.*)$", actions, re.M)
if ntfy_allowlist is None:
    errors.append("FAIL: alert_actions.conf lost allowlist.ntfy")
elif not re.match(ntfy_allowlist.group(1), recovered_url):
    errors.append("FAIL: allowlist.ntfy does not admit the rendered recovered URL")
ntfy_page_allowlist = re.search(r"^allowlist\.ntfy_page = (.*)$", actions, re.M)
if ntfy_page_allowlist is None:
    errors.append("FAIL: alert_actions.conf lost allowlist.ntfy_page")
elif not re.match(ntfy_page_allowlist.group(1), recovered_page_url):
    errors.append("FAIL: allowlist.ntfy_page does not admit the rendered critical recovered URL")

# The hub fanout replaces Zammad entirely: no direct-Zammad URL key, and no
# token anywhere in the rendered file.
if "action.zammad.param.url" in rendered:
    errors.append("FAIL: overlay renders action.zammad.param.url -- Splunk must post only to the hub")
if "token" in rendered.lower():
    errors.append("FAIL: overlay renders a token; delivery carries only the allowlisted hub URL")

# Empty URL renders no webhook at all, matching the savedsearches.conf.j2
# guard (assert_alerting_gates.yml makes the empty case unreachable in a
# real converge, but the overlay must not half-render one).
empty = render("")
if value(stanza_body(empty, "default"), "action.webhook") is not None:
    errors.append("FAIL: empty splunk_docker_alert_ntfy_url still renders webhook delivery in [default]")
if "action.webhook.param.url" in empty:
    errors.append("FAIL: empty splunk_docker_alert_ntfy_url still renders a webhook URL")
if value(stanza_body(empty, "default"), "action.zammad") != "0":
    errors.append("FAIL: empty-URL render lost the Zammad opt-out")
for recovered_name in ("homelab_alert_recovered", "homelab_alert_recovered_critical"):
    recovered_empty_body = stanza_body(empty, recovered_name)
    if recovered_empty_body is None:
        errors.append(f"FAIL: empty-URL render lost the [{recovered_name}] opt-out stanza")
        continue
    if value(recovered_empty_body, "action.webhook.param.url") is not None:
        errors.append(f"FAIL: empty splunk_docker_alert_ntfy_url still renders a webhook URL for [{recovered_name}]")
    if value(recovered_empty_body, "action.webhook") != "0":
        errors.append(f"FAIL: [{recovered_name}] must disable the webhook when the hub URL is empty")

# The overlay must be included after the app install include, or the
# version-aware upgrade deletes it in the same run that wrote it. The include
# lives in main.yml; the slurp and render tasks live in the included file.
tasks = yaml.safe_load(MAIN_TASKS.read_text())
names = [t["name"] for t in tasks]
for task in ("Install apps and add-ons", DELIVERY_INCLUDE):
    if task not in names:
        errors.append(f"FAIL: tasks/main.yml lost the {task!r} task")
if "Install apps and add-ons" in names and DELIVERY_INCLUDE in names:
    if names.index(DELIVERY_INCLUDE) < names.index("Install apps and add-ons"):
        errors.append("FAIL: the overlay include precedes 'Install apps and add-ons', whose upgrade wipes the overlay")
include_task = next((t for t in tasks if t["name"] == DELIVERY_INCLUDE), {})
if include_task.get("ansible.builtin.include_tasks") != "homelab_alerts_delivery.yml":
    errors.append("FAIL: tasks/main.yml does not include homelab_alerts_delivery.yml")
if "alerting" not in include_task.get("tags", []):
    errors.append("FAIL: the overlay include is not tagged alerting, so --tags alerting never runs it")
if not DELIVERY_TASKS.exists():
    errors.append(f"FAIL: {DELIVERY_TASKS.relative_to(ROOT)} does not exist")

delivery_tasks = yaml.safe_load(DELIVERY_TASKS.read_text()) if DELIVERY_TASKS.exists() else []
by_name = {t["name"]: t for t in delivery_tasks}
slurp = by_name.get("Read the installed splunk-homelab-alerts savedsearches.conf")
if not slurp or "default/savedsearches.conf" not in slurp.get("ansible.builtin.slurp", {}).get("src", ""):
    errors.append("FAIL: the overlay does not read the installed app's savedsearches.conf")

overlay = by_name.get("Render the splunk-homelab-alerts delivery overlay")
template_task = (overlay or {}).get("ansible.builtin.template", {})
if template_task.get("src") != TEMPLATE_FILE:
    errors.append(f"FAIL: the overlay task does not render {TEMPLATE_FILE}")
if not (TEMPLATES / TEMPLATE_FILE).exists():
    errors.append(f"FAIL: {TEMPLATE_FILE} does not exist")
if not template_task.get("dest", "").endswith(OVERLAY_DEST_SUFFIX):
    errors.append(f"FAIL: the overlay is not rendered to {OVERLAY_DEST_SUFFIX}")
if template_task.get("mode") != "0644":
    errors.append("FAIL: the overlay file mode is not 0644")
if "Restart Splunk container" not in (overlay or {}).get("notify", []):
    errors.append("FAIL: the overlay task does not notify Restart Splunk container")
if "alerting" not in (overlay or {}).get("tags", []):
    errors.append("FAIL: the overlay task is not tagged alerting")

macro_overlay = by_name.get("Render the splunk-homelab-alerts agent-evals macro override")
macro_task = (macro_overlay or {}).get("ansible.builtin.template", {})
if macro_task.get("src") != MACRO_TEMPLATE_FILE:
    errors.append(f"FAIL: the macro task does not render {MACRO_TEMPLATE_FILE}")
if not (TEMPLATES / MACRO_TEMPLATE_FILE).exists():
    errors.append(f"FAIL: {MACRO_TEMPLATE_FILE} does not exist")
if not macro_task.get("dest", "").endswith(MACRO_DEST_SUFFIX):
    errors.append(f"FAIL: the macro override is not rendered to {MACRO_DEST_SUFFIX}")
if macro_task.get("mode") != "0644":
    errors.append("FAIL: the macro override file mode is not 0644")
if "Restart Splunk container" not in (macro_overlay or {}).get("notify", []):
    errors.append("FAIL: the macro task does not notify Restart Splunk container")
if "alerting" not in (macro_overlay or {}).get("tags", []):
    errors.append("FAIL: the macro task is not tagged alerting")
if "splunk_docker_homelab_alerts_app_savedsearches.content is defined" not in str(
    (macro_overlay or {}).get("when", "")
):
    errors.append("FAIL: the macro task runs without the app-install slurp gate")

if errors:
    for err in errors:
        print(err)
    sys.exit(1)

print("PASS: splunk-homelab-alerts [default] delivers to the hub webhook with the packaged "
      "Zammad action off, scheduled reports opt out per stanza, the recovered reports deliver "
      "the resolved mark to their topics, the empty-URL guard holds, agent-evals overrides use "
      "variable-built URLs, the allowlist admits youtrack, and the overlays render after the "
      "app install")
print("\nAll tests passed.")
