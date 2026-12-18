---
name: product-audit-performance
description: Use when auditing how fast a product feels and stays — Core Web Vitals (LCP, INP, CLS) from CrUX field data and Lighthouse lab runs, TTFB, page weight and JavaScript budgets, images, fonts, compression, caching headers, HTTP/2 and HTTP/3, CDN, render-blocking and third-party scripts, a performance budget in CI, API p95 latency, CLI startup time, package install and bundle size, skeletons and optimistic UI; or when someone asks "is our site slow" or "why does the app feel sluggish". Part of product-audit; also runs on its own.
license: EUPL-1.2
---

# Product audit: performance

This Category checks how fast the product feels and whether it stays fast:
real-user Core Web Vitals first, then lab runs, then the causes (bytes,
images, fonts, headers, protocols, render-blocking and third-party code), the
guard that keeps it fast (a budget in CI, a trend over time), and the
equivalents for APIs, CLIs, and libraries. It owns every speed Check in the
audit. Uptime, alerting, and incident response belong to
`release-reliability`; how search engines rank or index pages belongs to
`seo`; whether the landing page renders on a phone belongs to `positioning`.
Words follow `product-audit/GLOSSARY.md`; sources are in
[SOURCES.md](SOURCES.md).

## Inputs

- The Product Profile: type, hosted or distributed (or both), stage,
  audience, repository path, and public URLs. Ask for the key routes: the
  landing page, a docs page, and the two or three app routes users spend the
  most time on.
- On a re-run, the previous Findings for `performance`, to set
  `previousStatus` and to compare numbers.

Run on its own, build that short Profile first (see "On its own").

## Checklist

**Field data first.** It is what users feel. Query the CrUX API when a key is
in the environment (never print it):

```console
$ curl -sS -X POST "https://chromeuxreport.googleapis.com/v1/records:queryRecord?key=$CRUX_API_KEY" \
    -H 'Content-Type: application/json' -d '{"origin":"<site>","formFactor":"PHONE"}' \
  | jq '.record.metrics | map_values(.percentiles.p75)'
```

Use `"url"` instead of `"origin"` for one page. A 404 means the page or
origin is below the CrUX traffic threshold or not publicly indexable: record
that, do not treat it as a pass. Without a key, the PageSpeed Insights API
works keyless on a small shared quota and often answers 429; its
`loadingExperience` holds the same CrUX data, `lighthouseResult` the lab run.
If neither answers, ask the owner for a key or a Search Console Core Web
Vitals export.

**Lab data second**, when Chrome and `npx` are available: run
`npx lighthouse <url> --only-categories=performance --output=json --output-path=lh-N.json --chrome-flags=--headless`
three times per route (mobile is the default) and take the median. Lab
numbers explain causes; they never turn a field fail into a pass. Lighthouse
13 reports causes as insights (`render-blocking-insight`,
`lcp-discovery-insight`, `image-delivery-insight`, `use-cache-insight`,
`third-parties-insight` and others); read them from `audits` in the JSON.

**Hosted** means the product serves web pages or an API; **public** means
those pages are reachable without login; **web app** means users work in a
browser UI after sign-in; **distributed** means users install a CLI, library,
or app. `<site>` is the canonical origin.

| ID | Check | Applies to | How to verify |
|---|---|---|---|
| performance-01 | Field Core Web Vitals pass for the origin on phones at the 75th percentile: LCP 2.5 s or less, INP 200 ms or less, CLS 0.1 or less | hosted, public, stage launched | CrUX API (`origin`, `PHONE`) or PSI `originLoadingExperience`; repeat with `DESKTOP`; quote the three p75 values and the collection period |
| performance-02 | The same three thresholds pass per key route: landing, a docs page, and the key app routes, not just the origin average | hosted, public or web app | CrUX API with `url` per route; for routes below the CrUX threshold or behind login, use the owner's real-user data (owner question) or record lab values as evidence, not a pass |
| performance-03 | A mobile lab run of each key route has LCP under 2.5 s, TBT under 200 ms, and CLS under 0.1 (median of three) | hosted | Lighthouse as above on each route; quote `largest-contentful-paint`, `total-blocking-time`, `cumulative-layout-shift` numericValues; for routes behind login, ask how to get a test account or record `unknown` |
| performance-04 | Server response is fast from more than one place: TTFB 0.8 s or less at p75 in the field, and HTML is not slower than that from a second region | hosted | CrUX `experimental_time_to_first_byte` p75; `curl -sS -o /dev/null -w 'dns %{time_namelookup} tls %{time_appconnect} ttfb %{time_starttransfer}\n' <url>` five times from here; PSI `document-latency-insight` as a second vantage point; ask the owner for synthetic checks in other regions |
| performance-05 | Page weight and JavaScript fit a budget on the landing and the heaviest app route: about 2 MiB transferred and 300 KiB of compressed JavaScript for a content page, about 1.2 MiB and 600 KiB for a JS-heavy app shell | hosted | Lighthouse `total-byte-weight` and `resource-summary` (script transfer size); check the bundler output for per-route code splitting; quote the numbers against the budget |
| performance-06 | Text responses are compressed with `br` or `gzip`, with `Vary: Accept-Encoding`; images, video, and archives are not compressed again | hosted | `curl -sS -o /dev/null -D - -H 'Accept-Encoding: br, gzip' <url>` on HTML, the main JS and CSS, and an API JSON response; check `content-encoding` and `vary` (Souders, *High Performance Web Sites*) |
| performance-07 | Caching headers are explicit and right: hashed static assets carry `Cache-Control: max-age=31536000, immutable`; HTML uses `no-cache` (or a short `max-age`) with an `ETag` or `Last-Modified`; no response relies on heuristic caching | hosted | `curl -sSI` on the HTML, a hashed JS file, a CSS file, an image, and a font; `curl -sSI -H 'If-None-Match: <etag>' <url>` returns 304; Lighthouse `use-cache-insight` (Souders, *High Performance Web Sites*) |
| performance-08 | Pages and assets are served over HTTP/2 or HTTP/3 from a CDN or edge cache close to users | hosted | `curl -sS -o /dev/null -w '%{http_version}\n' <url>`; `curl -sSI <url> \| grep -iE 'alt-svc\|server\|via\|x-cache\|cf-cache-status\|age'`; read the deploy config; Lighthouse `modern-http-insight` (Grigorik, *High Performance Browser Networking*) |
| performance-09 | Images use modern formats (AVIF or WebP), responsive `srcset` and `sizes`, explicit `width` and `height` (or `aspect-ratio`), and `loading="lazy"` only below the fold | hosted, public or web app | Grep `<img` and `<picture>` in the HTML and templates; `curl -sSI` large images for `content-type` and `content-length`; Lighthouse `image-delivery-insight` and `cls-culprits-insight` |
| performance-10 | The LCP element is discoverable in the initial HTML: an LCP image has its URL in the markup, is never lazy-loaded, and carries `fetchpriority="high"` or a preload | hosted, public | Find the LCP element in `lcp-discovery-insight` and `lcp-phases-insight`; grep its tag in `curl -sSL <url>` output |
| performance-11 | Fonts are WOFF2, subset to the scripts used, few in number, with `font-display` set and fallback metrics (`size-adjust` or similar) so the swap does not shift layout | hosted, public or web app | Grep `@font-face` in CSS for `format`, `font-display`, `unicode-range`, `size-adjust`; count font requests; Lighthouse `font-display-insight` |
| performance-12 | No render-blocking resources beyond a small critical CSS: head scripts are `defer`, `async`, or modules; non-critical CSS is not blocking | hosted | Read `<head>` in `curl -sSL <url>`; Lighthouse `render-blocking-insight` and `network-dependency-tree-insight` (Souders, *High Performance Web Sites*) |
| performance-13 | Every third-party script is known, earns its cost, and loads late: async or deferred, embeds (video, chat, maps) behind a click or a facade, total third-party main-thread time under 250 ms | hosted, public or web app | List third-party origins from the HTML and Lighthouse `third-parties-insight`; quote transfer size and main-thread time per origin; ask the owner which are required |
| performance-14 | Public pages are eligible for the back/forward cache: no `unload` handlers and no `Cache-Control: no-store` on non-sensitive HTML | hosted, public | `curl -sSI <url> \| grep -i cache-control`; `grep -rn "unload" <src>`; DevTools Application > Back/forward cache test when a browser is available |
| performance-15 | A performance budget runs in CI and fails the build on regression: Lighthouse CI assertions, `size-limit`, or bundler size limits, with the limits written down | hosted web, distributed library or CLI | Find `lighthouserc.*`, `.size-limit.*`, `performance.maxAssetSize`, `bundlesize`, or a size step in the CI config; check it is required, not `allow_failure` or `\|\| true` |
| performance-16 | Speed is tracked over time: real-user metrics (the `web-vitals` library or an RUM vendor) or CrUX History, looked at after releases | hosted, stage launched | Grep for `web-vitals`, `onLCP`, `onINP`, or an RUM snippet; ask the owner where the trend lives and when it was last checked |
| performance-17 | API latency is measured as a distribution: p95 (and p99) per key endpoint is known, has a target, and is split by success and error | hosted with an API | Ask the owner for the dashboard and the current p95; grep for histogram metrics (`_bucket`, `histogram`, `Summary`) in the service code; time a few public calls with `curl -w '%{time_total}'` (Gregg, *Systems Performance*) |
| performance-18 | The CLI starts fast: `--version` and `--help` return in well under 1 s on a warm machine, and the common command gives feedback within 1 s | distributed CLI | `hyperfine '<cli> --version'` or `for i in 1 2 3 4 5; do /usr/bin/time -f %e <cli> --version; done`; read the entry point for eager imports |
| performance-19 | The install is lean: the published package ships only runtime files, has few dependencies, and its size is known | distributed | `npm pack --dry-run --json \| jq '.[0] \| {size, unpackedSize, entryCount}'`; read `files` or `.npmignore`; `npm ls --all --omit=dev \| wc -l`; for binaries, the release asset sizes |
| performance-20 | A library's cost in a user's bundle is small and tree-shakeable: ESM build, `sideEffects` declared, no heavy dependency for a small feature | distributed library for the browser | `curl -sS 'https://bundlephobia.com/api/size?package=<pkg>@<version>' \| jq '{size, gzip, dependencyCount, hasJSModule, hasSideEffects}'`; read `exports`, `module`, `sideEffects` in `package.json` |
| performance-21 | The app feels fast while it waits: full-page loads of 1 to 10 s show a skeleton, module loads a spinner, waits over 10 s a progress indicator; frequent actions update optimistically; nothing jumps when data arrives | web app, desktop or mobile app | Open the key routes in a headless browser with network throttling and screenshot the first second; grep for skeleton, suspense, and optimistic update patterns; ask the owner which actions feel slow |
| performance-22 | Each resource the service depends on (CPU, memory, disk, network, connection pools) has utilization, saturation, and errors monitored, so a slowdown can be located | hosted | Ask for the infrastructure dashboard and check each resource has all three signals; look for exporters or agents in the deploy config. Fail when only request latency is watched. (Gregg, *Systems Performance*) |

Notes:

- Pre-launch products have no field data: 01, 02, 04 (field part), and 16 are
  `na` with the stage as evidence; the lab Checks still apply.
- Internal products behind login are not in CrUX: 01 is `na`, 02 needs the
  owner's real-user data or becomes `unknown`.
- A field fail on 01 or 02 for the landing page is `impact: high` for a
  public product that depends on sign-ups.

## Beyond the checklist

The checklist is the floor. Use your own knowledge of web and systems
performance to look further: redirect chains before the first byte, a cookie
banner or A/B test script that delays the LCP, a hydration cost that dwarfs
the HTML, client-side data waterfalls, oversized JSON payloads, missing
pagination, N+1 queries behind a slow endpoint, cold starts on serverless
routes, a service worker that slows first loads, a huge DOM, layout thrashing
in long lists, desktop and mobile apps with slow cold launch. Report each as
an extra Finding with ID `performance-x1`, `performance-x2`, and so on, with
the same evidence rules.

## Open Questions

Typical facts only the owner has:

- Is there a CrUX API or PageSpeed Insights key, or access to the Search
  Console Core Web Vitals report? Where is it stored?
- Which routes matter most to users and revenue, and how can an agent reach
  the ones behind login?
- Where do real-user performance numbers and API latency dashboards live, and
  what targets were set?
- Which regions and devices do most users come from?
- Which third-party scripts are contractually or commercially required?

## Fix Context

Ask a question only when a Check it names failed. Ask open-ended:

- Walk me through how a page reaches the user today: framework, rendering
  mode, build, hosting, CDN, and who can change each. (01 to 05, 08, 12)
- What do you already know about the slow parts, what has been tried, and
  what happened to the numbers after? (01 to 05, 17, 18)
- How are images, fonts, and other static assets produced and served, and
  who owns the design that decides them? (07, 09 to 11)
- Who added each third-party script, what does it pay for, and who must sign
  off before one is removed, delayed, or replaced? (13)
- How do headers and caching get set (framework, proxy, CDN rules), and what
  must never be cached? (06, 07, 14)
- What does CI look like, how long may it take, and how would the team want
  to hear that a change made things slower? (15, 16)
- How is the API deployed and observed, which endpoints carry the most
  traffic, and what latency do clients or contracts expect? (17)
- How is the CLI or package built and published, which dependencies are
  load-bearing, and what would break for users if the entry point changed?
  (18 to 20)
- Which moments in the app do users complain about waiting for, and how does
  the UI handle a slow or failed save today? (21)

<!-- fragment:audit_finding_format -->
## Return format

Return one JSON object and nothing after it. The `product-audit` orchestrator
merges it into `audit.json`; when you run on your own, you read it back to the
owner. Words follow `product-audit/GLOSSARY.md`.

```json
{
  "category": "seo",
  "skill": "product-audit-seo",
  "summary": "Two sentences: the state of this Category for this product.",
  "findings": [
    {
      "id": "seo-03",
      "check": "robots.txt does not block pages that should rank",
      "status": "fail",
      "evidence": [
        { "kind": "url", "ref": "https://example.org/robots.txt", "excerpt": "Disallow: /" }
      ],
      "impact": "high",
      "effort": "S",
      "blocks": ["seo-07"],
      "fix": "Allow crawling of public pages; keep /admin disallowed."
    }
  ],
  "openQuestions": [
    {
      "id": "seo-q1",
      "checks": ["seo-07"],
      "question": "Is the domain verified in Google Search Console, and which pages does it report as not indexed?",
      "why": "Coverage data is only in Search Console."
    }
  ],
  "fixContextQuestions": [
    {
      "id": "seo-fc1",
      "checks": ["seo-03"],
      "question": "Walk me through how a change to robots.txt reaches production today, and who can approve it."
    }
  ],
  "followUps": ["What another pass could settle with the answers above."]
}
```

- `status` is `pass`, `fail`, `na`, or `unknown`. Every Check in your
  checklist appears once. `na` names the Product Profile fact that rules the
  Check out. `unknown` has an Open Question that would settle it.
- `evidence` is required for `pass`, `fail`, and `na`. `kind` is `file`
  (path and line), `url`, `command` (what you ran), or `owner` (an answer from
  the grill). `excerpt` is the part that settles the Check, not a summary.
- `impact` is `high`, `medium`, or `low` for this product and its Goals
  (Nielsen, "Severity Ratings for Usability Problems").
  `effort` is `S` (under an hour), `M` (a day), or `L` (more). Set both only
  on `fail` and `unknown`.
- `blocks` lists Check ids that cannot pass until this one does.
- `fix` is one sentence of what to change. Do not change anything: the audit
  reads, it never writes to the product.
- `openQuestions` ask for facts only the owner has: accounts, dashboards,
  intent, people. Never ask for what a file, a URL, or a CLI can tell you.
- `fixContextQuestions` are open-ended. Ask how things work, who owns them,
  what has been tried, and what is off limits, so an agent can fix every
  failed Check without coming back. Ask one only when a related Check failed.
- Never put a secret in any field. Record that a credential exists and where
  it lives, never its value.
<!-- /fragment:audit_finding_format -->

## On its own

Without the orchestrator:

1. Build a short Product Profile from the repository and the public URLs:
   type, hosted or distributed, stage, audience, key routes. Ask the owner for
   what is missing.
2. Ask the Goals: what speed means for the product in the next one to three
   months, hard dates, and what is out of scope.
3. Run every Check and look beyond the checklist. Read only; change nothing.
4. Grill the Open Questions and then the Fix Context with the `grilling`
   skill (see `product-audit` for how to load it) until no Finding is
   `unknown` or the owner accepts it as unknown.
5. Print the Findings in the Return format, then one Fix Prompt built from
   `product-audit/fix-prompt-template.md`, items in priority order: field
   Core Web Vitals fails on the landing and key routes first, then the cause
   each one points to (LCP discovery, render-blocking, third parties, bytes),
   then headers and protocols, then the CI budget that keeps the fix.
