---
name: orchestrate-infra
description: Use when one infrastructure change spans the OpenTofu and Ansible repositories. Runs /agentops:orchestrate and adds the order between them.
---

# Orchestrate infrastructure

Run `/agentops:orchestrate` for dispatch, launch, observation and result checks.
This skill adds the order:

```text
tofu-proxmox                 guests, networks, storage
  -> ansible-proxmox         hosts
  -> ansible-proxmox-apps    applications
     -> ansible-splunk       Splunk Enterprise
```

1. **Preview everything first.** OpenTofu: a plan with `-target` set to the
   modules that change plus `aws_s3_object.ansible_inventory`, which publishes the
   inventory (`terrakube-ops`). Ansible: `ansible-playbook
   --syntax-check`, then the Semaphore preview (`semaphore-converge`). These
   playbooks aren't safe in check mode, so never use `--check`.
2. **Apply OpenTofu.** Then confirm that the inventory was published
   (`sync-inventory`). Ansible waits for it.
3. **Converge Ansible** in the order above. Repositories on the same level can run
   together.
4. **A phase fails?** Stop every phase below it. A repository on the same level
   may finish.
5. **Report** the state of each repository.

Terrakube and Ansible each fetch their own short-lived OpenBao credentials. Never
export or copy one for them.
