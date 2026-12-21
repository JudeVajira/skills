---
name: smart-code
description: Implement features, fix bugs and simplify production code across languages. Use for greenfield services, incremental refactoring, long methods, domain naming, system-wide trade-offs, replaceable dependencies, compatibility and tests in shared codebases. For a review without edits, prefer smart-code-review if available.
license: Apache-2.0
---

# Smart Code

Leave the next maintainer a clear path through the code. Deliver the requested behaviour and make the next related change safer. Scale the effort to the consequence of getting it wrong.

## Choose the change

Read the applicable project guidance, toolchain settings, tests and a nearby well-maintained example. Trace one real use from the caller through decisions and side effects to the result. Name the business rule, who owns it, and what must stay true. For a small change, do this briefly.

- **New code.** Start with a working path through the real entry point. Give the core rule a domain name and a direct test. Isolate the dependency most likely to change. Add structure as the next concrete use demands it.
- **Existing code.** Run a focused baseline. Pin observable behaviour at the nearest stable boundary. Improve names and disentangle one rule or effect at a time. Separate preparatory cleanup from the behaviour change so each can be reviewed and reverted. For a long method, shared rename or multi-step cleanup, use [Evolving existing code](references/evolving-code.md).
- **Shared contracts and services.** Trace another consumer, a failure and the rollout path. Use [Boundaries and production behaviour](references/boundaries.md) when changing adapters, concurrency, persistence or independently released clients.
- **Framework work.** Check the relevant entry in [Stack examples](references/stack-examples.md) when a short example clarifies the boundary. Adapt it to the installed version and project idioms. The same reasoning applies to other stacks.

## Simplify the whole operation

Ask what the caller needs and what work can disappear. When a problem spans steps, compare a local fix with removing its cause at the source. Follow the outcome across callers, including the cost of maintaining the solution. Use [Simplifying systems](references/simplifying-systems.md) for repeated work, tangled state or competing designs.

Name the next likely change. Where would it land? Keep the rule independent of a replaceable detail such as storage, transport or a vendor. If a direct solution already isolates it, stop there.

Match cleanup to the request. For a narrow fix, improve only the decision you touch and names needed to understand it. Keep the fix easy to spot. If a larger extraction would dominate the diff, propose it separately for approval. For an approved refactor, continue through the agreed scope in small, verified steps.

## P0

Protect these before polishing the implementation. Apply only rows relevant to this change.

| Concept | What to consider | Scope |
| --- | --- | --- |
| Behavioural contract | Cover inputs, outputs, errors, side effects and when they occur. Distinguish the intended change from behaviours that must survive. | All |
| Domain language | Use one term per concept within a domain. Name actions by their effect, quantities with units and booleans as predicates. Translate external names at the boundary. | All |
| Readability | Make the normal path easy to follow. Let names and control flow explain the work. Remove misleading names and redundant commentary. | All |
| Simplicity | Delete redundant work, state or options before adding helpers. Keep thin adapters that isolate a real dependency. | All |
| Cohesion | Put a rule and the data it needs together. Keep unrelated changes in different modules. | All |
| Compatibility | Check callers, stored data, wire names, defaults and errors. Protect supported use. Look for evidence before adding complexity for hypothetical callers. | Existing code |
| Invariants | Identify what must never happen. Enforce it where state can actually change, including on retry or concurrent access. | State changes |
| Input validation | Validate external data at entry. Distinguish missing, empty, zero and invalid values where the contract does. | Boundaries |
| Failure handling | Preserve actionable errors and failure causes. Propagate cancellation and release resources on every exit. | Effects |
| Data protection | Keep access checks at trusted boundaries. Avoid leaking private data into logs, errors, examples or tests. | Sensitive data |
| Verification | Prove the change through an observable result. Include a realistic failure or edge case and verify existing consumers still work. | All |

## P1

Use these to make the working change easier to read, extend and operate.

| Concept | What to consider | Scope |
| --- | --- | --- |
| Single level of abstraction | Let an orchestrator read as a sequence of domain actions. Move parsing, calculations or protocol details into their natural owners. | Long methods |
| Guard clauses | Handle exceptional paths early while preserving validation order and cleanup. | Branching |
| Locality of behaviour | Keep a decision near the code it governs. Avoid making readers chase a chain of tiny helpers. | All |
| Single source of truth | Derive facts from an authoritative value where practical. Share a policy only when its consumers must change together. | Duplication |
| Systems thinking | Trace the whole operation. Check repeated calls, intermediate results and obligations passed to other teams. Compare a typical change, a repeat with no change and a large update where relevant. | Multi-step work |
| Information hiding | Expose the operation and its guarantees. Keep internal representations and changeable details private. | Modules |
| Dependency inversion | Define the capability in the caller's terms. Adapt framework, database and vendor details at the edge. Wire dependencies at the entry point. | Integrations |
| Composition | Combine focused functions or components. Introduce inheritance only for a genuine, stable substitution relationship. | Design |
| Explicit states | Use the language's types, constructors or validation to rule out contradictory states. | State models |
| Ownership | Decide who can mutate a value or release a resource. Test what a consumer can change during a callback and what it can retain afterwards. | Shared data |
| Idiomatic code | Use the standard library and established project tools. Check supported runtime and deployment targets before adopting new syntax or APIs. | All |
| Meaningful comments | Explain a trade-off, invariant or surprising constraint that the code cannot express. Remove obsolete explanations. | All |
| Test quality | Assert the decision and its consequences. Make competing branches distinguishable even when their returned values coincide. | Tests |
| Hidden assumptions | Vary a relevant constraint such as locale, time zone, numeric range, encoding or the order in which work finishes. | Boundaries |
| Operability | Preserve useful diagnostics and add a signal when it changes how a team detects or recovers from failure. | Services |

## P2

Consider these when the likely benefit justifies the effort, rollout risk and lasting complexity.

| Concept | What to consider | Scope |
| --- | --- | --- |
| Extensibility | Name the expected replacement or variation. Test whether it fits behind a small interface before adding a framework for it. | Design |
| Performance | Reproduce the slow path at a realistic scale. Measure before and after. Account for memory, latency and correctness together. | Hot paths |
| Modernisation | Replace outdated patterns in small compatible steps. Check tooling, consumers, support windows and rollback before major changes. | Existing systems |
| Structural change | Extract a subsystem when it has a coherent responsibility, owner and boundary. Get agreement on a broader migration before beginning it. | Large teams |

## Second engineering pass

Read the diff in caller order as if maintaining it six months from now. Can you tell what each name means, where the policy lives, what can fail and which file would change for the next requirement? Did complexity disappear or move to a caller? Simplify the hardest relevant branch. Take unrelated churn out of your changes. Preserve other contributors' work.

For an approved cleanup, inspect the extracted code too. If a new helper still mixes unrelated decisions, separate the rules that change independently. Stop when the flow is clear and each responsibility has a natural home. Avoid a quota for lines, functions or files.

Exercise a counterexample. For a bug fix, show the regression failing before the fix when feasible. For a refactor, run the same characterisation checks before and after. Pick the most consequential mistake the tests could miss. When practical, simulate that mistake in isolation and confirm a relevant test fails for the right reason. Keep the test concise. Run the appropriate build, type, lint and test checks again after edits.

Report what changed, evidence from checks, remaining uncertainty and any wider cleanup that needs a decision. Keep the report proportional. Distinguish local, simulated and deployed evidence.
