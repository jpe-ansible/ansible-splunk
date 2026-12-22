---
name: sync-inventory
description: Check or refresh the inventory that OpenTofu publishes for the Ansible repositories. Use when an Ansible run sees an old or missing host, or after an infrastructure change that Ansible must pick up.
---

# Sync the inventory

A `tofu-proxmox` apply publishes the inventory by itself. How it works, and what
stops a publish, is in that repository's
[INVENTORY_PUBLISHING.md](https://github.com/dryvist/tofu-proxmox/blob/v3/docs/INVENTORY_PUBLISHING.md).

**Never build an inventory by hand** from `tofu output`, and never edit the
published object. Both skip the schema checks.

1. **Is it current?** Compare the object's `LastModified` with the last apply:

   ```bash
   aws s3api head-object --endpoint-url "$RUSTFS_ENDPOINT" \
     --bucket "$TOFU_INVENTORY_BUCKET" --key "$TOFU_INVENTORY_KEY" \
     --query '[LastModified,VersionId]'
   ```

2. **Refresh it** with an apply (`terrakube-ops`). A targeted apply publishes only
   when `aws_s3_object.ansible_inventory` is one of its targets.
3. **Does the consumer read it?** Run the consumer's `load_tofu.yml` with
   `-c local` and read the "Resolve inventory from …" task. It uses the first
   source that answers: `TOFU_INVENTORY_PATH`, the published object, then the
   local cache.

| Symptom | Do |
| --- | --- |
| The plan fails a publish precondition | Fix the configuration that produced the value |
| The consumer uses its cache | Restore its route to the object store, or its OpenBao policy |
| No cache and no credentials | Set `TOFU_INVENTORY_PATH` to a known good copy |

## Related skills

- orchestrate-infra (this package): the order across repositories
