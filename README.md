# Ansible Splunk

[![CI][ci-badge]][ci-url]

[ci-badge]: https://github.com/jpe-ansible/ansible-splunk/actions/workflows/ci-gate.yml/badge.svg
[ci-url]: https://github.com/jpe-ansible/ansible-splunk/actions/workflows/ci-gate.yml

Deploy and configure Splunk (Docker) on a Proxmox VM.

## Quick Facts

| Property | Value |
| --- | --- |
| **Type** | Ansible role + playbooks |
| **Target** | Splunk VM (VMID 200) — addressed from the tofu inventory, or by an explicit `SPLUNK_VM_HOST` |
| **Role** | `roles/splunk_docker` |
| **Entry point** | `playbooks/site.yml` |
| **Version** | See `VERSION` |

## Pipeline Architecture

```text
Cribl Edge (181/182) ──HEC :8088──> Splunk (200)
                                      │
                                  Splunk indexes:
                                    ai, claude, firewall, gemini,
                                    llm_pricefeed, mac_perf, netflow, netmon_metrics, network,
                                    openai, os, os_metrics, otel_traces, unifi,
                                    unifi_metrics, vscode
```

## Installation

This repo provides a [Nix dev shell][nix-develop] with all tools
(`ansible-playbook`, `ansible-lint`, `molecule`, etc.). Activate it once per worktree
with `direnv allow` — the committed `.envrc` wires up the shell automatically.

## Usage

Converges run through Semaphore, the execution plane, using
`scripts/run-ansible.sh`. Playbooks read plain environment variables.

The commands below are for local development and testing.

```bash
# 1. Deploy Splunk
ansible-playbook playbooks/site.yml

# 2. Validate deployment
ansible-playbook playbooks/validate.yml
```

## Custom Indexes

Per-index size caps and retention are set in
`roles/splunk_docker/defaults/main/09-custom-indexes-core.yml` and
`10-custom-indexes-extra.yml` (`splunk_docker_indexes`); most
indexes use the 365-day/10 GiB defaults, but `netflow`, `host_metrics`,
`llm_metrics`, `netmon_metrics`, `os_metrics`, and `unifi_metrics` use
90-day retention. `llm_pricefeed` uses 30-day retention and a 512 MB cap;
`netflow` caps at 50 GiB. Two indexes — `firewall` and `unifi` — are tiered:
their hot data stays on fast storage (`$SPLUNK_DB`) and their cold data rolls out to a separate
`splunk_docker_cold_dir` volume; every other index keeps both hot and cold
data on fast storage.

| Index | Purpose |
| --- | --- |
| `ai` | AI assistant activity and tool calls |
| `claude` | Claude-specific events |
| `firewall` | Palo Alto / Cisco firewall logs |
| `gemini` | Gemini-specific events |
| `llm_pricefeed` | Daily LiteLLM price snapshots (`litellm:price`, 30-day retention) |
| `mac_perf` | macOS performance metrics |
| `netflow` | NetFlow / IPFIX flow data |
| `netmon_metrics` | Per-WAN network-diagnosis probe telemetry, metric index (90-day retention) |
| `network` | Network device syslog |
| `openai` | OpenAI-specific events |
| `os` | Linux / Windows system logs |
| `os_metrics` | Per-host OS metric series (CPU/mem/disk/net, incl. per-process), metric index (90-day retention) |
| `otel_traces` | OpenTelemetry trace spans (sole trace index) |
| `unifi` | UniFi network syslog |
| `unifi_metrics` | UniFi controller device/port/client/WAN metrics (unpoller+Telegraf via Cribl, 90-day retention) |
| `vscode` | VS Code / Copilot events |

## Technology Add-ons

Archives must be placed in `roles/splunk_docker/files/` before running (gitignored).
See [`roles/splunk_docker/files/README.md`](roles/splunk_docker/files/README.md) for download instructions.

| Add-on | Source | Notes |
| --- | --- | --- |
| TA-unifi-cloud | Internal build | UniFi syslog parsing |
| TA-Nvidia | Splunkbase [#10131](https://splunkbase.splunk.com/app/10131) | Mirrored only (`install: false`) |
| Splunk_TA_Dynatrace | Splunkbase [#3969](https://splunkbase.splunk.com/app/3969) | Mirrored only (`install: false`) |
| Duck Yeah | Splunkbase | App packaging utilities |
| Splunk DB Connect | Splunkbase [#2686](https://splunkbase.splunk.com/app/2686) | DB connectivity |

## Playbooks

| Playbook | Purpose |
| --- | --- |
| `site.yml` | Full deployment: loads inventory, runs `splunk_docker` role |
| `deploy.yml` | Bare deployment (no inventory load) |
| `deploy_docker.yml` | Deploys Splunk container, assuming Docker is pre-installed |
| `validate.yml` | Post-deploy validation: ports, HEC, web UI |
| `configure_indexes.yml` | Index configuration only (idempotent) |
| `sync-splunkbase.yml` | Mirrors current Splunkbase packages, and optionally their release history, to object storage; publishes the manifest |

`sync-splunkbase.yml` keeps the current Splunkbase package at its version-free
key for the air-gapped host. Resolution uses the versioned Splunkbase
API, v2 (`https://api.splunkbase.splunk.com/api/v2`, override with
`splunkbase_api_url`). The bearer token comes from Splunk's login service
(`https://api.splunk.com/2.0/rest/login/splunk`, basic authentication).
Downloads follow each release's own path, which
redirects to the file. v2 app reads are rate limited per client address
(about 300/minute and 10,000/day); a 429 response is retried after the
`Retry-After` delay the API reports, at most `splunkbase_api_max_retries`
times (each wait floored at `splunkbase_api_retry_floor_seconds` and capped
at `splunkbase_api_retry_max_wait_seconds`, with the per-app total bounded
by `splunkbase_api_retry_total_cap_seconds`), so the sync never loops or
waits without a cap. A pin that matches no visible release is
reported and skipped. Each Splunkbase manifest entry also records the app
metadata the v2 detail provides: a `tier` derived beside the raw fields —
`splunk` (Splunk-built, or support `cisco`, `premium`, or `splunk`),
`developer` (support `developer`), `community` (support `community`,
`not_supported`, or any other value), or `unknown` (support absent) — plus
the raw `support`, `is_splunk_built`, `download_count`, `rating`
(`{count, average}`), and `archive_status` fields. A field the API response
lacks is recorded as null, so the sync
never fails on metadata. Each entry also carries a `popularity_rank`: its
download position within its own tier (1 = most downloads in the tier; ties
share a rank; apps whose download count is missing or not a digit string
rank last), computed over every app in the manifest.
The historical release backfill is off by default.
Enable it with `splunkbase_sync_release_history: true` only once the object
store has room; it stores each available Splunkbase release and each GitHub
release asset at `<app_dir>/<version-or-tag>/<filename>`, skipping keys that
already exist. When enabled, the manifest keeps its current `version` and
`filename` fields and adds a sorted `releases` list from versioned keys. Latest
Splunkbase objects carry `channel=latest`, `version`, `splunkbase_id`, and
`tier` tags; native S3 bucket versioning remains enabled for the stable key.
A release asset that returns HTTP 403 or 404 is logged and skipped. Run the priority vendor AI
scope with `-e splunkbase_update_scope=official_ai`; it updates Python for
Scientific Computing, Splunk AI Toolkit, MLTK Container, and Splunk AI Assistant
without replacing unrelated manifest entries.

## Role Structure

```text
roles/splunk_docker/
├── defaults/main/          # Core Docker + Splunk configuration (one file per topic)
├── tasks/
│   ├── main.yml            # Orchestrates all tasks
│   ├── java.yml            # Optional JRE-21 for DB Connect
│   └── wait_for_splunk.yml # Health check loop after container start
├── templates/
│   ├── docker-compose.yml.j2
│   ├── indexes.conf.j2
│   ├── inputs.conf.j2      # HEC token configuration
│   ├── web.conf.j2
│   ├── server.conf.j2
│   └── firewall.sh.j2
├── handlers/main.yml       # Restart Splunk container
└── files/                  # TA archives (gitignored)
```

## Configuration Variables

Key defaults in `roles/splunk_docker/defaults/main/`:

| Variable | Default | Description |
| --- | --- | --- |
| `splunk_docker_image` | `splunk/splunk:latest` | Docker image. Pin to a specific version for production. |
| `splunk_docker_web_port` | `8000` | Splunk Web UI port |
| `splunk_docker_hec_port` | `8088` | HEC ingestion port |
| `splunk_docker_data_dir` | `/opt/splunk` | Data volume mount path |
| `splunk_docker_web_ssl` | `true` | Enable Splunk Web SSL |
| `splunk_docker_java_enabled` | `false` | Enable JRE for DB Connect |
| `splunk_docker_firewall_enabled` | `false` | Guest iptables (disabled; use Proxmox firewall) |
| `splunk_docker_allow_internet_access` | `false` | Disables Splunkbase app browsing, update checks, and telemetry to prevent DNS timeouts on air-gapped VMs. |
| `splunk_docker_index_default_max_size_mb` | `102400` | 100 GiB per index |
| `splunk_docker_index_default_frozen_time_secs` | `31536000` | 365-day retention |

## Secrets

The playbooks read these as plain environment variables. The Splunk admin password is not one of them:
`inventory/load_tofu.yml` reads it from OpenBao into `splunk_admin_password`.

| Environment variable | Ansible Variable | Purpose |
| --- | --- | --- |
| `HEC_NAMESPACE` | `splunk_docker_hec_namespace` | UUID namespace for per-index HEC token derivation (required) |
| `SPLUNK_HEC_TOKEN` | `splunk_docker_hec_token_values.legacy` | Shared legacy HEC token (always required) |
| `SPLUNK_MCP_TOKEN` | — | MCP Server Bearer token (client-side). Minted per managed user by the role — see [Managed service users](#managed-service-users) |
| `PROXMOX_SSH_KEY_PATH` | — | SSH key for VM access |

> **Rotating the admin password:** the rotation writes the new value to OpenBao and starts the site playbook.
> The splunk/splunk image seeds the admin only on the container's first boot, so the role compares the running
> admin with the stored value and, on a mismatch, resets it through
> [user-seed.conf](https://docs.splunk.com/Documentation/Splunk/latest/Admin/User-seedconf).

## Managed service users

Service accounts (AI agents, MCP clients) get their own scoped Splunk identity
instead of sharing the admin password. Set `splunk_docker_manage_users: true`
and list them in `splunk_docker_users`:

```yaml
splunk_docker_users:
  - name: example-agent
    roles: [example_search]
```

Declare the role in `splunk_docker_roles` with the indexes and capabilities it needs. The inventory sorts every index
into one class of `splunk_search_classes`, and no login can search a new index until it is in a class. Give each login
one role: the rights of several roles add up.

After the REST API is up, the role (`tasks/manage_users.yml`) idempotently:

1. **Enables token authentication** deployment-wide.
2. **Creates each user** with its roles. A user with a `password` key gets that
   password, also after a change in the store; `playbooks/service-logins.yml`
   applies only these. Every other user gets a random one, since its token is
   the real credential.
3. **Validates the canonical authorization token** (JWT) from OpenBao and mints
   a replacement when it is missing, invalid, outside its validity window, or
   duplicated in Splunk, and when explicitly rotated.

The minted JWT is the client-side `SPLUNK_MCP_TOKEN` the Splunk MCP Server
(Splunkbase 7931) accepts as a Bearer token — a Splunk token inherits its
owner's roles, so searches run with the user's capabilities. Because Splunk
returns a token's value **only once at creation**, minting is gated on a
delivery path: set `splunk_docker_token_publish_openbao: true`; the role reads a
write-capable token from `BAO_ADDR` / `BAO_TOKEN` and merges the
canonical `SPLUNK_MCP_URL` and `SPLUNK_MCP_TOKEN` fields into
`secret/ai/mcp/splunk` without clobbering sibling keys. The token needs KV-v2
data read/write, metadata read, and undelete access for that exact path so a
soft-deleted current version can be recovered before a compare-and-set write.
The role validates the published JWT's subject, audience, validity window, and
token ID against Splunk on every converge; merely finding a token in Splunk
never suppresses recovery when the canonical key is missing or invalid.
To rotate that token, run one converge with
`splunk_docker_token_force_rotate: true`. The role identifies one new token,
publishes it through a version-checked OpenBao merge, then re-enumerates Splunk
and revokes every other eligible token, including tokens minted concurrently
after the initial snapshot. A final read proves the published token is the sole
eligible token. Disabled, expired, and not-yet-valid tokens never count as live.
A publish failure removes the unpublished replacement when possible and never
revokes the old snapshot. Forced rotation requires publication to be enabled
and returns to its default-off state on the next normal converge. Until
publication is wired, users and roles are still reconciled; only token delivery
is deferred. The URL uses the
inventory-derived Splunk FQDN when available and can be overridden with
`splunk_docker_mcp_url`.

## Testing

```bash
# Lint
ansible-lint

# Syntax check
ansible-playbook playbooks/site.yml --syntax-check

# Molecule (syntax-only CI test)
molecule test

# Post-deploy validation
ansible-playbook playbooks/validate.yml
```

## Dependencies

### Ansible Collections (`requirements.yml`)

Every collection comes from its source repository at a fixed commit, so an install does not need the Galaxy server.
`requirements.yml` lists them.

```bash
ansible-galaxy install -r requirements.yml --force
```

### External Services

- **Splunk VM (VMID 200)** — provisioned externally; this repo configures it
- **Proxmox firewall** — network access control (no guest iptables)

## Links

- [Changelog](CHANGELOG.md)
- [Contributing](CONTRIBUTING.md)
- [Splunk Docker image](https://hub.docker.com/r/splunk/splunk)

[nix-develop]: https://nixos.org/manual/nix/stable/command-ref/new-cli/nix3-develop.html

---

> Part of a [larger ecosystem of ~40 repos](https://docs.jacobpevans.com) — see how it all fits together.

## CI

This trunk-flow repository targets `main`: pull requests into `main` and
non-PR runs use the full matrix. The shared workflow selects changed-role
scenarios for repositories with a `develop` branch. Shared Ansible inputs and
unclassified role/scenario paths widen to the full matrix; CI-harness-only
changes use the repository's smoke scenario. Required validation is aggregated
by `gate / Merge Gate`. Public pull-request CI stays on GitHub-hosted runners.

See the canonical policy in the `JacobPEvans/.github` README, “Ansible CI policy.”
