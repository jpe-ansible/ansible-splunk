"""Keep the shared monitoring baseline after inventory loading for Splunk guests."""

from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[1]


def test_shared_baseline_follows_loader_for_only_splunk_guests():
    plays = yaml.safe_load((ROOT / "playbooks/site.yml").read_text())
    loader_index = next(
        index
        for index, play in enumerate(plays)
        if play.get("ansible.builtin.import_playbook") == "../inventory/load_tofu.yml"
    )
    baseline_index, baseline = next(
        (index, play)
        for index, play in enumerate(plays)
        if play.get("ansible.builtin.import_playbook") == "jacobpevans.platform.baseline"
    )

    assert baseline_index == loader_index + 1
    assert baseline["vars"] == {
        "baseline_hosts": "splunk:splunk_sh",
        "baseline_monitoring_only": True,
    }
    assert "tags" not in baseline
