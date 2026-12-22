# Owner questions: product-audit-release-reliability

Open Questions settle `unknown` Checks. Fix Context questions go to the grill
for failed Checks.

## Open Questions

Typical facts only the owner has:

- Which monitoring, uptime, error-tracking, and paging services are in use,
  and which URLs and alerts they cover.
- Who gets alerted when production breaks, through what, and at what hours.
- Where backups go, how often, how long they are kept, and when a restore was
  last tested.
- Whether anyone can deploy or publish by hand, and with which credentials.
- Which versions are still supported, and what users were told.
- The last incident: what broke, how it was found, how long it lasted.
- Branch protection or pipeline settings the CLI cannot read with the
  current token.

## Fix Context

Ask each only when a related Check failed. Follow the answers further than
the questions go.

- Walk me through how a release happens today, step by step, from merged
  change to users having it. Who runs each step, from where, with what
  credentials?
- What broke the last time a release or deploy went wrong? How did you find
  out, how long did it take, and how did you get back?
- Where does production run, who has access to it, and how is that access
  granted and removed?
- Which CI, hosting, registry, monitoring, and paging tools do you use, on
  which accounts or plans? Which of them can an agent reach through a CLI or
  an MCP server, and which need you in a browser?
- When something breaks at 3 a.m., who gets woken up, and how? Who should?
- How is data stored and backed up today, and what would you lose if the
  database disappeared right now?
- Which branch protection or required checks would get in your way, and who
  must still be able to bypass them?
- What is off limits: services you will not pay for, settings you do not want
  changed, tools you have tried and dropped (and why)?

For tags and forge releases, the Fix Prompt can point the fixing agent to
the `forge-release` skill. Otherwise name the product's own tools.
