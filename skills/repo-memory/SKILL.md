---
name: repo-memory
description: Maintain repository guidance when implementation, debugging, or review reveals reusable lessons, changed constraints, or stale docs. Use for shared/private placement, topic splitting, index links, searchable frontmatter, and discovery checks across AGENTS.md and related memory files.
license: Apache-2.0
metadata:
  version: "4"
---

# Repo Memory

Maintain accurate, scoped repository guidance during substantive work. Capture reusable findings and correct stale instructions without waiting for a separate documentation request. Exclude incidental inspection, one-off instructions, task transcripts, and temporary plans from durable memory.

## Working Rules

- Read applicable `AGENTS.md` files and same-scope `AGENTS.user.md` overlays before choosing a destination. Follow the repository's explicit constraints and publication boundaries; this skill does not override them.
- Draft sensible, non-sensitive documentation changes alongside the work for review. Label observations and proposed conventions accurately; ordinary uncertainty is not a reason to omit a useful draft.
- Keep personal preferences and sensitive context in an ignored overlay or private documentation outside the shared repository. Removing attribution does not make private material publishable. Never store credentials or secret values in agent memory.
- Ask when audience, sensitivity, conflicting guidance, or a consequential policy choice is materially unclear. Keep potentially sensitive content private while clarifying and continue independent work. Do not invent approval gates or treat a documentation draft as authorization to commit, push, or publish.
- Rewrite superseded rules instead of appending competing instructions. Preserve exceptions, evidence limits, and narrower scopes. Do not turn a personal preference, one observation, or example technology into a universal convention.
- Keep reusable maintenance procedures in this skill and its references. Root guides need a brief maintenance reminder and discoverable links; project rules and actual constraints belong in repository guidance.

## References

These hints suggest starting points, not an exhaustive reading list. Scan neighboring headers and follow relevant links when they may reveal useful constraints, dependencies, or exceptions, even without an exact keyword match.

- [Capture guidance](references/capture-guidance.md). Use for: private versus shared placement, evidence, conflicting conventions, README drift, and research notes.
- [Layout patterns](references/layout-patterns.md). Use for: choosing scope, splitting dense topics, directory indexes, and root navigation.
- [Frontmatter and discovery](references/frontmatter-and-discovery.md). Use for: meaningful descriptions, `especially_when` examples, search terms, links, indexes, and scoped logs.
- [Metadata and migration](references/repo-memory-spec.md). Use for: the root marker, v4 adoption, capability fields, and updating bundled copies.
- [Validation checklist](references/validation-checklist.md). Use for: checking substantive memory changes, including privacy, instruction preservation, and discovery.

## Maintenance Workflow

### Inspect And Classify

Read the existing topic and enough current source to establish scope and evidence. Distinguish explicit constraints, observed patterns, proposed changes, and runtime findings. Keep known exceptions beside the rules they qualify. Recheck stale sources rather than treating a previous note or last-checked date as proof of current behavior.

Choose the narrowest appropriate destination:

- Root `AGENTS.md`: defaults needed across tasks and links to deeper guidance.
- Local `AGENTS.md`: folder-owned rules that differ from broader guidance.
- Concept file: a coherent cross-cutting topic, convention, workflow, or source-backed reference.
- `AGENTS.user.md` or private docs: personal, machine-specific, or sensitive context.
- README or setup docs: human onboarding and local usage information.
- Skill: a reusable procedure that would otherwise expand always-loaded instructions.

Use the repository's existing layout. `docs/agent/` is a useful example, not a required destination. Do not create a scaffold for an incidental task. If initialization is warranted, use an available `agents-md-init` skill or follow the layout reference.

### Update And Split

Improve the existing rule or topic first. Split before adding more detail when a section mixes concerns, accumulates subsystem examples or exceptions, or needs distinct evidence and workflow instructions. Do not wait for a line-count threshold.

Move complete instruction clusters. Update the old location, destination, parent indexes, and known backlinks; remove duplicate or superseded content. Group files by how future readers find them, adding `index.md` only where it improves browsing. Keep root navigation near the top and short enough to scan.

Use a scoped `log.md` only when a layout migration or reference refresh needs explanation. Normal implementation history belongs in Git.

### Make Guidance Discoverable

For new or materially edited concept files, apply the frontmatter reference. Descriptions should name actual coverage and useful identifiers; `especially_when` and tags give non-exhaustive examples and search vocabulary. They must never restrict reading to exact matches.

Refresh metadata and routing hints when content changes or moves. Keep links relative, explain useful relationships, and preserve evidence and privacy boundaries in headers as well as bodies. Root/local `AGENTS.md`, `index.md`, and `log.md` keep their reserved structures; skill entrypoints use the skill schema.

### Verify And Report

Use the validation checklist before completing substantive memory work. Check current content as well as syntax: can a plausible task lead an agent to useful documents and related context? Compare moved guidance with its source for lost rules, caveats, or evidence. Check README updates when setup or usage changed.

Keep checks proportionate to the edit. Documentation validation does not require launching the application, and valid YAML does not prove successful discovery in a coding client. Report what changed and what was actually checked, including meaningful limits.

Root repositories using this memory model record `maintenanceSkill: repo-memory@4`; the marker format remains `specVersion: 1`. Follow the metadata reference when migrating. Never edit a human-managed global `AGENTS.md` or migrate unrelated repositories as incidental maintenance.
