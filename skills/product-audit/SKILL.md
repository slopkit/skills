---
name: product-audit
description: Use when auditing what a product still lacks before or after launch — open source, commercial, or internal — across SEO, agent readiness, positioning, docs, community, launch, analytics, trust and legal, and release reliability; when someone asks "what is missing", "are we ready to launch", or for a product checklist; or when they want a prioritized list of prompts agents can run to fix a project's setup.
license: EUPL-1.2
---

# Product audit

A Run finds what a product still lacks and turns it into an Action Plan: a
prioritized list of Prompts that fresh agents can carry out. It has three
parts: an automatic audit per Category, a grill with the owner, and the plan.
Words follow [GLOSSARY.md](GLOSSARY.md).

You orchestrate. Category skills audit; you dispatch them, grill the owner,
and write the outputs. The audit never changes the product.

## Categories

| Category | Skill | Covers |
|---|---|---|
| seo | `product-audit-seo` | robots.txt, sitemaps, Search Console, meta and Open Graph, canonical URLs, structured data |
| agent-readiness | `product-audit-agent-readiness` | llms.txt, Markdown docs, AGENTS.md, AI crawler rules, MCP and API discoverability, SDKs and API versioning |
| positioning | `product-audit-positioning` | landing page, value proposition, audience, proof, pricing page |
| onboarding-docs | `product-audit-onboarding-docs` | README, getting started, time to first success, reference docs |
| community | `product-audit-community` | contributing guide, code of conduct, issue and PR templates, channels, response times |
| launch-distribution | `product-audit-launch-distribution` | launch channels, changelog, release notes, social presence, newsletter, directories |
| analytics-feedback | `product-audit-analytics-feedback` | product analytics, funnels, feedback channels, error reporting from users |
| trust-legal | `product-audit-trust-legal` | license, privacy policy, terms, security.txt and SECURITY.md, cookie consent, status page |
| release-reliability | `product-audit-release-reliability` | CI, versioning, release process, monitoring, uptime, backups |
| supply-chain-security | `product-audit-supply-chain-security` | CI hardening, pinned dependencies and actions, SBOMs, verifiable provenance, registry account security, vulnerability response |
| accessibility | `product-audit-accessibility` | WCAG 2.2 AA on landing, docs and app, keyboard and focus, contrast, CLI output, accessibility feedback route |
| performance | `product-audit-performance` | Core Web Vitals from field data, page weight, caching and compression, API latency, CLI startup and install size |
| conversion-activation | `product-audit-conversion-activation` | every path from the call to action to first value: sign-up, waitlist, checkout, transactional email, cancel |

Run every Category. One that does not fit the Product Profile returns its
Checks as `na`; never skip a Category silently.

Every Check of every Category is listed as one checklist at
[https://skills.slopkit.dev/skills/product-audit/checks/](https://skills.slopkit.dev/skills/product-audit/checks/).

## Grilling

Load the `grilling` skill by name. If it is not installed, install it:

```console
$ npx skills add https://github.com/mattpocock/skills --skill grilling --yes
```

If that fails, fetch
`https://raw.githubusercontent.com/mattpocock/skills/main/skills/productivity/grilling/SKILL.md`
and follow it as written. Every grill below uses it: rounds, numbered
questions, a recommended answer for each, and wait.

For other sources, pinning, or a folder with sibling files, follow the
`skill-retrieval` skill.

## Run

The Run folder is `docs/product-audit/YYYY-MM-DD/` in the audited repository.

### 1. Checklist first

Before anything else, copy [checklist-template.md](checklist-template.md) to
`<run folder>/checklist.md` and fill in the product, date, and mode. Mirror it
in your own todo tool if you have one. Tick a line only when its result is in
`audit.json`. On any restart, resume at the first unticked line.

### 2. Previous Run

If `docs/product-audit/` has earlier Runs, ask the owner whether to read the
latest one. If they say no, do not open it. If they say yes, ask whether Checks
that passed last time should be verified again or carried over. Pass the
previous Findings to each Category so it can mark `previousStatus`.

### 3. Product Profile

Draft it from the repository and the public URLs you can find: README,
package manifests, deploy config, the landing page. Note what you could not
find; the grill asks for it.

### 4. Dispatch the audit

Dispatch one subagent per Category, all at once. Give each:

- its skill name and the instruction to load it;
- the Product Profile so far, the repository path, and the URLs;
- the previous Findings for that Category, when the owner allowed it;
- "Read only. Return the JSON in the skill's Return format."

If you cannot dispatch subagents, run the Category skills yourself, one at a
time, in checklist order, and grill between them.

### 5. Grill what does not wait for Findings

While the audit runs, grill the Product Profile gaps (type, hosted or distributed, stage, audience,
URLs, accounts) and the Goals: what the owner wants in the next one to three
months, hard dates, and what is out of scope. Goals set the priorities.

### 6. Collect and grill the Findings

Merge each Category's return into `audit.json` (schema:
[audit.schema.json](audit.schema.json)). Then grill the Open Questions as one
design tree: group them by Category, ask the frontier in rounds. Go deeper
than the questions as written; use your own knowledge of the field to ask what
the Category could not.

When answers settle a Check, update it with `owner` evidence. When answers
reopen something (a new URL, a second repository, a dashboard export), dispatch
a follow-up for that Category with the new facts. Repeat until the Run is
Complete: no Finding is `unknown`. A gap the owner cannot or will not fill
becomes an Accepted Unknown.

### 7. Grill the Fix Context

For every Category with a failed Check, ask its Fix Context questions, then
follow the answers. These are open-ended: how the thing works today, who owns
it, what was tried, what is off limits, which tools and access exist. The goal
is that an agent can fix every item without coming back.

Then ask whether the owner wants a Meta-Prompt that orchestrates all fixes. If
yes, also grill: where the code is hosted, the branch and merge-request
workflow, who reviews, which MCP servers and CLIs can act (DNS, Search
Console, analytics, registrar, hosting, socials), what needs approval, how
much may run in parallel, and how a fix is verified.

### 8. Build the Action Plan

Turn every failed Finding and every Accepted Unknown into plan items:

- **One item, one change.** It fits one merge request. Merge trivial fixes in
  the same Category into one item; split large ones.
- **Priority.**
  - P0: broken or harmful now (site down, `Disallow: /` on a public site, a
    leaked secret, no license on open source code).
  - P1: high impact on the Goals.
  - P2: worth doing.
  - P3: polish.
  Within a priority, smaller effort first. An item that blocks another is
  raised to at least the priority of what it blocks.
- **Accepted Unknowns** become "verify" items, usually P2.
- Each item gets a self-contained `prompt`: goal, where, constraints from the
  Fix Context, and an acceptance check a fresh agent can run.

### 9. Write the outputs

Into the Run folder:

| File | From |
|---|---|
| `audit.json` | the merged data; validate it against `audit.schema.json` |
| `prompt-<category>-fixes.md` | [fix-prompt-template.md](fix-prompt-template.md), one per Category with plan items |
| `prompt-meta.md` | [meta-prompt-template.md](meta-prompt-template.md), only when the owner asked for it |
| `report.html` | [report-template.html](report-template.html) |
| `checklist.md` | ticked to the last line |

To write `report.html`, copy the template and replace the contents of
`<script id="audit-data" type="application/json">` with `audit.json`. Escape
every `<` as `<` inside the JSON, so no `</script>` or `<!--` in an
evidence excerpt can break the page:

```console
$ node -e 'const fs=require("fs");const d=fs.readFileSync("audit.json","utf8").replace(/</g,"\\u003c");const t=fs.readFileSync(process.argv[1],"utf8");fs.writeFileSync("report.html",t.replace(/(<script id="audit-data" type="application\/json">)[\s\S]*?(<\/script>)/,(m,a,b)=>a+"\n"+d+"\n"+b))' <path-to>/report-template.html
```

The page renders from that block and works from `file://` with no network.
Open it once to check that it renders; if the JSON cannot be read, the page
says so instead of rendering.

Finish by telling the owner the folder path, the count of items per priority,
and the first three P0 or P1 items.

## Adding a Category

Follow [category-contract.md](category-contract.md), add a row to the table
above and to `checklist-template.md`, and render the fragments.

<!-- fragment:license -->
Copyright 2026 Witold Sosnowski (copyright@wsosnowski.pl). SPDX-License-Identifier: EUPL-1.2
<!-- /fragment:license -->
