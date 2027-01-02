#!/usr/bin/env python3
"""Assert the declared Splunk search identities retain their intended boundaries."""

import re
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
assert inventory["splunk_docker_retired_roles"] == ["open-llm", "test_user_clone_no_search"]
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

index_defaults = ROOT / "roles/splunk_docker/defaults/main"
declared = [
    entry["name"]
    for filename, variable in (
        ("08-system-indexes.yml", "splunk_docker_system_indexes"),
        ("09-custom-indexes-core.yml", "splunk_docker_indexes_core"),
        ("10-custom-indexes-extra.yml", "splunk_docker_indexes_extra"),
    )
    for entry in yaml.safe_load((index_defaults / filename).read_text())[variable]
]
classes = inventory["splunk_search_classes"]
classed = [index for indexes in classes.values() for index in indexes]
assert sorted(classed) == sorted(declared), (
    f"Each index needs exactly one class; differs: {sorted(set(classed) ^ set(declared))}, "
    f"twice: {sorted({index for index in classed if classed.count(index) > 1})}"
)

print("PASS: every declared index is in exactly one search class")

env = NativeEnvironment()
env.filters["flatten"] = lambda lists: [item for items in lists for item in items]


def value(role, field):
    """Return the rendered field of a declared role."""
    declared_value = role.get(field, [])
    return env.from_string(declared_value).render(inventory) if isinstance(declared_value, str) else declared_value


roles = {role["name"]: role for role in inventory["splunk_docker_roles"]}
readers = {
    name: {group for group, indexes in classes.items() if set(indexes) & set(value(role, "srch_indexes_allowed"))}
    for name, role in roles.items()
}
operations = {"ai_operations", "network", "systems"}
assert readers == {
    "hermes_search": operations | {"ai_content", "splunk_internal"},
    "agent_session_search": {"personal"},
    "platform_search": operations,
    "operator_search": set(classes),
    "investigation_search": operations | {"audit", "splunk_internal"},
    "mcp_token_minter": set(),
    "homelab_check_search": {"ai_content", "network", "systems"},
    "e2e_search": operations | {"ai_content", "personal"},
}
assert not any(index.startswith("_") for index in value(roles["platform_search"], "srch_indexes_allowed"))
shared = inventory["splunk_search_capabilities"]
assert {name: value(role, "capabilities") for name, role in roles.items()} == {
    "hermes_search": shared,
    "agent_session_search": ["mcp_tool_execute", "search"],
    "platform_search": ["search"],
    "operator_search": [*shared, "change_own_password", "edit_own_objects"],
    "investigation_search": shared,
    "mcp_token_minter": ["edit_tokens_all"],
    "homelab_check_search": ["mcp_tool_execute", "search"],
    "e2e_search": ["search"],
}
for name, role in roles.items():
    allowed = value(role, "srch_indexes_allowed")
    assert set(allowed) <= set(classed), f"{name} may search an index without a class"
    assert value(role, "srch_indexes_default") == allowed
    assert not role.get("imported_roles"), f"{name} imports the rights of another role"
    changes = {"admin_all_objects", "edit_user", "edit_roles", "delete_by_keyword"} & set(value(role, "capabilities"))
    assert not changes, f"{name} may change Splunk: {changes}"
assert roles["hermes_search"]["srch_filter"] == (
    "{{ hostvars['localhost'].openbao_secrets_by_domain.observability.SPLUNK_HERMES_SEARCH_FILTER }}"
), "the filter comes from the secret store, and a missing one fails the run"
assert roles["homelab_check_search"]["srch_filter"] == roles["hermes_search"]["srch_filter"]
assert all(len(user["roles"]) == 1 for user in inventory["splunk_docker_users"])

print("PASS: each login has one role, which reads only its classes")

passwords = {user["name"]: user["password"] for user in inventory["splunk_docker_users"] if "password" in user}
assert {name: text.split(".")[-1] for name, text in passwords.items()} == {
    "operator": "SPLUNK_OPERATOR_PASSWORD }}",
    "svc-investigation": "SPLUNK_INVESTIGATION_PASSWORD }}",
}, "each login with a password reads its own field of the secret store"

print("PASS: the logins without a token take their password from the secret store")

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
]
assert homelab_role["imported_roles"] == []
assert homelab_role["capabilities"] == ["mcp_tool_execute", "search"]
assert homelab_role["srch_indexes_allowed"] == expected_indexes
assert homelab_role["srch_indexes_default"] == expected_indexes
assert homelab_role["srch_jobs_quota"] == 2
assert homelab_role["srch_disk_quota"] == 200
assert homelab_role["srch_time_win"] == 691200
assert homelab_role["srch_time_earliest"] == 7776000

homelab_user = next(
    user for user in inventory["splunk_docker_users"] if user["name"] == "svc-homelab-check-search"
)
assert homelab_user["roles"] == ["homelab_check_search"]
assert homelab_user["token_audience"] == "mcp"
assert homelab_user["token_openbao_path"] == "apps/homelab-check"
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
    if user.get("token", True) and user.get("token_audience", TOKEN_DEFAULTS["splunk_docker_token_audience"]) == "mcp"
]
assert len(mcp_token_paths) == len(set(mcp_token_paths))
print("PASS: homelab-check search has exact scope and an independent managed mcp token")


def render_body(task_name, role):
    task = next(task for task in ROLE_TASKS if task["name"].startswith(task_name))
    env = NativeEnvironment()
    omit = object()
    body = {
        key: env.from_string(value).render(splunk_role=role, omit=omit)
        for key, value in task["ansible.builtin.uri"]["body"].items()
    }
    return {key: value for key, value in body.items() if value is not omit}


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
    "srchFilter": "",
    "capabilities": ["search"],
    "srchJobsQuota": 3,
    "srchDiskQuota": 100,
}
expected_reconcile = {key: value for key, value in expected_create.items() if key != "name"}
assert render_body("Create Splunk role", base_role) == expected_create
assert render_body("Reconcile Splunk role", base_role) == expected_reconcile
limited_role = {**base_role, "srch_time_win": 691200, "srch_time_earliest": 7776000}
assert render_body("Create Splunk role", limited_role) == {
    **expected_create,
    "srchTimeWin": 691200,
    "srchTimeEarliest": 7776000,
}
assert render_body("Reconcile Splunk role", limited_role) == {
    **expected_reconcile,
    "srchTimeWin": 691200,
    "srchTimeEarliest": 7776000,
}
print("PASS: undeclared time fields leave the role requests unchanged")

e2e_role = next(role for role in inventory["splunk_docker_roles"] if role["name"] == "e2e_search")
assert e2e_role["imported_roles"] == []
assert e2e_role["capabilities"] == ["search"]
assert set(e2e_role["srch_indexes_allowed"]) <= set(declared)
assert set(e2e_role["srch_indexes_allowed"]) != set(declared)
# Anything outside the marker lines is limited to three named feeds, so no agent session is readable.
assert e2e_role["srch_filter"].startswith("((TERM(e2e-*) (source::http:* OR source::syslog:*)) OR ")
assert re.findall(r"index::(\w+)", e2e_role["srch_filter"]) == ["netflow", "llm", "firewall"]
assert e2e_role["srch_filter"].endswith("sourcetype::macos:firewall)) NOT source::/*"), "a file is readable"

print("PASS: the release-test filter leaves marker lines and three feeds")


def named_task(tasks, prefix):
    """Return the task whose name starts with prefix, at any block depth."""
    for task in tasks:
        if task["name"].startswith(prefix):
            return task
        for section in ("block", "rescue", "always"):
            if found := named_task(task.get(section, []), prefix):
                return found
    return None


user_tasks = yaml.safe_load((ROOT / "roles/splunk_docker/tasks/mint_and_publish_token.yml").read_text())
publish = named_task(user_tasks, "Publish ")
assert publish["no_log"] is True
publish_env = NativeEnvironment()
publish_env.filters["combine"] = lambda base, extra: {**base, **extra}
for user, hec_field in (({"hec_token_index": "e2e"}, {"SPLUNK_HEC_TOKEN": "fixture-e2e"}), ({}, {})):
    written = publish_env.from_string(publish["ansible.builtin.uri"]["body"]["data"]).render(
        splunk_docker_bao_source_data={"SIBLING_FIELD": "kept"},
        splunk_docker_user_token_openbao_key="SPLUNK_TOKEN",
        splunk_docker_token_mint_value="fixture-search",
        splunk_docker_user_url_openbao_key="",
        splunk_docker_hec_token_values={"e2e": "fixture-e2e", "main": "fixture-main"},
        splunk_user=user,
    )
    assert written == {"SIBLING_FIELD": "kept", "SPLUNK_TOKEN": "fixture-search", **hec_field}

e2e_user = next(user for user in inventory["splunk_docker_users"] if user["name"] == "svc-e2e-search")
assert e2e_user["hec_token_index"] in declared

print("PASS: a user with hec_token_index publishes that index's HEC token beside the search token")
