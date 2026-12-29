# Hunt reference

## `hunt.toml`

```toml
features = "features"
steps = ["steps/**/*.ts"]
runtime = ["node"]            # or ["bun"], ["deno", "run", "-A"]
workers = 1
# step_timeout_secs = 30
# artifacts = ".hunt/runs"

[browser]                     # agent-browser; flags pick the Browser Host
adapter = "agent-browser"     # or "playwright" (the project's own) with engine = "chromium", "firefox" or "webkit"
args = ["--headed"]           # e.g. ["--cdp", "9222"]

[snapshots]
media = ".hunt/media"
tolerance_percent = 0.0

[server]                      # hosted service
url = "https://hunt.example.com"
project = "shop"
token_env = "HUNT_TOKEN"      # the token is read from the variable, never written in the file

[data_sources.app]            # read-only Postgres, MySQL or MariaDB (by URL scheme)
url_env = "APP_DATABASE_URL"
```

The Step Host loads `node_modules/@slopkit/hunt/dist/host.js`: the product needs `@slopkit/hunt` installed (`npm install --save-dev @slopkit/hunt`).

## Step definitions

```ts
import { Given, When, Then, Before, After, Serializer, hideKeys, ClockDriver, type Context } from "@slopkit/hunt";

Given("an Account {string}", async (ctx: Context, name: string) => {
  const res = await ctx.fetch(`${process.env.APP_URL}/api/accounts`, {
    method: "POST", body: JSON.stringify({ name }),
  });
  ctx.state.account = await res.json();
});
```

| Need | API |
|---|---|
| Shared state, one Scenario | `ctx.state`, `ctx.scenario.{name,tags,runId}`, `ctx.log(msg)` |
| HTTP to the product | `ctx.fetch` (adds `traceparent` and `baggage`); plain `fetch` does not, so Stubs and coverage miss it |
| Browser | `ctx.browser.open/click/fill/text/waitFor/press/eval/screenshot/snapshot/vitals/a11y`; targets are CSS or `{role,name}`, `{label}`, `{text}`, `{placeholder}`, `{testid}` |
| Window, dark mode | `ctx.browser.emulate({viewport?: {width, height}, scale?, colorScheme?})`, for the rest of the Scenario (from hunt 0.7.0) |
| Frames, routes, console errors, elements in shadow roots | `const page = await ctx.browser.playwright<Page>()`: Playwright's `Page` of the same tab (from hunt 0.7.0). Needs `playwright-core` in the project, a Node Step Host and the `agent-browser` adapter; Hunt opens and closes the browser |
| Screen | `ctx.screen(name, state?, {mask?, full?, compare?})` |
| Snapshots | `ctx.expect(v).toMatchSnapshot(name?)`, `.toMatchInlineSnapshot()` |
| Stubs | `ctx.stub({host, method?, path?: {exact}\|{prefix}, headers?, priority?, respond: {status, json, headers?} \| handler: "handlers/x.ts" \| {module, env, mode}})`, `ctx.stubCalls({host, path})` |
| Clock | `ctx.clock.shift("15d")`, `shiftTo(iso, {freeze})`, `advance("1h")`, `freeze()`, `reset()` |
| Database | `ctx.db.query(sql, params?)`, `ctx.db.source("name").query(...)`; parameters are `$1` on Postgres, `?` on MySQL and MariaDB |
| Hooks | `Before(fn)`, `After(fn)`; one that throws fails the Scenario (`After` from hunt 0.7.0); `ctx.scenario.tags` has `exploration` in `hunt explore` |

Patterns are Cucumber Expressions (`{string}`, `{int}`, `{float}`, `{word}`) or regular expressions. A doc string, then a data table, are appended to the function's arguments. Return a value from a Step to see it in `hunt explore`.

Decoy Handler (a Workers-style module run by Decoy; `env.decoy.ruleId` is the Rule):

```ts
export default {
  async fetch(request: Request, env: { limit?: number }) {
    return Response.json({ error: { type: "card_error", code: "card_declined" } }, { status: 402 });
  },
};
```

## Commands

| Command | Use |
|---|---|
| `hunt list [FEATURE[:LINE]...] [--tags EXPR]` | Features, Scenarios, Steps, expanded Outlines |
| `hunt steps` | the Step definitions that are loaded |
| `hunt explore STEP... [--save FILE --name NAME] [--json]` | Exploration; Steps as arguments or lines on stdin; exit 0 pass, 1 fail, 2 bad input; `--save` refuses to overwrite |
| `hunt run [FEATURE[:LINE]...] [-t EXPR] [--workers N] [-u] [--ci] [--format text\|json\|message] [--messages FILE]` | run Scenarios: all, or those of a directory, a Feature, a line or an Examples row |
| `hunt db [name]` | check the Data Source role |
| `hunt serve`, `hunt upload [RUN]` | the hosted service and sending a run to it |
| `hunt run --map` | Mapping Run: one Worker, writes `map.json` with the functions each Step's requests ran (needs Stalker Sensors and rat, `[mapping]` in `hunt.toml`) |
| `hunt select --diff BASE...HEAD [--out FILE]`, then `hunt run --scenarios-from FILE` | pick the Scenarios a change can affect from the latest Mapping Run index; `@smoke` always runs, unmapped or shared code falls back to the full suite |
| `-C DIR`, `--runtime "bun"` | before the command: another project directory, or another Step Host runtime |

| Run | New Snapshot | Mismatch |
|---|---|---|
| `hunt run` | written | fails |
| `hunt run -u` | written | replaced |
| `hunt run --ci` | fails | fails |

## Environment

| Variable | Meaning |
|---|---|
| `DECOY_URL` | Decoy control API, for `ctx.stub` |
| `HUNT_JETLAG_URLS`, `HUNT_JETLAG_TARGET` | Jetlag API URLs (one per shifted service) and Target (default `child`) |
| `HUNT_TOKEN` | hosted service token (read-write to upload; the viewer token only reads) |
| `HTTPS_PROXY`, `NODE_USE_ENV_PROXY=1`, `NODE_EXTRA_CA_CERTS` | route `ctx.fetch` through Decoy; `decoy run -- hunt run` sets them |

Sibling CLIs (`decoy`, `jetlag`) are not bundled with Hunt: the Environment runs them. The product's side of Stubs and Clock Shifts is in the Decoy and Jetlag READMEs.

In GitLab CI, include the component `$CI_SERVER_FQDN/slopkit/hunt/hunt@<version>` instead of writing jobs: it selects and runs Scenarios on merge requests, posts the Run Overview as a note, uploads `main` runs and runs the full suite nightly (hunt `docs/ci.md`).
