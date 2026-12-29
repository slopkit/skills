---
name: hunt
description: Use when writing, changing, running or debugging end-to-end tests for a product that uses SlopKit Hunt — `.feature` files, `@slopkit/hunt` Step definitions, `hunt.toml`, `hunt run`, `hunt explore`, Snapshots and Screens, Stubs for third parties (Decoy), Clock Shifts (Jetlag), read-only database checks, or a Hunt run that fails in CI.
license: EUPL-1.2
---

# SlopKit Hunt

Hunt runs Gherkin Scenarios against a deployed, running product. Steps are TypeScript (`@slopkit/hunt`) in a Step Host (node, bun or deno). Runs produce Snapshots, Screens and an Experience Map. Use the product's `CONTEXT.md` words in Features; Hunt's own terms are Feature, Scenario, Step, Screen, Screen State, Snapshot, Stub, Clock Shift, Exploration, Baseline.

Checkout wins if this skill drifts: `docs/*.md` and `CONTEXT.md` in the `slopkit/hunt` repo. Step API, `hunt.toml` and CLI flags are in [reference.md](reference.md); read [pitfalls.md](pitfalls.md) before the first run against a real product.

## Loop

1. **Explore first.** Do not write a Scenario you have not seen pass. Run the Steps once, with a one-off setup:

```console
$ hunt explore 'Given an Account "Grace"' 'When I open the pricing page' 'Then I see the "Pricing" Screen'
```

   `?` on a line means no Step definition matches: write it. Each Step prints what it returned. Nothing is recorded. For a browser look, use `agent-browser` (load its `core` skill) before you write the Step that clicks.
2. **Write the Feature** in `features/<capability>.feature`. One Feature per user-facing capability, named in product language ("Trial expiry", not "billing cron"). Scenario names state one behavior. Steps say what the user or business sees, never selectors, URLs or SQL.
3. **Write or reuse Step definitions.** Run `hunt steps` first and reuse. A new Step is one reusable, parameterized line (`{string}`, `{int}`), not a Scenario in disguise. Put state in `ctx.state`; it lives for one Scenario.
4. **Run.** `hunt run features/<capability>.feature:12` (the Scenario at that line, from hunt 0.7.0), then the Feature, then the whole suite, then `hunt run --ci`.
5. **Promote** a working Exploration with `hunt explore ... --save features/<name>.feature --name "<Scenario name>"`, then tidy the Feature by hand.

## Writing Scenarios

- Given sets up the world (Stubs, data, clock), When is one user action, Then is what is visible or stored. Keep Scenarios under ten Steps.
- Tag by risk, not by owner: `@smoke` (fast, safe on production), `@prod-safe`, `@controlled`. Select with `-t "@smoke and not @slow"`.
- `@controlled` on the Scenario, Rule or Feature when it holds the whole Environment, for example any Clock Shift. It runs alone, after the running Scenarios finish. Do not tag everything: it serializes the run.
- A Step that keeps state outside Hunt (a shared row, a fixed port, a fixed email address) must be made parallel-safe, or its Scenario tagged `@controlled`. Generate unique values per Scenario (`ctx.scenario.traceId`-based emails).
- Two Scenarios (or Outline rows) with the same name cannot share a Snapshot: name them differently.

## Screens and Snapshots

- A Step that reaches a place in the product declares it: `await ctx.screen("Pricing", "trial expired", { mask: [".date", ".email"] })`. That is what puts it on the Experience Map and takes the screenshot Snapshot. Wait for the page first (`ctx.browser.waitFor`). A screenshot alone is not a Screen.
- Mask what changes on every run (dates, emails, ids) so the pixels stay the same. Prefer masks over a looser `tolerance_percent`. When the layout itself moves on every run, `{ compare: false }` (from hunt 0.7.0) keeps the Screen and its screenshot without a Snapshot; then a Step has to assert what matters on it.
- Data Snapshots, `await ctx.expect(value).toMatchSnapshot("name")`: for a payload, a row set, a list. Use an inline Snapshot, `toMatchInlineSnapshot()`, only for a small value that reads well in the Step file, and see the pitfalls on `await` and one value per call site.
- Hide volatile fields once, with `Serializer(hideKeys(["id", "created_at"]))`, not per call.
- Never accept a Snapshot update you have not read. `hunt run -u` rewrites whatever the run produced; read the `git diff` of `__snapshots__/*.snap` and look at the changed images before you commit. Only the Reference Environment updates Snapshots.

## Third parties, time, data

- **Stubs** for payments, email, SMS, OAuth: `await ctx.stub({ host, method, path, respond })` in a Given Step. It is a Decoy Rule that answers only this Scenario's requests and is removed when it ends. Use `handler` (a module) when the answer depends on the request. Assert on `ctx.stubCalls({ host, path })` when the Then is "the provider was called once". The Environment must run through Decoy and propagate `baggage`; a request without it gets no Stub (Decoy answers 502).
- **Clock** `ctx.clock.shift("15d")` makes every Clock Driver (Jetlag, a product "set time" endpoint) move together, and Hunt resets it at the end of the Scenario. Tag the Scenario `@controlled`. The browser's pages move too (`Date` and `Intl`, from hunt 0.5.0); the database's `now()` does not, and cookies keep real time.
- **Database** checks use `ctx.db.query(sql, params)`: read-only by design, a role with `SELECT` only, one statement. Never try to seed or clean up through it. Create data through the product (UI or API), the way a user would.

## Running and reading failures

```console
$ hunt run --workers 4            # parallel Step Hosts; @controlled still runs alone
$ hunt run -u                     # write new Snapshots, replace changed ones (Reference Environment only)
$ hunt run --ci                   # a new Snapshot is a failure too; use in CI
$ hunt run --messages run.ndjson  # Cucumber Messages next to the normal output
$ hunt upload                     # send the newest run to the hosted service
```

- A failure prints the Step, the error and, for a Snapshot, a diff. A screenshot mismatch names the percentage and a diff image; open it (and the `.hunt/runs/<run>/<Scenario>/` screenshots) before you decide whether the product or the Baseline is wrong.
- A Step or `After` hook that fails with the browser open leaves `failed.png` (from hunt 0.7.0): the output names the file. Look at it before you change a wait or a selector.
- `unverified` means the Baseline image is not on this machine, so the changed screenshot could not be compared. It fails the Step (from hunt 0.5.0; older versions let it pass). Configure `[server]` in `hunt.toml` and `HUNT_TOKEN` so the run fetches Baseline images.
- `undefined` Steps need a definition, `ambiguous` ones have two: make the patterns distinct.
- With the hosted service, `hunt upload` prints a Run Overview image URL. Paste its Markdown in the merge request description; reviewers read the before and after thumbnails there.
- Decide per failure: product bug (fix the product, keep the Scenario), intended change (read the diff, `-u`, commit the `.snap` files in the same merge request as the product change), flaky wait (replace sleeps with `waitFor` on text or `data-screen`, never `setTimeout`).

## Done when

The new Scenario passes with `--workers 4` and then `--ci`, the `.snap` files and `features/` are committed, the Step names read as the product's words, and any Stub or Clock Shift is cleaned up by Hunt (no `After` hook of your own).
