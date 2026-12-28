# Templates in this role

This repository is for Ansible configuration of the Splunk deployment only.

**Never add user-facing Splunk content here.** That means reports, saved searches, alerts, dashboards,
macros and lookups that a person reads or that page someone.

- Put such content in a Splunk app repository in the `jpe-splunk` organization: the existing app for that
  subject, or a new app when none fits.
- Every alert rule lives in the app `splunk-homelab-alerts`. This role installs its release and sets only the
  values of this installation.
- Templates here configure the deployment itself: indexes, inputs, server, limits, the container and its
  firewall.
- A pull request that adds or changes user-facing content in this repository is in the wrong repository.
  Close it and open the change against the Splunk app.
