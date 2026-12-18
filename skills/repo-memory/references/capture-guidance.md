---
type: reference
title: Capturing guidance, privacy, and evidence
description: Explains proactive documentation drafts, shared versus private placement, convention evidence and exceptions, README updates, frontend guidance scope, and reusable research citations.
scope: repository memory content and publication decisions
especially_when:
  - Decide whether a reusable lesson belongs in shared docs, a private overlay, or nowhere durable.
  - Resolve uncertain or conflicting conventions without turning proposals into policy.
  - Capture setup changes, scoped frontend rules, or reusable external research.
tags: [repo-memory, privacy, AGENTS.user.md, conventions, evidence, proposals, README, research, citations]
status: active
---

# Capturing guidance, privacy, and evidence

## Default Behavior

Read the applicable `AGENTS.md` and optional local overlay before choosing where to record guidance. Follow their scope and publication rules throughout this workflow.

During substantive work, draft sensible, non-sensitive repository guidance for review. Label proposals and uncertain observations accurately. Routine improvements do not need a separate documentation request; reviewers can keep them, request revisions, or reject them.

Keep personal preferences and sensitive context in an ignored `AGENTS.user.md` or private documentation outside the repository. A durable preference is not automatically a shared convention, and removing attribution does not make private material suitable for publication. Never store credentials or secret values in agent memory.

Use repo memory as ordinary files:

- root `AGENTS.md` for repo-wide instructions and routing
- local `AGENTS.md` files for narrower subtree rules
- optional `docs/agent/*.md` concept files for deeper cross-cutting knowledge
- YAML frontmatter by default for concept files
- Markdown links for relationships between memory, docs, code, and research
- optional `index.md` files for directory maps
- optional `log.md` files for scoped memory or reference history

Ask the user only when:

- sensitivity or intended audience is materially unclear
- a consequential policy choice needs a decision
- it is genuinely unclear whether the guidance is one-off or durable
- a new instruction conflicts with existing project guidance and the right resolution is not clear from context
- the instruction could reasonably be interpreted as an exception rather than a new default

Continue independent, non-sensitive documentation work while clarifying. Keep potentially sensitive content private until its audience is clear; ordinary uncertainty can be recorded as a labeled observation or proposal rather than omitted.

Do not add approval or permissions notes by default. Record them only if they are actual repo workflow requirements.

## Durable Guidance

Usually durable:

- naming conventions
- language- or layer-specific style rules
- team or project conventions, and personal preferences kept in the appropriate private location, that future work in this repo should honor
- exceptions and special cases to otherwise broad conventions
- folder ownership and architecture boundaries
- config, environment, deployment, and testing expectations
- human onboarding and setup requirements that affect getting the project running locally
- API, DTO, serialization, validation, and contract conventions
- UX, frontend, and verification conventions that the repo repeatedly expects
- recurring debugging or operational gotchas
- useful external resources that are likely to matter again for this repository

Usually not durable:

- one ticket's special case
- temporary workaround notes without clear future value
- meeting history or why a specific chat happened
- notes that only matter to the current branch or task

## Convention Tracking

Conventions deserve active discovery. During substantive work, inspect enough evidence to understand the local rules before documenting or changing them.

Good evidence sources:

- existing `AGENTS.md` and `AGENTS.user.md` files
- `README.md`, contributing docs, setup docs, architecture docs, and ADRs
- lint, formatter, editor, compiler, test, package, and CI configuration
- neighboring code in the same folder, layer, language, or feature area
- tests and test naming patterns
- generated code boundaries and checked-in templates
- explicit user instructions and recurring review corrections
- scripts, build targets, release workflows, deployment files, and local tooling

When documenting a convention:

- state the scope precisely: repo-wide, folder, language, layer, feature, workflow, or environment
- distinguish explicit rules from inferred patterns
- cite evidence with repo-relative links, command names, config files, or short source notes
- include known exceptions directly next to the convention they qualify
- prefer replacing or tightening an older convention over appending a competing rule
- record preferences only when durable for this repo, separating shared conventions from personal or sensitive context according to the applicable repository instructions

Use confidence language for inferred conventions:

- `Explicit`: documented in repo memory, docs, config, or direct user instruction
- `Strongly inferred`: repeated in nearby code and supported by tooling/tests
- `Tentative`: observed in limited examples; document only when future mistakes are likely without the note

Avoid overgeneralizing. A convention under one folder should not become repo-wide unless the wider repo supports it.

## Writing Rules Well

- prefer precise, scoped rules over broad slogans
- preserve context when conventions vary by language, layer, or folder
- write rules so they are actionable and easy to verify
- update old rules in place when a new rule supersedes them
- remove stale duplicates and contradictions when encountered
- use repository-relative paths by default in repo memory and repo docs; only use absolute filesystem paths when they are genuinely necessary
- keep root navigation entries route-oriented instead of copying the target file contents

Good:

- `C#: locals and parameters use camelCase; types, methods, and properties use PascalCase.`
- `API request and response types use camelCase JSON fields.`
- `docs/agent/api-contracts.md`
  `Use for: endpoint changes, DTOs, validation, OpenAPI, Problem Details.`

Bad:

- `Use camelCase.`
- `Follow best practices.`
- `docs/agent/more-notes.md - extra stuff.`

## Frontend Guidance

If the repo has meaningful frontend work, store only the repo-specific frontend conventions locally. Do not paste large generic frontend taste guides into the repo memory.

Prefer short durable notes such as:

- required design system constraints
- brand or product-specific UI rules
- required visual verification steps
- framework-specific frontend patterns already used by the repo

Use relevant frontend skills for broader implementation guidance when available.

## README Maintenance

Keep `README.md` up to date when project changes affect human onboarding or local setup.

`README.md` should primarily help a human go from clone to a running local project. Prefer updating it when changes affect:

- prerequisites and dependencies
- installation steps
- environment variables or secrets needed for local setup
- local services or infrastructure requirements
- build, run, seed, migrate, or test commands needed to get started
- notable platform-specific setup issues

Do not turn `README.md` into agent memory. Keep agent-specific conventions in `AGENTS.md` and keep human onboarding, setup, and general human-facing project usage information in `README.md`.

## Research Memory

Maintain a lightweight repo-specific research log when external sources are likely to matter again for this repository.

This is especially useful when:

- the user explicitly says `learn from this` and provides a URL
- the repo depends on framework, vendor, or product docs that are repeatedly consulted
- a specific article, spec, or guide explains a project-specific integration or constraint

Preferred location:

- `docs/agent/research.md`

Each entry should include:

- URL
- short title
- very short synopsis of why it matters to this repo
- date and time the source was last checked
- optional note if the source was later re-checked and updated

What not to store:

- large copied excerpts
- generic links with no repo relevance
- search-engine result pages
- speculative notes with no source

When a source is revisited, update the existing entry instead of duplicating it.

If a research log exists, the root `AGENTS.md` should mention near the top that repo-specific sources are summarized there so future runs know to inspect it.

When learning from an external spec or guide, separate structural guidance from illustrative examples. Do not turn example vendor names, products, domains, or sample assets into repo-memory restrictions unless the source explicitly states they are requirements.

Recommended entry shape:

```md
# Repo Research

## Useful Sources
- Title: <short source title>
  URL: <source URL>
  Why it matters: <very short repo-specific synopsis>
  Last checked: <YYYY-MM-DD HH:mm UTC offset>
  Notes: <optional short update or caveat>
```

Use concise entries. The purpose is fast recall and later re-checking, not copying source material into repo memory.
