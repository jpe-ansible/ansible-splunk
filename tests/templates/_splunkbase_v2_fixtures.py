#!/usr/bin/env python3
"""Shared fixtures for the Splunkbase v2 sync test modules.

The v2 API suite is split by concern -- request paths and response shape in
test_splunkbase_v2_api.py, bounded 429 retry behaviour in
test_splunkbase_v2_retry.py -- and both modules exercise the same playbook,
task YAML, recorded API samples, and Jinja environment. This module loads
them once so the two views cannot drift apart.

These tests run as standalone scripts, not under pytest, so this is a plain
sibling module rather than a conftest -- same shape as _defaults_loader.py.
"""

import json
from pathlib import Path

import yaml

from _splunkbase_v2_helpers import create_env

ROOT = Path(__file__).resolve().parents[2]
TASKS = ROOT / "playbooks/tasks/sync-splunkbase"
PLAYBOOK = ROOT / "playbooks/sync-splunkbase.yml"
FIXTURES = Path(__file__).parent / "fixtures"

# Recorded Splunkbase API responses the sync must exercise against.
DETAIL_SAMPLE = json.loads((FIXTURES / "splunkbase_v2_app_detail.json").read_text())
THROTTLED_SAMPLE = json.loads((FIXTURES / "splunkbase_v2_rate_limited.json").read_text())

env = create_env()

resolve = yaml.safe_load((TASKS / "resolve-and-sync.yml").read_text())
detail = yaml.safe_load((TASKS / "resolve-app-detail.yml").read_text())
retry = yaml.safe_load((TASKS / "resolve-app-detail-retry.yml").read_text())
publish = yaml.safe_load((TASKS / "sync-and-publish.yml").read_text())
by_name = {task["name"]: task for task in resolve + detail + retry + publish}
retry_by_name = {task["name"]: task for task in retry}

plays = yaml.safe_load(PLAYBOOK.read_text())
sync_play = next(play for play in plays
                 if play.get("name") == "Mirror latest Splunkbase add-ons into object storage")
