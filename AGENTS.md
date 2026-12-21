# Maintaining the skill collection

This file covers packaging, privacy, and checks across the repository. There are no nested agent guides. Each `skills/<name>/SKILL.md` contains the instructions users install.

- [README](README.md) covers installation, usage examples, and local verification.
- [Research notes](docs/agent/research.md) cover the skill format, CLI discovery, companion skills, and design workflows.
- [Engineering notes](docs/agent/engineering.md) cover implementation and review principles, framework examples and comparative tests.
- [Validator](scripts/validate.py) checks metadata and local links and flags common privacy risks.

## Codex Repo Memory Metadata
- `specVersion: 1`
- `initializerSkill: agents-md-init@2`
- `maintenanceSkill: repo-memory@4`
- `capabilities: adaptive-layout, eager-memory-updates, scoped-agents, convention-tracking, topic-files-optional, proactive-splitting, progressive-indexes, relationship-links, link-style-guidance, frontmatter-default, change-log-optional, large-tree-grouping, repo-skills-optional, research-memory-optional, reference-layers-optional, permissive-validation, validation-checklist`

## Publishing skills

- Keep one installable folder per skill under `skills/`. Match the frontmatter name to the folder. Put required references inside that folder and use relative Markdown links.
- `agents-md-init` handles setup. `repo-memory` is an optional companion for maintenance. Refer to companion skills by name so a single installation still works.
- `smart-code` implements changes. `smart-code-review` assesses them without edits by default. Keep both standalone. Prefer language-neutral priorities and short, tested stack examples. Use domain names, preserve existing consumers and distinguish approved cleanup from changes that need a wider decision.
- Compare coding revisions on new code, maintenance and a follow-up change. Check behaviour, total work per operation, test sensitivity and readability separately. Use independent checks even when a trial omits author tests. For reviews include clean controls. Keep generated runs outside the skill bundles.
- In `smart-design`, use P0, P1, and P2 in order of decreasing priority. Keep one concept per row and preserve the platform column. Lead with practical advice. Where a familiar term clarifies that advice, include it in the same row. Leave room for other solutions.
- Keep motion principles and checks in [Motion and interaction](skills/smart-design/references/motion-and-interaction.md). Use [Interaction patterns](skills/smart-design/references/interaction-patterns.md) for reusable examples that fit existing tasks. Leave product-specific effects out of the shared guide.
- Keep visual guidance specific to the task and audience. When comparing layouts, check which facts remain visible and how many actions users need to retrieve them. Keep examples in the composition guide and avoid fixed density targets.
- When evaluating design skills, judge visual appeal separately from task completion on desktop and mobile. Compare each revision with its own original at the same viewport and state. Report individual builds alongside averages. Try different product types before generalising from a result.
- For motion comparisons, start each pair from the same layout. Preserve useful motion and automatic playback in the default experience. Check that copy settles, Pause persists and Resume works. Test explicit motion preferences separately. Align recordings to input. Use timed frames for visual changes and playback for smoothness.
- Use public, generic examples. Check every file for private project names, personal details, local paths, and credentials before publishing. Keep private guidance outside the tracked files.
- Run the checks in the README and review the staged diff. Use `--list` to verify discovery without installing.
- Keep setup and usage in the README. Maintain durable repository conventions here and update research notes when sources change. Use `repo-memory` when available.
