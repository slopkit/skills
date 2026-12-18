---
name: product-audit-launch-distribution
description: Use when auditing how people hear about a product and keep hearing about it — launch plan by stage, waitlist and email capture, Show HN, Product Hunt, subreddits, Lobsters, dev.to, niche newsletters, awesome-lists, directories and marketplaces, package registry metadata, repository topics and description, CHANGELOG and release notes, launch post, demo video, social accounts, press kit, launch timing, the ongoing distribution loop, content plan, comparison and review-site presence, integration listings, and repurposing launch content. Part of product-audit; also runs on its own.
license: EUPL-1.2
---

# Product audit: launch and distribution

This Category asks how people first hear about the product and how they keep
hearing about it: the launch plan for each stage (pre-launch, launch day,
after), the channels it uses and their rules, the listings where people search
(registries, marketplaces, directories, awesome-lists, repository metadata),
the changelog and release notes that give each release a reason to be shared,
and the loop that keeps distribution going after launch day. It leaves the
landing page copy, value proposition, and pricing to `positioning`; search
engine indexing, meta tags, and Open Graph on the site to `seo`; the
community's own channels (forum, Discord, contributing, response times) to
`community`; version numbers, tags, and the release pipeline to
`release-reliability`; and measuring where signups came from to
`analytics-feedback`. Here a changelog is checked as something users read,
not as a release mechanism.

A launch is not one event. Most first launches get little attention; plan to
launch again with each meaningful release, in each community the audience
belongs to.

## Inputs

- The Product Profile: type (open source, commercial, internal, hybrid),
  stage (idea, pre-launch, launched, mature), audience (developers, end-users,
  businesses, internal), repository path, public URLs (landing, docs, app,
  blog, changelog, registry pages), and known accounts (social, Product Hunt,
  newsletter tool) without credentials.
- On a re-run, the previous Findings for this Category; set `previousStatus`.

Run on its own, build a short Profile first (see "On its own").

## Checklist

Fetch each public URL once with `curl -sSIL <url>` and `curl -sSL <url>`, and
reuse the output. Read the repository metadata with `gh` or `glab` when they
are authenticated. Stage matters here: an `idea` product fails nothing about
launch day, and an `internal` product is audited only on the Checks that name
it. Never post, submit, subscribe, or sign up anywhere during the audit.

| ID | Check | Applies to | How to verify |
|---|---|---|---|
| launch-distribution-01 | A written launch plan exists with a goal (awareness, signups, design partners, stars), a date or window, the channels in order, who posts where, and what happens in the weeks after launch day | pre-launch, launched with a launch or relaunch in the Goals | Look for `docs/launch*`, `LAUNCH.md`, an issue or milestone; else ask the owner. A plan that ends on launch day fails. (Weinberg & Mares, *Traction*) |
| launch-distribution-02 | Before launch, the public site captures interest: a waitlist or email signup that works and says what people will get and when | pre-launch with a public URL | `curl -sSL <landing>` for a `<form>`, an `action` URL, or an embed of the email tool; confirm the action host answers `curl -sSI`. Do not submit it. |
| launch-distribution-03 | An email list or newsletter exists for launched products, signup is reachable from the site and docs, and the list was mailed within its stated cadence (release notes, monthly, launch-only) | launched, mature; not internal | Signup link on landing, blog, docs; a public archive URL (Buttondown, Substack, Ghost, Mailchimp archive) and the date of the last issue; else ask the owner for the last send date. |
| launch-distribution-04 | The product is ready for Show HN: something people can run or try now without signup or email, not a landing page, waitlist, or minor version bump; a draft title says plainly what it is with no superlatives; the maker can answer comments the first hours | open source, developer tools, anything people can try, before an HN post | Try the README quick start or demo URL without an account. Read the draft title and first comment if they exist. Fail a plan that posts a waitlist as Show HN. |
| launch-distribution-05 | Earlier launches are known and recorded: where the product was posted, when, and what happened, so a relaunch builds on it and respects relaunch limits | launched, mature | `curl -s 'https://hn.algolia.com/api/v1/search?query=<domain or name>&tags=story'` (look at `title`, `points`, `created_at`); `curl -sSIL https://www.producthunt.com/products/<slug>`; ask the owner for subreddits and newsletters. Missing records fail; a Product Hunt relaunch within two months needs a significant update. |
| launch-distribution-06 | A Product Hunt launch, when planned, has its assets ready: name (40 chars), tagline (60 chars, no hype), description (500 chars), 240x240 logo, at least three 1270x760 gallery images, a demo video, a maker comment, up to three launch tags, and co-makers with accounts created beforehand | end-users, businesses, developer tools planning Product Hunt; `na` when the owner ruled it out | Ask for the draft or the scheduled launch page; count characters and image sizes from files in the repo or the draft. Check the launch is scheduled for a day the team can cover 12:01 AM to midnight Pacific. |
| launch-distribution-07 | No launch material asks for upvotes, vote rings, booster comments, paid engagement, or mass DMs; it asks people to try it and give feedback | all with launch material | `git grep -niE 'upvote\|vote for us\|support us on (product hunt\|hn)'` over docs, README, drafts, and email templates; read the launch-day message drafts. Any upvote ask fails with impact high: it can get the post removed. |
| launch-distribution-08 | Community channels are chosen where the audience already is, and each one's rules are recorded: target subreddits with their self-promotion rules and promo-thread days, Lobsters only through an established member (new users cannot post self-promo or `show` for 70 days; self-promo under a quarter of a member's activity), dev.to posts that carry the full content, and only communities the team already takes part in | launched, pre-launch with a plan; developers and end-users | Read the plan for named channels and rules; ask who has accounts with history in each. A plan that posts the same link to many communities at once fails. |
| launch-distribution-09 | Niche newsletters, podcasts, and publications that reach the audience are listed with how each accepts submissions, and at least the best fits were pitched or are scheduled | launched, pre-launch with a plan | Ask for the list; check the product's mentions with `curl -s 'https://hn.algolia.com/api/v1/search?query=<name>'` and the owner's records. A list without a pitch angle per outlet is a partial fail. |
| launch-distribution-10 | The product is listed in the relevant awesome-lists and curated lists, following each list's contributing rules | open source, developer tools, launched | `gh search code '<repo-url or name>' --filename README.md` or search the specific lists the owner names; read each list's `contributing.md` for criteria (age, stars, format). |
| launch-distribution-11 | The product has complete listings in the directories and marketplaces where its audience searches (alternativeTo and similar for alternatives, the editor or browser extension marketplace, app stores, integration marketplaces of the platforms it plugs into) | launched, mature; not internal | `curl -sSIL` the listing URLs the owner or docs give; check each listing names the current version, links the site, and shows screenshots. Name directories that fit but have no listing. |
| launch-distribution-12 | Every published package has complete registry metadata: description, keywords, homepage, repository, and bug tracker (npm); summary, readme, keywords, classifiers, and `project_urls` with Homepage, Documentation, Repository, Issues, Changelog (PyPI); description, keywords, categories, homepage, repository (crates.io) | open source, hybrid, anything with a published package | `curl -s https://registry.npmjs.org/<pkg>/latest \| jq '{description,keywords,homepage,repository,bugs}'`; `curl -s https://pypi.org/pypi/<pkg>/json \| jq '.info\|{summary,keywords,classifiers,project_urls}'`; `curl -s -A product-audit https://crates.io/api/v1/crates/<crate> \| jq '.crate\|{description,keywords,categories,homepage,repository}'`. Compare with the manifest in the repo: the published copy is what users see. |
| launch-distribution-13 | Extension and app marketplace manifests carry listing metadata: icon (VS Code: PNG at least 128x128), banner color, display name, keywords within the limit (VS Code: 30), categories, repository, a README written for the listing, and a `CHANGELOG.md` | products shipped as editor, browser, or platform extensions or apps | Read `package.json` (`icon`, `galleryBanner`, `displayName`, `keywords`, `categories`, `repository`), `manifest.json`, or the store listing URL. |
| launch-distribution-14 | The repository is findable: a one-line description, a homepage URL, and topics (up to 20, lowercase and hyphens) that name the problem, language, and ecosystem | open source, hybrid with a public repo | `gh repo view <owner>/<repo> --json description,homepageUrl,repositoryTopics`; GitLab: `glab api projects/<url-encoded path> \| jq '{description,topics,web_url}'`. Empty topics or no homepage fail. |
| launch-distribution-15 | The repository has a custom social preview image (1280x640, under 1 MB, readable on dark and light backgrounds), so shared links do not show only the owner's avatar | open source, hybrid with a public GitHub repo | `gh repo view <owner>/<repo> --json usesCustomOpenGraphImage,openGraphImageUrl`. Site-wide Open Graph tags belong to `seo`. |
| launch-distribution-16 | A changelog users can read exists: newest first, every release with an ISO date, changes grouped (Added, Changed, Deprecated, Removed, Fixed, Security), an Unreleased section, breaking changes and deprecations called out, and not a dump of commit messages | launched, mature; internal with other teams as users | `ls CHANGELOG* HISTORY* NEWS*` or the changelog URL; compare the newest entry with `gh release list --limit 1` or `git describe --tags --abbrev=0`. The writing itself can be fixed with the `write-tech-changelog` skill. |
| launch-distribution-17 | Each release has human release notes where users look (forge Releases page, changelog page, in-app "what's new"), with the user-visible change first; generated notes are grouped by label | launched, mature with versioned releases | `gh release view <latest> --json body,publishedAt`; `glab release view <latest>`; check `.github/release.yml` for categories when notes are generated. A release with an empty body or only a commit list fails. |
| launch-distribution-18 | Notable releases are announced beyond the repo: a post, the newsletter, and social accounts, so each release is a small relaunch | launched, mature; not internal | Compare the last three notable release dates with blog, newsletter archive, or social post dates; ask the owner where the last release was announced. |
| launch-distribution-19 | A launch post exists or is drafted: the story, the problem, why now, what it does with a concrete example, what comes next, and how to try it; it is linked from the site and the launch posts | pre-launch with a date, launched | Find it on the blog or as a draft; `curl -sSL <post>` for links back to the product and the try-it path. The writing can be fixed with the `write-tech-blog-post` skill. |
| launch-distribution-20 | A short demo (video or GIF) shows the product working, sits in the README and on the launch page, and passes the screenshot test: someone understands the product from it alone | all public; not idea | `grep -niE '\.(gif\|mp4\|webm)\|youtube\|vimeo\|loom\|asciinema' README*`; `curl -sSL <landing>` for `<video>` or an embed. |
| launch-distribution-21 | Social accounts are claimed on the networks the audience uses, with one consistent handle, linked from the site footer and the repo, and each profile links back; founders' personal accounts are active where they speak for the product | launched, pre-launch with a date; not internal | `curl -sSL <landing> \| grep -oE 'https://(x\|twitter\|bsky\|mastodon\|linkedin\|youtube\|github)[^"]+' \| sort -u`; compare handles; ask the owner which handles are reserved but unused. |
| launch-distribution-22 | A press or brand kit is public: logos (SVG and PNG, light and dark), product screenshots, a short and a long description, founder names, and a press contact | commercial, hybrid, or any product courting press or partners; launched or with a launch date | `curl -sSIL <landing>/press` and `/brand`, `/media`; footer links. Fail if journalists or partners would have to email for a logo. |
| launch-distribution-23 | The launch date avoids conflicts: major holidays in the core market, big platform or industry events that drown the news, the team's travel, and other launches; someone is present for the first hours and the audience's peak time | pre-launch with a date, any planned relaunch | Ask for the date and team availability; check it against the Goals' hard dates and the audience's main region. |
| launch-distribution-24 | An ongoing distribution loop runs after launch: a content cadence (posts or videos at a steady rhythm on questions the audience asks), syndication to the communities where readers are, and integrations or partners that bring users | launched, mature; not internal | Read dates from the blog feed (`curl -sSL <blog>/rss.xml` or `/feed`) for the last 90 days; an integrations or partners page; ask the owner what brought the last 50 users. No post in 90 days fails for products whose Goals include growth. (Weinberg & Mares, *Traction*) |
| launch-distribution-25 | An internal product is announced to the people who should use it: an announcement in the company's channels, a page in the internal docs or tool catalog, and release notes where its users look | internal; `na` otherwise | Ask where it was announced and where colleagues find it; check the internal catalog entry or wiki page the owner names. |
| launch-distribution-26 | A written content plan backs the loop in 24: the audience questions it answers (from support, issues, sales calls, search queries), formats, a cadence the team can keep for a year, an owner per piece, and where each piece is distributed | launched, mature with growth in the Goals; not internal | Look for `docs/content*`, an editorial calendar, or a content issue board; else ask the owner. Compare the last ten posts with the plan's topics. Fail on a cadence with no topics, or topics that answer no question the audience asks. |
| launch-distribution-27 | Comparison and alternatives content (the pages `positioning-09` checks) reaches the places buyers compare: alternatives directories, a claimed and current profile on the review sites the audience reads (G2, Capterra for business software), and community threads asking for alternatives, answered by a team member who says so | public in a crowded market; launched, mature | `curl -sSIL` the alternatives and review-site profile URLs the owner gives; note the claimed status and the date of the newest review. Ask how the team answers "alternatives to X" threads; undisclosed answers fail. |
| launch-distribution-28 | Every integration the docs list has a listing in that platform's marketplace or partner directory, the integration page links to it, and the partner mentions the product where it lists partners. Extends 11 | products with integrations or plugins for other platforms | List integrations from the docs; for each, `curl -sSIL` the marketplace listing (Slack, Zapier, Vercel, Shopify, an IDE marketplace) and check version, screenshots, and a link back. Name integrations with no listing. |
| launch-distribution-29 | Launch content is reused: the launch post and demo feed docs, the newsletter, short clips, and talks, and cross-posts point back to the original (`canonical_url` on dev.to; a `noindex` term with syndication partners that republish whole posts) | launched, mature; not internal | Compare the launch post with later posts, docs pages, and videos. `curl -sSL <cross-post> \| grep -io '<link rel="canonical"[^>]*>'` on each cross-post. A cross-post with no link back fails. |
| launch-distribution-30 | Channels are chosen by test, not habit: the owner ranked candidate channels, ran small cheap tests on the top few, and kept the ones with measured results | launched, mature | Ask for the channel list and the result of each test (visits, sign-ups, activations per channel, from UTM data in analytics-feedback-21). Fail when every channel was chosen without a measured test. (Weinberg & Mares, *Traction*) |

## Beyond the checklist

The checklist is the floor. Use your own knowledge of launches and developer
and consumer marketing to look further, and report extra Findings as
`launch-distribution-x1`, `launch-distribution-x2`, and so on. Examples worth
checking when they fit: a launch week (several announcements over consecutive
days), conference talks and meetups the audience attends, a referral or share
loop in the product, a "Powered by" or badge that spreads with usage,
templates or starters that rank in marketplaces, translations for a
non-English audience, a public roadmap that gives followers a reason to come
back, GitHub Discussions or Releases watch settings, a docs or changelog RSS feed, YouTube or short-form video, and
claims in launch material that the product cannot back.

## Open Questions

Ask only what files, URLs, and CLIs cannot tell you.

- What has been launched before, where, when, and with what result?
- Which communities, newsletters, and people does the audience follow?
- Which accounts exist (social, Product Hunt, Hacker News, Reddit, Lobsters,
  newsletter tool, marketplaces) and who holds them? Never ask for passwords.
- Is a launch or relaunch date set, and what else happens around it?
- How many subscribers does the list have, and when was it last mailed?
- Which drafts (launch post, maker comment, press kit, demo) exist outside the
  repository?
- What brought the last users or customers in, as far as the owner knows?
- Is there a content plan or editorial calendar, and which integrations,
  review sites, and partners list the product today?

## Fix Context

Ask only for Categories of Checks that failed. Open-ended; follow the answers.

- Where do the people you want already spend time, online and offline, and
  what do they read, watch, and listen to each week? How do you know?
- Walk me through every launch or big announcement so far: what you posted,
  where, on which day, what happened in the first 48 hours, and what you
  would change.
- Who can post in which channels, under which accounts, and how much history
  and standing does each account have there? Who can answer comments live on
  launch day, and in which time zones?
- How comfortable are you with public self-promotion? Which channels, tones,
  or tactics are off limits for you or your company?
- What constraints shape the launch date: funding, a conference, a customer
  deadline, a release that must ship first, holidays, people's availability?
- Which tools send email and host the blog today, who owns them, and what
  cadence could you keep for a year without burning out?
- When a release ships today, what happens between the tag and users hearing
  about it? Who writes the notes, and where do they go?
- Which directories, marketplaces, or partner platforms have you listed on or
  rejected, and why?
- What brand assets exist (logo sources, screenshots, video footage, fonts),
  where do they live, and who can make new ones?
- Which partners, integrations, or adjacent products share your audience, and
  what relationship do you have with them?
- Which questions do prospects ask before they buy or install, who could
  write or record the answers, and which past pieces brought the most users?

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

When run without the `product-audit` orchestrator:

1. Build a short Product Profile from the repository and public URLs: type,
   stage, audience and where it lives, repo, URLs, known accounts. Confirm it
   with the owner.
2. Ask the owner's Goals for the next one to three months, including any
   launch or relaunch date.
3. Run the checklist and Beyond the checklist. Read only; never post,
   submit, or sign up anywhere.
4. Grill the Open Questions, then the Fix Context for failed Checks, with the
   `grilling` skill (see `product-audit` for how to load it).
5. Print the Findings in the Return format, then one Fix Prompt built from
   `product-audit/fix-prompt-template.md`, ordered by the priorities in
   `product-audit`. Launch material that asks for upvotes is at least P1 when
   a launch is near. Items that post, submit, or email in public say the
   owner must approve the text and post it from their own accounts.

Sources behind each Check are in [SOURCES.md](SOURCES.md).
