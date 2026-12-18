# Sources for product-audit-launch-distribution

The research behind each Check, accessed 2026-12-06. These notes are
background, not rules: a channel's current published rules win over anything
summarized here. Check IDs drop the `launch-distribution-` prefix.

## Launch strategy

- [How to Launch (Again and Again)](https://www.ycombinator.com/library),
  Kat Mañalac, YC Startup Library. Launching is a series of launches, not one
  event: a silent launch, friends and family, each online community the team
  belongs to, request access, social. Most first launches get ignored, which
  is normal, so launch again. Checks: 01, 05, 18, 24.
- [How to Launch Your Startup Out of Stealth, from Figma's First Marketer](https://review.firstround.com/how-to-launch-your-startup-out-of-stealth/),
  First Round Review, September 2025. Set the date early and work backward;
  prepare a founder announcement post (story, why now, vision), a launch video
  or demo, and a screenshot test; go where the customer already is; claim a
  brand account and keep founders' accounts active; email users and network;
  list helpers weeks before; launch day is a starting line. Checks: 01, 03,
  19, 20, 21, 22, 23, 24.
- [How not to launch your developer tool](https://www.amplifypartners.com/blog-posts/how-not-to-launch-your-developer-tool),
  Justin Gage, Amplify Partners, March 2025. Set the goal first because it
  decides metrics and calls to action; plan post-launch content, events,
  partnerships, and releases; HN voting rings get posts removed; Product Hunt
  upvotes from friends and PR newswires rarely bring developer customers.
  Checks: 01, 07, 08, 22, 24.
- [How we grew our startup from $400 to $2,750 MRR in 135 days without ads](https://plausible.io/blog/startup-marketing),
  Marko Saric, Plausible Analytics, July 2020. A retrospective of an open
  source product: roughly one post a week on questions people ask, syndicated
  to dev.to; HN posts of the strongest pieces; pitch relevant publications and
  podcasts with a story, not a sales angle; join relevant subreddits and
  contribute before posting; pick a few channels and stay consistent.
  Checks: 08, 09, 18, 24.

## Hacker News

- [Show HN Guidelines](https://news.ycombinator.com/showhn.html), Hacker
  News. Show HN is for something people can run or hold, that they can try
  easily, ideally without signup; not landing pages, waitlists, reading
  material, or routine version bumps; do not ask friends to upvote or comment.
  Checks: 04, 07.
- [Hacker News Guidelines](https://news.ycombinator.com/newsguidelines.html),
  Hacker News. Own work is fine part of the time; titles without uppercase,
  exclamation marks, or hype; do not solicit upvotes, comments, or
  submissions; do not delete and repost; no generated or automated posts.
  Checks: 04, 07.
- [How to do a successful Hacker News launch](https://www.lucasfcosta.com/blog/hn-launch),
  Lucas F. Costa, August 2023. Direct, specific titles; Show HN keeps a post
  on the less crowded show page longer; no best posting time; engage with
  every comment; use the repository and README as the landing page for
  technical products; no vote asks. Checks: 04, 20.
- [HN Search API](https://hn.algolia.com/api), Algolia. Public search over
  HN stories by query and tag, returning title, points, and date: the way to
  find earlier posts about a product. Checks: 05, 09.

## Product Hunt

- [Set your goals and pick your launch date](https://help.producthunt.com/en/articles/17734355-3-set-your-goals-and-pick-your-launch-date),
  Product Hunt Help Center. No weekday guarantees a top spot; pick a day the
  team can be present, not travelling, not on a holiday in the core market;
  launches run 12:01 AM to midnight Pacific; schedule up to 30 days ahead.
  Checks: 06, 23.
- [Build your product page](https://help.producthunt.com/en/articles/17834537-4-build-your-product-page),
  Product Hunt Help Center. Name 40 characters, tagline 60 without hype,
  description 500, logo 240x240, gallery 1270x760 (three or more stands out),
  optional video and clickable demo, maker comment up to 5,000 characters
  asking for feedback, up to three launch tags, co-makers set up before launch
  day. Checks: 06, 20.
- [How to promote your launch (and what to avoid)](https://help.producthunt.com/en/articles/17734384-5-how-to-promote-your-launch-and-what-to-avoid),
  Product Hunt Help Center. Never ask for upvotes or reward them; no paid
  engagement, mass DMs, or fake accounts; share only in communities where the
  team is already active; prepare emails and posts before launch day.
  Checks: 06, 07, 08.
- [Relaunch your product](https://help.producthunt.com/en/articles/17734411-7-relaunch-your-product),
  Product Hunt Help Center. Within two months of the last launch a relaunch
  needs a request and a significant update (major feature, new platform,
  redesign, pivot); changing the URL to dodge the check gets the launch
  removed. Checks: 05, 18.
- [Launch FAQ and myths](https://help.producthunt.com/en/articles/17734646-8-launch-faq-and-myths),
  Product Hunt Help Center. A famous hunter is not needed; featuring is an
  editorial decision; upvotes from established members weigh more; success
  is feedback and users, not rank. Checks: 06, 07.

## Other communities

- [About Lobsters](https://lobste.rs/about), Lobsters. Invitation only;
  self-promotion should stay under a quarter of a member's stories and
  comments in the last year; new users (70 days) cannot post self-promotion
  or use the `show` tag. Checks: 08.
- [DEV Terms of Use, Content Policy](https://dev.to/terms), DEV Community.
  Avoid content designed mainly for promotion or backlinks; posts need
  substantial content, not just an external link. Checks: 08, 24.
- Reddit content policy on spam, via secondary summaries (Reddit's own help
  pages refused automated fetches): users who contribute mainly links to
  businesses they own count as spammers; each subreddit sets its own
  self-promotion rules and promo-thread days; cross-posting one link to many
  subreddits is flagged. Verify against the subreddit's sidebar and wiki at
  fix time. Checks: 08.
- [Awesome list contribution guidelines](https://github.com/sindresorhus/awesome/blob/main/pull_request_template.md),
  sindresorhus/awesome. Curated lists have strict, list-specific criteria and
  entry formats; read each list's `contributing.md` before proposing an
  entry; AI-generated pull requests are refused. Checks: 10.

## Registries, marketplaces, and repository metadata

- [package.json](https://docs.npmjs.com/cli/v10/configuring-npm/package-json),
  npm Docs. `description` and `keywords` drive `npm search`; `homepage`,
  `bugs`, and `repository` give users a way to the project. Checks: 12.
- [npm registry API](https://github.com/npm/registry/blob/main/docs/REGISTRY-API.md),
  npm. `GET /{package}` returns the published metadata; this is what users
  see, which can differ from the manifest in the repo. Checks: 12.
- [Writing your pyproject.toml](https://packaging.python.org/en/latest/guides/writing-pyproject-toml/),
  Python Packaging User Guide. `description` is the PyPI headline; `keywords`
  and `classifiers` feed search and browsing; `[project.urls]` with
  well-known labels (Homepage, Documentation, Repository, Issues, Changelog)
  shows in the sidebar. Checks: 12.
- [PyPI JSON API](https://docs.pypi.org/api/json/), PyPI. `GET
  /pypi/<project>/json` returns `info.summary`, `keywords`, `classifiers`,
  and `project_urls`. Checks: 12.
- [Publishing Extensions](https://code.visualstudio.com/api/working-with-extensions/publishing-extension),
  Visual Studio Code. The Marketplace page shows README and CHANGELOG; PNG
  icon at least 128x128; `galleryBanner`; at most 30 keywords; `repository`
  fixes relative links. Checks: 11, 13.
- [Classifying your repository with topics](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/classifying-your-repository-with-topics),
  GitHub Docs. Topics drive topic browsing and search; up to 20, lowercase,
  numbers and hyphens, 50 characters each. Checks: 14.
- [Customizing your repository's social media preview](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/customizing-your-repositorys-social-media-preview),
  GitHub Docs. Without an image, shared links show the owner's avatar; use
  1280x640, under 1 MB, and check it on dark backgrounds. Checks: 15.

## Changelog and release notes

- [Keep a Changelog 1.1.0](https://keepachangelog.com/en/1.1.0/), Olivier
  Lacan. Changelogs are for people; every version has an entry, newest first,
  with an ISO 8601 date; changes grouped as Added, Changed, Deprecated,
  Removed, Fixed, Security; an Unreleased section; no commit log dumps;
  deprecations and breaking changes called out. Checks: 16.
- [Automatically generated release notes](https://docs.github.com/en/repositories/releasing-projects-on-github/automatically-generated-release-notes),
  GitHub Docs. Generated notes list merged pull requests; `.github/release.yml`
  groups them into categories by label and excludes noise. Checks: 17.

## Content marketing

- [Creating helpful, reliable, people-first content](https://developers.google.com/search/docs/fundamentals/creating-helpful-content),
  Google Search Central. Write for an existing or intended audience with
  first-hand expertise; producing lots of content on many topics in the hope
  that some ranks is a warning sign. A content plan starts from the questions
  the audience asks. Checks: 26.
- The Plausible and Amplify entries under "Launch strategy" also support 26:
  a steady rhythm of posts on questions people ask, planned beyond launch day.
- [Claim your G2 profile](https://sell.g2.com/claim-your-profile), G2.
  Claiming a product profile is free and lets the vendor keep product,
  pricing, and trial information current and collect reviews; claims are
  reviewed in a few business days. Checks: 27.
- [Integration publishing requirements](https://docs.zapier.com/platform/publish/integration-publishing-requirements),
  Zapier Docs. A public listing in an integration directory has its own
  review, branding, and usage requirements (for Zapier: a beta period and live
  users before full listing), so listings must be planned per platform.
  Checks: 28.
- [Writing, editing, and scheduling](https://dev.to/help/writing-editing-scheduling),
  DEV Community help. A `canonical_url` in front matter, or the Canonical URL
  field, marks the original source of a cross-posted article. Checks: 29.
- [Fix canonicalization issues](https://developers.google.com/search/docs/crawling-indexing/canonicalization-troubleshooting),
  Google Search Central. The canonical link element is not recommended
  against duplication by syndication partners, because their pages differ;
  the most effective fix is for partners to block indexing of the copy.
  Checks: 29.

## Not covered by a single source

- Check 02 (waitlist) draws on First Round (the call to action is a waitlist,
  signup, or sales conversation) and Show HN (a waitlist is not a Show HN).
- Check 25 (internal launches) applies the YC "launch to each community you
  belong to" advice to a company's own channels; no external source covers
  internal launches specifically.

## Books and other literature

- *Traction: How Any Startup Can Achieve Explosive Customer Growth*, Gabriel
  Weinberg and Justin Mares, Portfolio, 2015.
  The Bullseye framework: rank channels, run cheap tests, focus on the one that works.
  Checks: launch-distribution-01, 24, 30.
