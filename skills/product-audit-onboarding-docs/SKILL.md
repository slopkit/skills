---
name: product-audit-onboarding-docs
description: Use when auditing whether a new user can get from zero to first success and find answers afterwards — README essentials, install paths, getting started and time to first success, tutorial/how-to/reference/explanation coverage, API and CLI reference, examples, troubleshooting, docs search, versioned docs, broken links, upgrade guides, translated docs and the locale switch, and for SaaS the sign-up to first value path and empty states. Part of product-audit; also runs on its own.
license: EUPL-1.2
---

# Product audit: onboarding and docs

This Category asks two questions. Can a first-time user get from nothing to a
first success without help? Once they succeed, can they find answers? It
covers the README, install paths, the getting-started guide, time to first
success, documentation coverage by reader need, reference completeness,
examples, troubleshooting, search, versioning, link health, and upgrade
guides. For commercial SaaS it also covers sign-up to first value, in-app
onboarding, and empty states.

Other Categories own these:

- `agent-readiness`: `llms.txt`, Markdown for agents, and `AGENTS.md`.
- `positioning`: landing page copy and the value proposition.
- `launch-distribution`: changelog and release notes. This Category checks
  only that breaking changes have an upgrade guide.
- `community`: contributing guides, support channels, and response times. This
  Category checks only that the docs say where to get help.
- `trust-legal`: whether a license exists and whether it fits. This Category
  checks only that the README names it.
- `analytics-feedback`: instrumenting the onboarding funnel. Use its data as
  evidence here when the owner has it.
- `seo`: `hreflang` and indexing of translated pages. This Category checks
  only that translated docs exist, can be reached, and stay current.

## Inputs

From the orchestrator:

- The Product Profile: type (open source, commercial, internal, hybrid),
  stage, audience, repository path, and public URLs (landing page, docs site,
  app, package registry pages).
- On a re-run, the previous Findings for this Category. Mark
  `previousStatus` on each.

On your own, build a short Profile first from the README, package manifests,
and docs config. Record what you could not find as Open Questions.

Before checking anything, write down two things: the first-time user (who
they are and what they already know) and the first success (the smallest
result that proves the product works for them, such as a first API response,
a rendered page, or a first project created). Every Check below is measured
against them. If the docs never name a first success, that is evidence for
`onboarding-docs-05`.

## Checklist

"Has an interface" means a CLI, library, SDK, or API. "SaaS" means a hosted
product people sign up for.

| ID | Check | Applies to | How to verify |
|---|---|---|---|
| onboarding-docs-01 | The README says what the product is and why someone would use it, within its first screen | all with a repository | Read the README GitHub or GitLab would render (`.github/`, the root, or `docs/`). Quote the first paragraph. Fail if it opens with badges, a logo, and install steps but no plain statement of what the product does. |
| onboarding-docs-02 | The README has install steps, a minimal usage example with expected output, links to the full docs and to help, and names the license | open source, hybrid; internal with a repository | Find each part in the README. Name any part that is missing. The license is a pass if the README names it or links the `LICENSE` file. (Bhatti et al., *Docs for Developers*) |
| onboarding-docs-03 | Prerequisites and supported versions are stated before the first install step: runtimes, operating systems, browsers, accounts, and keys | all | Read the install section and the quickstart. Compare the stated versions with the manifest constraints (`engines`, `requires-python`, `rust-version`, `go` directive, CI matrix). Fail when they disagree or are missing. |
| onboarding-docs-04 | Every documented install path works for each supported platform | has an interface; self-hosted apps | List each path (package manager, binary, container, source). Confirm that the package or image exists at the documented name and version: `npm view <pkg> version`, `pip index versions <pkg>`, `curl -sSIL` on release asset URLs, `docker manifest inspect <image>`. Run the install in a scratch directory only when it is safe and quick (see below). Otherwise read the steps and check each command exists. |
| onboarding-docs-05 | A getting-started guide or quickstart exists, is linked from the README and the docs home, and ends in a named, observable first success with expected output | all | Find the guide. Quote the step that shows the result: output, a screenshot, or "you should see". Fail when it ends without telling the reader what success looks like. (Carroll, *The Nurnberg Funnel*) |
| onboarding-docs-06 | Time to first success is short and has no blocking gates: no manual approval, waitlist, sales call, or credit card before the first success | all; commercial SaaS and APIs especially | Count the steps, the accounts, and the waits between landing and first success. Note every manual gate. Ask the owner for measured time to first success if they have it. Treat more than about 15 minutes for a library or CLI, or any human approval step, as a fail unless the Goals explain it. (Carroll, *The Nurnberg Funnel*) |
| onboarding-docs-07 | Code in the quickstart and examples is current, copyable, and tested | has an interface | Compare quickstart code against current exported names, flags, and endpoints in the source. Look for CI that runs examples or doctests (`doctest`, `examples/` built in CI, snippet tests). Fail on a name that no longer exists. Note untested samples as a risk. (Bhatti et al., *Docs for Developers*) |
| onboarding-docs-08 | The docs cover all four reader needs and keep them apart: tutorial, how-to guides, reference, explanation | all past idea stage | Map docs pages or headings to the four types. Name the missing types. Note pages that mix them, such as a tutorial that turns into option reference. |
| onboarding-docs-09 | API, CLI, and config reference is complete and is generated from the source or checked against it | has an interface; self-hosted apps with config | Compare the reference with the source of truth: `<cli> --help` and subcommands, the OpenAPI or GraphQL schema, exported symbols, the config schema. List undocumented items. Note whether a generator (OpenAPI, typedoc, rustdoc, Sphinx autodoc) produces the reference. |
| onboarding-docs-10 | Runnable examples or starter templates exist for the main use cases and are linked from the docs | has an interface; platforms and frameworks | Look for `examples/`, a templates repository, `create-*` scaffolders, or a sandbox link. Check that each example pins a version that still exists. |
| onboarding-docs-11 | Troubleshooting covers the errors new users actually hit, with the exact message and the fix | all past prototype | Find a troubleshooting or common-errors page. Check that its entries quote real error strings from the source (`grep` a few). An FAQ alone is a fail if it is the only place answers live. (Bhatti et al., *Docs for Developers*) |
| onboarding-docs-12 | The docs site has search that finds pages by their main terms | products with a docs site of more than a few pages | Open the docs home and look for a search box or index. Search for two terms from the reference and confirm results. A single README needs no search: `na`. |
| onboarding-docs-13 | Published docs match the current release, and older supported majors have their own docs or a version selector | has an interface; versioned self-hosted apps | Compare the version the docs show with the latest release tag or registry version. Check that a flag or field added in the latest release appears in the docs. If more than one major is supported, look for a version selector. |
| onboarding-docs-14 | Docs and README have no broken links or anchors | all | Crawl with `lychee` if installed, otherwise with `curl` (see below). Report each broken URL with the page it is on. |
| onboarding-docs-15 | Docs source lives in version control, builds in CI, and published pages link to their source ("edit this page") | all with public docs | Find the docs source (`docs/`, `website/`, a docs repository). Find the CI job that builds or deploys it. Fetch a docs page and look for an edit or source link. |
| onboarding-docs-16 | Every breaking release has an upgrade or migration guide with concrete before and after steps | has an interface; self-hosted apps; past first major release | List major versions or breaking releases from tags or the registry. Find a migration guide for each recent one. A changelog line that says "breaking" with no steps is a fail. |
| onboarding-docs-17 | The docs tell a stuck user where to get help | all | Look for a support, help, or "getting help" link in the README, the docs footer or sidebar, and the troubleshooting page. Whether that channel works belongs to `community`. |
| onboarding-docs-18 | A first-time visitor can find the start: the landing page and the app link to the docs and the quickstart in one click | all with a landing page or app | `curl -sSL` the landing page and look for links to docs and to getting started. In the app, look for a help or docs link. |
| onboarding-docs-19 | Sign-up asks only for what the first success needs and lands the user on a guided first action, not a blank screen | commercial SaaS, hybrid with a hosted app | Read the sign-up and post-sign-up route code, or ask the owner for a walkthrough or recording. Do not create accounts in production. List the fields asked and the first screen shown. (Carroll, *The Nurnberg Funnel*) |
| onboarding-docs-20 | Empty states explain what belongs there and offer the action that fills them | commercial SaaS, apps with a UI | Find empty-state components or zero-data branches in the UI source (`length === 0`, `EmptyState`). Check that each main list or dashboard has text and a primary action. |
| onboarding-docs-21 | In-app help is contextual, short, and skippable, and links to the docs; no long forced tour | commercial SaaS, apps with a UI | Look for tour or tooltip libraries and help links in the UI source. Fail on a forced multi-step tour before first use, or on no route from the app to the docs. |
| onboarding-docs-22 | Docs exist in each language the Goals target, covering at least install, the quickstart, and troubleshooting, and a fluent person reviewed them (no unreviewed machine translation) | only when the Goals or Profile name non-English markets; `na` otherwise, citing the Profile | List locales from the docs config (`i18n.locales` in `docusaurus.config.*`, `languages` in `hugo.toml` or `mkdocs.yml`, `i18n/<lang>/`, `content/<lang>/`). Fetch the quickstart in each locale. Ask the owner who reviews translations. |
| onboarding-docs-23 | Every docs page links to its other language versions, labelled in their own language (not flags); the switch keeps the reader on the same page and is remembered; nobody is redirected by IP address | same as 22 | Read the switcher markup in `curl -sSL` of one deep page and follow a link: it lands on the same page in the other locale, not the docs home. Compare `curl -sSIL -H 'Accept-Language: de' <page>` with no header: a suggestion is fine, a forced redirect with no way back fails. |
| onboarding-docs-24 | A translation workflow keeps locales current: a named process or platform syncs from the source language, outdated pages are detected and marked, and untranslated pages fall back to the source language with a notice | same as 22 | Find `crowdin.yml`, a Weblate or Transifex config, `l10n.toml`, or a documented PR process. For two pages compare `git log -1 --format=%cs` of the source and the translation; a translation older than a breaking source change, with no "outdated" banner, fails. |
| onboarding-docs-25 | Docs have an owner and a review cadence: stale pages are detected (a last-reviewed date, page analytics, or an issue label), and a feature is not done until its docs are updated | all with docs beyond the README | Look for `CODEOWNERS` entries on docs paths, last-reviewed front matter, and a docs item in the PR or MR template; `git log -1 --format=%cs -- <page>` on the most visited pages. (Bhatti et al., *Docs for Developers*) |

### Trying an install

Run a documented install only when all of these hold: it needs no account,
key, or payment; it needs no `sudo` and changes no global state; it runs in a
fresh temporary directory or a container; and it finishes in a few minutes.
Record the command and the last lines of output as `command` evidence. If any
condition fails, read the steps instead and say so in the evidence.

### Crawling links

```console
$ lychee --no-progress --format json --max-concurrency 8 'https://docs.example.org/' README.md 'docs/**/*.md'
```

Without `lychee`, extract `href` values from the docs pages with `curl -sSL`
and check each with `curl -sS -o /dev/null -w '%{http_code} %{url_effective}\n' -L`.
Stay on the product's own hosts plus outbound links found on its pages, and
keep the crawl polite.

## Beyond the checklist

The checklist is the floor. Use your own knowledge of documentation and
developer experience to look further: a quickstart that assumes a tool it
never installs, docs that only work on one operating system, screenshots of
an old UI, terminology that differs between README and docs, reference pages
with no examples, an error message in the product that points nowhere. Report
each as an extra Finding with IDs `onboarding-docs-x1`, `onboarding-docs-x2`,
and so on, with the same evidence rules.

## Open Questions

Ask only what files, URLs, and CLIs cannot tell you:

- Who is the first-time user, and what do they consider a first success?
- Is time to first success measured? What is it, and where does the data live?
- Which platforms, runtimes, and versions are supported, and which only
  happen to work?
- Which major versions are still supported, and for how long?
- Where are the docs hosted, and is any docs content outside the repository
  (a wiki, a CMS, a help-center product)?
- What does a new SaaS user see right after sign-up? A recording or a test
  account the owner provides settles `onboarding-docs-19` to
  `onboarding-docs-21`.
- Which questions do support and community channels hear most from new users?
- Which non-English markets do the Goals target, and who translates and
  reviews docs for them?

## Fix Context

Ask only for Checks that failed. These are open-ended on purpose:

- Describe the person who arrives at the product for the first time: what
  they know, what they are trying to do that day, and what would make them
  give up.
- Where do new users get stuck today, and how do you know? Which support
  threads, issues, or session recordings show it?
- Walk me through how the docs are written, built, previewed, deployed, and
  versioned today. What breaks when a release ships?
- Who reviews docs changes, and who decides what the quickstart promises?
- Which parts of onboarding can change (sign-up fields, approval steps,
  sandbox keys), and which are fixed by sales, legal, or security?
- What docs tooling is already chosen or ruled out, and which generators,
  link checkers, or test runners can run in CI?
- Which writing skills or style guides should a fixing agent follow? The
  `write-tech-readme`, `write-tech-getting-started`, `write-tech-reference`,
  and `write-tech-how-to` skills cover the matching page types.
- Which platforms can a fixing agent actually test an install on?
- How do translations get made and reviewed today, who notices when a
  translated page falls behind, and which locales would you drop rather than
  keep half-current?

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
   name the first-time user and the first success.
2. Ask the owner for the Goals: what they want in the next one to three
   months, hard dates, and what is out of scope.
3. Run the checklist and look beyond it.
4. Grill the Open Questions, then the Fix Context for failed Checks, with the
   `grilling` skill (see `product-audit` for how to load it).
5. Print the Findings in the Return format, then one Fix Prompt built from
   `product-audit/fix-prompt-template.md`, with items ordered by impact on
   the first success.
