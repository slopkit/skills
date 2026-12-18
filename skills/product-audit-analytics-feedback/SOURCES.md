# Sources and research notes

These notes record the sources behind the `product-audit-analytics-feedback`
Checks. They are background, not rules. All were accessed 2026-12-06. Each
entry ends with the Checks it supports.

## Activation and north-star metrics

- [Every Product Needs a North Star Metric: Here's How to Find Yours](https://amplitude.com/blog/product-north-star-metric),
  Amplitude. A north star is one leading measure of customer value near the
  "aha" moment; daily actives, registered users, and revenue usually fall
  short. Checks: 04, 20.
- [Users getting value: Measuring activation with PostHog](https://posthog.com/docs/new-to-posthog/activation),
  PostHog. Define activation as the behavior that shows a user got value (one
  event, a count, or a composite), confirm it is tracked, measure it as a
  funnel, and put it on a dashboard next to the north star. Checks: 03, 05,
  06, 20.
- [How to determine your activation metric](https://www.lennysnewsletter.com/p/how-to-determine-your-activation),
  Lenny Rachitsky, Nov 8, 2022. Brainstorm candidate moments from usage data,
  test their correlation with retention, then experiment; a good activation
  metric is causal for retention. Checks: 03, 05.

## Event tracking and catalogs

- [Internal analytics](https://docs.gitlab.com/development/internal_analytics/),
  GitLab Docs. Events and metrics are defined first, from an instrumentation
  plan, before code tracks them; a large product keeps them as a governed
  set. Checks: 07, 08.

## Web analytics

- [Plausible data policy](https://plausible.io/data-policy), Plausible. No
  cookies or persistent identifiers; unique visitors come from a daily
  rotating salted hash; raw IPs and User-Agents are not stored. Shows that
  privacy-friendly web analytics exists and what to record for
  `trust-legal`. Checks: 01, 02.
- [Add the Plausible tracking script](https://plausible.io/docs/plausible-script),
  Plausible docs. The snippet goes in `<head>` and is all the site needs, so
  page source is a reliable place to detect it. Checks: 01, 02.
- [Add the embed script](https://usefathom.com/docs/script/embed), Fathom
  Analytics. The tag is `cdn.usefathom.com/script.js` with `data-site`, a
  concrete pattern to grep for. Checks: 01, 02.
- [URL builders: Collect campaign data with custom URLs](https://support.google.com/analytics/answer/10917952),
  Google Analytics Help. `utm_source`, `utm_medium`, and `utm_campaign` are
  required; values are case sensitive, so use lowercase and one value per
  source. Checks: 21.

## CLI and library telemetry

- [Console Do Not Track](https://consoledonottrack.com/). Proposed one
  variable, `DO_NOT_TRACK=1`, to turn off tracking and reporting in console
  tools. On 2026-12-06 the domain served unrelated content, so the
  convention is cited through the tools below that implement it. Checks: 11.
- [GitHub CLI telemetry](https://docs.github.com/en/enterprise-cloud@latest/github-cli/github-cli/github-cli-telemetry),
  GitHub Docs. Lists every collected field, opts out with `GH_TELEMETRY=false`,
  a config key, or `DO_NOT_TRACK=true`, and has a `log` mode that prints the
  payload instead of sending it. Checks: 09, 10, 11.
- [Telemetry](https://nextjs.org/telemetry), Next.js. Public page lists what
  is and is not collected, a debug variable prints events locally, and opt
  out is a command or `NEXT_TELEMETRY_DISABLED=1`; machine info includes
  whether it runs in CI. Checks: 09, 10, 11.
- [Telemetry](https://astro.build/telemetry/), Astro. Same shape: collected
  and excluded data, `astro telemetry disable`, `ASTRO_TELEMETRY_DISABLED=1`,
  and a debug mode. Checks: 09, 10.
- [Anonymous Analytics](https://docs.brew.sh/Analytics), Homebrew. Documents
  fields, retention (365 days), opt out (`brew analytics off`,
  `HOMEBREW_NO_ANALYTICS=1`), and publishes aggregates on
  formulae.brew.sh. Checks: 09, 10, 12.
- [CLI telemetry](https://archive.docs.dagger.io/0.2/1218/cli-telemetry),
  Dagger (archived docs). Implements Console Do Not Track: `DO_NOT_TRACK=1`
  disables telemetry. Checks: 11.

## Downloads and repository traffic

- [Download counts](https://github.com/npm/registry/blob/main/docs/download-counts.md),
  npm registry docs. `api.npmjs.org/downloads/point/{period}/{package}` and
  `/range/` return totals and daily counts. Checks: 12.
- [PyPI Download Stats API](https://pypistats.org/api/), pypistats.org.
  `/api/packages/<package>/recent` returns day, week, and month counts.
  Checks: 12.
- [REST API endpoints for repository traffic](https://docs.github.com/en/rest/metrics/traffic),
  GitHub Docs. Views, clones, referrers, and paths for the last 14 days;
  data older than that is lost unless someone saves it. Checks: 12.

## Error reporting from the field

- [Sentry for Browser JavaScript](https://docs.sentry.io/platforms/javascript/),
  Sentry Docs. `Sentry.init` with a DSN captures uncaught errors; set
  `release` and upload source maps or stack traces point at minified code.
  Checks: 14, 15.
- [Feedback](https://docs.sentry.io/product/user-feedback/), Sentry Docs. A
  feedback widget, a crash-report modal after errors, and an API tie user
  reports to errors and replays. Checks: 13, 14.

## Feedback channels, surveys, and interviews

- [User-Feedback Requests: 5 Guidelines](https://www.nngroup.com/articles/user-feedback/),
  Anna Kaley, Nielsen Norman Group, Mar 26, 2023. Ask after the task, not on
  page load; keep an always-available feedback option; keep surveys to about
  a minute; review feedback regularly and group it into themes. Checks: 13,
  18, 19.
- [28 Tips for Creating Great Qualitative Surveys](https://www.nngroup.com/articles/qualitative-surveys/),
  Susan Farrell, Nielsen Norman Group, Sep 25, 2016. Define what you will do
  with answers before asking; do not ask about behavior analytics already
  captures. Checks: 18.
- [Introducing: The Net Promoter System](https://www.bain.com/insights/introducing-the-net-promoter-system-loyalty-insights/),
  Bain & Company. NPS is promoters minus detractors on a 0 to 10 scale; its
  value is the closed loop of following up with respondents and acting.
  Checks: 18, 19.
- [The Mom Test](https://www.momtestbook.com/), Rob Fitzpatrick. Customer
  conversations yield real data only when they ask about past behavior and
  real pain, not opinions about the idea. Checks: 17.
- [Configuring issue templates for your repository](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/configuring-issue-templates-for-your-repository),
  GitHub Docs. Issue forms and `contact_links` route reporters to the right
  place; labels make feedback findable. Checks: 13, 19.
- [Analytics, User Feedback, and SEO](https://www.docsy.dev/docs/content/feedback/),
  Docsy. A "was this page helpful" widget on every docs page, a follow-up
  after "no", and triage starting with high-traffic, low-rated pages.
  Checks: 16.

## Research cadence, closing the loop, and insight repositories

- [Customer Recruiting for Continuous Discovery](https://www.producttalk.org/2024/10/customer-recruiting/),
  Teresa Torres, Product Talk, accessed 2026-12-06. Talk to customers every
  week; weekly interviews only happen when recruiting takes care of itself:
  in-product opt-in, triggers from customer-facing teams, advisory boards,
  and email outreach, with scheduling automated. Checks: 22.
- [Research Repositories 101](https://www.nngroup.com/articles/research-repositories/),
  Maria Rosala, Nielsen Norman Group, July 5, 2024, accessed 2026-12-06. A
  repository makes past research findable for the whole team; insight
  databases are easier to search than document libraries but need upkeep;
  start small with broad tags, strong search, and controlled access to
  participant data. Checks: 24.
- [Linking a pull request to an issue](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/linking-a-pull-request-to-an-issue),
  GitHub Docs, accessed 2026-12-06. Closing keywords in a PR close the issue
  when the PR merges to the default branch, which ties a request to the change
  that answered it. Checks: 23.
- The Bain Net Promoter System and NN/g user-feedback entries above also
  support 23: the value of feedback is the follow-up with the person who
  gave it.

## Books and other literature

- *Lean Analytics*, Alistair Croll and Benjamin Yoskovitz, O'Reilly, 2013.
  One metric that matters at each stage; a good metric is a rate or ratio that changes behaviour.
  Checks: analytics-feedback-04, 25.
- *Continuous Discovery Habits*, Teresa Torres, Product Talk, 2021.
  Weekly customer touchpoints by the team that builds the product, with automated recruiting.
  Checks: analytics-feedback-17, 22.
- *Trustworthy Online Controlled Experiments*, Ron Kohavi, Diane Tang, and Ya Xu,
  Cambridge University Press, 2020.
  Controlled experiments with guardrail metrics as the way to judge a change.
  Checks: analytics-feedback-26.
