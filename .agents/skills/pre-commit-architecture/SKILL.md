---
name: pre-commit-architecture
description: Use when adding or editing .pre-commit-config.yaml, wiring pre-commit hooks into a repo, or setting up linting in a new repo. Says where the shared hooks and lint configs live, so that no repo keeps its own copy.
---

# Pre-commit architecture

Each hook and each lint config has one home. A repo picks a profile and never
copies a definition.

- Hooks for a repo with a flake: [`jpe-nix/nix-devenv`](https://github.com/jpe-nix/nix-devenv):
  `lib/pre-commit-hooks.nix`, `flake-modules/profiles/`. How a repo gets it:
  `imports = [ inputs.nix-devenv.flakeModules.<profile> ]`.
- Hooks for any other repo:
  [`JacobPEvans/.github`](https://github.com/JacobPEvans/.github/blob/main/precommit/README.md):
  `precommit/templates/<profile>.yaml`. How a repo gets it: The commands in that README, once;
  Renovate updates the `rev:` pins.
- Lint configs and `zizmor.yml`: `JacobPEvans/.github`: the root and `precommit/configs/`. How a
  repo gets it: The flake profile passes them to the hooks; other repos follow the README.

- **Profiles:** `base`, `nix` and `markdown` hold the same hooks. `docs` leaves
  out the formatter, so it never reflows prose. `terraform`, `ansible` and
  `python` add their own linters. The comments on `flakeModules` in the
  `nix-devenv` flake are the reference.
- **New repo:** `nix flake init -t github:jpe-nix/nix-devenv#with-hooks`.

## Rules

- A hook is missing? Add it to the base or the profile in `nix-devenv`, then
  update the input of each repo in a pull request. Don't add it to one repo's
  `.pre-commit-config.yaml`.
- Don't pin a hook version in one repo. Versions come from `flake.lock`, or from
  `rev:` in the template.
- Moving a repo to the flake: add `flake.nix` and `flake.lock`, change `.envrc`,
  and delete `.pre-commit-config.yaml` and every lint config that the profile
  covers.
- `terraform-validate` downloads modules, and `nix flake check` has no network. A
  repo with remote modules sets `terraform-validate.enable = lib.mkForce false`
  for that check and leaves validation to CI.
