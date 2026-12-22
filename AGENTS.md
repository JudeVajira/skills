# Maintaining the skill collection

This file covers packaging, privacy, and checks across the repository. There are no nested agent guides. Each `skills/<name>/SKILL.md` contains the instructions users install.

- [README](README.md) covers installation, usage examples, and local verification.
- [Research notes](docs/agent/research.md) cover the skill format, CLI discovery, companion skills, and design workflows.
- [Validator](scripts/validate.py) checks metadata and local links and flags common privacy risks.

## Codex Repo Memory Metadata
- `specVersion: 1`
- `initializerSkill: agents-md-init@2`
- `maintenanceSkill: repo-memory@4`
- `capabilities: adaptive-layout, eager-memory-updates, scoped-agents, convention-tracking, topic-files-optional, proactive-splitting, progressive-indexes, relationship-links, link-style-guidance, frontmatter-default, change-log-optional, large-tree-grouping, repo-skills-optional, research-memory-optional, reference-layers-optional, permissive-validation, validation-checklist`

## Publishing skills

- Keep one installable folder per skill under `skills/`. Match the frontmatter name to the folder. Put required references inside that folder and use relative Markdown links.
- `agents-md-init` handles setup. `repo-memory` is an optional companion for maintenance. Refer to companion skills by name so a single installation still works.
- Follow the [smart-design priority guide](skills/smart-design/SKILL.md#how-to-prioritise) across the skill and its references. Keep P0 for essential checks, P1 for everyday design quality, P2 for specific difficulties and P3 for optional additions. Use one row per concept with practical guidance and a platform. Include familiar terms where they help. Leave room for other solutions.
- Keep motion principles and checks in [Motion and interaction](skills/smart-design/references/motion-and-interaction.md). Use [Interaction patterns](skills/smart-design/references/interaction-patterns.md) for reusable examples that fit existing tasks. Leave product-specific effects out of the shared guide.
- Keep motion discovery self-contained. Evaluate user input, recurring background activity and first-use moments separately. Tune feedback by testing repeated input and idle reading. Avoid frequency cutoffs.
- Keep visual guidance specific to the task and audience. When comparing layouts, check which facts remain visible and how many actions users need to retrieve them. Keep examples in the composition guide and avoid fixed density targets.
- When evaluating design skills, judge first impressions and enjoyment on repeat use separately from task completion. Compare each revision with its original at the same viewport and state on desktop and mobile. Report individual builds alongside averages. Try different product types before generalising from a result.
- In `smart-design`, treat delight as a design goal. Keep specific flourishes optional. Check pointer effects with a precise pointer and verify that the task remains clear with touch and keyboard.
- For motion comparisons, start each pair from the same layout. Preserve useful motion and autoplay by default. Check that brief transitions settle without extra controls. For ongoing playback, check that Pause persists and Resume works. Test explicit motion preferences separately. Align recordings to input. Use timed frames for visual changes and playback for smoothness.
- Use public, generic examples. Check every file for private project names, personal details, local paths, and credentials before publishing. Keep private guidance outside the tracked files.
- Run the checks in the README and review the staged diff. Use `--list` to verify discovery without installing.
- Keep setup and usage in the README. Maintain durable repository conventions here and update research notes when sources change. Use `repo-memory` when available.
