---
name: product-audit-agent-readiness
description: Use when auditing how well AI agents and LLM answer engines can discover, read, and use a product — llms.txt and llms-full.txt, Markdown versions of docs, AGENTS.md, robots.txt rules for GPTBot, ClaudeBot and other AI crawlers, CDN bot blocking, MCP servers and the MCP registry, OpenAPI specs, agent-friendly CLIs and errors, agent skills, Context7, being cited in AI answers, API SDKs, versioning and deprecation, rate limit headers, an API changelog, and sandbox keys. Part of product-audit; also runs on its own.
license: EUPL-1.2
---

# Product audit: agent readiness

This Category checks whether AI agents and LLM-based answer engines can find
the product, read its docs, and act on it: llms.txt, Markdown docs, AGENTS.md,
a deliberate AI crawler policy, hosting that does not block agents by
accident, MCP servers, machine-readable API and CLI surfaces, agent skills,
docs indexes for agents, and pages that AI answers can cite. It also covers
the API surface agents and developers build on: official SDKs, versioning
and deprecation, rate limits, an API changelog, and test keys. Classic search
(robots.txt rules for Googlebot and Bingbot, sitemaps, Search Console,
structured data) belongs to `seo`. README and getting-started quality belong
to `onboarding-docs`. Words follow `product-audit/GLOSSARY.md`; sources are in
[SOURCES.md](SOURCES.md).

Whether AI crawlers are allowed or blocked is the owner's choice. This
Category never fails a product for blocking them. It fails a product when the
policy is accidental, inconsistent, or works against the Goals.

## Inputs

- The Product Profile: type (open source, commercial, internal, hybrid),
  stage, audience, repository path, and public URLs (site, docs, API, status).
- The Goals, when known. They decide whether agent traffic is wanted.
- On a re-run, the previous Findings for this Category. Set
  `previousStatus` on each Finding from them.

Run on its own, build a short Profile first (see "On its own").

## Checklist

People can tick these Checks off by hand at [https://skills.slopkit.dev/skills/product-audit/checks/#agent-readiness](https://skills.slopkit.dev/skills/product-audit/checks/#agent-readiness).

Replace `<site>`, `<docs>`, and `<page>` with the product's own URLs. `<page>`
is one real docs page; pick a long one with code. "Public" means a product with
a public site or docs (open source, commercial, hybrid). "Developer" means the
audience is developers or the product has an API, SDK, or CLI.

| ID | Check | Applies to | How to verify |
|---|---|---|---|
| agent-readiness-01 | `/llms.txt` exists and follows llmstxt.org: an H1 name, a blockquote summary, H2 sections of `[name](url): note` links | public | `curl -sSIL https://<site>/llms.txt` and `https://<docs>/llms.txt` return 200 with a text type; `curl -sSL` it and read the structure |
| agent-readiness-02 | Every link in llms.txt resolves, and the file lists the pages that matter now (no retired pages, no missing core guides) | public | Extract the links and `curl -sSIL -o /dev/null -w '%{http_code} %{url_effective}\n'` each; compare against the docs navigation |
| agent-readiness-03 | Docs-heavy products publish `/llms-full.txt` with the full docs as Markdown, regenerated on deploy | public, developer | `curl -sSIL https://<docs>/llms-full.txt`; check its size and that a recently changed page's text is in it; find the generator in the docs build |
| agent-readiness-04 | Docs pages have a Markdown twin at the same URL plus `.md` (or `index.md`) | public, developer | `curl -sSIL https://<docs>/<page>.md` returns 200 and a Markdown body, not HTML or a 404 page |
| agent-readiness-05 | Docs answer `Accept: text/markdown` with Markdown, send `Vary: Accept`, and keep HTML for browsers | public, developer | `curl -sSI -H 'Accept: text/markdown' https://<docs>/<page>` shows `Content-Type: text/markdown` and `Vary: Accept`; the same URL without the header is HTML |
| agent-readiness-06 | Agents can find the Markdown: HTML pages carry `<link rel="alternate" type="text/markdown">` or a `Link` header, and Markdown responses point back with `rel="canonical"` | public, developer | `curl -sSL https://<docs>/<page>` and look in `<head>`; `curl -sSI` the `.md` URL for a `Link` header |
| agent-readiness-07 | Docs and key product pages render their text in the server response, not only after JavaScript runs | public | `curl -sSL https://<docs>/<page>` and look for a sentence you see in the browser; an empty `<div id="root">` fails |
| agent-readiness-08 | Public docs, pricing, and API reference are readable without a login, cookie wall, or interstitial | public | `curl -sSIL` each; a redirect to a login or consent page, a 401, or a 403 fails |
| agent-readiness-09 | robots.txt names AI crawlers on purpose, by token, and the choice per crawler matches the Goals | public | `curl -sSL https://<site>/robots.txt`; look for groups for the tokens in the crawler table below; ask the owner if the Goals do not settle intent |
| agent-readiness-10 | Training crawlers and answer-time crawlers are decided separately (training opt-out does not also hide the product from AI search) | public | In robots.txt, compare the rules for GPTBot, ClaudeBot, Google-Extended, Applebot-Extended, CCBot with OAI-SearchBot, Claude-SearchBot, PerplexityBot; read any `Content-Signal` or `Content-Usage` line |
| agent-readiness-11 | The CDN, WAF, or host does not block the AI agents the policy allows | public | For each allowed token, `curl -sSIL -A '<UA string> <token>' https://<site>/` and `https://<docs>/<page>`; a 403, 429, or challenge page where robots.txt allows fails |
| agent-readiness-12 | A managed robots.txt from the host (for example Cloudflare's) is known to the owner and agrees with the repository's robots.txt | public | Diff the live robots.txt against the file in the repository; text the repository does not have, such as a managed block or a `Content-Signal` line, means the host adds it |
| agent-readiness-13 | The repository has an `AGENTS.md` (root, plus nested ones in large monorepos) with build, test, and lint commands that work | open source, hybrid, internal | Read `AGENTS.md`; run its test or lint command if it is safe and read only; check that `CLAUDE.md` or other agent files do not contradict it |
| agent-readiness-14 | Products with an API or actions users take ship an MCP server, local or remote, with install docs | developer, commercial | Search the repository and docs for `modelcontextprotocol`, `mcp`, `server.json`; find the install page |
| agent-readiness-15 | The MCP server is listed in the official MCP registry under a verified namespace, at the current version | open source, commercial (when 14 applies) | `curl -sS 'https://registry.modelcontextprotocol.io/v0/servers?search=<name>'`; compare `version` and `websiteUrl` with the latest release |
| agent-readiness-16 | The API publishes a machine-readable spec (OpenAPI or JSON Schema) at a stable public URL, linked from the docs and matching the live API | developer | Find the spec in the repository and on the docs; `curl -sSIL` its URL; spot-check two endpoints against the code |
| agent-readiness-17 | API and tool errors are machine-readable and say how to fix the call (for example RFC 9457 `application/problem+json` with a useful `detail`) | developer | Send one bad request to a public endpoint, or read the error handler in the code; a bare 500 or an opaque code fails |
| agent-readiness-18 | The CLI has `--help` on every command, accepts every prompted value as a flag, and never needs a TTY | developer (has a CLI) | Run `<cli> --help` and `<cli> <sub> --help`; run one command with stdin closed (`</dev/null`) and see it fail fast with a message, not hang |
| agent-readiness-19 | The CLI offers `--json` (or similar) for its data commands, keeps data on stdout and errors on stderr, and exits non-zero on failure | developer (has a CLI) | Run a read command with `--json` and parse it with `jq`; run a failing command and check `echo $?` and that stdout is empty |
| agent-readiness-20 | The product ships agent skills or packaged prompts for its main tasks, in the Agent Skills `SKILL.md` format | developer | Look for `skills/*/SKILL.md`, `.agents/skills/`, or a published skills repo; check `name` and `description` frontmatter |
| agent-readiness-21 | Libraries, SDKs, and frameworks are indexed in a docs index for agents such as Context7, at a current version | open source, developer | `curl -sS 'https://context7.com/api/v1/search?query=<name>'` and find the product's library id; look for `context7.json` in the repository |
| agent-readiness-22 | The site has plain factual pages AI answers can quote: what the product is, who it is for, limits and pricing in text, comparisons with alternatives, and an FAQ | public | Read the landing, pricing, and docs index; facts that exist only in images, videos, or tabs that need JavaScript fail |
| agent-readiness-23 | The owner knows how AI answer engines describe the product today and whether they cite its own pages | public | Owner question; the audit does not query answer engines |
| agent-readiness-24 | Official SDKs exist for the languages most of the audience uses, are generated from or tested against the spec, and are released when the API changes | developer (has a public API) | Find the SDK page in the docs; `npm view <sdk> version time.modified`, `pip index versions <sdk>`, or the registry page for each; compare the last SDK release with the last spec change; look for generator config in the SDK repos |
| agent-readiness-25 | The API has a stated versioning scheme and a deprecation policy with a minimum notice period, and deprecated endpoints say so in responses (`Deprecation`, `Sunset`, `Link: rel="deprecation"`) | developer (has a public API) | Find the versioning and deprecation page; `curl -sSI` a deprecated endpoint or grep the server code for `Deprecation` and `Sunset`; a removal with no notice in the changelog fails |
| agent-readiness-26 | Rate limits are documented per plan or endpoint, responses carry the current limit state in headers (`RateLimit` and `RateLimit-Policy`, or `X-RateLimit-*`), and a 429 carries `Retry-After` | developer (has a public API) | Read the limits page; `curl -sSI` a public endpoint and list the limit headers; read the limiter middleware for the 429 response |
| agent-readiness-27 | A dated API changelog lists every change to the API surface, marks breaking ones, and links migration steps | developer (has a public API) | Find the API changelog or breaking-changes page; compare its newest entry with `git log -1 --format=%cs -- <spec file>`. The product changelog as a whole is `launch-distribution-16` |
| agent-readiness-28 | Developers and agents can try the API without real data or payment: a sandbox or test mode with its own keys, key prefixes that tell test from live, and documented test fixtures | developer (has a public API); commercial especially | Find the testing page; check the key format in the auth code (for example `_test_` and `_live_` prefixes); ask the owner whether test keys are self-serve |

AI crawler tokens to look for in robots.txt (agent-readiness-09 to 12):

| Token | Operator | Use |
|---|---|---|
| `GPTBot` | OpenAI | training |
| `OAI-SearchBot` | OpenAI | ChatGPT search results |
| `ChatGPT-User` | OpenAI | fetches on a user's request; may ignore robots.txt |
| `ClaudeBot` | Anthropic | training |
| `Claude-SearchBot` | Anthropic | search indexing |
| `Claude-User` | Anthropic | fetches on a user's request |
| `Google-Extended` | Google | Gemini training and grounding outside Search; no effect on Search or AI Overviews |
| `PerplexityBot` | Perplexity | Perplexity search results; not training |
| `Perplexity-User` | Perplexity | fetches on a user's request; generally ignores robots.txt |
| `Applebot-Extended` | Apple | training only; no effect on Apple search |
| `CCBot` | Common Crawl | open crawl corpus widely used for model training |

Notes:

- Google says AI Overviews and AI Mode do not use llms.txt and need only
  normal Search eligibility. Do not raise the impact of 01 to 06 because of
  Google. They matter for coding agents and answer engines that fetch pages.
- A `Disallow: /` for `*` hides the site from every agent. Report it here as
  well as in `seo`, with `impact: high`.
- Internal products: 01 to 12, 21, 22, and 23 are usually `na` (cite the
  Profile type). 13, 14, and 16 to 20 still apply when internal teams use
  agents, and 24 to 28 when other teams build on the API.

## Beyond the checklist

The checklist is the floor. Use your own knowledge of agent tooling and AI
search to look further: agent-hostile rate limits, docs split across
subdomains that llms.txt does not cover, token-heavy pages that bury the
answer, OAuth flows an agent cannot finish, missing pagination or filtering in
tool responses, stale examples that agents copy, an MCP server that exposes
dozens of overlapping tools. Report each as an extra Finding with IDs
`agent-readiness-x1`, `agent-readiness-x2`, and so on, with the same evidence
rules.

## Open Questions

Typical facts only the owner has:

- Does the owner want AI crawlers to train on the content, to show it in AI
  answers, both, or neither? Is that written down anywhere?
- Which CDN, WAF, or host sits in front of the site and docs, and which bot
  settings are on (AI crawler blocking, managed robots.txt, bot fight modes)?
- Is there an MCP server, an official one in progress, or a community one the
  owner endorses? Under which namespace would it be published?
- Is the API public, partner-only, or internal? Is the OpenAPI spec the source
  of truth or generated from code?
- What does the Search Console "Search generative AI features" setting say
  (for Google AI Overviews and AI Mode)?
- How do ChatGPT, Claude, Perplexity, and Google AI Overviews describe the
  product today? Which pages do they cite, and is anything wrong?
- Which agents do the product's own users run (coding agents, chat
  assistants), and what do they complain about?
- Which languages do API users write in, what deprecation notice do contracts
  promise, and what are the rate limits per plan?

## Fix Context

Ask a question only when a Check it names failed. Ask open-ended:

- How are the docs built and deployed today, and where would a generated
  llms.txt, llms-full.txt, or `.md` twin fit into that build? (01 to 06)
- How does the site render: which pages are static, which are client-side, and
  what has kept server rendering off so far? (07, 08)
- Who decides what crawlers may do with the content, and what do they want
  agents to be able to do with it? What changed their mind before? (09, 10)
- Which hosting and CDN dashboards exist, who has access, and which bot or WAF
  rules were turned on and why? (11, 12)
- Who owns the API surface and its spec, and how does a change to errors or
  the spec get reviewed and released? (16, 17)
- Who owns the CLI, how is it released, and which commands do scripts and
  agents already depend on? (18, 19)
- Which MCP servers exist or are planned, where would one be hosted, and who
  can publish to the registry under the product's domain or GitHub org? (14,
  15)
- Which tasks would the owner most want an agent to do with the product, and
  who would maintain skills or prompts for them? (13, 20, 21)
- What do the owner and their users believe AI answers get wrong about the
  product, and which pages should be the source of truth? (22, 23)
- How do API changes get versioned, announced, and reflected in the SDKs
  today, who owns each SDK, and what has broken integrators before? (24 to
  28)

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

When run without the orchestrator:

1. Build a short Profile from the repository and public URLs: type, stage,
   audience, site, docs, API, CLI. Ask the owner for what you cannot find.
2. Ask the Goals: what they want in the next one to three months, and whether
   they want agents and AI answers to use the product's content.
3. Audit every Check above, plus your own `x` Findings.
4. Load the `grilling` skill (see `product-audit` for how to install it) and
   grill the Open Questions, then the Fix Context for every failed Check.
5. Print the JSON in the Return format, then one Fix Prompt built from
   `product-audit/fix-prompt-template.md`, items in priority order.

Never change the product during the audit.

<!-- fragment:license -->
Copyright 2026 Witold Sosnowski (copyright@wsosnowski.pl). SPDX-License-Identifier: EUPL-1.2
<!-- /fragment:license -->
