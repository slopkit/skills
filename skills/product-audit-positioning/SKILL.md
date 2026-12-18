---
name: product-audit-positioning
description: Use when auditing whether a product's public face says clearly what it is, who it is for, and why it beats the alternatives — landing page hero, value proposition, primary call to action, product visuals, honest proof and testimonials, comparison and alternatives pages, FAQ and objections, pricing page clarity, one-liner and naming consistency across site, repository, package registry, and socials, logo, favicon, brand kit, landing mobile rendering, domain and email, localized landing and prices for non-English markets. Part of product-audit; also runs on its own.
license: EUPL-1.2
---

# Product audit: positioning

This Category checks whether the product's public face makes its value
obvious: the landing page says in plain words what the product is, who it is
for, and what outcome they get; it shows the real product; its proof is
honest; it answers why this over the alternatives and the common objections;
the pricing page lets a buyer decide; and the name and one-liner match on every
surface. It also covers brand assets, the landing page on a phone (its speed belongs to
`performance`), and the domain and email the product speaks from. The frame is April Dunford's
positioning: competitive alternatives, differentiated capabilities, value,
best-fit customers, market category. Meta tags, Open Graph tags, and
site-wide search performance belong to `seo`. Plain-text facts for AI answers
belong to `agent-readiness`. README, getting started, and docs belong to
`onboarding-docs`. Launch channels, social presence, and directories belong to
`launch-distribution`. Privacy, terms, and the legal side of refunds belong to
`trust-legal`. For non-English markets this Category checks the localized
landing, the language switch, and local prices; `hreflang` and indexing of
translated pages belong to `seo`, translated docs to `onboarding-docs`.
Words follow `product-audit/GLOSSARY.md`; sources are in
[SOURCES.md](SOURCES.md).

## Inputs

- The Product Profile: type (open source, commercial, internal, hybrid),
  stage (pre-launch, launched, growing), audience, repository path, and public
  URLs (landing, pricing, docs, app, repository, package registry pages,
  social accounts).
- The Goals, when known. They decide which call to action is right.
- On a re-run, the previous Findings for this Category. Set `previousStatus`
  on each Finding from them.

Run on its own, build a short Profile first (see "On its own").

## Checklist

Fetch each page once and keep it: `curl -sSL https://<site>/ -o landing.html`.
If the body is an empty app shell, render it with a headless browser
(`agent-browser`, Playwright) when one is available, or mark text Checks
`unknown`. "Hero" is the first screen: the H1, the line under it, and the
buttons, at 1280x800 and at 375x812. "Public" means open source, commercial,
or hybrid with a public site. Quote the exact strings you judge.

| ID | Check | Applies to | How to verify |
|---|---|---|---|
| positioning-01 | The hero says what the product is in plain words: a known market category, qualified if needed ("open source feature flags for mobile apps"), no slogan-only headline, no internal jargon | public | Quote the H1 and subhead. Pass if a stranger could name the category from those two lines alone; fail on a slogan, a metaphor, or an undefined product term |
| positioning-02 | The hero or the next section names who it is for: a role, team, or situation, not "everyone" or "teams of all sizes" | public | Quote the line that names the audience; fail when none exists in the first two screens (Moore, *Crossing the Chasm*) |
| positioning-03 | The page states the outcome the product delivers, tied to what it does differently, and backs claims with specifics rather than "fast", "powerful", "seamless" | public | List every adjective claim in the first two screens; pass when the main claim names a concrete result or number and how the product gets there |
| positioning-04 | One primary call to action in the hero, labelled with a specific verb that fits the stage (pre-launch: join waitlist; open source: install or star; commercial: start trial or sign up; sales-led: book a demo), plus at most one lighter secondary; nothing (popup, carousel, splash) blocks it | public | Quote the button labels; `curl -sSIL -o /dev/null -w '%{http_code} %{url_effective}\n'` each target; fail on "Learn more" or "Get started" with no object, a broken target, or a stage mismatch |
| positioning-05 | The page shows the real product within the first two screens: a current screenshot, a short demo video, a runnable code sample, or a live demo; abstract art only for pre-launch or invisible infrastructure | public | Name the visual and its source file; compare a screenshot with the live app or current UI; stock photos or mockups of a UI that does not exist fail |
| positioning-06 | Every proof is real and verifiable: testimonials carry a real name, role, and company; logos are actual users; numbers (stars, downloads, users, uptime) match their source; no invented, AI-written, or undisclosed insider quotes | public | For each number, run its source (`gh api repos/<o>/<r> --jq .stargazers_count`, `curl -sSL https://api.npmjs.org/downloads/point/last-month/<pkg>`); list each quote and logo and ask the owner which are customers who agreed to be quoted |
| positioning-07 | Some proof exists and sits next to the claim it supports: a quote, case study, notable user, benchmark with method, or usage number | launched, growing | Find at least one proof item tied to the main value claim; fail when the page has none, or only a generic logo strip far from any claim |
| positioning-08 | The page answers "why this over the alternatives", naming the real alternatives buyers consider, including the status quo (spreadsheets, scripts, doing nothing) | public | Quote the section; fail when no alternative is named anywhere on the landing or a linked page. Ask the owner which alternatives come up in real deals or issues (Moore, *Crossing the Chasm*) |
| positioning-09 | In a crowded market, comparison or "alternatives to X" pages exist; every claim about a competitor is accurate, dated, and links to the competitor's own docs or pricing | public, when 08 names named competitors | Find `/vs/`, `/compare`, `/alternatives` pages; spot-check two competitor claims against their live pages; an undated or wrong claim fails |
| positioning-10 | An FAQ or objections section answers the top doubts for this audience: price, lock-in and data export, migration, security, maintenance and bus factor for open source, license | public | List the questions on the page; compare with the objections the owner and the issue tracker report (`gh issue list --search "pricing OR license OR migrate"`) |
| positioning-11 | A pricing page exists, is linked from the main navigation, and loads without a login | commercial, hybrid | Find the nav link in `landing.html`; `curl -sSIL https://<site>/pricing` returns 200 |
| positioning-12 | The pricing page shows prices (or representative examples for custom pricing), plan names a buyer can self-select from, the limits that decide the plan, and what is free | commercial, hybrid | Quote each plan name, price, and its deciding limits; "Contact us" as the only price for self-serve plans fails |
| positioning-13 | The pricing page says how to buy and the risk terms: trial length and whether a card is needed, cancellation, refund policy, currency and tax, and the path for enterprise or invoices | commercial, hybrid | Find each term on the pricing page or its FAQ; name the missing ones; check the checkout or sign-up link resolves |
| positioning-14 | For open core and hosted open source, the free versus paid line is stated the same way on the landing, pricing page, and README | hybrid | Quote the free/paid boundary from each surface; fail on contradictions (a feature called free in one place and paid in another) |
| positioning-15 | One one-liner across surfaces: the landing H1 or subhead, the repository description, the package registry description, and the social bios say the same thing about category and audience | public | `gh repo view <o>/<r> --json description,homepageUrl` (or `glab repo view`); `npm view <pkg> description homepage`, `curl -sSL https://pypi.org/pypi/<pkg>/json` (`.info.summary`); social bios from public pages or the owner; quote each and mark the differences (Ries & Trout, *Positioning*) |
| positioning-16 | The product name is spelled and cased the same everywhere, old names are gone, and the domain and handles match the name | public | Grep `landing.html`, the README, manifests, and registry pages for variants of the name; compare repository name, package name, domain, and handles |
| positioning-17 | Positioning is written down: alternatives, differentiated capabilities, value, best-fit customers, and market category, and the landing claims trace to it | all | Look for a positioning or messaging doc in the repository or wiki; otherwise ask the owner to state the five parts and compare them with the hero (Dunford, *Obviously Awesome*) |
| positioning-18 | A logo exists as SVG (or a large PNG) in light and dark variants, and the site serves a square favicon of 48 px or more | public | Find logo files in the repository or site; read `<link rel="icon">` in `landing.html` and `curl -sSIL` it; check its size with `file` or `identify` |
| positioning-19 | A designed social image exists and is used where the product is shared outside the site: the repository social preview and social profile banners. Open Graph tags belong to `seo` | public | `gh api graphql -f query='{repository(owner:"<o>",name:"<r>"){usesCustomOpenGraphImage openGraphImageUrl}}'`; ask the owner for social banners |
| positioning-20 | A brand or press page or folder offers logo files, the name's correct spelling, the one-liner, a short boilerplate, screenshots, and a press contact | launched, growing; public | Look for `/brand`, `/press`, `/media`, or a `brand/` folder; list which parts exist |
| positioning-21 | The landing page works on a phone: a `viewport` meta tag, no horizontal scroll at 375 px, readable text, and the hero call to action visible without scrolling | public | Read `<meta name="viewport">` in `landing.html`; in a headless browser at 375x812, compare `document.documentElement.scrollWidth` with `innerWidth` and screenshot the first screen |
| positioning-22 | Retired: landing page speed moved to `performance-02` | — | Do not report |
| positioning-23 | The product lives on its own domain (or a clear path or subdomain of its company), served over HTTPS, with apex and `www` resolving to one canonical host | public | `curl -sSIL http://<domain>/`, `https://www.<domain>/`; both end at one HTTPS URL; a free-host subdomain for a commercial product fails |
| positioning-24 | Public contact email uses the product's domain, and that domain can send mail: MX, SPF, and DMARC exist | commercial, hybrid; open source with a domain | Find contact addresses in `landing.html` and the README; `dig +short MX <domain>`, `dig +short TXT <domain>`, `dig +short TXT _dmarc.<domain>`; a gmail.com contact fails |
| positioning-25 | A visitor can see who is behind the product: company or maintainer names, an about page or section, and a way to reach a person | public | Find the about page, team or maintainer names, and the contact path; fail when the site is anonymous |
| positioning-26 | Internal products have one page (portal entry, wiki page, or README top) that says what the tool is, which teams it is for, and how to get access | internal | Ask the owner for the page; read it and quote the three parts |
| positioning-27 | Each market the Goals target has a landing hero, pricing page, and sign-up path in its language, written or reviewed by a fluent speaker; no page with translated navigation around an English body | public, only when the Goals or Profile name non-English markets; `na` otherwise, citing the Profile | List locale paths or subdomains; `curl -sSL` each localized landing and pricing page; quote the H1 next to the English one; flag English paragraphs in a localized body. Ask the owner who reviewed the copy |
| positioning-28 | The visitor chooses the language: every landing page links to its other language versions, labelled in their own language (not flags); the site may suggest one from `Accept-Language` but never forces it by IP address, and remembers the choice | same as 27 | Read the switcher in `landing.html`; compare `curl -sSIL -H 'Accept-Language: de-DE' https://<site>/` with no header; a forced redirect with no visible way back fails |
| positioning-29 | Prices appear in the currency of each target market (fixed local prices, or a stated conversion), checkout charges the currency shown, and consumer prices include taxes where the law requires it (EU consumers: the total price with VAT) | commercial, hybrid; only when the Goals name markets outside the price's currency or EU consumers | Fetch the pricing page per locale and quote the currency and tax wording; grep the billing code for per-currency prices (Stripe `currency_options`, `adaptive_pricing`) or a converter; ask the owner what checkout charges |
| positioning-30 | The positioning names one beachhead segment the product sets out to win first, not several markets at once | stage pre-launch or launched | Read the written positioning (17) and the landing: is one segment named first, with proof aimed at it? Ask the owner which segment they would give up last. (Moore, *Crossing the Chasm*) |

Notes:

- Judge copy as a first-time visitor from the audience in the Profile, not
  as the team. When a Check is a judgment, quote the strings and say which
  pass condition they miss.
- Pre-launch products: 07, 09, and 20 are often `na` or low impact; 04
  must point at a waitlist or early access, not a sign-up that does not exist.
- Internal products: everything but 17 and 26 is usually `na`; cite the
  Profile type.
- A fabricated testimonial, logo, or metric (06) is `impact: high`: it can
  break consumer-protection law and costs trust when found.

## Beyond the checklist

The checklist is the floor. Use your own knowledge of positioning, copywriting,
and developer and B2B marketing to look further: a category the audience does
not search for, a hero that sells a feature the best-fit customer does not
care about, a page that tries to serve three audiences at once, a demo that
skips the differentiating part, pricing metrics that punish the best
customers, stale screenshots after a redesign, a changelog that contradicts
the landing, a second product page that cannibalises the first. Report each
as an extra Finding with IDs `positioning-x1`, `positioning-x2`, and so on,
with the same evidence rules.

## Open Questions

Typical facts only the owner has:

- Who are the happiest customers or users today, and what were they using
  before?
- Which alternatives come up when people evaluate the product, and which ones
  does it lose to?
- Which testimonials, logos, and numbers are real, and which people and
  companies agreed to be named?
- What are the social accounts, package names, and old product names, if any?
- What is the stage, and what should a first visitor do next: install, sign
  up, join a waitlist, star, or talk to sales?
- For commercial products: are prices decided, is there a trial, and what is
  the refund policy?
- Who owns the domain and the mail setup, and where are the brand files?
- Which non-English markets or currencies do the Goals target, and who
  reviews copy in each language?

## Fix Context

Ask a question only when a Check it names failed. Ask open-ended:

- Tell me about the best customer you have today: who they are, what they
  used before, why they chose this product, and what they would miss most if
  it vanished. (01 to 03, 08, 17)
- When someone decides against the product, what do they pick instead and
  what reason do they give? Which competitors do you never actually meet?
  (08, 09, 10)
- What proof do you have that is real and may be quoted: names, companies,
  numbers, case studies, and who gave permission? What may not be shown?
  (06, 07)
- What should a first-time visitor do next, and what happens after they
  click? What do you want that number to be in three months? (04, 11 to 13)
- How were prices and plans decided, who can change them, and what terms
  (trial, refund, tax, invoices) are already promised in contracts or the
  terms of service? (12, 13, 14)
- Who writes and approves public copy, and is there a voice, a name style, or
  wording that is off limits? (01 to 03, 15, 16)
- How is the site built and deployed: framework, repository, hosting, who can
  merge, and how a change reaches production? (04, 05, 11, 21)
- Where do the logo, design files, and screenshots live, who made them, and
  can an agent export new sizes or must a designer? (05, 18 to 20)
- Who controls the domain, DNS, mail provider, repository settings, package
  registry, and social accounts, and which of those may an agent change?
  (15, 16, 19, 23, 24)
- For each target market: who writes and reviews the copy, which proof and
  prices are local, and what the payment provider can charge in that
  currency? Which markets would you rather leave in English? (27 to 29)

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

When run without the orchestrator:

1. Build a short Profile from the repository and public URLs: type, stage,
   audience, landing, pricing, repository, package registry, socials. Ask the
   owner for what you cannot find.
2. Ask the Goals: what they want in the next one to three months, and what a
   first visitor should do.
3. Audit every Check above, plus your own `x` Findings.
4. Load the `grilling` skill (see `product-audit` for how to install it) and
   grill the Open Questions, then the Fix Context for every failed Check.
5. Print the JSON in the Return format, then one Fix Prompt built from
   `product-audit/fix-prompt-template.md`, items in priority order. For copy
   rewrites, have the Fix Prompt load `write-tech-landing` by name when it is
   installed, and run its grill on the value tree before any copy changes.

Never change the product during the audit.
