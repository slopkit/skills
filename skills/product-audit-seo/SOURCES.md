# Sources and research notes

These notes record the sources behind the `product-audit-seo` Checks. They are
background, not rules. All were accessed on 2026-12-06. Search engines change
their behavior; when a source and live behavior disagree, the live behavior
and the current version of the source win.

## Crawling and robots.txt

- [RFC 9309: Robots Exclusion Protocol](https://www.rfc-editor.org/rfc/rfc9309.html),
  IETF, September 2022.
  The file lives at `/robots.txt` on each host, as UTF-8 `text/plain`; a 4xx
  means "crawl anything", a 5xx means "assume complete disallow"; parsers must
  read at least 500 KiB; caches should not outlive 24 hours.
  Checks: seo-01, seo-02.
- [How Google interprets the robots.txt specification](https://developers.google.com/search/docs/crawling-indexing/robots/robots_txt),
  Google Search Central.
  Google ignores content past 500 KiB, stops crawling for 12 hours on 5xx and
  uses a cached copy for up to 30 days; rules apply per host, protocol, and
  port; `Sitemap:` takes an absolute URL and is independent of user agents;
  robots.txt controls crawling, not indexing.
  Checks: seo-01, seo-02, seo-03.
- [Block Search indexing with noindex](https://developers.google.com/search/docs/crawling-indexing/block-indexing),
  Google Search Central.
  `noindex` works through meta robots or `X-Robots-Tag`, and only when the
  page is not blocked by robots.txt; robots.txt `noindex` is not supported.
  Checks: seo-02, seo-05.
- [Google Search technical requirements](https://developers.google.com/search/docs/essentials/technical),
  Google Search Central.
  A page is eligible only if Googlebot can reach it without login, it
  returns success, and it has indexable content.
  Checks: seo-05, seo-21, seo-22.

## Sitemaps and submission

- [Build and submit a sitemap](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap),
  Google Search Central.
  50,000 URLs or 50 MB uncompressed per file, absolute URLs, `lastmod` used
  only when accurate, `priority` and `changefreq` ignored; submit through
  Search Console or a robots.txt `Sitemap:` line.
  Checks: seo-03, seo-04, seo-07.
- [Sitemaps ping endpoint is going away](https://developers.google.com/search/blog/2023/06/sitemaps-lastmod-ping),
  Google Search Central Blog, June 26, 2023.
  The ping endpoint is gone (404); `lastmod` is a crawl scheduling signal and
  must reflect significant changes, or be omitted.
  Checks: seo-04, seo-07.
- [Keeping Content Discoverable with Sitemaps in AI Powered Search](https://blogs.bing.com/webmaster/July-2025/Keeping-Content-Discoverable-with-Sitemaps-in-AI-Powered-Search),
  Bing Webmaster Blog, July 2025.
  Bing asks for a complete XML sitemap with accurate `lastmod`, referenced in
  robots.txt or submitted in Bing Webmaster Tools, alongside IndexNow.
  Checks: seo-04, seo-08, seo-09.

## Search engine accounts

- [Verify your site ownership](https://support.google.com/webmasters/answer/9008080),
  Search Console Help.
  DNS (TXT or CNAME) is the only way to verify a Domain property, which
  covers all protocols and subdomains; every method's token must stay in
  place or ownership lapses.
  Checks: seo-06.
- [Page indexing report](https://support.google.com/webmasters/answer/7440203),
  Search Console Help.
  Defines statuses such as soft 404, redirect error, blocked by robots.txt,
  and "Duplicate without user-selected canonical", and how to validate fixes.
  Checks: seo-07, seo-12, seo-21.
- [Easily verify your site in Bing Webmaster Tools by importing from Google Search Console](https://blogs.bing.com/webmaster/september-2019/Import-sites-from-Search-Console-to-Bing-Webmaster-Tools),
  Bing Webmaster Blog, updated June 2025.
  Import brings sites and sitemaps across and keeps re-validating ownership
  through the Search Console link.
  Checks: seo-08.
- [IndexNow documentation](https://www.indexnow.org/documentation),
  IndexNow.org.
  A key file of 8 to 128 characters at the host root, single GET or batch POST
  of up to 10,000 URLs; submitted URLs are shared with all participating
  engines.
  Checks: seo-09.
- [Get started with IndexNow](https://www.bing.com/indexnow/getstarted),
  Microsoft Bing.
  Steps to generate the key, host it, submit, and confirm receipt in Bing
  Webmaster Tools; Bing recommends IndexNow as its main real-time submission
  method.
  Checks: seo-08, seo-09.

## Canonical URLs, redirects, and errors

- [How to specify a canonical URL with rel="canonical" and other methods](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls),
  Google Search Central.
  Redirects are the strongest canonical signal, then `rel="canonical"`, then
  sitemaps; use absolute, self-referencing canonicals, keep methods
  consistent, link internally to the canonical, prefer HTTPS, and keep the
  canonical in the HTML source on JavaScript sites.
  Checks: seo-10, seo-11, seo-12, seo-23.
- [How HTTP status codes and network errors affect Google Search](https://developers.google.com/search/docs/crawling-indexing/http-network-errors),
  Google Search Central.
  301 and 308 are strong signals, 302 and 307 weak; Googlebot follows up to
  10 hops; 4xx pages are not indexed; a 2xx page with error content is a soft
  404.
  Checks: seo-10, seo-11, seo-21.

## Page metadata and share cards

- [Influencing your title links in search results](https://developers.google.com/search/docs/appearance/title-link),
  Google Search Central.
  Every page needs a descriptive, concise, distinct `<title>`; avoid "Home"
  and boilerplate; put the site name at one end with a delimiter.
  Checks: seo-13.
- [Control your snippets in search results](https://developers.google.com/search/docs/appearance/snippet),
  Google Search Central.
  Write unique meta descriptions per page, at least for the home page and
  popular pages; there is no length limit, but snippets are truncated.
  Checks: seo-14.
- [The Open Graph protocol](https://ogp.me/), ogp.me.
  `og:title`, `og:type`, `og:image`, and `og:url` are required; `og:image:alt`
  should accompany an image; URLs use http or https.
  Checks: seo-15.
- [Cards markup](https://developer.x.com/cards/markup), X Developer Platform.
  Card types and tags; X falls back to Open Graph for title, description, and
  image; images must be under 5 MB, JPG, PNG, WEBP, or GIF, and SVG is not
  supported. (The page blocked automated fetches; details were confirmed
  through search excerpts of the official page.)
  Checks: seo-16.
- [Define a favicon to show in search results](https://developers.google.com/search/docs/appearance/favicon-in-search),
  Google Search Central.
  One `<link rel="icon">` on the home page per host; square, at least 8x8 and
  better above 48x48; the home page and the icon must be crawlable; keep the
  URL stable.
  Checks: seo-25.

## Structured data

- [General structured data guidelines](https://developers.google.com/search/docs/appearance/structured-data/sd-policies),
  Google Search Central.
  JSON-LD is recommended; markup must describe visible content, must not
  mislead, and the page must not be blocked; validate with the Rich Results
  Test and URL Inspection.
  Checks: seo-17, seo-18, seo-19.
- [Organization structured data](https://developers.google.com/search/docs/appearance/structured-data/organization),
  Google Search Central.
  Place it on the home page or an about page with name, url, logo (at least
  112x112), and sameAs.
  Checks: seo-17.
- [Provide a site name to Google Search](https://developers.google.com/search/docs/appearance/site-names),
  Google Search Central.
  `WebSite` markup with `name`, `url`, and optional `alternateName` on the
  home page sets the site name; one per domain or subdomain.
  Checks: seo-17.
- [Software app structured data](https://developers.google.com/search/docs/appearance/structured-data/software-app),
  Google Search Central.
  Rich results need name, offers.price, and a rating or review;
  applicationCategory and operatingSystem are recommended.
  Checks: seo-18.
- [SoftwareApplication](https://schema.org/SoftwareApplication), schema.org.
  The type and its subtypes `WebApplication` and `MobileApplication`, with
  properties such as applicationCategory, operatingSystem, offers,
  downloadUrl, and softwareVersion.
  Checks: seo-18.
- [Breadcrumb structured data](https://developers.google.com/search/docs/appearance/structured-data/breadcrumb),
  Google Search Central.
  `BreadcrumbList` with at least two ordered `ListItem`s carrying position,
  name, and item.
  Checks: seo-19.

## Languages, rendering, links, and speed

- [Tell Google about localized versions of your page](https://developers.google.com/search/docs/specialty/international/localized-versions),
  Google Search Central.
  hreflang through HTML, headers, or sitemap; return links are required,
  each version references itself, URLs are fully qualified, codes are ISO
  639-1 with optional ISO 3166-1 region, and `x-default` marks the fallback.
  Checks: seo-20.
- [Understand JavaScript SEO basics](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics),
  Google Search Central.
  Rendering is queued; server-side or pre-rendering is still recommended
  because not all bots run JavaScript; only `<a href>` links are followed;
  SPAs need a real 404 or `noindex` for missing routes; a `noindex` in the
  initial HTML may stop rendering.
  Checks: seo-05, seo-21, seo-22, seo-23.
- [SEO Starter Guide](https://developers.google.com/search/docs/fundamentals/seo-starter-guide),
  Google Search Central.
  Descriptive anchor text and internal links help discovery; duplicate URLs
  waste crawling; descriptive URLs; the keywords meta tag is ignored.
  Checks: seo-11, seo-23.
- [Understanding Core Web Vitals and Google search results](https://developers.google.com/search/docs/appearance/core-web-vitals),
  Google Search Central.
  LCP within 2.5 s, INP under 200 ms, CLS under 0.1; page experience aligns
  with what core ranking systems reward; data is in the Search Console report.
  Checks: seo-24.
- [Web Vitals](https://web.dev/articles/vitals), web.dev, updated October 31,
  2024.
  Thresholds are measured at the 75th percentile of page loads, split by
  mobile and desktop; field data (CrUX, PageSpeed Insights) is needed because
  Lighthouse cannot measure INP.
  Checks: seo-24.

## Practitioner launch checklists

- [Website Launch Checklist (Pre-Launch and Post-Launch)](https://www.semrush.com/blog/website-launch-checklist/),
  Dana Nicole, Semrush.
  Launch-day items: 301 redirects for changed URLs, titles and descriptions,
  a submitted sitemap, a robots.txt without `Disallow: /`, HTTPS redirects,
  and a post-launch crawl for broken links.
  Checks: seo-02, seo-04, seo-10, seo-11, seo-23.
- [SEO checklist for launching a new website](https://hawksem.com/blog/seo-checklist-for-launching-a-new-website),
  Shire Lyon, HawkSEM, updated March 4, 2026.
  Redirect chains and loops waste crawl budget and confuse search engines;
  point every redirect straight at its final URL.
  Checks: seo-11.

## Boundaries

AI crawler user agents, `llms.txt`, and Markdown versions of docs are left to
`agent-readiness`; this file does not cite sources for them.
