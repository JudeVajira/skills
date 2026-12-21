---
name: smart-code-review
description: Review a diff, pull request or existing module for actionable defects, compatibility risks, maintainability and missing safeguards. Use for read-only assessment, pre-merge feedback and prioritising incremental cleanup across languages. Use smart-code for implementation if available.
license: Apache-2.0
---

# Smart Code Review

Help a team decide what to change before merging and what can safely wait. Keep the review read-only unless the user requests edits. Do not post, approve or merge a review without direction.

## Establish scope

1. Identify the requested change and the supported behaviour. Read the relevant project guidance. Confirm which base and revision you are comparing. For a local review include relevant staged, unstaged and new files. For a branch use the intended merge base. State any uncertainty that affects the verdict.
2. Inventory the changes, including tests, schemas, generated surfaces, dependencies and configuration where relevant. Trace a real caller through the affected code to an observable outcome. Look beyond the diff for guards, defaults, consumers and release constraints.
3. For each candidate issue, compare the same input on both sides. Find a supported trigger, the first changed decision, and the consequence. Try to disprove it. A caller, transaction, earlier check or framework guarantee may already cover it.
4. Verify the most important claims with focused tests, a small isolated reproduction or a precise execution trace. Use safe local checks. Mark what you inferred, what you ran and what remains unverified. A green suite can miss an unchanged client or a failure path.

For a module assessment without a diff, establish its current responsibilities, consumers and failure modes. Prioritise observed risks and the smallest safe improvements. Do not imply that an existing issue is a regression.

## Review in order of risk

Choose the rows that apply. These priorities guide inspection. Assign severity to actual findings separately.

| Priority | Concept | What to check |
| --- | --- | --- |
| P0 | Correctness | Follow the changed branch to a wrong result, missing action or invalid state. Test plausible boundary values. |
| P0 | Trust and data | Check who may perform the operation, what is persisted or exposed and how partial work is recovered. |
| P0 | Compatibility | Compare supported source, binary, wire and storage contracts. Check independently deployed consumers, defaults, errors and migration order. |
| P0 | Effect ordering | Find the point of commitment. Trace retries, concurrent calls, cancellation, resource cleanup and what happens if the next step fails. |
| P1 | Regression tests | Ask which credible mistake would still pass. Identify the narrowest assertion that would detect it. |
| P1 | Change isolation | Trace the next likely change. Look for split policy, leaky dependencies and several owners forced to change together. |
| P1 | Whole operation | Compare the same user action end to end. Did a simpler function add work, state or coordination for every caller? Show a concrete cost or missed guarantee. |
| P1 | Readability | Look for ambiguous domain names and long routines that conceal a rule, a side effect or an ordering constraint. Explain the maintenance cost. |
| P1 | Operability | Check whether failure is detectable and recoverable. Examine time, memory and request growth against a plausible workload. |
| P2 | Refinement | Suggest a small improvement only when it makes this change meaningfully easier to reason about or maintain. |

For complex changes, use [Review probes](references/review-probes.md) for targeted checks and examples. Skip irrelevant categories.

## Give a useful verdict

Lead with confirmed findings in impact order. Group symptoms that share a cause. Give separate fixes their own findings. Use the team's severity scale when available. Otherwise use **Blocker** for serious likely harm or a broken required path, **Major** for a material defect with a narrower trigger and **Minor** for a concrete low-impact problem. Explain the impact. Use an open question for material uncertainty.

For each finding give a precise file and line or symbol, the trigger, the observable consequence, the smallest credible correction and a regression check. Anchor a patch finding to a changed line when possible. Keep each item short. Respect any requested output format.

Distinguish newly introduced defects from existing risks. Keep optional cleanup separate and proportionate. Do not demand a rewrite, a speculative abstraction or a naming change based only on taste. If no actionable issues remain, say so plainly. Close with relevant checks and any material limits. Avoid a generic checklist or a claim of production readiness.
