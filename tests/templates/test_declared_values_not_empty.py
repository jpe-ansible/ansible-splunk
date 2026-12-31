#!/usr/bin/env python3
"""A declared search filter or password without a value stops the run before Splunk gets it."""

import sys
from pathlib import Path

import jinja2
import yaml

TASKS = Path(__file__).resolve().parents[2] / "roles/splunk_docker/tasks"
CASES = (("manage_one_role.yml", "splunk_role", "srch_filter"), ("manage_one_user.yml", "splunk_user", "password"))


def main():
    env = jinja2.Environment()
    for file, var, field in CASES:
        guard = yaml.safe_load((TASKS / file).read_text())[0]["ansible.builtin.assert"]["that"]
        passes = env.compile_expression(guard)
        for item, want in (({}, True), ({field: "x"}, True), ({field: ""}, False), ({field: " "}, False), ({field: None}, False)):
            assert passes(**{var: item}) is want, f"{file}: {item}"
    print("declared values are never empty OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
