---
type: reference
title: Repository memory validation and discovery checks
description: Checks documentation scope, root metadata, relative links, indexes, searchable concept frontmatter, split migrations, convention evidence, privacy boundaries, research citations, and README consistency after memory changes.
scope: repository agent documentation review
especially_when:
  - Validate newly authored or reorganized AGENTS.md and docs/agent guidance.
  - Check whether task queries find useful documents and lead to related context.
  - Review a topic split for lost instructions, stale links, duplication, or private content.
tags: [repo-memory, validation, frontmatter, discoverability, search, especially_when, tags, links, topic-splitting, privacy, README]
status: active
---

# Repo Memory Validation Checklist

Use this when repo memory was created, reorganized, or materially updated.

## Scope

- The nearest relevant `AGENTS.md` was updated, not a broader file by habit.
- Folder-specific rules live in the nearest local `AGENTS.md`.
- Cross-cutting detail lives in a topic file only when it would clutter root memory.
- No temporary plan, ticket-only detail, transcript note, or branch-local trivia was recorded as durable memory.

## Root Memory

- The root repo `AGENTS.md` has the repo-memory metadata block unless it is the global user-level file.
- The top summary explains where repo-wide rules, local memory files, topic files, and research notes live.
- Each linked topic or local memory file has a short `Use for:` line.
- `Keywords:` is present only when alternate wording would materially help routing.

## Links And Relationships

- Repository-relative Markdown links point to existing files.
- Concept files link to each other when that relationship affects task routing.
- Link prose explains the relationship instead of relying on the link alone.
- Index links are relative to the index file location unless the repo has an established different style.
- Bundle-relative links are used only when the repo renderer or local tooling supports them.
- One dominant link style is used per repo or memory tree unless there is a clear reason to mix styles.
- Research and reference files are linked from root navigation when future agents should know they exist.
- Absolute filesystem paths are used only when a repo-relative path would be ambiguous or unusable.

## Progressive Layout

- `docs/agent/index.md` exists only when the topic tree is large enough to need a second-level map.
- Directory `index.md` files list child files or folders with `Use for:` hints.
- Directory `index.md` files do not duplicate the detailed guidance from target files.
- Large memory trees are grouped by actual task shape or repo language, not by a forced taxonomy.
- Group folders such as `core/`, `workflows/`, `features/`, `topics/`, `reference/`, and `research/` exist only when they improve routing.
- Concept files each cover one coherent subsystem, workflow, concept, or constraint.
- Concept files use clear headings, lists, tables, and examples rather than long unstructured prose.
- `# Schema`, `# Examples`, and `# Citations` are used when they fit the content.
- Sourced claims in concept files use `# Citations`, even outside research files.
- Optional `log.md` files use newest-first `YYYY-MM-DD HH:mm:ss ±HH:MM` sections and record memory or reference changes, not task transcripts or normal implementation history. Preserve date-only historical entries when their time is unknown.

## Frontmatter

- New or materially edited concept files have parseable frontmatter with a non-empty `type`, unless a concrete repo convention justifies omitting it.
- Reserved `index.md` and `log.md` files follow their own structures and do not need frontmatter by default.
- Frontmatter is parseable YAML.
- `description` names the actual topics and relevant systems or identifiers, rather than merely restating a broad title.
- `especially_when` gives non-exhaustive examples of tasks, questions, changes, or failure symptoms that the body helps address; `tags` include useful search terms and aliases without keyword stuffing. Neither field restricts when the document may be read.
- A reader can identify promising documents from frontmatter alone. Check realistic task queries, alternate wording, and tasks spanning adjacent topics; confirm descriptions match the bodies and follow links to supporting context. Missing keywords or task examples must not exclude plausibly useful documents.
- Metadata preserves scope, privacy boundaries, and evidence limits. Refresh it and the parent index when coverage changes or moves to another file.
- Code-derived facts include source paths and an accurate `last_checked` date. Do not treat that date as evidence of runtime or deployed behavior, or fabricate a source-check date for purely prescriptive guidance.
- Frontmatter does not duplicate large content from the Markdown body.
- `resource` is present when a concept describes a concrete asset that needs a canonical URI, repo path, command, or stable identifier.
- `status: read-only-baseline` is used for reference files that should ground future work without becoming active instructions.
- Unknown frontmatter fields are preserved when updating a file.

## Split Migration

- Root `AGENTS.md` was checked for density before appending more durable guidance.
- Dense root sections were split when they crossed the threshold for examples, exceptions, evidence, workflow detail, or subsystem-specific rules.
- Moved instruction clusters kept exceptions, caveats, evidence, and user/team/project preferences with the rule they qualify.
- Root detail that moved into topic files was replaced with route-oriented summaries and links.
- New concept files include default frontmatter.
- The migration was checked for instruction loss by comparing old root guidance to the new root plus split files.
- When shortening a skill entrypoint, compare its previous sections with the entrypoint and linked references together. Preserve substantive examples, exceptions, privacy boundaries, evidence requirements, and migration behavior; record where moved detail can now be found.

## Convention Tracking

- Conventions state their scope precisely: repo-wide, folder, language, layer, subsystem, workflow, or environment.
- Explicit conventions are distinguished from inferred patterns.
- Inferred conventions cite evidence such as nearby code, tests, config, docs, scripts, or user/team/project instruction.
- Known exceptions and special cases are documented next to the convention they qualify.
- Preferences are recorded only when durable for this repo; personal preferences and sensitive context stay in ignored overlays or private documentation outside the repository.
- Shared observations and proposals are labeled accurately. Unclear sensitivity, audience, conflicts, or consequential policy choices are clarified without blocking independent non-sensitive documentation work.
- Shared files contain no private attribution, local-only document links, or secret values. Private agent memory also excludes credentials and secret values.
- Limited local patterns were not promoted to repo-wide rules without wider evidence.
- Superseded conventions were rewritten, moved to scoped exceptions, or removed instead of duplicated.
- Convention navigation in root `AGENTS.md` or `docs/agent/index.md` points to the right file.

## Read-Only References

- Read-only baselines live under a clear location such as `docs/agent/reference/`.
- Each reference states `Status: read-only baseline`.
- Each reference names its source and last-checked date when practical.
- Reference files describe observed facts, not active project instructions.
- Dependent instructions say what should be rechecked before relying on an old baseline.

## Research Notes

- Research entries include title, URL, repo relevance, and last-checked date.
- Revisited sources update the existing entry instead of creating duplicates.
- Entries summarize why the source matters to this repo instead of copying large excerpts.

## Consistency

- New rules do not duplicate or contradict older rules.
- Superseded guidance was rewritten or removed in place.
- Vague rules were tightened into concrete, scoped, verifiable guidance.
- README or setup docs were updated when human setup, run, build, test, environment, or migration steps changed.
- The skill release and affected repository marker agree. Preserve the initializer version and marker schema unless their meaning actually changed.
- Bundled skills resolve their own references without personal installation paths. Compare intended copies for drift and preserve project-specific constraints during updates.

## Avoid

- Do not create `docs/agent/reference/` or `docs/agent/research.md` just to satisfy a pattern.
- Do not create directory `index.md` or `log.md` files just to satisfy a pattern.
- Do not turn read-only references into a second instruction hierarchy.
