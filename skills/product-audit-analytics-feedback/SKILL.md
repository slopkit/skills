---
name: product-audit-analytics-feedback
description: Use when auditing whether a product's owner knows what users do and what they think — web analytics on the landing and docs, a defined activation event and north-star metric, the funnel from visit to activation, a product event catalog, CLI and library telemetry with opt-out and DO_NOT_TRACK, package download stats, feedback channels, interviews and surveys, research cadence and recruiting, closing the loop with users, an insights repository, field error reporting, docs feedback, dashboards, and UTM conventions. Part of product-audit; also runs on its own.
license: EUPL-1.2
---

# Product audit: analytics and feedback

This Category asks whether the owner can answer two questions with evidence:
what do users do, and what do they think? It covers web analytics on the
landing and docs, the activation event and north-star metric, the funnel from
first visit to activation, product events and their catalog, telemetry in open
source CLIs and libraries, package download stats, feedback channels the
product shows, interviews and surveys, error reporting from the field, docs
feedback, dashboards, and UTM conventions for launch links. It works with any
analytics tool. Name the tool you find; never require a specific one.

Other Categories own these:

- `trust-legal`: whether analytics and telemetry are lawful: cookie consent,
  the privacy policy, data processing terms. This Category records which
  tools set cookies or collect personal data and hands that fact over; it
  does not judge consent.
- `seo`: Search Console and search traffic.
- `community`: issue and PR templates, support channels, and response times.
  This Category checks only that the product points users to a feedback path.
- `onboarding-docs`: the onboarding flow itself. This Category checks only
  that the funnel through it is measured.
- `release-reliability`: server-side monitoring, uptime, and alerting. This
  Category covers errors users hit in their browser, app, or CLI.

## Inputs

From the orchestrator:

- The Product Profile: type (open source, commercial, internal, hybrid),
  stage, audience, repository path, and public URLs (landing, docs, app,
  package registry pages, repository host).
- On a re-run, the previous Findings for this Category. Mark
  `previousStatus` on each.

On your own, build a short Profile first from the README, package manifests,
and the landing page. Record what you could not find as Open Questions.

Before checking anything, write down what "a user got value" most likely
means for this product, from the README and landing page: a first deploy, a
first API response, a first report shared. Checks 03 to 06 are measured
against it. Mark it as your guess until the owner confirms it.

## Checklist

"Has a site" means a public landing or docs site. "Ships a CLI or library"
means users install it locally from a registry or release. "Has an app" means
a hosted product people sign in to.

| ID | Check | Applies to | How to verify |
|---|---|---|---|
| analytics-feedback-01 | The landing page loads a web analytics tool | all with a site | `curl -sSL <landing>` and grep the HTML and linked scripts for known tools (see below). Name the tool and the script URL as evidence. A tool loaded only through a tag manager counts; note the container ID. |
| analytics-feedback-02 | The docs site is measured too, with the same tool or one the owner reads | all with a docs site separate from the landing | Same grep on two docs pages. Also check the docs config (`docusaurus.config.*`, `mkdocs.yml`, `astro.config.*`, `docs.json`) for an analytics block. |
| analytics-feedback-03 | One activation event is defined in writing: the action that shows a new user got value, with a time window | all past idea stage | Search the repo and docs for "activation", "aha", "north star", a metrics doc, or a tracking plan. Otherwise ask the owner. Fail on "sign-ups" or "page views" alone; those are not value moments. |
| analytics-feedback-04 | A north-star metric is defined: one leading measure of value delivered, not revenue or raw sign-ups | commercial, hybrid; open source past launch | Same search as 03. Ask the owner what it is and its current value. Fail when no one can state it. (Croll & Yoskovitz, *Lean Analytics*) |
| analytics-feedback-05 | The activation event is actually tracked | has an app; ships a CLI with telemetry; hybrid | Grep the source for the tracking call that fires the event from 03 (`track(`, `capture(`, `logEvent(`, `analytics.`, the tool's SDK). Quote file and line. For an open source library with no telemetry, pass only if a stated proxy exists (for example weekly downloads plus GitHub "used by"), else fail. |
| analytics-feedback-06 | The funnel from visit to install or sign-up to activation can be measured end to end | all past idea stage | Map each step to its source: web analytics for visits, a CTA click or sign-up event, registry downloads or an install event, then 05. Fail on any step with no data source. Note where identity breaks between steps (anonymous visit to signed-in user). |
| analytics-feedback-07 | Product events have a catalog or tracking plan: each name, when it fires, and its properties | has an app; ships a CLI with telemetry | Look for a tracking plan (`tracking-plan.*`, `events.*`, `catalog/`, an events enum, YAML event definitions). Compare a sample of tracking calls in the source with it. Fail when there is no catalog or calls fire names it lacks. |
| analytics-feedback-08 | Event names follow one convention | has an app; ships a CLI with telemetry | List tracked event names from the source. Fail on mixed styles for the same kind of thing (`signup`, `user_signed_up`, `Signed Up`) or names with IDs baked in. |
| analytics-feedback-09 | Telemetry in a CLI or library is either absent by decision or documented: a public page lists what is collected, what is not, and how to inspect it | open source, hybrid that ship a CLI or library | Grep the repo for telemetry (see below). If found, find the docs page and check it lists collected fields, excluded data, retention, and a debug or log mode. If absent, pass and record that. |
| analytics-feedback-10 | Telemetry is disclosed before the first event is sent and can be turned off by a command or environment variable | ships a CLI or library with telemetry | Read the code path that sends the first event: is there a first-run notice? Find the opt-out (`<tool> telemetry disable`, `<TOOL>_TELEMETRY_DISABLED`). Note whether it is opt-in or opt-out and whether the README says so. |
| analytics-feedback-11 | Telemetry honors `DO_NOT_TRACK=1` and does not send from CI unless documented | ships a CLI or library with telemetry | Grep the telemetry code for `DO_NOT_TRACK` and CI detection (`CI`, `GITHUB_ACTIONS`, `GITLAB_CI`). Quote the condition. Fail if neither appears. |
| analytics-feedback-12 | The owner knows package downloads and repository traffic, and the numbers can be pulled | ships a package; open source with a public repository | Query the registry: `curl -s https://api.npmjs.org/downloads/point/last-month/<pkg>`, `curl -s https://pypistats.org/api/packages/<pkg>/recent`, or the registry's own stats page for other ecosystems. Traffic: `gh api repos/<owner>/<repo>/traffic/views` (needs push access). Record the numbers. Ask the owner whether anyone looks at them. |
| analytics-feedback-13 | A user can send feedback from inside the product: a widget, a feedback link, an email, or an issue link | all | Look in the app UI source, the landing and docs footer (`curl -sSL`), the CLI `--help` and top-level error output, and the README for a feedback or "report a problem" path. Quote where it appears. |
| analytics-feedback-14 | Errors users hit in the field reach the owner: frontend error tracking, crash reports, or a CLI error that asks for a report | has an app; desktop and mobile apps; ships a CLI | Grep for an error tracker SDK and its init (`Sentry.init`, `@sentry/`, `bugsnag`, `rollbar`, `posthog` exceptions, `datadogRum`, `honeybadger`, `highlight`). For a CLI, read the top-level error handler: does it print where to report and what to include? |
| analytics-feedback-15 | Field errors are tied to a release and readable: release or version tag set, source maps or debug symbols uploaded | has an app with error tracking | In the tracker init, look for `release` or `version`. Look in the build or CI config for source map or symbol upload. Fail when stack traces would point at minified code. |
| analytics-feedback-16 | Docs pages ask for feedback ("was this helpful", a rating, or an issue or edit link that captures the page) | all with a docs site | `curl -sSL` two docs pages and grep for a feedback widget, "helpful", a rating, or a "report an issue" link with the page URL. |
| analytics-feedback-17 | The owner talks to users on a cadence: interviews or calls with notes kept | all past idea stage | Ask the owner how many users they spoke with in the last month, how they recruit them, and where notes live. Fail on none in the last quarter. (Torres, *Continuous Discovery Habits*) |
| analytics-feedback-18 | A recurring survey or score (NPS, satisfaction, "how disappointed would you be") runs, and its answers lead to follow-up | commercial, hybrid with users past launch; open source with a user survey | Grep the app for a survey SDK or in-app prompt, look for a published annual user survey, or ask the owner. Fail when results are collected but nobody follows up with respondents. |
| analytics-feedback-19 | Feedback from all channels lands in one place and someone reviews it on a schedule | all past launch | Ask the owner where widget messages, emails, issues, survey answers, and interview notes end up, who reads them, and how often. Look for a feedback label in the issue tracker (`gh label list`, `glab label list`). |
| analytics-feedback-20 | A dashboard shows the north star, activation, and the funnel, and a named person looks at it on a set day | all past launch | Ask the owner for the dashboard and who opens it. If the tool exposes dashboards as code (for example a folder of page and query files), read them. Fail on dashboards nobody has opened in a month. |
| analytics-feedback-21 | Launch and campaign links follow a written UTM convention: lowercase `utm_source`, `utm_medium`, `utm_campaign`, one value per channel | all at pre-launch or launched with campaigns | Look for a UTM convention in the repo or the launch docs. Grep the README, social link files, and launch posts in the repo for `utm_`. Check that the web analytics tool reports UTM parameters. |
| analytics-feedback-22 | Interviews run continuously, not in bursts: recruiting runs by itself (an in-product opt-in, a standing calendar slot, a panel of willing users), and the people who build the product take part. Extends 17 | all past launch | Grep the app and site for a recruiting prompt or booking link (`ethn.io`, `calendly.com`, `cal.com`, "talk to us"). Ask the owner for interview dates by week over the last quarter and who attended. Fail on gaps longer than a month or recruiting done by hand each time. (Torres, *Continuous Discovery Habits*) |
| analytics-feedback-23 | People who asked for a change hear back when it ships or is declined: issues closed with a link to the release, requesters and voters told, survey respondents answered. Extends 18 and 19 | all past launch | `gh issue list --state closed --label enhancement --limit 10 --json number,closedAt,stateReason,comments` (or the feedback label from 19); check each for a closing comment or linked PR and release. Ask how widget and email requesters are told. Silent closes fail. |
| analytics-feedback-24 | Synthesised insights, not only raw feedback, live in one searchable research repository with tags and links to the evidence, and roadmap items cite it. Extends 19 | commercial, hybrid past launch; any team with more than one person deciding the roadmap | Ask the owner for the repository (a notes database, a `research/` folder, a research tool). Open three recent roadmap issues or specs and look for a link to an insight or interview note. |
| analytics-feedback-25 | Each metric on the dashboard is a rate or ratio tied to a decision someone would make differently, not a vanity count such as total sign-ups or page views | all past launch | Read the dashboard (20) and ask, per metric, which decision it changes. Fail when the headline numbers only grow (cumulative totals) or no one can name the decision. (Croll & Yoskovitz, *Lean Analytics*) |
| analytics-feedback-26 | A change meant to move a metric is judged by a controlled experiment, or by a stated before and after comparison with a guardrail metric, not by anecdote | past launch, with enough traffic to measure | Ask for the last change meant to move activation or retention and how its effect was judged; look for an experiment or feature-flag tool in the code (`git grep -niE 'experiment\|variant\|ab_test\|growthbook\|statsig'`). (Kohavi et al., *Trustworthy Online Controlled Experiments*) |

### Detecting tools

Grep the fetched HTML for these. A hit names the tool; the absence of all of
them with no first-party `/api/event` or proxy path is a fail on 01.

```console
$ curl -sSL https://example.org/ | grep -oiE 'plausible\.io|usefathom\.com|googletagmanager\.com|gtag\(|posthog|umami|simpleanalytics|cloudflareinsights|_vercel/insights|matomo|segment\.com|mixpanel|amplitude|heap|clarity\.ms|hotjar|pirsch|goatcounter|data-domain=|data-site=|data-website-id=' | sort -u
```

Then fetch each `<script src>` on your own hosts and grep it too; proxied
analytics hides behind first-party paths. Record whether the tool sets
cookies or persistent identifiers, from the response headers and the tool's
own docs (Plausible, for one, documents that it sets none), and pass that
fact to `trust-legal`.

For telemetry in the repository:

```console
$ git grep -nIiE 'telemetry|DO_NOT_TRACK|analytics|posthog|segment|mixpanel|amplitude|usage.?stats|_TELEMETRY_DISABLED' -- ':!*.lock' ':!node_modules'
```

## Beyond the checklist

The checklist is the floor. Use your own knowledge of product analytics and
user research to look further: events that fire twice, internal and bot
traffic counted as users, staging sending to the production project, a
retention view that does not exist, a feedback email that bounces, an error
tracker over quota and dropping events, analytics blocked by the site's own
Content-Security-Policy, survey prompts on page load, telemetry that sends
file paths. Report each as an extra Finding with IDs `analytics-feedback-x1`,
`analytics-feedback-x2`, and so on, with the same evidence rules.

## Open Questions

Ask only what files, URLs, and CLIs cannot tell you:

- What does "a user got value" mean for this product, and within what time?
  Is there a number for it today?
- Which analytics, error tracking, survey, and feedback tools have accounts,
  and who can log in? Record where credentials live, never their values.
- What were last month's visits, sign-ups or installs, and activations? If
  nobody can say, which tool should have had them?
- How many users did the owner talk to in the last quarter, how were they
  recruited, and where do the notes and insights live?
- Is there a dashboard, and who opened it last?
- Is telemetry in the CLI or library a decided yes or no, and was that ever
  announced to users?
- Which campaigns or launches are planned, and who writes the links?

## Fix Context

Ask only for Checks that failed. These are open-ended on purpose:

- What decision would you make differently next month if you had this data?
  Which number would make you change the roadmap?
- Describe the moment a new user gets value, in their words. What do they
  do just before it, and what do people who leave never do?
- Walk me through the analytics, error tracking, and feedback tools you
  already pay for or have accounts on, and which ones you would rather drop.
  Which CLIs or MCP servers can an agent use to act on them (analytics,
  error tracker, issue tracker, survey tool)?
- What is your privacy stance: cookieless only, consent banner acceptable,
  self-hosted only, no telemetry in open source tools? Who decided it, and
  has it been promised publicly?
- Who reads dashboards and feedback today, how often, and where do
  conclusions get written down? Who will own it after the fix?
- Where should feedback go when a user sends it, and who answers it? What
  response time can you keep?
- How are you finding people to talk to, and what stopped you from doing it
  more often? When a requested change ships, how would the person who asked
  find out, and where would someone look up what users told you last year?
- How do releases get built and deployed, so release tags and source maps
  can reach the error tracker? Which secrets does CI already hold?
- Which analytics tool and SDK should a fixing agent use, and where do event
  definitions and dashboards live?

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

1. Build a short Product Profile from the repository and public URLs, and
   write down your guess at the activation moment.
2. Ask the owner for the Goals: what they want in the next one to three
   months, hard dates, and what is out of scope.
3. Run the checklist and look beyond it.
4. Grill the Open Questions, then the Fix Context for failed Checks, with the
   `grilling` skill (see `product-audit` for how to load it).
5. Print the Findings in the Return format, then one Fix Prompt built from
   `product-audit/fix-prompt-template.md`. Order items so the activation
   definition and its tracking come before dashboards, which need them.
