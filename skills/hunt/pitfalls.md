# Hunt pitfalls

Each one cost a failed run. Check them before you blame the product.

## Snapshots

- **`await` inline Snapshots.** `await ctx.expect(v).toMatchInlineSnapshot()`, never `return ctx.expect(...)...`. Hunt finds the call site from the stack, and Bun drops a tail call's caller from it, so the first run cannot write the value.
- **One call site, one value.** An inline Snapshot is stored in the source line, so every Scenario that runs that Step must produce the same value. If an Outline row or a second Scenario differs, the run fails on the second. Use `toMatchSnapshot("name")` (stored per Scenario) for values that differ.
- **Same name twice.** Two Scenarios with one name collide in the `.snap` file. Rename.
- **Volatile values.** Ids, timestamps, tokens: `Serializer(hideKeys([...]))` for data, `mask` for screenshots. A Snapshot that changes every run teaches the team to run `-u` blindly.
- **`-u` on a branch environment.** Only the Reference Environment updates the Baseline. Anywhere else, set `[server]` so a changed screenshot can be compared: without its Baseline image it is `unverified` and fails. A CI run uses `--ci`.

## Stubs

- **Match the provider's real error shape.** A Stub that returns `{"error":"declined"}` passes your Step and breaks the product's real error handling, which reads the provider's own shape. Copy a captured real response from the provider's docs or a recorded call: status, `Content-Type`, and body. Stripe, for example, answers a declined card `402` with `{"error":{"type":"card_error","code":"card_declined","message":"..."}}`, and the product reads `error.code`. The same holds for every provider: status code, headers, error envelope, even field casing.
- **No baggage, no Stub.** Rules match on the Scenario's `baggage`. Use `ctx.fetch` in Steps, and make the product forward `baggage` on outgoing calls (OpenTelemetry auto-instrumentation, or Stalker's preload). A call without it gets Decoy's Unmatched Policy, usually 502.
- **Node ignores the proxy.** Node 24 needs `NODE_USE_ENV_PROXY=1`, or `fetch` goes to the real provider. `SSL_CERT_FILE` replaces the roots, so it must name public roots plus the Decoy CA (`decoy ca bundle`).
- **Assert the call, not only the result.** `ctx.stubCalls` proves the product called the provider once, with the right body.

## Browser, traces and CORS

- **Trace headers on every request.** The browser adapter sends `traceparent` and `baggage` on every request the page makes, to every origin. A separate API origin gets a CORS preflight for those headers and must allow them: `Access-Control-Allow-Headers: traceparent, baggage`. A page that works by hand and fails under Hunt with a CORS error on its API call is this.
- **Wait on the page, not the clock.** `ctx.browser.waitFor({ text })`, `{ url }` or `{ css: 'body[data-screen="Pricing"]' }`. A fixed sleep is the main source of flaky Scenarios.
- **One browser per Scenario run**, with its own cookies. Do not log in once in a `Before` and share it.
- **Only the page's clock shifts** in the browser, from hunt 0.5.0: `Date` and `Intl`. Timers run on, and the browser expires cookies and checks certificates by real time.

- **Playwright's `goBack`** across documents hangs on a page that Chrome brings back from memory: pass `{ waitUntil: "commit" }` and wait for what the page shows.

## Time and data

- **Shifted time is for servers.** Jetlag shifts the services it started (`jetlag run --listen`), not the database: `now()` in a query stays real, so seed through the product and compare relative to real time.
- **Always `@controlled`** with `ctx.clock`. Another Scenario running while the clock is shifted fails for a reason nobody can see.
- **Database access is read-only** and Hunt refuses a role with write privileges. If `hunt db` fails on the role, fix the role, not Hunt.
- **Unique data per Scenario.** Parallel Workers share one Environment. A fixed email makes Scenarios fight over it. Where the product has tenants, give each Scenario its own.
- **A Step is ready when the product is.** What the product does in the background (events, indexes, jobs) lags behind on a busy machine: end a Given by polling the API until it is there. `--workers 8` a few times brings such races out.

## Step definitions

- **`/` and `()` in a pattern are syntax.** `print/press` means either word and `(s)` is optional. Use a regular expression when the text has them, or the Step is `undefined`.

## Process

- Do not write a Scenario from a spec you have not explored; the product is the source of truth for what is on the page.
- Do not edit `.snap` files by hand, and do not commit a run that wrote them without reading the diff.
- `hunt.toml` never holds a token or a database password: `token_env`, `url_env`.
