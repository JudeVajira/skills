---
name: agents-md-init
description: Use when a repository needs an initial AGENTS.md or when the current memory layout should be reinitialized more intelligently. Inspects the repo, infers project shape, chooses a minimal memory layout, and creates only the files that are justified by the repo's actual complexity.
license: Apache-2.0
---

# AGENTS.md Init

Use this skill when:

- a repo has no `AGENTS.md`
- the existing repo memory is missing obvious project structure or guidance
- the current memory layout is bloated, flat, or poorly scoped

Do not use this skill for:

- incidental directory inspection
- one-off listing or search tasks
- quick read-only questions with no sign of ongoing project work
- arbitrary folders that are not clearly being treated as a maintained project or app

Use this skill on its own for initial setup. For ongoing updates, use the companion `repo-memory` skill if available. Otherwise, suggest it to the user when ongoing maintenance would help. Complete setup with the local references below.

## Objective

Create the smallest effective repo memory layout for the current project.

Do not scaffold a full hierarchy by default. Infer what the repo actually needs.

Default to a navigation-first root `AGENTS.md`, not a monolithic dump.

Use plain Markdown files, parseable YAML frontmatter for new concept documents, and normal Markdown links for repo memory. Give each topic a specific description, non-exhaustive `especially_when` examples, and useful search terms. These hints encourage exploration of related documents without restricting reading to exact matches.

For larger memory layouts, borrow the useful plain-file pattern of directory maps and scoped logs: optional `index.md` files help agents browse one level at a time, and optional `log.md` files record memory/reference history only when that history matters. Do not create these by default.

In deeper memory trees, use generic concept placement: `<concept>.md` for a memory topic and `<subdirectory>/` for grouped concepts. `index.md` files are maps without frontmatter by default; `log.md` files use newest-first `YYYY-MM-DD HH:mm:ss ±HH:MM` sections with a numeric UTC offset.

For larger trees, consider group names such as `core/`, `workflows/`, `features/`, `topics/`, `reference/`, and `research.md` only when those groups match the repo. These are examples, not required folders.

Only initialize repo memory when it is justified by the work. Favor initialization when:

- the user is clearly working on a specific project or app
- the task involves implementation, maintenance, debugging, review, or repeated future work
- durable project-specific guidance has already started to emerge
- the lack of repo memory is likely to hurt future work in this same project

## Inspection Pass

Before writing files, inspect enough of the repo to answer:

1. what kind of project is this
2. how many major surfaces or subsystems exist
3. where the durable conventions are likely to live
4. whether the repo already has docs or structure that should be referenced instead of duplicated

Look at signals such as:

- top-level files: `README*`, manifests, solution files, package files, docker files, infra directories
- major source directories and tests
- frameworks and languages in use
- deployment and environment setup
- local setup prerequisites and onboarding complexity
- whether recurring external docs or vendor references are likely to be useful
- whether the repo is tiny, layered, or monorepo-like
- lint, formatter, editor, compiler, test, package, and CI configuration
- repeated nearby code patterns, naming patterns, file layout patterns, and test conventions
- explicit user/team/project preferences in docs, comments, templates, scripts, or prior local memory
- exceptions and special cases where one folder, layer, or workflow intentionally differs from the broader repo

## Layout Selection

Choose the smallest shape that fits:

- tiny repo: root `AGENTS.md` only
- modest single-product repo: root `AGENTS.md`, optionally one topic file if clearly justified
- multi-surface or layered repo: root `AGENTS.md` plus narrowly targeted topic files or local `AGENTS.md` files where rules actually differ
- frontend-heavy repo: store repo-specific UI rules briefly and rely on frontend skills for general design guidance
- infra-heavy repo: capture deployment, environment, and operator expectations explicitly
- convention-heavy repo: root `AGENTS.md` plus `docs/agent/conventions.md` only when conventions have enough scope, exceptions, or evidence to justify a topic file
- deep agent-memory tree: root `AGENTS.md`, concept folders under `docs/agent/`, and optional directory `index.md` maps only when there are enough files to justify progressive browsing

Do not create local `AGENTS.md` files or topic files unless they clearly reduce clutter or improve scoping.

Do not let root `AGENTS.md` become the default destination for every durable note. If initialization already needs multiple deep sections, conventions with exceptions, workflow steps, or reference/research evidence, start with the smallest useful topic file instead of stuffing those details into root.

When topic files or local subtree `AGENTS.md` files are justified, design the root file as an index/router:

- keep repo-wide defaults in root
- link deeper files near the top
- say when each linked file should be read
- prefer `Use for:` lines as the primary routing hint
- add `Keywords:` only when alternate naming or searchability would materially help

If `docs/agent/` gets several topic files or subfolders, add `docs/agent/index.md` as a concise map. If a subfolder such as `architecture/`, `workflows/`, or `reference/` gets several files, add a local `index.md` there. Keep indexes as maps, not copies.

In index files, prefer links relative to the index file location, such as `workflows/local-dev.md` or `../topics/api-contracts.md`, unless the repo already uses another link style.

## Root File Standard

The initial root `AGENTS.md` should:

- explain how repo memory is maintained
- route reusable maintenance procedures to the skill instead of copying them into root; keep repository constraints and a brief maintenance/privacy reminder locally
- record a few high-value repo-wide conventions
- distinguish explicit conventions from inferred patterns when that matters
- keep exceptions close to the convention they qualify
- include the repo-memory metadata block
- include a short top-of-file navigation summary so important deeper content is discoverable quickly
- point to any deeper topic files if they are justified
- point to `docs/agent/index.md` when that second-level map exists
- use short route-oriented descriptions for linked files, preferably with `Use for:` lines
- use optional `Keywords:` only when they materially improve routing or searchability
- stay concise enough to remain useful as always-loaded context
- remind future updates to keep `README.md` accurate for human onboarding when setup or run requirements change
- carry forward important repo-memory structure guidance from broader/global instructions when the repo would otherwise be missing it, but adapt it to the repo rather than copying broad global policy verbatim

## Topic File Standard

Create topic files only when there is enough durable content to justify them. Good candidates:

- naming and conventions
- architecture and invariants
- workflows such as build, test, deploy, debugging
- research notes for repo-relevant external sources
- read-only reference baselines when observed facts should ground future edits without becoming active instructions

Prefer referencing existing docs over copying them.

Topic files are concept documents. Use non-empty `type`, `title`, `description`, `scope`, and `status`, plus useful `especially_when` examples and `tags`; preserve concrete repository schema exceptions. Include `resource`, `sources`, `last_checked`, and `related` where appropriate. Metadata should describe actual contents well enough to find useful documents and adjacent context without knowing their filenames.

Prefer structural Markdown in concept bodies. Use `# Schema`, `# Examples`, and `# Citations` headings when they fit the content. Use `# Citations` for sourced claims, not only research files.

For conventions topic files, include scope, evidence, exceptions, and whether each convention is explicit or inferred. Do not turn a limited local pattern into a repo-wide rule without evidence from the wider repo.

When topic files exist, the root navigation should make them easy to discover. Example shape:

- `docs/agent/api-contracts.md`
  `Use for: endpoint changes, DTOs, validation, OpenAPI, Problem Details.`
- `infra/AGENTS.md`
  `Use for: infrastructure, deployment scripts, secrets, and environment settings.`
- `docs/agent/identity.md`
  `Use for: auth flows, token handling, tenant scoping, and permission checks.`
  `Keywords: auth, authentication, authorization, token, RBAC.`

## Adaptation Examples

- Console app: root file may only need commands, runtime assumptions, packaging rules, and naming conventions.
- Web app: root file may need app/config/deploy touchpoints, plus one workflow or architecture note.
- API + worker + infra repo: root file should capture cross-layer update expectations; topic files may be justified.
- Monorepo: root file should stay minimal and route to local memory near each major app or package.

For more examples, see [references/layout-patterns.md](references/layout-patterns.md).

## Writing Rules

- use precise scoped language
- avoid vague best-practice filler
- preserve language- and layer-specific nuance
- record conventions with their known exceptions and special cases
- distinguish direct user/team/project preferences from patterns inferred from code
- keep personal and confidential details out of shared files. Draft non-sensitive guidance for review. Clarify material uncertainty about the audience or policy.
- prefer updating existing docs over introducing parallel conflicting docs
- avoid approval notes unless the repo truly requires them
- prefer repository-relative paths in repo memory and repo docs unless an absolute filesystem path is clearly necessary
- when deriving memory structure from an external spec, separate generic structural rules from illustrative domain examples
- in root navigation entries, describe what a linked file is for instead of repeating its contents
- keep `Use for:` text current if later work shows the file has a clearer or broader purpose than originally captured

If the repo depends on external references that are likely to be reused, initialize a compact research log rather than scattering raw URLs through `AGENTS.md`.

If a research log is created, use a compact structure with title, URL, why-it-matters synopsis, and last-checked timestamp so future runs can decide quickly whether to revisit the source.

If the repo has observed baselines that future runs should consult but not edit as instructions, create a clearly marked read-only reference file under `docs/agent/reference/` only when justified. Use this for source-backed facts such as API snapshots, generated architecture summaries, or vendor behavior notes.

If a memory folder needs history to be interpreted correctly, create a scoped `log.md` with newest-first `YYYY-MM-DD HH:mm:ss ±HH:MM` sections, such as `2026-06-15 14:30:00 +00:00`. Use actual update times for memory migrations or reference refreshes, not task transcripts or normal implementation history. Preserve historical date-only headings when their time is unknown.

## Metadata And Migration

The initialized root `AGENTS.md` should include the standard repo-memory metadata block so future runs can detect that the repo is using this memory model.

If the repo already has an `AGENTS.md` but lacks this marker:

- keep the existing useful guidance
- add the metadata block near the top
- only perform broader restructuring when the file is clearly bloated, inconsistent, or missing obvious project-memory responsibilities

For the metadata format, see [references/repo-memory-spec.md](references/repo-memory-spec.md).

Use the current skill versions when initializing or materially reinitializing repo memory:

- `initializerSkill: agents-md-init@2`
- `maintenanceSkill: repo-memory@4`

## Completion Standard

After initialization:

- the repo has a minimal but useful memory layout
- the root `AGENTS.md` is concise
- the root `AGENTS.md` includes repo-memory metadata
- the root `AGENTS.md` works as a navigation-first file when deeper memory exists
- extra files exist only when they are clearly justified
- new concept documents include parseable frontmatter with non-empty `type`
- optional research or reference files are discoverable from root navigation when they exist
- optional directory `index.md` files exist only when they improve browsing
- future maintenance can be handled by the `repo-memory` skill
