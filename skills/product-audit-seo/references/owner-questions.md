# Owner questions: product-audit-seo

Open Questions settle `unknown` Checks. Fix Context questions go to the grill
for failed Checks.

## Open Questions

Typical facts only the owner has:

- Is the domain in Google Search Console and Bing Webmaster Tools, as which
  property type, and who are the verified owners?
- What does the Page Indexing report show for the pages that matter most?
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
- seo-25: Where do the brand assets live and who owns them?
