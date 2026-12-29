#!/usr/bin/env python3
"""Assert the declared Splunk search identities retain their intended boundaries."""

from pathlib import Path

import yaml
from jinja2.nativetypes import NativeEnvironment

ROOT = Path(__file__).parent.parent.parent
INVENTORY = ROOT / "inventory/group_vars/splunk.yml"
source = INVENTORY.read_text()
inventory = yaml.safe_load(source)
ROLE_TASKS = yaml.safe_load((ROOT / "roles/splunk_docker/tasks/manage_one_role.yml").read_text())
TOKEN_DEFAULTS = yaml.safe_load(
    (ROOT / "roles/splunk_docker/defaults/main/03-users-tokens-mcp.yml").read_text()
)
AUDIT_TASKS = yaml.safe_load((ROOT / "roles/splunk_docker/tasks/audit_undeclared_tokens.yml").read_text())

assert not any(role.get("name") == "open-llm" for role in inventory["splunk_docker_roles"])
assert not any(user.get("name") == "sandbox-agent" for user in inventory["splunk_docker_users"])
assert inventory["splunk_docker_retired_users"] == ["sandbox-agent"]
assert inventory["splunk_docker_retired_roles"] == ["open-llm"]
assert not any(
    isinstance(user.get("token_openbao_path"), str)
    and user["token_openbao_path"].startswith("apps/sandbox-agent")
    for user in inventory["splunk_docker_users"]
)
assert "splunk_docker_open_llm_token_openbao_path" not in inventory
assert "splunk_docker_open_llm_token_openbao_key" not in inventory

print("PASS: no Splunk identity mints or publishes a sandbox-agent token")

search_user = next(user for user in inventory["splunk_docker_users"] if user["name"] == "svc-platform-search")
assert search_user["roles"] == ["platform_search"]
assert search_user["token_audience"] == "platform-search"
assert search_user["token_openbao_path"] == "platform/splunk/search"
assert search_user["token_openbao_key"] == "SPLUNK_TOKEN"
assert search_user["url_openbao_key"] == ""

platform_role = next(role for role in inventory["splunk_docker_roles"] if role["name"] == "platform_search")
assert platform_role["imported_roles"] == []
assert platform_role["capabilities"] == ["search"]

index_defaults = ROOT / "roles/splunk_docker/defaults/main"
index_registry = []
for filename, variable in (
    ("09-custom-indexes-core.yml", "splunk_docker_indexes_core"),
    ("10-custom-indexes-extra.yml", "splunk_docker_indexes_extra"),
):
    index_registry.extend(yaml.safe_load((index_defaults / filename).read_text())[variable])

render = NativeEnvironment().from_string
platform_allowed = render(platform_role["srch_indexes_allowed"]).render(splunk_docker_indexes=index_registry)
platform_default = render(platform_role["srch_indexes_default"]).render(splunk_docker_indexes=index_registry)
declared_indexes = [entry["name"] for entry in index_registry]
assert platform_allowed == declared_indexes
assert platform_default == declared_indexes
assert all(index and not index.startswith("_") for index in platform_allowed)
assert "*" not in platform_allowed and "_*" not in platform_allowed

hermes_role = next(role for role in inventory["splunk_docker_roles"] if role["name"] == "hermes_search")
assert "admin" not in hermes_role["capabilities"]
assert "user" in hermes_role["imported_roles"]

print("PASS: platform search has only search capability on declared non-internal indexes")

homelab_role = next(role for role in inventory["splunk_docker_roles"] if role["name"] == "homelab_check_search")
expected_indexes = [
    "ansible",
    "cribl_internal",
    "dns",
    "hermes",
    "netflow",
    "network",
    "os",
    "os_ai",
    "os_proxmox",
    "semaphore",
    "workstation",
]
assert homelab_role["imported_roles"] == []
assert homelab_role["capabilities"] == ["mcp_tool_execute", "search"]
assert homelab_role["srch_indexes_allowed"] == expected_indexes
assert homelab_role["srch_indexes_default"] == expected_indexes
assert homelab_role["srch_jobs_quota"] == 2
assert homelab_role["srch_disk_quota"] == 200
assert homelab_role["srch_time_win"] == 691200
assert homelab_role["srch_time_earliest"] == 7776000
assert homelab_role["srch_max_time"] == "2m"

homelab_user = next(
    user for user in inventory["splunk_docker_users"] if user["name"] == "svc-homelab-check-search"
)
assert homelab_user["roles"] == ["homelab_check_search"]
assert homelab_user["token_audience"] == "mcp"
assert homelab_user["token_openbao_path"] == "apps/homelab-check"
assert homelab_user["token_openbao_path"] != TOKEN_DEFAULTS["splunk_docker_token_openbao_path"]
assert homelab_user["token_openbao_key"] == "hermes_homelab_check_splunk_search_token"
assert homelab_user["url_openbao_key"] == ""
audit_selection = next(
    task for task in AUDIT_TASKS if task["name"] == "Select live tokens with an undeclared owner or audience"
)
assert "splunk_docker_users | map(attribute='name') | list" in audit_selection["ansible.builtin.set_fact"][
    "splunk_docker_undeclared_tokens"
]
mcp_token_paths = [
    user.get("token_openbao_path", TOKEN_DEFAULTS["splunk_docker_token_openbao_path"])
    for user in inventory["splunk_docker_users"]
    if user.get("token_audience", TOKEN_DEFAULTS["splunk_docker_token_audience"]) == "mcp"
]
assert len(mcp_token_paths) == len(set(mcp_token_paths))
print("PASS: homelab-check search has exact scope and an independent managed mcp token")


def render_body(task_name, role):
    from jinja2.nativetypes import NativeEnvironment

    task = next(task for task in ROLE_TASKS if task["name"].startswith(task_name))
    env = NativeEnvironment()
    env.filters["combine"] = lambda left, right: {**left, **right}
    return env.from_string(task["ansible.builtin.uri"]["body"]).render(splunk_role=role)


base_role = {
    "name": "existing_role",
    "imported_roles": ["user"],
    "srch_indexes_allowed": ["alpha"],
    "srch_indexes_default": ["alpha"],
    "capabilities": ["search"],
    "srch_jobs_quota": 3,
    "srch_disk_quota": 100,
}
expected_create = {
    "name": "existing_role",
    "imported_roles": ["user"],
    "srchIndexesAllowed": ["alpha"],
    "srchIndexesDefault": ["alpha"],
    "capabilities": ["search"],
    "srchJobsQuota": 3,
    "srchDiskQuota": 100,
}
expected_reconcile = {key: value for key, value in expected_create.items() if key != "name"}
assert render_body("Create Splunk role", base_role) == expected_create
assert render_body("Reconcile Splunk role", base_role) == expected_reconcile
limited_role = {**base_role, "srch_time_win": 691200, "srch_time_earliest": 7776000, "srch_max_time": "2m"}
assert render_body("Create Splunk role", limited_role) == {
    **expected_create,
    "srchTimeWin": 691200,
    "srchTimeEarliest": 7776000,
    "srchMaxTime": "2m",
}
assert render_body("Reconcile Splunk role", limited_role) == {
    **expected_reconcile,
    "srchTimeWin": 691200,
    "srchTimeEarliest": 7776000,
    "srchMaxTime": "2m",
}
print("PASS: undeclared time fields leave the role requests unchanged")
