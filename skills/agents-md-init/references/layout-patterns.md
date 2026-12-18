# Initialization Patterns

Use these as heuristics, not templates.

Across all patterns:

- keep the root `AGENTS.md` concise and navigation-first
- if deeper memory files exist, link them near the top of the root file
- use `Use for:` as the primary routing hint
- add `Keywords:` only when alternate naming or searchability would materially help
- use optional directory `index.md` files only when a deeper memory tree benefits from progressive browsing
- use optional `log.md` files only for memory/reference history that changes how future agents should interpret the files
- use frontmatter by default for concept documents such as topic, research, and reference files
- keep `index.md` and `log.md` as reserved files with their own structures

## Console app or simple utility

Usually enough:

- root `AGENTS.md`

Likely contents:

- build and run commands
- runtime assumptions
- packaging or release notes
- language-specific conventions

## Library or SDK

Usually enough:

- root `AGENTS.md`
- maybe a workflow note if release/testing is nontrivial

Likely contents:

- public API stability expectations
- versioning and test requirements
- compatibility constraints

## Single app repo

Usually enough:

- root `AGENTS.md`
- maybe one topic file if deploy/config/testing guidance is substantial
- maybe `docs/agent/conventions.md` if conventions have meaningful exceptions or evidence notes

Likely contents:

- main architecture touchpoints
- config and environment expectations
- test and deploy workflow
- one short navigation entry if a deeper topic file exists

## Layered app with infra

Often useful:

- root `AGENTS.md`
- one or more topic files
- local `AGENTS.md` only where rules truly diverge
- optional `docs/agent/index.md` if topic files split into several folders

Likely contents:

- cross-layer change expectations
- infra/config touchpoints
- deployment gotchas
- navigation links near the top of root memory pointing to topic files or local subtree memory

## Monorepo

Usually:

- minimal root `AGENTS.md`
- local `AGENTS.md` files near major apps or packages
- topic files only for shared conventions
- optional directory `index.md` maps under `docs/agent/` for shared memory that has several topic folders

Likely contents:

- how scope resolution works
- where local memory should live
- shared conventions that actually apply across the repo
- route-oriented entries telling agents which subtree memory files to open for which task shapes

## Deep agent-memory tree

Use only when simpler layouts are getting hard to browse:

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

- root `AGENTS.md` remains the first file to read
- `index.md` files are maps with `Use for:` hints
- concept files hold the detailed guidance
- frontmatter is required for new concept files and can carry `type`, `title`, `description`, `scope`, `resource`, `tags`, `status`, `sources`, and `related`
- `log.md` files are optional and scoped to memory/reference history

Common group folders for larger trees:

- `core/`: repo shape, architecture boundaries, durable constraints, and invariants
- `workflows/`: setup, test, release, migration, operations, and debugging procedures
- `features/`: feature-specific memory that spans folders or teams
- `topics/`: cross-cutting subjects such as identity, API contracts, data flow, or frontend conventions
- `reference/`: read-only baselines, generated summaries, schema/API snapshots, or measured behavior
- `research.md` or `research/`: external sources and last-checked notes

Use these as examples, not required folders. In `index.md` files, prefer links relative to the index file location.

## Split migration

When initialization or migration splits root memory:

- inventory existing root rules before moving anything
- move complete instruction clusters, including exceptions, caveats, evidence, and user preferences
- add frontmatter to every new concept file
- replace moved root detail with route-oriented links and `Use for:` hints
- update or create directory `index.md` only when it improves browsing
- check for instruction loss, duplicate rules, broken links, and stale navigation

## Convention files

Create `docs/agent/conventions.md` only when root bullets are not enough.

Good triggers:

- conventions differ by language, layer, folder, or subsystem
- known exceptions or special cases need to stay next to the rule
- a convention is inferred from code and should preserve its evidence
- durable user/team/project preferences recur across tasks
- tooling config enforces behavior that future agents might miss

Each convention should state scope, evidence, exceptions, and whether it is explicit or inferred.
