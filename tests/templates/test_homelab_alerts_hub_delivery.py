#!/usr/bin/env python3
"""Guard the packaged app overlay, report exclusions and installation order."""

import re
import sys
from pathlib import Path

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
QUERY = DEFAULTS["splunk_docker_alert_ntfy_template"]

# Shaped like the app's default/savedsearches.conf: a [default] stanza
# enabling Zammad for everything, one detector inheriting it, and two
# scheduled reports opting out with explicit action.zammad = 0.
FIXTURE_APP_CONF = (
    "# Delivery defaults for every saved search in THIS app.\n"
    "#\n"
    "[default]\n"
    "enableSched = 1\n"
    "alert.track = 1\n"
    "alert.suppress.period = 2d\n"
    "action.zammad = 1\n"
    "action.zammad.param.group = Homelab Infrastructure\n"
    "action.zammad.param.correlation_key = $name$\n"
    "\n"
    "[HomelabAlert - hermes errors]\n"
    'search = `homelab_s2("hermes errors","alert","ai","Check",job)`\n'
    "alert.severity = 3\n"
    "alert.digest_mode = 0\n"
    "alert.suppress.period = 6h\n"
    "disabled = 0\n"
    "\n"
    "[HomelabAlert - job runs too long]\n"
    'search = `homelab_s2("job runs too long","critical","automation","Check",job)`\n'
    "alert.severity = 5\n"
    "disabled = 0\n"
    "\n"
    "[hermes_cron_delivered_run_rate]\n"
    "action.zammad = 0\n"
    "cron_schedule = 5 * * * *\n"
    "disabled = 0\n"
    "\n"
    "[agent_evals_daily_report]\n"
    "alert.digest_mode = 0\n"
    "alert.severity = 1\n"
    "action.webhook = 0\n"
    "action.webhook.param.url =\n"
    "action.zammad = 0\n"
)

errors = []


def render(url):
    return env.get_template(TEMPLATE_FILE).render(
        splunk_docker_homelab_alerts_app_conf=FIXTURE_APP_CONF,
        **{**DEFAULTS, "splunk_docker_alert_ntfy_url": url},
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
if value(default_body, "action.webhook") is not None:
    errors.append("FAIL: webhook belongs only on eligible stanzas")

report_body = stanza_body(rendered, "hermes_cron_delivered_run_rate")
if report_body is None:
    errors.append("FAIL: the fixture's action.zammad = 0 report got no overlay stanza")
elif value(report_body, "action.webhook") != "0":
    errors.append(f"FAIL: the report must disable the webhook (got {value(report_body, 'action.webhook')!r})")
base = NTFY.rsplit("/", 1)[0]
for detector, topic, area, period in (
    ("hermes errors", "$result.severity$", "ai", "24h"),
    ("job runs too long", "critical", "automation", "2d"),
):
    body = stanza_body(rendered, "HomelabAlert - " + detector)
    if value(body, "alert.suppress") != "1" or value(body, "alert.suppress.period") != period:
        errors.append(f"FAIL: incorrect repeat period for {detector}")
    if topic == "$result.severity$" and value(body, "alert.suppress.fields") != "check":
        errors.append(f"FAIL: {detector} lacks a per-result suppression key")
    if value(body, "action.webhook") != "1" or value(body, "action.webhook.param.url") != f"{base}/{topic}{QUERY}{area},firing":
        errors.append(f"FAIL: incorrect detector delivery for {detector}")

agent_body = stanza_body(rendered, "agent_evals_daily_report")
expected_report_url = base + "/$result.severity$" + QUERY + "ai,firing"
if agent_body is None:
    errors.append("FAIL: [agent_evals_daily_report] local override did not render")
else:
    if value(agent_body, "action.webhook") != "1":
        errors.append("FAIL: [agent_evals_daily_report] local override does not enable the webhook")
    if value(agent_body, "action.webhook.param.url") != expected_report_url:
        errors.append(
            "FAIL: [agent_evals_daily_report] local URL is not derived from the hub variables "
            f"(got {value(agent_body, 'action.webhook.param.url')!r})"
        )
    if len(re.findall(r"^action\.webhook(?:\.param\.url)? =", agent_body, re.M)) != 2:
        errors.append("FAIL: [agent_evals_daily_report] has duplicate or incomplete webhook keys")
    if len(re.findall(r"^\[agent_evals_daily_report\]$", rendered, re.M)) != 1:
        errors.append("FAIL: [agent_evals_daily_report] local stanza is emitted more than once")

macro_rendered = env.get_template(MACRO_TEMPLATE_FILE).render(
    splunk_docker_web_base_url=WEB_BASE,
    splunk_docker_homelab_alerts_macro_conf='[homelab_recovered_alerts(1)]\nargs = topic\ndefinition = search',
)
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
    splunk_docker_alert_topics=DEFAULTS["splunk_docker_alert_topics"],
    splunk_docker_alert_slack_webhook=None,
)
allowlist = re.search(r"^allowlist\.ntfy = (.*)$", actions, re.M)
if allowlist is None:
    errors.append("FAIL: alert_actions.conf lost allowlist.ntfy")
elif not re.match(allowlist.group(1), expected_report_url):
    errors.append("FAIL: allowlist.ntfy does not admit the rendered agent-evals URL")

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

print("PASS: packaged detectors and allowed reports use the hub after app installation")
