---
type: reference
title: Repository memory layouts and topic splitting
description: Offers adaptable layouts for small apps, layered repositories, and monorepos; explains progressive indexes, topic grouping, split migrations, convention files, concept frontmatter, and relative links.
scope: repository agent documentation structure
especially_when:
  - Choose where repository guidance belongs or decide whether a topic needs its own file.
  - Split a crowded AGENTS.md into indexed topics without losing exceptions or links.
  - Create a concept document with searchable metadata and source citations.
tags: [repo-memory, AGENTS.md, docs/agent, monorepo, topic-splitting, progressive-disclosure, index.md, frontmatter, relative-links]
status: active
---

# Layout Patterns

These are examples, not fixed scaffolds. Choose the smallest layout that matches the repo.

## File Roles And Ownership

The root `AGENTS.md` holds repository-wide rules and routing; local `AGENTS.md` files narrow instructions to their subtrees. `index.md` maps a directory, and optional `log.md` records scoped memory or reference history. These are reserved structures. Other topic Markdown files are concept documents; their concept ID is the file path without `.md`, relative to the memory root. Skill entrypoints retain their own schema.

Keep generic maintenance procedures in skills. Keep repository constraints in repository guidance, folder-owned rules in the nearest local `AGENTS.md`, and personal or sensitive context in private overlays or private docs. Deep cross-cutting material belongs in concept files; human setup belongs in the README or existing setup docs.

When broader guidance contains a useful memory rule missing locally, propagate only the relevant subset into the repository's guidance, preserving its scope and publication boundary. Do not copy an entire global policy or private source. A strong existing layout needs no replacement just to match these examples.

## Tiny repo

Use only:

- root `AGENTS.md`

Good for:

- console apps
- small utilities
- simple libraries
- throwaway prototypes that still have a few durable conventions

## Small product repo

Usually:

- root `AGENTS.md`
- maybe one topic file if cross-cutting detail starts to crowd the root
- maybe `docs/agent/conventions.md` if conventions have meaningful exceptions or evidence notes

Good for:

- single web app
- single API
- worker service
- mobile app

## Multi-layer product repo

Usually:

- root `AGENTS.md`
- one or more topic files for conventions, architecture, or workflows
- local `AGENTS.md` files only where rules genuinely diverge
- optional `docs/agent/index.md` when there are several topic files or subdirectories

Good for:

- backend + frontend + infra in one repo
- API + worker + migrations
- app with significant deployment or environment knowledge

## Monorepo

Usually:

- concise root `AGENTS.md`
- local `AGENTS.md` files in major apps or packages
- topic files for shared org or platform conventions
- repo skills for repeated workflows
- optional directory `index.md` files under `docs/agent/` when shared memory is deep enough to browse by topic

Good for:

- multiple apps
- package workspaces
- large teams with divergent subdomains

## Heuristic

Start with the smallest useful memory shape.

Expand only when:

- root `AGENTS.md` is getting crowded
- rules differ across subtrees
- a repeated workflow is too large for a concise rule
- the `docs/agent/` tree has enough topic files that a directory map would save future agents from opening everything
- root `AGENTS.md` is over roughly 120-160 lines and includes details that are not needed on every run; this is a diagnostic example, not a threshold to wait for
- any root section is accumulating examples, exceptions, evidence, or workflow steps instead of short route-oriented rules

## Progressive Memory Tree

Use this pattern only when a repo's agent memory has enough depth to justify it:

```text
docs/agent/
|-- index.md
|-- log.md
|-- <concept>.md
|-- <subdirectory>/
|   |-- index.md
|   |-- <concept>.md
|   `-- <subdirectory>/
|       `-- ...
```

Rules:

- root `AGENTS.md` is still the first routing file
- `index.md` files list what to open next and include `Use for:` hints
- concept files hold the details
- frontmatter is default for concept files and can carry `type`, `title`, `description`, `scope`, `tags`, `status`, `sources`, and `related`
- `log.md` files are optional and only for memory/reference history that changes how future agents should interpret the files

## Large Tree Grouping

Use group folders only when they match the repo's real task shapes. Common examples:

- `core/`: repo shape, architecture boundaries, durable constraints, and invariants
- `workflows/`: setup, test, release, migration, operations, and debugging procedures
- `features/`: feature-specific memory that spans folders or teams
- `topics/`: cross-cutting subjects such as identity, API contracts, data flow, or frontend conventions
- `reference/`: read-only baselines, generated summaries, schema/API snapshots, or measured behavior
- `research.md` or `research/`: external sources and last-checked notes

Example root index groups:

```md
# Core Routing
* [Core Memory](core/index.md) - repo shape, boundaries, invariants, and durable constraints.

# Workflow Memory
* [Workflow Memory](workflows/index.md) - verification, setup, migration, release, and operations workflows.

# Feature And Topic Memory
* [Feature Memory](features/index.md) - feature-specific guidance that spans folders.
* [Topic Memory](topics/index.md) - cross-cutting subjects such as identity, API contracts, and data flow.

# References
* [Reference Baselines](reference/index.md) - read-only evidence that should ground future edits.
* [Repo Research](research.md) - reusable external sources and last-checked notes.

# History
* [Agent Memory Log](log.md) - memory-layout migrations and reference refreshes.
```

## Split Migration

When root memory is split:

- inventory existing root rules before moving anything
- move complete instruction clusters, including exceptions, caveats, evidence, and user preferences
- add frontmatter to every new concept file
- replace moved root detail with route-oriented links and `Use for:` hints
- update or create directory `index.md` only when it improves browsing
- check for instruction loss, duplicate rules, broken links, and stale navigation

Preserve publication boundaries while moving content: personal or sensitive preferences stay private. Split when concerns diverge or need their own evidence, regardless of line count. Add a scoped log entry only when the migration changes how future agents should interpret the files.

## Convention Files

Use `docs/agent/conventions.md` or a narrower convention topic when conventions need more than a few root bullets.

Good triggers:

- conventions differ by language, layer, folder, or subsystem
- there are known exceptions or special cases
- a convention is inferred from code and should preserve its evidence
- user/team/project preferences recur across tasks
- tooling config enforces behavior that future agents might otherwise miss

Good sections:

- `## Naming`
- `## File Layout`
- `## Tests`
- `## Formatting And Linting`
- `## Generated Code`
- `## Exceptions`
- `## Inferred Patterns To Recheck`

Each convention should state scope, evidence, exceptions, and whether it is explicit or inferred.

## Concept File Shape

Concept files should be regular Markdown first and structured enough to skim.

New concept files should include parseable YAML frontmatter with a non-empty `type`. Default frontmatter fields:

- `type`: `topic`, `conventions`, `research`, or `reference`
- `title`: short display title
- `description`: actual coverage with named systems or identifiers and relevant limits
- `scope`: repo-relative path, subsystem, or workflow
- `especially_when`: non-exhaustive examples of tasks, questions, changes, or failure symptoms the body helps with; discovery hints, not restrictions on reading
- `resource`: canonical URI, repo path, command, or asset identifier when the concept describes a concrete asset
- `status`: `active`, `read-only-baseline`, or `deprecated`
- `tags`: likely search terms, useful aliases, and exact identifiers supported by the body
- `sources`: source paths, commands, URLs, or docs
- `related`: linked memory files, docs, or code areas

Useful body labels:

- `Use for:` when this file should be opened
- `Especially useful when:` example task triggers that do not exclude other relevant reading
- `Related:` links to nearby memory, docs, or code
- `Sources:` source paths, commands, or URLs when the guidance depends on evidence

Conventional headings:

- `# Schema`: structured fields, contracts, config keys, data shapes, or API surfaces
- `# Examples`: concrete usage examples, commands, snippets, or expected patterns
- `# Citations`: external sources or repo docs that back claims in the body

Use `# Citations` for sourced claims in any concept document, not only research files.

Use standard Markdown links between concept files. Links express relationships; explain the relationship in the surrounding prose.

Link style:

- In `index.md` files, prefer links relative to the index file location.
- In concept files, use relative links for nearby files and bundle-relative links for cross-tree links when the repo renderer supports them.
- Keep one dominant link style per repo or memory tree.
- Consumers should tolerate broken links during partial generation or migration; maintenance should fix stale links when found.

## Top-Of-File Navigation

Because some agent runs may only inspect the beginning of a file, the root repo `AGENTS.md` should include a short navigation summary near the top.

That summary should briefly state:

- what kinds of instructions live in this file
- whether there are local `AGENTS.md` files in important subtrees
- whether topic files such as conventions, architecture, workflows, or research notes exist
- whether `docs/agent/index.md` exists as a deeper memory map
- where repo-specific external references are summarized

When topic files or local subtree `AGENTS.md` files exist, include a short `Use for:` line for each linked file. Add `Keywords:` only when alternate naming or likely search terms would materially help routing.
