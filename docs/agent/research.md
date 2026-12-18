---
type: research
title: Skill packaging, discovery, and design workflows
description: Sources for SKILL.md metadata, CLI installation, optional companion skills, and smart-design comparisons.
scope: skills/
status: active
especially_when:
  - A skill is missing from the CLI list.
  - A reference works in a clone but fails after a single-skill installation.
  - Reviewing how design skills choose a layout for a specific product.
tags: [agent-skills, npx, CLI, discovery, references, smart-design, art-direction]
---

# Skill packaging, discovery, and design workflows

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
| [Taste Skill 2.6](https://github.com/Leonxlnx/taste-skill/blob/bada7b70eb0c0f0d59ebfeac5c3022d54646b0eb/skills/taste-skill/SKILL.md) | Separates dashboard tasks from public sites, selects a visual direction from the brief, and checks the result in a browser. | 2026-12-18 10:03 |
| [Taste workspaces](https://github.com/Leonxlnx/taste-skill/blob/bada7b70eb0c0f0d59ebfeac5c3022d54646b0eb/skills/taste-skill/subskills/workspace/SKILL.md) and [operations](https://github.com/Leonxlnx/taste-skill/blob/bada7b70eb0c0f0d59ebfeac5c3022d54646b0eb/skills/taste-skill/subskills/operations/SKILL.md) | Editor and workflow guidance covers draft visibility, rejected saves, and returning keyboard focus. | 2026-12-18 10:03 |
