"""Every Splunk guest gets the package cache before anything installs packages."""

from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[1]


def test_the_package_cache_comes_first_for_every_guest_of_the_baseline():
    plays = yaml.safe_load((ROOT / "playbooks/site.yml").read_text())
    names = [play["name"] for play in plays]
    cache = next(
        play
        for play in plays
        if any(role["role"] == "dryvist.homelab.apt_cache_client" for role in play.get("roles", []))
    )
    baseline = next(
        play for play in plays if play.get("ansible.builtin.import_playbook") == "jacobpevans.platform.baseline"
    )

    first_guest_play = next(play for play in plays if "splunk" in play.get("hosts", ""))
    assert cache is first_guest_play
    assert names.index(cache["name"]) < names.index(baseline["name"])
    assert "always" in cache["tags"]
    assert names.index(baseline["name"]) < names.index("Deploy Splunk")
    assert cache["hosts"] == "splunk:splunk_sh"
    assert baseline["vars"] == {"baseline_hosts": cache["hosts"], "baseline_monitoring_only": True}
    assert "tags" not in baseline
