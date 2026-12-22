# Owner questions: product-audit-supply-chain-security

Open Questions settle `unknown` Checks. Fix Context questions go to the grill
for failed Checks.

## Open Questions

Ask only what files, URLs, and CLIs cannot tell you.

- Which people and bots can push, merge, tag, publish to each registry, and
  deploy, and when was that list last reviewed?
- Is 2FA required for every maintainer on the forge and on each registry, and
  is token publishing disabled on npm?
- Which long-lived tokens or cloud keys exist for CI, who issued them, and
  when do they expire?
- How is the cloud OIDC trust policy scoped, if it lives outside the repo?
- Have users ever been exposed to a vulnerability, and was it disclosed?
- Do customers or buyers ask for SBOMs, provenance, or a SLSA level?
- Is the product sold or monetised in the EU (the trust-legal-24 answer)?

## Fix Context

Ask a question only when one of the Checks it names failed. Follow the
answers deeper.

- 01 to 09: Walk me through every pipeline that runs today, what each one can
  write to (repo, registry, cloud, production), and which of them outside
  contributors can trigger. Which workflows are shared from other repos or
  templates, and who owns those?
- 04, 05, 10, 11: How do dependency and pin updates reach the default branch
  today, who merges them, and how much review noise will the team accept?
  Which ecosystems or vendored code does the update bot not cover?
- 06, 07, 14: For each publish or deploy credential, which system issued it,
  who can rotate or revoke it, and what breaks while it changes? Which cloud
  accounts and registries can an agent configure through a CLI or MCP
  server, and which need the owner in a browser?
- 12, 13, 22: Who consumes the artifacts (end users, package managers,
  enterprise buyers, internal deploys), how would they verify a download
  today, and what format or level have any of them asked for?
- 15, 16: How are people given and removed from the org, the registries, and
  the cloud accounts? What happened the last time someone left the project?
- 17, 18, 23: Walk me through the last security report or fix from first
  message to users updating. Who decided severity, where was the fix
  prepared, and what would you change? Who would answer ENISA or a customer
  within a day?
- 19, 20, 21: Which security features does the current forge or registry
  plan include, and which paid plans or tools are off limits?
