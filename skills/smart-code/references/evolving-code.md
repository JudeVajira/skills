# Evolving existing code

## Choose a safe slice

Start with the path the request actually touches. For a broad cleanup mandate, identify pain from recurring edits, defects, conflicted files, confusing ownership or an expensive test setup. Prefer a high-value improvement you can verify and roll back in isolation. A complexity report is a lead to investigate.

| Situation | Action |
| --- | --- |
| A local name hides the business rule | Rename the private symbol and its direct uses in the affected decision. Check the result from the caller. |
| A small bug sits in a very long method | Reproduce it and isolate the faulty condition. Limit cleanup to what helps a reviewer verify that fix. Leave other responsibilities in place until their cleanup is approved. |
| A feature sits inside a long method | Pin the current result and effects. Extract the smallest coherent decision that makes the feature easier to implement. |
| The request explicitly covers a larger cleanup | Break the approved work into reviewable steps. Check each step and continue within the agreed scope. Honour any requested review gates. |
| A useful cleanup would cross owners, public names, persistent data or the agreed scope | Finish the safe part. Explain the concrete problem, smallest next step, affected consumers, proof and rollback. Obtain approval before undertaking the wider work. |
| A change would alter a disputed business rule | Show one concrete input and the competing outcomes. Resolve it from the contract or ask for the decision. Keep independent work moving. |

An approval applies to its stated scope. Use existing approval for the steps it covers. A request for advice or review alone does not grant permission to edit, ship or migrate.

## Simplify a long method over time

1. Draw the execution path in order. Mark early exits, mutations, deferred work, callbacks, transactions and cleanup. Find the reason the method is hard to change.
2. Add a behaviour check at the public seam. Include an error or boundary where order matters. Keep existing tests and run them before changing structure.
3. Rename unclear local values. Look for a branch, conversion or piece of state you can remove. If several steps repeat work, [check the whole operation](simplifying-systems.md) first. Extract a cohesive decision when its inputs, result and name make the caller clearer.
4. Keep the effect order visible. If extraction needs a bag of flags, many unrelated arguments or access to most of the parent, try a different boundary. A clear linear routine may be best left intact.
5. Rerun the same checks. Keep mechanical moves separate from intentional changes. Continue with the next agreed slice, or identify one worthwhile next step with evidence.

Do not chase a method-length quota. A shorter caller that conceals the same branching in anonymous helpers can be harder to maintain.

### Example of staged cleanup

A long scheduling method reads a calendar, resolves local times, checks for conflicts and books a room. A daylight saving bug is in scope. A calendar provider change is still under discussion.

- **This fix.** Reproduce the scheduling error across a clock change. Distinguish the requested local time from the resolved instant. Extract the conversion and test the team's policy for an ambiguous time. Keep the booking sequence intact.
- **After approval for a recurring event.** Reuse the conversion for each date. Test a series that crosses the clock change. Establish whether a conflict cancels the series or only the affected occurrence before implementing that decision.
- **If the provider changes later.** Identify which conflict and booking guarantees the replacement must satisfy. Demonstrate them against both adapters. Keep the old provider until the rollout is agreed.

## Get the names right

Trace a term from user story or domain documentation to public API, storage and tests. Use the existing canonical term within that domain. Distinguish concepts with different lifecycles, such as a booking request, a confirmed booking and a dispatch. Different teams may intentionally use different terms for the same external object.

For example, if the business calls it a **reservation**, use `reservationId` throughout that feature. Map a supplier's `ref` once in its adapter. Preserve `ref` on the wire. Avoid a repository-wide replacement that also changes reporting fields or unrelated domains.

For a shared rename, check reflection, serializers, named arguments, plugin exports, generated clients, configuration and queries where applicable. Change the source of generated code and regenerate by the project process. Keep a compatibility path only when a consumer needs it. Give temporary bridges a removal condition.

Read the changed caller aloud. Replace vague terms such as `process`, `manager`, `data` or `result` when the name hides which business action, unit or state is involved. A short conventional name in a small scope can be clearer than a long one.

## Characterise the right things

- Protect documented outcomes and real callers. Check error shape, order, laziness and object identity where observable. Use representative old data, including ambiguous defaults.
- Distinguish supported behaviour from an implementation accident. Avoid encoding an imagined caller's unusual input or private read order in permanent abstractions. If evidence is incomplete and the difference matters, preserve the existing path or raise it.
- A reference comparison can exercise many cases. Keep a few readable regression tests that explain the rule. An old bug deserves an explicit decision before it becomes a permanent expectation.
- Where the task fixes a bug, change the failing expectation for that rule deliberately. Check adjacent behaviour for collateral changes.
- Vary one assumption at a time. A case-sensitive identifier and a human-facing label may need different comparison rules. A calculation can overflow before its final range check. Choose examples that make those differences visible on the supported runtime.
