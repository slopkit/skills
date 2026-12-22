# Owner questions: product-audit-agent-readiness

Open Questions settle `unknown` Checks. Fix Context questions go to the grill
for failed Checks.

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
