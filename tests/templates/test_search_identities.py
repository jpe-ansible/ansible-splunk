#!/usr/bin/env python3
"""Assert the declared Splunk search identities retain their intended boundaries."""

from pathlib import Path

import yaml
from jinja2.nativetypes import NativeEnvironment

ROOT = Path(__file__).parent.parent.parent
INVENTORY = ROOT / "inventory/group_vars/splunk.yml"
source = INVENTORY.read_text()
inventory = yaml.safe_load(source)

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
assert all(len(user["roles"]) == 1 for user in inventory["splunk_docker_users"])

print("PASS: each login has one role, which reads only its classes")

passwords = {user["name"]: user["password"] for user in inventory["splunk_docker_users"] if "password" in user}
assert {name: text.split(".")[-1] for name, text in passwords.items()} == {
    "operator": "SPLUNK_OPERATOR_PASSWORD }}",
    "svc-investigation": "SPLUNK_INVESTIGATION_PASSWORD }}",
}, "each login with a password reads its own field of the secret store"

print("PASS: the logins without a token take their password from the secret store")
