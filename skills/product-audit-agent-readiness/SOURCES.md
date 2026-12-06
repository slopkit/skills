# Sources and research notes

These notes record the sources behind `product-audit-agent-readiness`. They
are background, not rules. All sources were accessed on 2026-12-06. Standards
in this area move fast; recheck the drafts and crawler lists before changing a
Check.

## llms.txt and Markdown docs

### The /llms.txt file

- [The /llms.txt file](https://llmstxt.org/), Jeremy Howard, llmstxt.org.
- Takeaway: `/llms.txt` is Markdown at the site root or a subpath, with a
  required H1, a blockquote summary, and H2 sections of `[name](url): notes`
  links. Pages agents need should have a Markdown version at the same URL plus
  `.md` (`index.md` for directory URLs), discoverable through
  `rel="alternate" type="text/markdown"`.
- Checks: agent-readiness-01, 02, 04, 06.

### How to serve documentation for agents

- [How to serve documentation for agents](https://vercel.com/kb/guide/how-to-serve-documentation-for-agents),
  Vercel Knowledge Base, updated 2026-09-17.
- Takeaway: serve Markdown on `Accept: text/markdown` and at explicit `.md`
  URLs, publish `llms.txt` and `llms-full.txt`, send `Vary: Accept` so caches
  keep HTML and Markdown apart, and point Markdown back to the HTML page with
  `Link: <...>; rel="canonical"`. Verified live: `curl -sSI -H 'Accept:
  text/markdown' https://vercel.com/docs/functions` returns `text/markdown`,
  `Vary: Accept`, and a canonical `Link`.
- Checks: agent-readiness-03, 04, 05, 06.

### Markdown for Agents

- [Markdown for Agents](https://developers.cloudflare.com/fundamentals/reference/markdown-for-agents),
  Cloudflare docs; announced in the Cloudflare changelog on 2026-02-12.
- Takeaway: Cloudflare can convert HTML to Markdown at the edge for clients
  that send `Accept: text/markdown`. Content negotiation is becoming a
  platform feature, not a custom build.
- Checks: agent-readiness-05.

### The current state of content negotiation for AI agents

- [The Current State of Content Negotiation for AI Agents](https://www.checklyhq.com/blog/state-of-ai-agent-content-negotation/),
  Checkly blog, 2026-02-19.
- Takeaway: several coding agents send `Accept: text/markdown`;
  Codex, Gemini CLI, Copilot, and Windsurf did not when tested. Serve both
  negotiation and `.md` URLs, because agents differ.
- Checks: agent-readiness-04, 05.

### AI features and your website (Google)

- [AI features and your website](https://developers.google.com/search/docs/appearance/ai-features),
  Google Search Central.
- Takeaway: AI Overviews and AI Mode need a page that is indexed,
  snippet-eligible, and crawlable, plus inclusion in the Search Console
  generative AI setting. Google Search does not use llms.txt and needs no
  AI-specific markup. This bounds the impact of the llms.txt Checks and keeps
  classic indexing in `seo`.
- Checks: agent-readiness-07, 08, 22, 23 (and the Notes on impact).

## Repository instructions and skills

### AGENTS.md

- [AGENTS.md](https://agents.md/), stewarded by the Agentic AI Foundation
  under the Linux Foundation.
- Takeaway: a Markdown "README for agents" at the repository root, with
  nested files in monorepos where the closest file wins. It holds build and
  test commands, code style, and security notes. Many coding agents read it.
- Checks: agent-readiness-13.

### Agent Skills specification

- [Specification](https://agentskills.io/specification), Agent Skills.
- Takeaway: a skill is a directory with a `SKILL.md` that has `name` and
  `description` frontmatter and Markdown instructions, loaded progressively.
  It is the portable way to package prompts for a product's tasks.
- Checks: agent-readiness-20.

### Context7

- [Context7 docs](https://context7.com/docs) and
  [Adding libraries](https://context7.com/docs/adding-libraries), Upstash.
- Takeaway: Context7 serves version-specific library docs to coding agents.
  Public GitHub repositories are added at `context7.com/add-library`, and a
  `context7.json` in the repository controls what is indexed. Verified live:
  `https://context7.com/api/v1/search?query=<name>` returns library ids and
  last update dates.
- Checks: agent-readiness-21.

## AI crawlers and robots.txt

### Overview of OpenAI crawlers

- [Overview of OpenAI Crawlers](https://developers.openai.com/api/docs/bots),
  OpenAI.
- Takeaway: `GPTBot` is for training, `OAI-SearchBot` for ChatGPT search, and
  `ChatGPT-User` for user-initiated fetches, which robots.txt may not govern.
  The settings are independent, so a site can allow search and refuse
  training. IP lists are published per bot.
- Checks: agent-readiness-09, 10, 11.

### Anthropic's crawlers

- [Does Anthropic crawl data from the web, and how can site owners block the crawler?](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler),
  Anthropic Help Center.
- Takeaway: `ClaudeBot` (training), `Claude-SearchBot` (search), and
  `Claude-User` (user requests) are separate tokens that honor robots.txt and
  `Crawl-delay`. Anthropic advises against IP blocking because it stops the
  bots from reading robots.txt, and it honors a machine-readable no-training
  signal from October 30, 2026, with explicit `ClaudeBot` rules taking
  priority.
- Checks: agent-readiness-09, 10, 11.

### Google-Extended

- [Overview of the Google-Extended token](https://developers.google.com/crawling/docs/google-extended),
  Google Crawling Infrastructure docs.
- Takeaway: `Google-Extended` is a robots.txt control token, not a crawler.
  It governs Gemini training and grounding outside Search and does not affect
  Search inclusion, ranking, or AI Overviews; the Search Console generative AI
  control handles those. Google plans to support the shared
  `__usage_ai-training` preference in early 2027.
- Checks: agent-readiness-09, 10, 23.

### Perplexity crawlers

- [Perplexity Crawlers](https://docs.perplexity.ai/guides/bots), Perplexity.
- Takeaway: `PerplexityBot` indexes for Perplexity search and is not used for
  training; `Perplexity-User` fetches on a user's request and generally ignores
  robots.txt. WAF rules should match user agent and published IP ranges.
- Checks: agent-readiness-09, 10, 11.

### Applebot-Extended

- [About Applebot](https://support.apple.com/en-us/119829), Apple Support.
- Takeaway: `Applebot-Extended` does not crawl; disallowing it opts content
  out of Apple model training without affecting Apple search.
- Checks: agent-readiness-09, 10.

### CCBot

- [CCBot](https://commoncrawl.org/ccbot), Common Crawl.
- Takeaway: `CCBot` builds the open Common Crawl corpus, honors robots.txt,
  and crawls from verifiable IP ranges. The corpus is a common input to model
  training, so blocking or allowing it is a training decision.
- Checks: agent-readiness-09, 10.

### IETF AI preferences

- [AI Preference Vocabulary](https://datatracker.ietf.org/doc/draft-ietf-aipref-vocab/)
  (draft-ietf-aipref-vocab-08, September 2026) and
  [Associating AI Usage Preferences with Content](https://datatracker.ietf.org/doc/draft-ietf-aipref-attach/)
  (draft-ietf-aipref-attach-05, August 2026), IETF AIPREF working group.
- Takeaway: a draft standard for usage preferences such as AI training,
  carried in a `Content-Usage` robots.txt directive or HTTP header. Still a
  draft, but Anthropic and Google have said they will honor the training
  signal.
- Checks: agent-readiness-10.

## Hosting and bot blocking

### Cloudflare AI Crawl Control and managed robots.txt

- [AI Crawl Control](https://developers.cloudflare.com/ai-crawl-control/) and
  [Managed robots.txt](https://developers.cloudflare.com/bots/additional-configurations/managed-robots-txt/),
  Cloudflare docs.
- Takeaway: Cloudflare can block AI crawlers per crawler at the edge and can
  prepend managed `Disallow` rules for crawlers such as GPTBot, ClaudeBot,
  Google-Extended, Applebot-Extended, and CCBot to the site's own robots.txt,
  or serve one when none exists. The live file can differ from the repository.
- Checks: agent-readiness-11, 12.

### Content Signals Policy

- [Giving users choice with Cloudflare's new Content Signals Policy](https://blog.cloudflare.com/content-signals-policy/),
  Cloudflare blog, 2025-09-24.
- Takeaway: `Content-Signal: search=yes, ai-train=no` style lines separate
  search, AI input, and AI training. Managed robots.txt on millions of domains
  sets `ai-train=no` by default, so an owner may carry a training opt-out they
  never chose. Signals are preferences, not enforcement.
- Checks: agent-readiness-10, 12.

## MCP, APIs, and CLIs

### The MCP Registry

- [The MCP Registry](https://modelcontextprotocol.io/registry/about),
  Model Context Protocol, in preview.
- Takeaway: the official metadata registry for public MCP servers, with
  reverse-DNS names tied to a verified GitHub account or domain and a REST API
  meant for aggregators. Verified live:
  `https://registry.modelcontextprotocol.io/v0/servers?search=<name>` returns
  `server.name`, `version`, `websiteUrl`, and `remotes`.
- Checks: agent-readiness-14, 15.

### Writing effective tools for AI agents

- [Writing effective tools for AI agents — with agents](https://www.anthropic.com/engineering/writing-tools-for-agents),
  Anthropic Engineering, 2025-09-11.
- Takeaway: errors should tell the agent how to fix the call, responses should
  be token-efficient with pagination and filtering, and tools should be
  namespaced and few. Applies to MCP tools, APIs, and CLIs alike.
- Checks: agent-readiness-14, 17, and the `x` examples.

### Problem Details for HTTP APIs

- [RFC 9457: Problem Details for HTTP APIs](https://www.rfc-editor.org/rfc/rfc9457.html),
  IETF, July 2023.
- Takeaway: `application/problem+json` with `type`, `title`, `status`,
  `detail`, and `instance` is the standard machine-readable error body;
  `detail` should help the client fix the problem.
- Checks: agent-readiness-17.

### OpenAPI Specification

- [OpenAPI Specification](https://spec.openapis.org/oas/latest.html),
  OpenAPI Initiative.
- Takeaway: the standard machine-readable description of an HTTP API; agents,
  SDK generators, and MCP bridges consume it directly.
- Checks: agent-readiness-16.

### Command Line Interface Guidelines

- [Command Line Interface Guidelines](https://clig.dev/), Aanand Prasad, Ben
  Firshman, Carl Tashian, Eva Parish.
- Takeaway: help on `-h` and `--help` for every subcommand, `--json` for
  machine output on stdout, errors on stderr, zero exit on success and
  non-zero on failure, never require a prompt, and skip prompts when stdin is
  not a TTY.
- Checks: agent-readiness-18, 19.

## Being cited in AI answers

### GEO: Generative Engine Optimization

- [GEO: Generative Engine Optimization](https://arxiv.org/abs/2311.09735),
  Aggarwal et al., KDD 2024.
- Takeaway: content changes such as adding citations, quotations, and
  statistics raised visibility in generative engine answers by up to 40%, with
  effects that vary by domain. Plain, factual, quotable pages are the lever
  the owner controls.
- Checks: agent-readiness-22, 23.

## Developer API surface

### Azure SDK General Guidelines: Introduction

- [Azure SDK General Guidelines: Introduction](https://azure.github.io/azure-sdk/general_introduction.html),
  Microsoft, accessed 2026-12-06.
- Takeaway: SDKs should be idiomatic per language, consistent, approachable,
  diagnosable, and dependable; breaking changes are costly and need strong
  justification. The guidelines cover .NET, Java, Python, TypeScript, Go,
  Rust, C, C++, Android, and iOS.
- Checks: agent-readiness-24.

### The Deprecation HTTP Response Header Field (RFC 9745)

- [RFC 9745](https://www.rfc-editor.org/rfc/rfc9745.html), IETF, March 2025,
  accessed 2026-12-06.
- Takeaway: `Deprecation: @<unix time>` says a resource is or will be
  deprecated; `Link: rel="deprecation"` points to the policy or migration
  notes; `Sunset` (RFC 8594) gives the date it stops responding and must not
  precede the deprecation date.
- Checks: agent-readiness-25.

### API Versions (GitHub REST API)

- [API Versions](https://docs.github.com/en/rest/about-the-rest-api/api-versions),
  GitHub Docs, accessed 2026-12-06.
- Takeaway: a worked example: versions named by date in a request header,
  breaking changes only in a new version, the previous version supported for
  at least 24 months, `Deprecation` and `Sunset` headers on closing versions,
  and a breaking-changes page per version.
- Checks: agent-readiness-25, 27.

### Rate limits and RateLimit header fields

- [Rate limits for the REST API](https://docs.github.com/en/rest/using-the-rest-api/rate-limits-for-the-rest-api),
  GitHub Docs, accessed 2026-12-06.
- [RateLimit header fields for HTTP](https://datatracker.ietf.org/doc/draft-ietf-httpapi-ratelimit-headers/),
  IETF HTTPAPI working group Internet-Draft, accessed 2026-12-06.
- Takeaway: GitHub documents limits and sends `x-ratelimit-limit`,
  `-remaining`, `-used`, `-reset`, plus `retry-after` on secondary limits,
  and tells clients to wait rather than retry. The IETF draft standardises
  `RateLimit-Policy` and `RateLimit`; it is still a draft, so the `X-` style
  passes too.
- Checks: agent-readiness-26.

### API keys (Stripe)

- [API keys](https://docs.stripe.com/keys), Stripe Docs, accessed 2026-12-06.
- Takeaway: sandboxes have their own keys (`pk_test_`, `sk_test_`) and data
  isolated from live mode (`pk_live_`, `sk_live_`), with test cards and
  fixtures for simulated objects. The prefix lets people and secret scanners
  tell test keys from live ones.
- Checks: agent-readiness-28.
