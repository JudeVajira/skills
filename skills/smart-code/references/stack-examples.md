# Stack examples

Use one relevant example when it clarifies a decision. Follow the project's versions, conventions and existing seams. These fragments illustrate a boundary inside a larger application. They are independent of each other.

## Python · Flask and FastAPI

A large route mixes request parsing with a publishing rule. Extract the decision once. Keep validation and HTTP response mapping in the framework. In Flask, read request data inside the request context. In FastAPI, let the request model and injected dependencies supply the values. Pass plain domain inputs to the same decision.

```python
def can_publish(*, approved: bool, pending_checks: int) -> bool:
    return approved and pending_checks == 0
```

Check an approved draft with one pending check and an unapproved draft with none. Use the route's test client to verify what happens when the count is missing. Preserve the distinction between missing and zero. Avoid passing request objects into background work.

## JavaScript · Express

An HTTP handler knows how an external catalogue stores products. Inject the lookup by the operation the route needs. Let the adapter handle provider fields and credentials.

```js
export function productHandler(findProduct) {
  return async (req, res) => {
    const product = await findProduct(req.params.id);
    if (product == null) return res.sendStatus(404);
    return res.json({ id: product.id, name: product.name });
  };
}
```

Check the public JSON and a missing product through the router. A failed lookup must reach error middleware. Express 5 forwards rejected handler promises. On earlier versions, use the project's asynchronous error wrapper or forward the failure to `next`.

## TypeScript · React Native

Keep the domain event independent of navigation and native modules. Translate a platform event into a specific operation. Let the owner of the screen decide how to execute it.

```tsx
import { Pressable, Text } from "react-native";

type Props = { orderId: string; onRetry: (orderId: string) => void };

export function RetryOrder({ orderId, onRetry }: Props) {
  return (
    <Pressable accessibilityRole="button" onPress={() => onRetry(orderId)}>
      <Text>Retry order</Text>
    </Pressable>
  );
}
```

Test a press after the order changes. Assert the current identifier reaches the operation. For ongoing work, check rapid input, stale replies and unmount. A component test cannot prove native platform behaviour.

## Rust · Tauri

Preserve an established command name and argument spelling at the IPC boundary. Parse once before a domain operation. Return a stable error code the frontend understands.

```rust
use std::num::NonZeroU32;

fn parse_copies(raw: &str) -> Result<NonZeroU32, &'static str> {
    raw.parse().map_err(|_| "invalid_copies")
}

#[tauri::command]
fn copy_count(raw_count: String) -> Result<u32, &'static str> {
    parse_copies(&raw_count).map(NonZeroU32::get)
}
```

Exercise the command through the registered handler with `rawCount` under Tauri's default argument naming. Check a valid value, zero and malformed input. Keep resource guards short and avoid holding a blocking lock across an await.

## C# · ASP.NET Core

A handler depends on one operation. Accept a small application contract. Bind the request's cancellation token all the way to the store.

```csharp
public sealed record Summary(string Title);

public interface IReports
{
    Task<Summary?> FindAsync(int id, CancellationToken ct);
}

public static class ReportEndpoint
{
    public static async Task<IResult> Get(int id, IReports reports, CancellationToken ct)
    {
        var report = await reports.FindAsync(id, ct);
        return report is null ? Results.NotFound() : Results.Ok(report);
    }
}
```

In a minimal API using web SDK implicit usings, register the service at its correct lifetime and map the route to the handler. Check binding, status and serialisation through the host. Prove cancellation reaches the adapter. Keep cancellation distinct from an absent report.
