---
type: reference
title: AGENTS.md repo-memory marker and migration rules
description: Defines the Codex Repo Memory Metadata block, specVersion, skill-version markers, capability meanings, and migration rules for root AGENTS.md; includes the top-of-file navigation recommendation.
scope: root AGENTS.md repo-memory metadata
especially_when:
  - Add or repair the root repo-memory marker without rewriting unrelated guidance.
  - Interpret specVersion, initializerSkill, maintenanceSkill, or capability flags.
  - Decide whether a memory-layout change requires a metadata migration or version change.
tags: [AGENTS.md, repo-memory, specVersion, initializerSkill, maintenanceSkill, capabilities, metadata-migration, navigation]
status: active
---

# Repo Memory Spec

## Purpose

This spec defines a lightweight marker block for repository-level `AGENTS.md` files that use the Codex repo-memory model.

The marker helps future runs answer:

- is this repo already using structured repo memory
- which skill versions shaped it
- which memory capabilities should be maintained

## Standard Metadata Block

Place this near the top of the root repo `AGENTS.md`:

```md
## Codex Repo Memory Metadata
- `specVersion: 1`
- `initializerSkill: agents-md-init@2`
- `maintenanceSkill: repo-memory@4`
- `capabilities: adaptive-layout, eager-memory-updates, scoped-agents, convention-tracking, topic-files-optional, proactive-splitting, progressive-indexes, relationship-links, link-style-guidance, frontmatter-default, change-log-optional, large-tree-grouping, repo-skills-optional, research-memory-optional, reference-layers-optional, permissive-validation, validation-checklist`
```

## Field Meanings

- `specVersion`: version of this repo-memory metadata structure
- `initializerSkill`: skill version used to initialize or migrate the repo memory shape
- `maintenanceSkill`: skill version expected to maintain repo memory
- `capabilities`: high-level behaviors the repo memory structure supports

## Top Summary Recommendation

Near the top of the root repo `AGENTS.md`, include a short summary that points to deeper memory locations when they exist.

Example:

```md
## Quick Map
- Repo-wide conventions and maintenance rules are in this file.
- Folder-specific rules may exist in local `AGENTS.md` files closer to the code.
- Human onboarding and local setup belong in `README.md`.
- Repo-specific external references and short research notes live in `docs/agent/research.md` when present.
```

## Capabilities

- `adaptive-layout`: the repo memory shape should fit the repo rather than following a rigid scaffold
- `eager-memory-updates`: durable project guidance should usually be recorded automatically
- `scoped-agents`: local `AGENTS.md` files may be used where narrower scope is better
- `convention-tracking`: project conventions, preferences, exceptions, special cases, and inferred-vs-explicit evidence should be documented and updated progressively
- `topic-files-optional`: topic files may be created when justified but are not required
- `proactive-splitting`: dense root memory should be split into routed topic files before it becomes hard to scan, with migration checks to prevent instruction loss
- `progressive-indexes`: directory-level `index.md` files may be used as maps when topic trees grow deep enough to browse one level at a time
- `relationship-links`: normal Markdown links should connect related memory files, source docs, setup docs, research notes, and code areas when relationships affect routing
- `link-style-guidance`: memory should choose and maintain relative or bundle-relative Markdown links according to repo renderer/tooling behavior
- `frontmatter-default`: new concept documents should use parseable YAML frontmatter with non-empty `type`, while `AGENTS.md`, `index.md`, and `log.md` keep their reserved structures
- `change-log-optional`: scoped `log.md` files may record memory-layout migrations or reference refreshes when that history changes interpretation
- `large-tree-grouping`: larger memory trees may use task-shaped groups such as core, workflows, features, topics, reference, and research when justified
- `repo-skills-optional`: repo skills may be used for larger repeated workflows but are not required
- `research-memory-optional`: repo-specific external references may be summarized in a compact research log when justified
- `reference-layers-optional`: read-only baseline files may be used to ground future edits when observed facts should not become active instructions
- `permissive-validation`: consumers should tolerate missing optional fields, unknown types, unknown fields, broken cross-links, and missing indexes
- `validation-checklist`: substantive memory changes should be checked for scope, navigation, links, duplication, stale references, and README/setup drift

## Migration Rules

- if the root repo `AGENTS.md` has no metadata block, add one
- if the metadata block exists but uses an older spec, migrate it in place
- do not rewrite a good existing `AGENTS.md` just to modernize the marker
- do not add this block to the global user-level `AGENTS.md`
- if a repo has no `AGENTS.md`, create one using the initializer skill and include this block

## Future Versioning

Increase `specVersion` only when the metadata structure or expected maintenance model changes materially.

## Adopting Repo Memory v4

The skill release is recorded as `metadata.version: "4"` in `SKILL.md` and `maintenanceSkill: repo-memory@4` in a repository marker. The marker format remains `specVersion: 1`; searchable descriptions and optional discovery fields do not require a new marker schema. Preserve the recorded initializer version unless initialization or reinitialization actually occurred.

v4 adds explicit shared/private classification, proactive non-sensitive drafts, and clarification for consequential ambiguity. It strengthens searchable frontmatter with non-exhaustive `especially_when` examples and exploratory reading beyond exact matches. The entrypoint routes to detailed references instead of repeating the whole procedure in root repository guides.

When adopting it:

1. Read the current skill and repository guidance, including overlays. Compare local changes before replacing a bundled copy; preserve real project constraints and useful customizations.
2. Move reusable maintenance procedure into the skill or its references. Keep a short invocation reminder and discovery/privacy essentials in root `AGENTS.md`. Keep repository-specific destinations and rules in scoped project docs, and sensitive context private.
3. Improve materially edited concept metadata and links. Tolerate older documents until they need maintenance; do not force a repository-wide migration or discard unknown fields. If changing a restrictive `read_when` label to `especially_when`, preserve the examples and check any consumers before renaming it.
4. Update the affected repository marker after adopting the workflow. Do not change human-managed global instructions or unrelated repositories just to align version strings.
5. Check references and compare the previous guidance with the new entrypoint plus supporting files. A shorter entrypoint must not lose examples, exceptions, evidence limits, or validation requirements.

Keep bundled copies self-contained. They must work on another developer's machine without a personal skill installation or absolute machine paths. Store project adaptations in repository guidance when possible so the portable skill stays reusable. If copies intentionally diverge, document the difference and reconcile it during the next update rather than blindly overwriting either side.
