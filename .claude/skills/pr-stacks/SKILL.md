---
name: pr-stacks
description: Use when you split one change into dependent pull requests, or submit or merge a stack of them. Adds the house rules to the upstream gh-stack skill, which owns the commands.
---

# PR stacks

The upstream `gh-stack` skill owns the commands, the merge scope and the exit
codes. This skill holds only what is different here.

- **Setup.** Nix provides `gh` and the extension (`nix-home`,
  `programs.gh.extensions`). Skip the upstream `gh extension install` step. If
  `gh stack` is missing, change the Nix repository.
- **Branches.** Names, targets and syncing follow the
  [Git Town rule](https://github.com/jpe-ai-agents/ai-llm-prompts/blob/v1/auto-ai-agent/instructions/agentsmd/rules/on-demand/git-flow.md).
  Never merge one layer's branch into another.
- **Layers.** Put types, schemas and shared helpers at the bottom and their
  users above. Keep each layer reviewable alone.
- **Submit** with `gh stack submit --open`, so no layer stays a draft. Then edit
  each body to fit the PR template (`pr-standards`).
- **After a partial merge** GitHub points the layers above at the new base. Those
  branches are still in use, so leave them alone.
- **Merging through the API** needs GitHub's asynchronous merge endpoint. The
  synchronous ones can't merge a stack.
