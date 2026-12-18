---
type: research
title: Skill packaging and discovery
description: Sources for SKILL.md metadata, CLI installation, and optional companion skills.
scope: skills/
status: active
especially_when:
  - A skill is missing from the CLI list.
  - A reference works in a clone but fails after a single-skill installation.
tags: [agent-skills, npx, CLI, discovery, references]
---

# Skill packaging and discovery

Keep each skill usable by itself. Name optional companions in the instructions and document the combined installation in the README.

## Citations

| Source | Why it matters | Last checked (UTC) |
| --- | --- | --- |
| [Agent Skills specification](https://agentskills.io/specification) | Directory names, frontmatter, and bundled references. | 2026-12-18 07:43 |
| [Skills CLI discovery](https://github.com/vercel-labs/skills/blob/main/docs/creating-skills.md) | The CLI searches the repository's `skills/` directory. | 2026-12-18 07:43 |
| [Skills CLI commands](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) | Selecting skills, targeting Codex, and checking discovery with `--list`. | 2026-12-18 07:43 |
| [Cursor pstack](https://github.com/cursor/plugins/blob/main/pstack/skills/ketchup-video/SKILL.md) | A sibling link assumes the companion is present in the plugin. | 2026-12-18 07:47 |
| [Addy Osmani's shared references](https://github.com/addyosmani/agent-skills/blob/main/scripts/sync-shared-references.js) | A pattern for distributing mandatory references with multiple skills. | 2026-12-18 07:47 |
| [Matt Pocock's setup guidance](https://github.com/mattpocock/skills/blob/main/skills/engineering/implement-spec/SKILL.md) | A skill can direct users to a named companion for setup. | 2026-12-18 07:47 |
