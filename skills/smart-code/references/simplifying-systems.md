# Simplifying systems

Use this when a change crosses boundaries or a local fix leaves a recurring problem. For a self-contained correction, keep the direct fix.

## Choose the right scope

1. **Define the outcome.** Name one real operation, the problem people experience and a guarantee to preserve. A report might need to finish sooner while showing equally fresh data.
2. **Locate the constraint.** Trace the producer, the decision, the effects and the consumers. Count work across the whole operation at typical and demanding sizes. For maintenance, trace every place that must agree on one rule.
3. **Compare options.** Try the smallest local fix. Then ask whether an earlier decision, a simpler representation or eliminating a step would remove the cause. Compare correctness, total work, ownership and rollout cost.
4. **Change one thing.** Pick the smallest approved step that improves the outcome. Keep unrelated cleanup separate. If a wider design needs approval, give its expected benefit, affected owners and a reversible first step.
5. **Check the result.** Replay the same operation and a counterexample. Check where complexity went. A change can move work to startup, another service, the caller or the next maintainer.

## Ways to remove complexity

| Signal | Try | Check |
| --- | --- | --- |
| Multiple facts must stay in sync | Keep the authoritative state and derive cheap answers when read. | Avoid a full rescan on every update. Is a historic value a separate fact? |
| Branches compensate for invalid combinations | Model valid states directly. Translate external variations once at the boundary. | Preserve meaningful distinctions, validation order and public errors. |
| Repeated conditions hide a rule | Name the decision. Use a table for independent mappings or guard clauses for exceptional cases. | Preserve precedence and short-circuit effects. |
| Long chains of tiny methods | Inline pass-through functions that hide the flow. Extract a decision whose name saves the reader work. | Keep real policy, lifetime and compatibility boundaries intact. |
| Several callers repeat the same ritual | Give the owner one operation that enforces its invariant. | Preserve consumer-specific choices and legitimate intermediate observations. |
| A tiny update touches everything | Delay expensive work until a meaningful change. Keep the common unchanged path cheap. | Some callers still need an acknowledgement or an audit entry. Count both internal work and visible effects. |
| Work multiplies across layers | Combine compatible reads, bound each batch or reuse a result for its valid lifetime. | Verify resource limits, ordering, partial failure, permissions and freshness. |
| Similar code changes for different reasons | Separate the policies. Share only the stable mechanism they need. | Could one team change a rule without surprising the other? |

## One example

A form sends an expiry date to three services. Each client parses it, guesses the time zone and trims the time again. A shared date formatter would make each client shorter. First determine whether the business concept is a calendar date or an instant.

If it is a calendar date, validate it once where the form is accepted. Carry the date through the operation and adapt it only where an existing service requires another representation. Test a boundary day in two time zones. Keep the old wire format during migration. If one service records the exact moment of approval, keep that separate instant.

The improvement is one owner for the expiry rule. Three unrelated timestamps can stay separate. If only a display label is wrong, correct the label locally.
