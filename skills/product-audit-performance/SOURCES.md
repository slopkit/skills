# Sources and research notes

These notes record the sources behind the `product-audit-performance` Checks.
They are background, not rules. All were accessed on 2026-12-06. Thresholds
and tools change; when a source and live behavior disagree, the current
version of the source wins.

## Core Web Vitals and field data

- [Web Vitals](https://web.dev/articles/vitals), web.dev.
  The stable Core Web Vitals are LCP (2.5 s or less), INP (200 ms or less),
  and CLS (0.1 or less), judged at the 75th percentile of page loads,
  segmented by mobile and desktop. INP replaced FID as a stable vital in 2024.
  Checks: performance-01, performance-02, performance-03.
- [CrUX API](https://developer.chrome.com/docs/crux/api), Chrome for
  Developers.
  `POST https://chromeuxreport.googleapis.com/v1/records:queryRecord` with a
  Google Cloud API key; query by `origin` or `url`, optional `formFactor`
  (`PHONE`, `DESKTOP`, `TABLET`); returns p75 per metric over a 28-day
  rolling window, including TTFB; free quota of 150 queries per minute.
  Checks: performance-01, performance-02, performance-04.
- [CrUX methodology](https://developer.chrome.com/docs/crux/methodology),
  Chrome for Developers.
  Only publicly discoverable pages (200, not `noindex`) that pass an
  undisclosed popularity threshold are in the dataset; others are absent,
  so a missing record is not a pass and logged-in routes need other data.
  Checks: performance-01, performance-02.
- [PageSpeed Insights API: get started](https://developers.google.com/speed/docs/insights/v5/get-started),
  Google for Developers.
  `runPagespeed?url=` returns `loadingExperience` and
  `originLoadingExperience` (CrUX field data) and `lighthouseResult` (lab).
  The page states Google plans to stop including CrUX data in this API and
  points to the CrUX API and CrUX History API instead, so the skill prefers
  the CrUX API. A keyless call from this machine returned 429 on the
  shared quota during research.
  Checks: performance-01, performance-03, performance-04, performance-16.
- [About PageSpeed Insights](https://developers.google.com/speed/docs/insights/v5/about),
  Google for Developers.
  Field data is the previous 28 days of CrUX; lab data is for debugging and
  can differ from field data; a URL without enough data falls back to the
  origin.
  Checks: performance-01, performance-02, performance-03.
- [Time to First Byte](https://web.dev/articles/ttfb), web.dev.
  Good TTFB is 0.8 s or less, poor above 1.8 s; it covers redirects, DNS,
  connection, TLS, and request time; not a Core Web Vital but a part of LCP.
  Checks: performance-04.

## Lab data and causes

- [Lighthouse performance scoring](https://developer.chrome.com/docs/lighthouse/performance/performance-scoring),
  Chrome for Developers.
  The score weights TBT 30%, LCP 25%, CLS 25%, FCP and Speed Index 10% each;
  scores vary run to run, so treat them as a distribution.
  Checks: performance-03.
- [Lighthouse 13.0](https://developer.chrome.com/blog/lighthouse-13-0),
  Chrome for Developers, October 2025.
  Old audits were replaced by insights in the report and JSON, including
  `render-blocking-insight`, `lcp-discovery-insight`, `lcp-phases-insight`,
  `image-delivery-insight`, `use-cache-insight`, `font-display-insight`,
  `third-parties-insight`, `modern-http-insight`, `document-latency-insight`,
  `cls-culprits-insight`, `network-dependency-tree-insight`. PSI moved to
  Lighthouse 13 on 2025-10-20 (PSI release notes).
  Checks: performance-03, performance-04, performance-07 to performance-13.
- [Optimize LCP](https://web.dev/articles/optimize-lcp), web.dev.
  LCP splits into TTFB, load delay, load duration, and render delay; the LCP
  image belongs in the initial HTML, never lazy-loaded, with
  `fetchpriority="high"`; preload resources found only in CSS or JS.
  Checks: performance-04, performance-10.
- [Optimize INP](https://web.dev/articles/optimize-inp), web.dev.
  INP is input delay plus processing plus presentation delay; long tasks,
  large DOMs, and layout thrashing are the usual causes.
  Checks: performance-03, performance-05, performance-13.
- [Optimize CLS](https://web.dev/articles/optimize-cls), web.dev.
  Reserve space for images (`width`, `height`, `aspect-ratio`) and late
  content; match fallback font metrics; animate with `transform`.
  Checks: performance-09, performance-11, performance-21.
- [The Performance Inequality Gap, 2026](https://infrequently.org/2025/11/performance-inequality-gap-2026/),
  Alex Russell, November 2025.
  For a 3 s target on a 75th-percentile device and network, critical-path
  budgets are about 2.0 MiB with 0.3 MiB of JavaScript for JS-light pages and
  1.2 MiB with 0.62 MiB of JavaScript for JS-heavy ones. The numbers in
  performance-05 round these.
  Checks: performance-05.
- [Web Almanac 2025: Performance](https://almanac.httparchive.org/en/2025/performance),
  HTTP Archive, published 2026-01-15.
  48% of mobile sites pass all Core Web Vitals; 16-17% of pages lazy-load
  their LCP image; only 15% of mobile pages pass the render-blocking audit;
  `no-store` and `unload` still block bfcache on many sites.
  Checks: performance-01, performance-10, performance-12, performance-14.

## Assets, headers, and protocols

- [Learn Images](https://web.dev/learn/images/), web.dev.
  AVIF and WebP for size, `srcset` with accurate `sizes`, progressive JPEG
  fallback; late JavaScript-driven image loading hurts LCP.
  Checks: performance-09.
- [Best practices for fonts](https://web.dev/articles/font-best-practices),
  web.dev.
  WOFF2 only, a `font-display` strategy, subsetting with `unicode-range`,
  `size-adjust` to reduce shifts, preload with care.
  Checks: performance-11.
- [HTTP caching](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Caching),
  MDN.
  Versioned assets: `max-age=31536000, immutable`; HTML: `no-cache` with
  `ETag` and `Last-Modified`; always set `Cache-Control`, since heuristic
  caching reuses content unpredictably.
  Checks: performance-07.
- [Compression in HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Compression),
  MDN.
  `br` and `gzip` via `Accept-Encoding` and `Content-Encoding`; send
  `Vary: Accept-Encoding`; do not recompress images, audio, or video.
  Checks: performance-06.
- [HTTP/3](https://developer.mozilla.org/en-US/docs/Glossary/HTTP_3), MDN.
  HTTP/3 runs over QUIC and removes head-of-line blocking; servers advertise
  it with `Alt-Svc: h3=":443"` (RFC 7838).
  Checks: performance-08.
- [Back/forward cache](https://web.dev/articles/bfcache), web.dev.
  `unload` listeners and `Cache-Control: no-store` keep pages out of bfcache;
  use `pagehide` and reserve `no-store` for sensitive pages.
  Checks: performance-14.
- [Loading third-party JavaScript](https://web.dev/articles/optimizing-content-efficiency-loading-third-party-javascript),
  web.dev.
  Measure third-party cost in Lighthouse and DevTools; load with `defer` or
  `async`, preconnect, lazy-load embeds, remove what adds little value.
  Lighthouse flags third-party main-thread blocking of 250 ms or more.
  Checks: performance-12, performance-13.

## Budgets and keeping it fast

- [Performance budgets 101](https://web.dev/articles/performance-budgets-101),
  web.dev.
  Combine quantity budgets (bytes, requests) with timing budgets; set them
  per page type; enforce them in the build with Lighthouse CI or size tools;
  keep measuring real users after launch.
  Checks: performance-05, performance-15, performance-16.
- [Lighthouse CI: getting started](https://github.com/GoogleChrome/lighthouse-ci/blob/main/docs/getting-started.md),
  GoogleChrome.
  `lhci autorun` with assertions in `lighthouserc`; failed assertions fail
  the build; a `|| echo` in the job hides failures.
  Checks: performance-15.
- [Size Limit](https://github.com/ai/size-limit), Andrey Sitnik.
  Fails CI when a JavaScript bundle passes a size or time limit; fits
  libraries and apps.
  Checks: performance-15, performance-20.

## APIs, CLIs, libraries, and perceived speed

- [Monitoring distributed systems](https://sre.google/sre-book/monitoring-distributed-systems/),
  Google SRE book.
  Latency is a golden signal; track it as a histogram, not an average, and
  separate successful from failed requests; one backend's p99 becomes the
  frontend's median.
  Checks: performance-17.
- [npm pack](https://docs.npmjs.com/cli/v11/commands/npm-pack), npm Docs.
  `--dry-run` reports without writing a tarball. Verified locally that
  `npm pack --dry-run --json` returns `size`, `unpackedSize`, `entryCount`,
  and the file list.
  Checks: performance-19.
- [Bundlephobia](https://bundlephobia.com/), Bundlephobia.
  Reports a package's cost in a frontend bundle. Verified locally that
  `https://bundlephobia.com/api/size?package=<pkg>@<version>` returns `size`,
  `gzip`, `dependencyCount`, `hasJSModule`, `hasSideEffects`.
  Checks: performance-20.
- [Response times: the 3 important limits](https://www.nngroup.com/articles/response-times-3-important-limits/),
  Nielsen Norman Group.
  0.1 s feels instant, 1 s keeps the flow of thought, 10 s is the limit of
  attention; show progress past 1 s and a percent-done past 10 s.
  Checks: performance-18, performance-21.
- [Skeleton screens 101](https://www.nngroup.com/articles/skeleton-screens/),
  Nielsen Norman Group.
  No indicator under 1 s; skeletons for full-page loads of 1 to 10 s;
  spinners for single modules; progress bars past 10 s; skeletons do not
  replace real speed work.
  Checks: performance-21.

## Books and other literature

- *High Performance Web Sites*, Steve Souders, O'Reilly, 2007.
  Front-end rules on compression, caching headers, and render-blocking resources.
  Checks: performance-06, 07, 12.
- [*High Performance Browser Networking*](https://hpbn.co/), Ilya Grigorik,
  O'Reilly, 2013.
  Latency, TLS, and HTTP/2 multiplexing.
  Checks: performance-08.
- *Systems Performance*, second edition, Brendan Gregg, Addison-Wesley, 2020;
  [The USE Method](https://www.brendangregg.com/usemethod.html).
  Latency distributions and the USE method: utilization, saturation, and errors per resource.
  Checks: performance-17, 22.
