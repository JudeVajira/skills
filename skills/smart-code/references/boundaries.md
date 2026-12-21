# Boundaries and production behaviour

## Make the likely replacement cheap

Name the volatile choice and the capability the domain needs. One boundary can be a function, protocol, trait, component prop or narrow interface. Give it inputs, outcomes, ordering and failure semantics the caller understands. Translate provider data and errors at the edge. Wire the concrete dependency in one place.

Make the supported outcomes and caller obligations visible where other teams use the operation. Use the type system for a closed set of outcomes when it fits. Document a constraint that the signature cannot express, such as keeping a callback stable across renders.

Try the substitution on paper or in a test. Could another provider implement the same operation without changing the business rule or forcing callers to understand its SDK? If semantics differ, surface that difference. A fake that only implements the happy path proves little. Avoid an interface per class, a base service for every feature or a general repository that merely mirrors an ORM.

Use a real integration check at the boundary where risk lives. A fake can test a decision. A real route, database or renderer can catch binding, transaction and lifecycle behaviour a fake misses. Run local, isolated checks within authorised scope.

## Follow the work through failure

| Concern | What to verify |
| --- | --- |
| Request lifetime | Carry cancellation and deadlines to the work. Decide what happens to shared work if one subscriber leaves. Release listeners, handles and enumerators on every path. |
| Concurrency | Exercise overlapping operations and a stale result arriving last. Avoid relying on timing sleeps. Use controllable completions, barriers or an injected clock. |
| Handoffs | Check the caller immediately before and after a change of ownership or completion, with both success and failure. If all observers leave, verify the next caller still sees the correct state. An extra wait can hide a race. |
| Capacity | Bound queues, batches, parallelism, buffering and retries. Verify behaviour under partial input or slow consumers. |
| Atomicity | Identify the point of commit. Enforce invariants where writes compete. Consider a conditional write, uniqueness constraint or transaction where supported. |
| Partial failure | Trace what persists if the next step fails. For a durable handoff, consider an outbox or equivalent when losing an event would violate the contract. Plan repair or reconciliation. |
| Retries | A timeout may follow a successful write. Retry only transient failures where repetition is safe. Bound attempts, apply backoff and use a stable operation identity when needed. |
| Observability | Preserve useful error causes, latency and outcome signals. Avoid sensitive payloads or unbounded labels. Give operators a way to recognise and recover from the specific failure. |

## Change a public contract

Identify old and new readers, writers and deploy order. Include downstream builds, saved records and clients outside the immediate repository. Distinguish source, binary and wire compatibility. A source build of the newest caller cannot establish all three.

For an incompatible change that must span releases, expand the contract first, migrate consumers and existing data in verifiable batches, then remove the old path when usage and rollback evidence permit it. Check old-reader/new-writer and new-reader/old-writer combinations that can coexist. A code rollback may be unsafe after a data change. State the recovery path and stop condition before rollout.

For a private change with all uses in the same release, an atomic edit can be simpler. Do not invent a migration where there is no supported older consumer.
