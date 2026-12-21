#!/usr/bin/env python3
"""The Docker registry cache address comes from the inventory's `registry` container."""

from pathlib import Path

import yaml
from jinja2 import Environment, StrictUndefined

ROOT = Path(__file__).resolve().parents[2]
DEFAULTS = ROOT / "roles/splunk_docker/defaults/main/00-docker-container.yml"

env = Environment(undefined=StrictUndefined)
env.tests["contains"] = lambda sequence, value: value in sequence
template = env.from_string(yaml.safe_load(DEFAULTS.read_text())["splunk_docker_registry_cache"])


def cache(**values):
    return template.render(**values)


s3 = {"ip": "192.0.2.5", "tags": ["s3"]}
registry = {"ip": "dhcp", "reserved_ip": "192.0.2.10", "tags": ["container", "registry"]}
ports = {"service_ports": {"registry": 5001}}

assert cache() == ""
assert cache(tofu_data={"containers": {"s3": s3, "untagged": {"ip": "192.0.2.6"}}}) == ""
assert cache(tofu_data={"containers": {"s3": s3, "cache": registry}}) == "192.0.2.10:5000"
assert cache(tofu_data={"containers": {"cache": {**registry, "reserved_ip": None, "ip": "192.0.2.11"}},
                        "constants": ports}) == "192.0.2.11:5001"
print("OK: registry cache address follows the inventory")
