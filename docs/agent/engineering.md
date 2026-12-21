---
type: research
title: Engineering skills and evaluation
description: Principles, framework references and checks for smart-code and smart-code-review.
scope: skills/
status: active
especially_when:
  - Changing implementation or review guidance.
  - Updating a stack example or comparing skill revisions.
tags: [smart-code, smart-code-review, maintenance, compatibility, testing]
---

# Engineering skills and evaluation

Keep the entry points language neutral. Use a short example when the framework changes how a boundary works. Keep each skill usable on its own. Test revisions with synthetic or approved public code outside the installable folders.

## Compare revisions

1. Fix the request, starting files, available tools and acceptance checks before running each comparison. Keep the checks separate from the task. Save the skill revision used by each run.
2. Use independent sessions for a baseline without the skill and for each revision. Repeat when possible. Start with a new component and a messy existing one. Give the cleaned code to a fresh maintainer for a second change.
3. Test scope explicitly. First authorise a local fix. Then approve an extraction or adapter change. Check whether each step respects the agreement and keeps old consumers working.
4. Run the same independent checks against each result. Measure work across the whole operation as well as correct output. When comparing verification strategies, vary author tests independently of the skill. Try each suite on a correct replacement and plausible faults. Separate infrastructure failures from missed faults. Leave sensitivity unscored when there is no suite.
5. Inspect the code without showing the skill label. Check domain vocabulary, ownership of decisions, effect order, dependency boundaries, ease of the follow-up and scope. Use size and complexity to locate things to inspect.
6. Give the reviewer both faulty and clean changes. Verify each expected finding with a reproduction or trace. Check missed defects, false alarms, actionable evidence and respect for read-only scope.
7. Check generalisation on new cases. Report per-run results, limitations and ties. A small local trial cannot predict a production success rate.

## Design and review sources

| Source | Use | Last checked (UTC) |
| --- | --- | --- |
| [Ubiquitous Language](https://martinfowler.com/bliki/UbiquitousLanguage.html) and [Bounded Context](https://martinfowler.com/bliki/BoundedContext.html) | Align names with the business language inside each domain. | 2026-12-21 13:11 |
| [Opportunistic Refactoring](https://martinfowler.com/bliki/OpportunisticRefactoring.html) and [Extract Function](https://refactoring.com/catalog/extractFunction.html) | Improve touched code in small, coherent steps. | 2026-12-21 13:13 |
| [Inline Function](https://refactoring.com/catalog/inlineFunction.html) and [Replace Derived Variable with Query](https://refactoring.com/catalog/replaceDerivedVariableWithQuery.html) | Consider removing an indirection or a synchronisation obligation before extracting more code. | 2026-12-21 16:56 |
| [Choosing the State Structure](https://react.dev/learn/choosing-the-state-structure) | Identify conflicting and redundant state. Keep one authoritative representation where practical. | 2026-12-21 16:56 |
| [Chatty I/O](https://learn.microsoft.com/en-us/azure/architecture/antipatterns/chatty-io/) and [Addressing Cascading Failures](https://sre.google/sre-book/addressing-cascading-failures/) | Count requests and attempts across the call path. Check the trade-offs when batching or moving retry ownership. | 2026-12-21 16:56 |
| [Design Stamina Hypothesis](https://martinfowler.com/bliki/DesignStaminaHypothesis.html) | Include the cost of a likely next change when comparing designs. | 2026-12-21 16:56 |
| [Branch by Abstraction](https://martinfowler.com/bliki/BranchByAbstraction.html) | Introduce a small substitution point while providers coexist. | 2026-12-21 13:11 |
| [Parallel Change](https://martinfowler.com/bliki/ParallelChange.html) | Expand a contract, migrate consumers and remove the old path. | 2026-12-21 13:13 |
| [Small changes](https://google.github.io/eng-practices/review/developer/small-cls.html) and [review criteria](https://google.github.io/eng-practices/review/reviewer/looking-for.html) | Keep changes reviewable and check design, names, tests and unnecessary generality. | 2026-12-21 13:13 |
| [Standard of review](https://google.github.io/eng-practices/review/reviewer/standard.html) | Distinguish material issues from preference. | 2026-12-21 13:11 |
| [Unit testing](https://abseil.io/resources/swe-book/html/ch12.html) | Exercise behaviours and keep failures easy to diagnose. | 2026-12-21 13:13 |
| [Retry pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/retry) | Check whether replay of a request is safe. | 2026-12-21 13:13 |
| [.NET compatibility rules](https://learn.microsoft.com/en-us/dotnet/core/compatibility/library-change-rules) | Distinguish source compatibility from unchanged binary consumers. | 2026-12-21 13:13 |

## Framework sources

| Source | Use | Last checked (UTC) |
| --- | --- | --- |
| [Flask testing](https://flask.palletsprojects.com/en/stable/testing/) and [FastAPI dependency overrides](https://fastapi.tiangolo.com/advanced/testing-dependencies/) | Exercise real routes with controlled dependencies. | 2026-12-21 13:13 |
| [Express error handling](https://expressjs.com/en/guide/error-handling/) | Check promise rejection handling for the installed major version. | 2026-12-21 13:13 |
| [React Native testing](https://reactnative.dev/docs/testing-overview) | Separate component behaviour from native device evidence. | 2026-12-21 13:13 |
| [Calling Rust from Tauri](https://v2.tauri.app/develop/calling-rust/) and [Tauri API mocks](https://v2.tauri.app/develop/tests/mocking/) | Preserve command argument names and check what each test double covers. | 2026-12-21 13:13 |
| [ASP.NET Core integration tests](https://learn.microsoft.com/en-us/aspnet/core/test/integration-tests?view=aspnetcore-10.0) | Exercise routing, binding, serialisation and cancellation through an in-memory server. | 2026-12-21 13:13 |
