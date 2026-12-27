"""Every native webhook and REST override publishes to its declared level."""

import re
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

import yaml

from _defaults_loader import load_defaults
from _render_env import ansible_env

root = Path(__file__).parents[2]
env = ansible_env(root / "roles/splunk_docker/templates")
env.filters.update(comment=lambda text: "# " + text, regex_escape=re.escape)
values = load_defaults(root)
values.update(splunk_docker_alert_ntfy_url="hub/legacy", ansible_managed="test")
rendered = env.get_template("savedsearches.conf.j2").render(values)
actions = env.get_template("alert_actions.conf.j2").render(values)
allowed = re.findall(r"^allowlist\.\S+ = (.*)$", actions, re.M)
levels = {1: "info", 3: "alert", 5: "critical"}
seen = set()


def check(name, severity, url):
    parts = urlsplit(url)
    assert parts.path == "hub/" + levels[severity], name
    assert any(re.fullmatch(pattern, url) for pattern in allowed), name
    query = parse_qs(parts.query)
    assert query["click"] == ["$results_link$"] and url.count("$results_link$") == 1, name
    assert re.fullmatch(r"[\w-]+,firing", query["tags"][0]), name
    assert ".result.summary" in query["m"][0] and "range" not in query["m"][0], name
    seen.add(severity)


for name, body in re.findall(r"^\[(\S+)\]$(.*?)(?=^\[|\Z)", rendered, re.M | re.S):
    settings = dict(re.findall(r"^([\w.]+) = (.*)$", body, re.M))
    if name in {"os_silence_roster_refresh", "llm_surface_freshness", "bench_verdict_maturity", "bench_score_trend"}:
        assert "action.webhook" not in settings, name
        continue
    assert settings["action.webhook"] == "1" and body.count("alert.severity = ") == 1, name
    assert "summary=" in body and "action.logevent" not in body, name
    check(name, int(settings["alert.severity"]), settings["action.webhook.param.url"])
assert seen == set(levels) and "[alert_digest_12h]" in rendered

delivery = values["splunk_docker_saved_search_delivery_ntfy"]
for override in yaml.safe_load((root / "inventory/group_vars/splunk.yml").read_text())["splunk_docker_saved_search_overrides"]:
    url = env.from_string(delivery["action.webhook.param.url"]).render(values, splunk_override=override)
    check(override["name"], override["settings"]["alert.severity"], url)
print("PASS: every rendered alert uses its level as the allowed topic")
