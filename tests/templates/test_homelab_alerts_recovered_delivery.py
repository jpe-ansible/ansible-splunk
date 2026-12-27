"""Recovery posts use the same title and area as the corresponding alert."""

import re
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

from _defaults_loader import load_defaults
from _render_env import ansible_env

ROOT = Path(__file__).parents[2]
env = ansible_env(ROOT / "roles/splunk_docker/templates")
env.filters.update(regex_findall=lambda s, p: re.findall(p, s), regex_search=lambda s, p: re.search(p, s))
defaults = load_defaults(ROOT)
base = env.from_string(defaults["splunk_docker_alert_ntfy_base"])
app = """
[default]
action.zammad = 1
[Disk check]
search = `homelab_s2("Disk check","critical","storage","Check",disk)`
alert.severity = 5
[Job failure]
search = `homelab_s2("Job failure","alert","automation","Check",job)`
alert.severity = 3
alert.digest_mode = 0
"""
reports = ("homelab_alert_recovered", "homelab_alert_recovered_critical", "homelab_alert_recovered_jobs")
app += "".join(f"[{name}]\naction.zammad = 0\nalert.digest_mode = 0\n" for name in reports)
template = env.get_template("homelab_alerts_app_delivery.conf.j2")


def render(url):
    text = template.render(
        defaults,
        splunk_docker_homelab_alerts_app_conf=app,
        splunk_docker_alert_ntfy_url=url,
        splunk_docker_alert_ntfy_base=base.render(splunk_docker_alert_ntfy_url=url),
    )
    found = re.findall(r"^\[([^\]]+)\]$(.*?)(?=^\[|\Z)", text, re.M | re.S)
    # Of two stanzas with one name the last wins silently.
    assert len(found) == len(dict(found))
    return dict(found)


stanzas = render("hub/legacy")
empty = render("")
for name in reports:
    job = name.endswith("_jobs")
    original = "Job failure" if job else "Disk check"
    area = "automation" if job else "storage"
    body = stanzas[name]
    assert "action.webhook = 0" in empty[name] and "param.url" not in empty[name]
    assert "alert.severity = 1" in body and "action.webhook = 1" in body
    firing, resolved = [urlsplit(re.search(r"^action.webhook.param.url = (.*)$", b, re.M)[1])
                        for b in (stanzas[original], body)]
    assert resolved.path == "hub/info"
    fire, close = parse_qs(firing.query), parse_qs(resolved.query)
    assert fire["tags"] == [area + ",firing"]
    assert close["tags"][0].replace("$result.area$", area) == area + ",resolved"
    assert fire["t"] == close["t"] == [
        "Splunk: {{or .result.savedsearch_name .search_name}}{{if .result.ticket_for}} - {{.result.ticket_for}}{{end}}"
    ]
    assert ".result.proof" in close["m"][0]
print("PASS: all recovery reports use info, resolved and the original title")
