---
name: product-audit-seo
description: Use when auditing a product's search engine readiness — robots.txt, XML sitemaps, Google Search Console and Bing Webmaster Tools, IndexNow, canonical URLs and redirects, titles and meta descriptions, Open Graph and X cards, structured data, hreflang, 404 handling, JS-only rendering, internal links, Core Web Vitals, and favicons in results; or when someone asks "why are we not on Google" or "is our SEO set up". Part of product-audit; also runs on its own.
---

# Product audit: SEO

This Category checks whether search engines can crawl, index, and present the
product's public site well: crawl rules, sitemaps, search engine accounts,
canonical URLs and redirects, page metadata, share cards, structured data,
language variants, error handling, rendering, internal links, page speed
signals, and the favicon. It does not judge what the pages say:
landing copy, value proposition, and pricing belong to `positioning`. Rules
for AI crawlers (GPTBot, ClaudeBot and the like), `llms.txt`, and Markdown
versions of docs belong to `agent-readiness`; this Category only checks that
robots.txt does not block ordinary search crawlers. Words follow
`product-audit/GLOSSARY.md`. Sources for every Check are in
[SOURCES.md](SOURCES.md).

## Inputs

From the orchestrator:

- the Product Profile: type, stage, audience, repository path, public URLs
  (site, docs, blog, app, each language version);
- on a re-run, the previous Findings for `seo`, to set `previousStatus`.

Run on its own, build that short Profile first (see "On its own").

In the table, **public** means the product has a site meant to be found in
search: type open source, commercial, or hybrid with a public URL. An internal
product with no public pages gets `na` on every Check except seo-05 (its hosts
must stay out of the index). `<site>` is the canonical origin, such as
`https://example.com`.

## Checklist

| ID | Check | Applies to | How to verify |
|---|---|---|---|
| seo-01 | robots.txt is served at the host root as `text/plain` with status 200 (or a deliberate 404), never 5xx, and stays under 500 KiB | public | `curl -sSI <site>/robots.txt`; repeat for every public host (docs, blog subdomains) since each host needs its own |
| seo-02 | robots.txt does not block pages meant to rank, nor the CSS, JS, images, or favicon they need; no `Disallow: /` for `User-agent: *` on production | public | `curl -sSL <site>/robots.txt`; read each group; check the paths of the home page, docs, pricing, and assets against the rules |
| seo-03 | robots.txt lists every sitemap with an absolute `Sitemap:` URL | public | `curl -sSL <site>/robots.txt \| grep -i '^sitemap:'`; the URLs resolve with 200 |
| seo-04 | The XML sitemap is valid and lists only canonical, absolute `https` URLs that return 200 and are indexable; under 50,000 URLs and 50 MB per file (else a sitemap index); `lastmod` is true or omitted | public | `curl -sSL <sitemap> \| xmllint --noout -`; sample 20 `<loc>` URLs with `curl -sSIL`; compare `lastmod` with git history or page dates; find the generator in the repo |
| seo-05 | No stray `noindex`: public pages carry no `noindex` in meta robots or `X-Robots-Tag`; staging, preview, and internal hosts are `noindex` or behind auth | all | `curl -sSI <url> \| grep -i x-robots-tag`; `curl -sSL <url> \| grep -io '<meta[^>]*robots[^>]*>'`; repeat on preview and staging hosts from deploy config |
| seo-06 | The site is verified in Google Search Console, ideally as a Domain property via DNS TXT, and the verification token is still in place | public | Owner question: which property type, which method, who are the owners; if HTML tag or file, `curl` the home page or token file |
| seo-07 | Sitemaps are submitted in Search Console and the Page Indexing report shows no unexplained errors on important pages (server error, redirect error, soft 404, blocked by robots.txt, noindex) | public, stage launched | Owner question or a screenshot or export of the Sitemaps and Page Indexing reports |
| seo-08 | The site is verified in Bing Webmaster Tools (import from Search Console is fine) with sitemaps submitted | public, stage launched or launching | Owner question; `curl -sSL <site> \| grep -i msvalidate` or `curl -sSI <site>/BingSiteAuth.xml` for the meta tag or file methods |
| seo-09 | IndexNow is set up where content changes often: a key file is served and new or changed URLs are submitted on publish | public with a blog, docs, or changelog that updates weekly or more | Find the key in the repo or CI (`grep -ri indexnow`); `curl -sS <site>/<key>.txt` returns the key; the publish job calls an IndexNow endpoint |
| seo-10 | One canonical origin: `http` redirects to `https`, `www` and apex resolve to one, each in a single permanent (301 or 308) hop; the certificate is valid | public | `curl -sSIL http://<domain>/`, `curl -sSIL http://www.<domain>/`, `curl -sSIL https://www.<domain>/`; count hops and status codes |
| seo-11 | URL variants (trailing slash, `index.html`, letter case, tracking parameters) redirect or canonicalize to one URL, and moved pages 301 to their new home with no chains or loops | public | `curl -sSIL <site>/docs` and `<site>/docs/`, `<site>/index.html`; check old URLs from git history or the redirect config |
| seo-12 | Every indexable page has one self-referencing, absolute `rel="canonical"` in the initial HTML that matches the sitemap and internal links | public | `curl -sSL <url> \| grep -io '<link[^>]*canonical[^>]*>'` on home, docs, pricing, blog post; exactly one per page |
| seo-13 | Each page has a unique, descriptive `<title>` with the site name at one end; the home page is not titled "Home" | public | Fetch home and 5-10 key pages; list titles; flag duplicates, empties, and boilerplate; check the layout or head component in the repo |
| seo-14 | The home page and key pages have unique meta descriptions that summarize the page | public | `curl -sSL <url> \| grep -io '<meta[^>]*name="description"[^>]*>'` on the same pages; flag missing and duplicated text |
| seo-15 | Key pages carry Open Graph `og:title`, `og:type`, `og:url`, and `og:image`, with an absolute image URL that returns 200 with an image content type, plus `og:image:alt` | public | grep `og:` tags; `curl -sSI <og:image>`; check size and that the image is not blocked by robots.txt |
| seo-16 | X card tags are present: `twitter:card` set (usually `summary_large_image`), falling back to Open Graph for title and image; the image is JPG, PNG, WEBP, or GIF under 5 MB, not SVG | public | grep `twitter:` tags; `curl -sSI <image>` for `content-type` and `content-length` |
| seo-17 | The home page has valid JSON-LD for `Organization` (name, url, logo, sameAs) and `WebSite` (name, url, optional alternateName), matching what the page shows | public | Extract `<script type="application/ld+json">` blocks, parse with `jq`, check types and properties; ask the owner for a Rich Results Test run when it cannot be reached |
| seo-18 | The product page has `SoftwareApplication` (or `WebApplication`, `MobileApplication`) markup with name, offers, applicationCategory, and operatingSystem; ratings appear only if real and shown on the page | public, the product is software | Same extraction on the product or home page; compare any `aggregateRating` with visible reviews |
| seo-19 | Pages two or more levels deep (docs, blog) have `BreadcrumbList` markup that matches the visible breadcrumb or path | public with docs or a blog | Extract JSON-LD on a nested docs page; check `position`, `name`, `item` |
| seo-20 | Language versions use `hreflang` with self-references, return links on every version, absolute URLs, valid codes, and an `x-default` | public with two or more languages | grep `hreflang` in HTML, `Link` headers, or the sitemap; check the set is identical on each version |
| seo-21 | A missing URL returns 404 or 410, not 200 with an error page (soft 404), and the 404 page links back into the site | public | `curl -sS -o /dev/null -w '%{http_code}\n' <site>/no-such-page-$RANDOM`; repeat under `/docs/` and `/blog/`; in a SPA, check the not-found route |
| seo-22 | Indexable content is in the server response: the HTML from `curl` holds the title, main heading, body text, canonical, and links, without running JavaScript | public | `curl -sSL <url>` on home and a docs page; check for the H1 and a sentence of body text; find the rendering mode (SSR, SSG, SPA) in the repo |
| seo-23 | Key pages are reachable through plain `<a href>` links from the home page within a few clicks, with descriptive anchor text and no broken internal links | public | Read the nav and footer in the repo or HTML; follow links from home with `curl`; list sitemap URLs that nothing links to; a link checker if one is installed |
| seo-24 | Core Web Vitals pass at the 75th percentile on mobile: LCP within 2.5 s, INP within 200 ms, CLS within 0.1 | public, stage launched | Field data from the Search Console Core Web Vitals report or PageSpeed Insights (owner question if you cannot reach it); without field data, record lab results from Lighthouse as evidence, not a pass |
| seo-25 | The home page declares a favicon with `<link rel="icon">`; the file is square, at least 48x48, served with 200, crawlable, and on a stable URL | public | `curl -sSL <site> \| grep -io '<link[^>]*icon[^>]*>'`; `curl -sSI <icon>`; check robots.txt does not block it |

## Beyond the checklist

The checklist is the floor. Use your own knowledge of search to look further
on this product: duplicate docs on two hosts, versioned docs competing with
each other, paginated or faceted URLs that explode the crawl, a status or app
subdomain leaking into the index, images without `alt`, a blog on a separate
platform with its own robots rules, PDFs without `X-Robots-Tag`, or a recent
domain move. Report each as an extra Finding with ID `seo-x1`, `seo-x2`, and
so on, with the same evidence rules.

## Open Questions

Typical facts only the owner has:

- Is the domain in Google Search Console and Bing Webmaster Tools, as which
  property type, and who are the verified owners?
- What does the Page Indexing report show for the pages that matter most, and
  what does the Core Web Vitals report say for mobile?
- Which pages should rank and for which searches, and which hosts or paths
  should stay out of search?
- Are there older domains, paths, or a previous site whose URLs still get
  traffic or links?
- Which languages and regions does the product serve, now and in the next
  three months?

## Fix Context

Ask a question only when one of the Checks it names failed.

- seo-01 to seo-05: Walk me through how robots.txt, the sitemap, and robots
  meta tags are produced today and how a change reaches production. Who
  approves it, and what must never be crawled?
- seo-06 to seo-09: Who controls DNS for the domain, through which provider,
  and which tools, CLIs, or MCP servers can an agent use for DNS, Search
  Console, and Bing Webmaster Tools? What has been tried with these accounts
  before?
- seo-10, seo-11, seo-21: Where do redirects and error pages live today
  (framework, CDN, proxy, hosting config), and what changed in the URL
  structure over the product's life?
- seo-12 to seo-20: How are page heads, share images, and structured data
  generated, and who decides titles, descriptions, and images? What brand or
  legal limits apply to them?
- seo-22, seo-23: How does the site render today, why was that chosen, and
  what would a change to the rendering or navigation have to keep working?
- seo-24: What is known about the slow parts of the site, what has been tried,
  and which third-party scripts are off limits to remove?
- seo-25: Where do the brand assets live and who owns them?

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
- `impact` is `high`, `medium`, or `low` for this product and its Goals.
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
   type, stage, audience, hosts, languages. Ask the owner for what is missing.
2. Ask the Goals: what search should bring in the next one to three months,
   hard dates, and what is out of scope.
3. Run every Check and look beyond the checklist. Read only; change nothing.
4. Grill the Open Questions and then the Fix Context with the `grilling`
   skill (see `product-audit` for how to load it) until no Finding is
   `unknown` or the owner accepts it as unknown.
5. Print the Findings in the Return format, then one Fix Prompt built from
   `product-audit/fix-prompt-template.md`, items in priority order:
   `Disallow: /` or `noindex` on production first, then verification and
   sitemaps, then canonical URLs and redirects, then metadata and polish.
