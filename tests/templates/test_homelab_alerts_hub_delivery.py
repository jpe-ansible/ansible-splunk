"""The app uses one webhook URL before and after Splunk expands the level."""

import re
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

import yaml

from _defaults_loader import load_defaults
from _render_env import ansible_env

root = Path(__file__).resolve().parents[2]
role = root / "roles/splunk_docker"
defaults = load_defaults(root)
env = ansible_env(role / "templates")
env.filters["regex_escape"] = re.escape
base = env.from_string(defaults["splunk_docker_alert_ntfy_base"]).render(
    splunk_docker_alert_ntfy_url="https://ntfy.example.test/alert"
)
tasks = yaml.safe_load((role / "tasks/homelab_alerts_delivery.yml").read_text())
[task] = [t for t in tasks if "ansible.builtin.copy" in t]  # whole files, so no old per-search setting survives
settings = {i["file"]: dict(line.split(" = ", 1) for line in i["settings"].splitlines() if " = " in line) for i in task["loop"]}
assert settings["savedsearches"]["action.webhook"] == "1"
context = {**defaults, "splunk_docker_alert_ntfy_base": base}
allowlist = re.compile(env.from_string(env.from_string(
    settings["alert_actions"]["allowlist.ntfy"]).render(context)).render(context))
url = env.from_string(settings["savedsearches"]["action.webhook.param.url"]).render(context)
assert url == "https://ntfy.example.test/$result.severity$" + defaults["splunk_docker_alert_ntfy_template"] + "$result.hub_tags$"
for level in ("$result.severity$", "critical", "alert", "info"):
    delivery = url.replace("$result.severity$", level)
    assert allowlist.match(delivery)
    assert not allowlist.match(delivery.replace("ntfy.example", "ntfy-example"))
assert not allowlist.match(url.replace(base, "https://$result.hub$"))
query = parse_qs(urlsplit(env.from_string(url).render(splunk_docker_web_base_url="https://logs.example.test")).query)
assert query["tpl"] == ["yes"]
assert query["click"] == ["https://logs.example.test/app/splunk-homelab-alerts/@go?sid=$job.sid$"]
assert "splunk_docker_web_base_url" in settings["alert_actions"]["hostname"], "the Open link needs the public address"
assert {i["file"]: i["section"] for i in task["loop"]}["alert_actions"] == "webhook", "only [webhook] is shared with all apps"
assert query["tags"] == ["$result.hub_tags$"]
assert query["t"] == ["Splunk: {{or .result.savedsearch_name .search_name}}{{if .result.ticket_for}} - {{.result.ticket_for}}{{end}}"]
assert ".result.proof" in query["m"][0]
print("PASS: the app webhook keeps one literal host and accepts every alert level")
