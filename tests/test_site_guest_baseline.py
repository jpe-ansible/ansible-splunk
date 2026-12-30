"""Keep the shared monitoring baseline behind the package cache for Splunk guests."""

from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[1]


def test_shared_baseline_follows_the_package_cache_for_only_splunk_guests():
    plays = yaml.safe_load((ROOT / "playbooks/site.yml").read_text())
    cache_index = next(
        index
        for index, play in enumerate(plays)
        if any(role["role"] == "dryvist.homelab.apt_cache_client" for role in play.get("roles", []))
    )
    baseline_index, baseline = next(
        (index, play)
        for index, play in enumerate(plays)
        if play.get("ansible.builtin.import_playbook") == "jacobpevans.platform.baseline"
    )

    assert baseline_index == cache_index + 1
    assert baseline["vars"] == {
        "baseline_hosts": "splunk:splunk_sh",
        "baseline_monitoring_only": True,
    }
    assert "tags" not in baseline
