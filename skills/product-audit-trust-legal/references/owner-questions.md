# Owner questions: product-audit-trust-legal

Open Questions settle `unknown` Checks. Fix Context questions go to the grill
for failed Checks.

## Open Questions

Ask only what files, URLs, and CLIs cannot tell you.

- Which personal data does the product collect, including logs, analytics,
  support tools, and email, and which services receive it?
- Where is the company established, and where do the users live?
- Who receives a vulnerability report today, and how fast do they answer?
- Do a privacy policy, terms, DPA, or subprocessor list exist somewhere not
  linked from the site (a shared drive, a sales deck, on request)?
- Is there a SOC 2 report, ISO certificate, or pentest behind any claim?
- Was a trademark search done for the name, and is the name registered?
- How large is the company (for EAA microenterprise exemption), and does it
  sell software in the EU?
- Does the project plan to relicense, dual-license, or sell a commercial edition?
- Is there a data inventory or record of processing, and who keeps it current?
- How many deletion and export requests arrived last year, how were they
  handled, and how long did each take?

## Fix Context

Ask a question only when a related Check failed. Follow the answers deeper.

- Walk me through what personal data the product collects, from the first page
  view to a deleted account, and every service it passes through.
- Which jurisdictions do the company and its users sit in, and which laws has
  anyone already looked at for this product?
- Who can review legal text before it goes live: in-house counsel, an outside
  lawyer, a generator service, or only you? What is their turnaround?
- Which policies or legal documents already exist elsewhere (other products,
  the parent company, templates you bought), and may we reuse them?
- When a vulnerability report arrives today, who sees it first, who decides
  severity, and how does a fix reach users? What would you want that to look like?
- How do HTTP headers and redirects reach production: the app, a reverse
  proxy, the CDN, or the hosting platform? Who can change that layer?
- If a secret was found: which system issued it, who can rotate it, and what
  breaks while it is rotated? Is rewriting history allowed?
- Which cookie or consent tool, if any, was tried before, and why was it dropped?
  Would you rather remove the tracking than add a banner?
- What licensing outcome do you want for the project in two years (community,
  open core, sale), and who holds copyright in the code today?
- What do business buyers ask for in security reviews, and what did you answer?
- When a user asks to be deleted or for their data, what happens step by step,
  which systems does someone clean by hand, and what must be kept for law or
  fraud reasons? Who signs off on new vendors that touch personal data?
