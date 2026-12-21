# Review probes

Pick a concrete failure that would matter to the caller. Follow it to the final response, persistent change or user-visible state. Use the strongest available counterevidence before reporting it.

| Change | Probe |
| --- | --- |
| Defaults or conversions | Try omitted, empty, zero, boundary and malformed inputs that the caller can produce. Check units and rounding on the way back. |
| Iteration or streaming | Use a single-pass source. Stop early or fail midway. Observe consumption, order, memory and cleanup. |
| Cache or shared work | Vary one input or scope that changes the answer. Let a request fail or a subscriber leave. Verify the next caller's result. |
| State or UI | Start two operations. Finish the older one last. Check who owns the result after navigation or disposal. |
| Dependencies or framework | Check registered bindings, versions, service lifetimes and error translation at the real boundary. A direct function call can skip that wiring. |
| Persistent change | Exercise old and new readers during rollout. Trace a retry after a successful write with a lost response. Check rollback against new data. |
| Public API | Compile a caller or exercise a previously built one as appropriate. Check named arguments, exports, serialized names and exhaustive consumers. |
| Long method | Identify the interleaved decisions and effects. Trace one change that could accidentally alter both. Recommend a small extraction with a behaviour check. |
| Domain names | Check that words describe the right lifecycle state and units. Confirm external spellings and local terms can legitimately differ. |

## Check a local improvement in context

Follow the change one step upstream and through each affected consumer. Compare the same valid operation before and after. Count repeated reads, retries and updates. Try a repeat with no change. Check what the implementation trades for a smaller count, such as memory, freshness or failure isolation.

For example, a helper that retries up to three total attempts inside a caller that already makes four can turn four calls into twelve. Check whether the error qualifies at both layers and whether a shared deadline cuts that short. Report the reachable cost, its trigger and a check at the outer boundary.

Ask which obligation could disappear at its source. Recommend one owner for a shared rule when it removes real coordination. Preserve independent rules that happen to look alike. A smaller function, fewer lines or one quicker microbenchmark alone gives no verdict.

## Example of a finding

**Major · `src/receipt.ts:47` · Retrying an upload can duplicate a receipt**

When storage accepts the upload but the response times out, the retry creates a second receipt ID. Both copies then appear in the history. Allocate the ID once per operation and use the store's existing create-if-absent operation. Simulate a lost acknowledgement and assert that retry leaves one receipt.

## When to withhold a finding

If the store already enforces uniqueness for this operation and returns the previous receipt, the duplicate is unproven. Check that behaviour and the identity used. If the store contract is unavailable and the risk matters, ask a specific question about it. Avoid claiming that a duplicate occurred.

## When to recommend a follow-up

Suppose three export paths each calculate a different meaning of `total`. Trace the meaning to callers before suggesting consolidation. If two use the same rule, suggest a named calculation for those two with a shared example. Retain different terms for gross and net amounts. Flag any public rename or wider restructuring for team agreement.
