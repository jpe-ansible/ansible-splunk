#!/usr/bin/env python3
"""
Guard the CriblVision settings against an index that this deployment lacks.

An unknown index name in a Splunk search returns zero rows with no error, so
every CriblVision page would open empty.

Run from repo root:
  python3 tests/templates/test_criblvision_settings.py
"""

import re
from pathlib import Path

import yaml

ROLE = Path(__file__).parent.parent.parent / "roles/splunk_docker"

tasks = yaml.safe_load((ROLE / "tasks/criblvision.yml").read_text())
files = {item["file"]: item["content"] for item in tasks[-1]["loop"]}
index = re.search(r"index=(\w+)", files["macros.conf"])[1]
indexes = (ROLE / "defaults/main/10-custom-indexes-extra.yml").read_text()

assert re.search(rf"- name: {index}$", indexes, re.M), f"FAIL: CriblVision reads index {index}, which is not defined"
print("OK: CriblVision reads an index that exists")
