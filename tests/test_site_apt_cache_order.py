"""Keep the shared apt cache client ahead of Splunk host package tasks."""

from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[1]


def _all_tasks(tasks):
    for task in tasks:
        yield task
        for key in ("block", "rescue", "always"):
            yield from _all_tasks(task.get(key, []))


def test_apt_cache_client_precedes_splunk_apt_roles():
    plays = yaml.safe_load((ROOT / "playbooks/site.yml").read_text())
    splunk_plays = [
        (index, play)
        for index, play in enumerate(plays)
        if play.get("hosts") == "splunk"
    ]

    client_index, client_play = next(
        (index, play)
        for index, play in splunk_plays
        if any(
            role.get("role") == "dryvist.homelab.apt_cache_client"
            for role in play.get("roles", [])
        )
    )
    client_role = next(
        role
        for role in client_play["roles"]
        if role.get("role") == "dryvist.homelab.apt_cache_client"
    )
    assert {"apt_proxy", "apt_cache_client"} <= set(client_role["tags"])

    ntp_index = next(
        index
        for index, play in splunk_plays
        if any(role.get("role") == "ntp" for role in play.get("roles", []))
    )
    splunk_docker_index = next(
        index
        for index, play in splunk_plays
        if any(
            task.get("ansible.builtin.include_role", {}).get("name")
            == "splunk_docker"
            for task in _all_tasks(play.get("tasks", []))
        )
    )

    assert client_index < ntp_index < splunk_docker_index
