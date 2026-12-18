# Repo Memory Spec

Use the same metadata block defined by the `repo-memory` skill.

Root repo `AGENTS.md` files using this memory model should include:

```md
## Codex Repo Memory Metadata
- `specVersion: 1`
- `initializerSkill: agents-md-init@2`
- `maintenanceSkill: repo-memory@4`
- `capabilities: adaptive-layout, eager-memory-updates, scoped-agents, convention-tracking, topic-files-optional, proactive-splitting, progressive-indexes, relationship-links, link-style-guidance, frontmatter-default, change-log-optional, large-tree-grouping, repo-skills-optional, research-memory-optional, reference-layers-optional, permissive-validation, validation-checklist`
```

If the repo already has useful project memory, add this block without unnecessary rewriting.

For migration details, consult the companion `repo-memory` skill when available. Preserve the recorded initializer version unless you initialise or reinitialise the repository. Keep `specVersion: 1` for the existing marker format.
