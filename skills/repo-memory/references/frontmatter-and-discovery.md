---
type: reference
title: Concept metadata, discovery, and links
description: Explains searchable YAML descriptions, especially_when hints, tags and evidence fields, exploratory reading beyond exact matches, relative links, index maps, and scoped documentation logs.
scope: repository memory concept files and navigation
especially_when:
  - Write or refresh frontmatter so agents can find useful documents without knowing their paths.
  - Improve discovery for related tasks or repair links after splitting a topic.
  - Choose the structure of an index or a documentation migration log.
tags: [frontmatter, discovery, especially_when, tags, aliases, relative-links, index.md, log.md]
status: active
---

# Concept metadata, discovery, and links

## Concept Documents

A concept document has two parts:

1. YAML frontmatter at the top of the file.
2. A Markdown body.

Use structural Markdown in the body: headings, lists, tables, and fenced code blocks. Avoid long freeform prose when a table, list, or example would be easier for humans and agents to scan.

There are no required body sections. Use these headings when they fit the content:

- `# Schema`: structured fields, contracts, config keys, data shapes, or API surfaces.
- `# Examples`: concrete usage examples, commands, snippets, or expected patterns.
- `# Citations`: external sources or repo docs that back claims in the body.

Use `# Citations` for sourced claims in any concept document, not only research files. Citation links may point to external URLs, repo docs, source files, or reference concepts.

## Frontmatter

Use parseable YAML frontmatter with a non-empty `type` in new concept documents. This metadata helps agents route and validate topic, reference, research and convention files, then search or reorganize them later.

Reserved `index.md` and `log.md` files follow their own structures and do not need frontmatter by default.

Do not add frontmatter to root or local `AGENTS.md` files by default; those files already have instruction-resolution semantics.

When maintaining older memory, tolerate concept files that do not yet have frontmatter, but add it when the file is materially edited unless a concrete repo convention says otherwise.

Recommended fields:

```md
---
type: topic | conventions | research | reference
title: <short display title>
description: <specific coverage, named systems or identifiers, and relevant limits>
scope: <repo-relative path, subsystem, or workflow>
especially_when:
  - <example task, change, question, or failure this document is especially useful for>
resource: <optional canonical URI, repo path, command, or asset identifier>
status: active | read-only-baseline | deprecated
tags: [<likely search term>, <useful alias or exact identifier>]
last_checked: <YYYY-MM-DD>
sources:
  - <repo path, command, URL, or doc path>
related:
  - <repo-relative path>
---
```

Rules:

- keep `type` values small and descriptive
- treat unknown `type` values and unknown fields as acceptable; preserve them when updating files
- keep frontmatter parseable YAML
- Include source paths and `last_checked` for code-derived facts. Record the date the cited source was actually checked; it does not establish current runtime or deployed behavior. Purely prescriptive guidance need not invent a source-check date.
- do not duplicate large body content in frontmatter
- use `resource` when a concept describes a concrete asset such as an API endpoint, schema, command, config file, generated baseline, package, service, or workflow artifact
- use `status: read-only-baseline` for reference files that ground future edits but are not active instructions

### Discovery From Frontmatter

Write metadata so an agent scanning file headers can decide which document to open without knowing its filename or reading its body. For new or materially edited concept documents, use non-empty `type`, `title`, `description`, `scope`, and `status`, plus useful `especially_when` examples and `tags`. Preserve concrete repository schema exceptions and unknown metadata fields.

These are non-exhaustive discovery hints, not conditions for reading. Start with likely matches, scan neighboring topics, and follow related links. Skim a document when it may supply useful context even if the task or exact terms are absent from its metadata. Shared dependencies, boundaries, and failure modes can make an adjacent topic relevant.

- Describe what the body actually explains. Name the relevant subsystem, workflow, and distinctive mechanisms or identifiers; avoid summaries such as "backend guidance" or "useful configuration notes."
- Write `especially_when` entries as examples of concrete tasks, questions, or failure symptoms the document helps with. They highlight likely uses without limiting other useful reading. Do not imply that a source map is a complete troubleshooting guide.
- Use `tags` for plausible query vocabulary, including common aliases, acronyms, config keys, or paths when they help distinguish the topic. Retain recognizable spellings such as `OpenAPI`, `SQL`, or `CLAUDE.md`. Do not pad every file with generic tags or unrelated technology names.
- Keep `scope` precise and preserve limitations such as untested runtime behavior or historical baselines. Apply the same privacy boundary to metadata as to the body.
- Refresh metadata when content changes. After a split, remove coverage moved out of the old file and describe it in the destination; update the index's `Use for:` hints too.
- Before finishing, try realistic task queries against frontmatter alone, including alternate wording and tasks that span adjacent topics. Check that useful documents remain discoverable, then follow index and body links to find supporting context beyond exact matches. Keep descriptions accurate without treating unmatched metadata as evidence that a document is irrelevant; valid YAML alone does not establish discoverability.

For example, prefer "Explains `.env` loading, Joi validation, and Kubernetes environment mappings" over "Runtime configuration guidance" when those are the file's actual contents. Add task triggers such as "Add an environment variable" and search terms such as `Joi`, `sample.env`, and `Kubernetes` only when supported by the body.

Keep metadata compact; it is a selection aid, not a second copy of the document. Reserved `AGENTS.md`, `index.md`, and `log.md` files keep their existing structures; make their opening navigation and `Use for:` hints equally specific. Skill entrypoints keep their skill schema and express discovery triggers in `description`.

## Cross-Linking

Concept documents may link to other concept documents with standard Markdown links. A link asserts that the two concepts are related; the surrounding prose should explain the relationship.

Supported forms:

- bundle-relative links beginning with `/`, interpreted from the memory root when the repo tooling supports them
- normal relative Markdown links such as `./other.md` or `../architecture/boundaries.md`

Use this rule of thumb:

- In `index.md` files, prefer links relative to the index file location: `core/index.md`, `workflows/local-dev.md`, `../topics/api-contracts.md`.
- In concept files, use relative links for nearby files and bundle-relative links for cross-tree links when the repo renderer supports them.
- Keep one dominant style per repo or memory tree; do not mix styles without a reason.
- When moving files, update links in the moved file, the old parent index, the new parent index, and any known backlinks.

Examples:

```md
See [neighboring guidance](./other.md).
See [workflow memory](../workflows/index.md).
See [API contracts](/docs/agent/topics/api-contracts.md).
```

Consumers should tolerate broken links while memory is being split, moved, or partially generated. Maintenance should fix stale links when they are found.

## Index Files

An `index.md` file may appear in any memory directory when that directory benefits from progressive disclosure. Use it to show what is available before an agent opens individual concept documents.

Index files:

- contain no frontmatter by default
- group entries under one or more Markdown headings
- link to child concept documents and subdirectories
- include a short description for each entry, preferably derived from the linked concept's frontmatter
- stay as maps, not copies of the target files

Example:

```md
# Architecture
* [Boundaries](architecture/boundaries.md) - cross-layer ownership and dependency rules.
* [Data flow](architecture/data-flow.md) - source-to-consumer flow and invariants.

# Workflows
* [Local dev](workflows/local-dev.md) - setup, run, and troubleshooting commands.
```

A larger root index can group directories:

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

## Log Files

A `log.md` file may appear at any level of the memory hierarchy when scoped history helps future agents interpret the files in that directory.

Log files:

- use flat lists grouped under `YYYY-MM-DD HH:mm:ss ±HH:MM` headings, newest first, with a numeric UTC offset so multiple updates on the same day remain distinguishable
- use the actual update time for new sections; preserve historical date-only headings when their time is unknown rather than inventing timestamps
- describe memory-layout migrations, source refreshes, reference baseline updates, or major rule replacements
- avoid task transcripts, temporary plans, and normal implementation history that belongs in Git
- may use leading labels such as `Update`, `Creation`, or `Deprecation`, but the label vocabulary is not fixed

Example:

```md
# Directory Update Log

## 2026-06-15 14:30:00 +00:00
* **Update**: Split API contract guidance into [API contracts](/docs/agent/api-contracts.md).
* **Creation**: Added [Local dev](/docs/agent/workflows/local-dev.md) for recurring setup and run steps.

## 2026-06-15 09:15:00 +00:00
* **Initialization**: Created the initial memory tree and root index.
```
