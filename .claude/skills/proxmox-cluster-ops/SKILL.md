---
name: proxmox-cluster-ops
description: Use for Proxmox VE cluster work that can cost quorum, such as rolling node updates, node reboots, or joining a new node. Gives the order and the gates.
---

# Proxmox VE cluster operations

Read all state through `monitoring-first`, and name the query or panel you used.
Change guests only through their code: shape in OpenTofu (`terrakube-ops`),
configuration in Ansible.

## Rolling updates

1. Confirm in monitoring that the cluster is quorate.
2. Move or stop every guest on the node that can't take the reboot.
3. Update, reboot if the kernel changed, and wait until monitoring shows the node
   back **and** quorate.
4. Only then start the next node. A second node that is down while the first one
   rejoins can cost quorum, and the cluster turns read-only.

Update a node with a scheduled power-off last and outside its window, so it has
time to rejoin.

## Joining a node

Each step is a gate for the next one. A half-joined node is worse than one that
never joined.

1. **Same major version** and working network before anything else.
2. **Hardware shows up in monitoring:** GPUs, network cards, disks.
3. **DNS answers:** `dig +short <node>.<domain>` returns the expected address.
4. **Join through automation.** It checks the version, that the ring is reachable
   and that the node holds no older cluster config. It also compares the
   cluster's fingerprint, because a join trusts whatever answers.
5. **Work out the new quorum** from monitoring. Four nodes need three votes where
   three needed two.
6. **Converge fully**, then mark the node commissioned in the desired state.
7. **Storage:** pools are imported and healthy, and the other nodes see them.
   Schedule guests only after that.
