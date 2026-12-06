---
name: product-audit-trust-legal
description: Use when auditing whether users and companies can trust and legally use a product — license and SPDX ids, third-party notices, CLA or DCO, privacy policy, terms, cookie consent, records of processing, retention, deletion and export requests, imprint, security.txt and SECURITY.md, vulnerability reporting, secrets in the repo, HTTPS and security headers, DPA and subprocessors, accessibility statement, trademark conflicts, status page. Part of product-audit; also runs on its own.
license: EUPL-1.2
---

# Product audit: trust and legal

This Category asks whether people and companies can trust the product and are
allowed to use it: licensing, privacy and cookie rules, legal pages, how
vulnerabilities are reported and handled, secrets and transport security, and
the documents a business buyer asks for. It also checks data governance
behind the privacy policy: an inventory of personal data, retention that is
enforced, and deletion and export requests that work end to end. Uptime
monitoring, CI, backups, and the release process belong to
`release-reliability`; the contributing guide and code of conduct to
`community`; the pricing page to `positioning`; analytics setup to
`analytics-feedback` (this Category only checks that what it collects is
disclosed and consented to).

This is not legal advice. Flag gaps and name the rule behind them. Never
present drafted legal text (policy, terms, DPA, imprint) as final: every fix
that produces legal text says it needs review by the owner or their counsel.

## Inputs

- The Product Profile: type (open source, commercial, internal, hybrid),
  stage, audience (consumers, developers, businesses; where they live),
  repository path, public URLs (landing, app, docs, registry pages).
- On a re-run, the previous Findings for this Category; set `previousStatus`.

Run on its own, build a short Profile first (see "On its own").

## Checklist

People can tick these Checks off by hand at [https://skills.slopkit.dev/skills/product-audit/checks/#trust-legal](https://skills.slopkit.dev/skills/product-audit/checks/#trust-legal).

Fetch each public URL once with `curl -sSIL <url>` (headers, redirects) and
`curl -sSL <url>` (body), and reuse the output. "EU" below means the company
is established in the EU/EEA or offers the product to people there.

| ID | Check | Applies to | How to verify |
|---|---|---|---|
| trust-legal-01 | A license file exists at the repository root and the forge detects it | open source, hybrid | `ls LICENSE* COPYING*`; `gh api repos/{owner}/{repo}/license --jq .license.spdx_id` or `glab api projects/:id?license=true`. No license on public code means nobody may legally reuse it: impact high. |
| trust-legal-02 | The license is OSI-approved, or a non-OSI choice (source-available, proprietary, dual) is deliberate and explained | open source, hybrid, commercial with public code | Match the text against the SPDX list; for anything else find the README or docs line that explains it. Do not call a source-available license "open source". |
| trust-legal-03 | Every package manifest carries a valid SPDX expression that matches the license file, the forge, and the published registry entry | open source, hybrid with published packages | `license` in `package.json`, `Cargo.toml`, `pyproject.toml` (`license` or classifiers), `*.gemspec`, `pom.xml`, `flake.nix` `meta.license`; `npm view <pkg> license`, `pip show`, crates.io page. Flag `UNLICENSED`, `SEE LICENSE IN`, or mismatches. |
| trust-legal-04 | Third-party licenses are honored: no dependency license incompatible with the outbound license, and bundled or vendored code keeps its notices (Apache-2.0 `NOTICE`, MIT copyright lines) in source and in shipped artifacts | all with dependencies | List dependency licenses with the ecosystem tool if installed (`npx license-checker --summary`, `cargo deny check licenses`, `pip-licenses`); check `vendor/`, `third_party/`, copied files for headers; check that built bundles or images ship the notices. `reuse lint` if the repo uses REUSE. |
| trust-legal-05 | If the project accepts outside contributions, the inbound terms are stated: DCO sign-off, a CLA, or inbound=outbound in the contributing guide | open source, hybrid that take contributions | `CONTRIBUTING*` for "DCO", "Signed-off-by", "CLA"; CI config for a DCO or CLA check. A CLA is a choice, not a requirement; fail only when nothing is stated and the owner plans to relicense or sell. |
| trust-legal-06 | A privacy policy exists and is linked from every public page footer and from signup, whenever any personal data is collected (accounts, email capture, analytics, error reporting, server logs with IP addresses) | all public with any personal data | Body grep for `privacy` links on the landing and app; fetch the policy. It names the controller and contact, data collected, purposes and legal basis, recipients and processors, retention, transfers outside the EU, and user rights (GDPR Art. 13). |
| trust-legal-07 | The privacy policy matches reality: every third party the site loads or the app sends data to is listed | all with a privacy policy | `curl -sSL <url> \| grep -oE '(src\|href)="https?://[^"/]+' \| sort -u`; grep the repo for analytics, error-reporting, email, and payment SDKs. Compare with the processors the policy names. Google Fonts, CDNs, and embeds count. |
| trust-legal-08 | No non-essential cookie or storage is set before consent, and refusing is as easy as accepting | EU audience, public sites | `curl -sSIL <url> \| grep -i set-cookie`; if a headless browser is available (for example the `agent-browser` skill), load each public page without interacting and list cookies and `localStorage` keys. Strictly necessary items (session, CSRF, load balancer, consent choice) need no consent; analytics, ads, and A/B ids do. Cookieless analytics needs no banner. |
| trust-legal-09 | Terms of service exist for a hosted or paid product and are accepted at signup or checkout | commercial, hybrid hosted, any SaaS | Links in the footer and on the signup or checkout page. They cover acceptable use, liability, termination, governing law, and how changes are announced. |
| trust-legal-10 | An imprint (Impressum) with legal name, postal address, contact email, and register and VAT details is one click from every page | commercial sites of EU-established companies, mandatory in DE (DDG §5) and AT | Footer link named Impressum, Imprint, or Legal notice; fetch it and check the fields. Not applicable to purely private non-commercial projects; ask if unsure. |
| trust-legal-11 | `/.well-known/security.txt` is served over HTTPS with `Contact` and a future `Expires` less than a year out | all with a public domain | `curl -sSL https://<domain>/.well-known/security.txt`. Contact is a `mailto:` or `https:` URI; `Expires` appears once. Extra credit: `Policy`, `Preferred-Languages`, `Canonical`, a PGP signature. |
| trust-legal-12 | `SECURITY.md` (root, `.github/`, or `docs/`) gives a private reporting channel, supported versions, and what a reporter can expect (acknowledgement time, disclosure policy) | open source, hybrid; all with a public repo | Read the file. A public issue tracker as the only channel fails. The org-wide `.github` repo counts for GitHub. |
| trust-legal-13 | Private reporting is switched on where the forge offers it: GitHub private vulnerability reporting, or GitLab confidential issues named in `SECURITY.md` | public GitHub or GitLab repos | `gh api repos/{owner}/{repo}/private-vulnerability-reporting --jq .enabled`; on GitLab check that `SECURITY.md` points to a confidential issue or an address. Past fixes have advisories or CVEs if users were exposed. |
| trust-legal-14 | Dependencies are scanned for known vulnerabilities and kept updated, and no high or critical advisory is open | all with dependencies | Config for Dependabot (`.github/dependabot.yml`), Renovate (`renovate.json*`), GitLab dependency scanning, or OSV-Scanner in CI. Run `osv-scanner scan source -r .` or the ecosystem audit (`npm audit --omit=dev`, `cargo audit`, `pip-audit`) if installed. |
| trust-legal-15 | No secrets are committed, in the tree or in history | all | Prefer `gitleaks git --redact --no-banner .` (older: `gitleaks detect --redact`). Else `git log --all --name-only --format= \| sort -u \| grep -Ei '\.env$\|\.pem$\|id_rsa\|\.p12$\|credentials'` and `git grep -nIlE 'AKIA[0-9A-Z]{16}\|-----BEGIN [A-Z ]*PRIVATE KEY\|ghp_[A-Za-z0-9]{36}\|glpat-\|xox[bp]-\|sk_live_'`. Report path, line, and type only; never the value. A live secret is P0: it must be rotated, not only deleted. |
| trust-legal-16 | Every public host redirects HTTP to HTTPS, has a valid certificate, and sends `Strict-Transport-Security` with `max-age` of at least six months | all public | `curl -sSI http://<host>` shows a 301/308 to https; `curl -sSIL https://<host> \| grep -i strict-transport`; certificate expiry via `echo \| openssl s_client -connect <host>:443 -servername <host> 2>/dev/null \| openssl x509 -noout -enddate`. |
| trust-legal-17 | Basic security headers are sent: `Content-Security-Policy` (at least `frame-ancestors`), `X-Content-Type-Options: nosniff`, `Referrer-Policy`, and no version-leaking `Server` or `X-Powered-By` | all public, stronger for apps with login | `curl -sSIL https://<host>` on landing and app. A static marketing page with no CSP is medium; an app with sessions and no CSP or framing protection is high. |
| trust-legal-18 | Business buyers can get a DPA and see a current subprocessor list with locations | commercial or hybrid sold to businesses that process customer personal data | Links from the privacy, legal, or trust page; ask the owner if it exists only on request. |
| trust-legal-19 | Where customer data is stored and processed (region, cloud provider) is stated, and transfers outside the EU name their mechanism | commercial or hybrid hosted, business audience or EU users | Privacy policy, trust page, or docs. Compare with the deploy config in the repo (regions, providers). |
| trust-legal-20 | Every compliance or security claim (SOC 2, ISO 27001, "GDPR compliant", "end-to-end encrypted", "we never sell data") is true and backed by evidence | all making such claims | Grep the landing and docs for the claims; ask the owner for the report, certificate, or design that backs each one. An unbacked claim fails, impact high. |
| trust-legal-21 | An accessibility statement is published where the European Accessibility Act applies, describing conformance (EN 301 549 / WCAG), known gaps, and a feedback contact | EU consumer services in EAA scope (e-commerce, banking, e-books, transport, communications), non-micro businesses; `na` otherwise | Footer link or `/accessibility`; ask the owner about company size and whether the service is in scope. Auditing the UI itself is out of scope here. |
| trust-legal-22 | The product name does not collide with a registered trademark or an established product in the same field, and package names are not squatted or confusable | all, high for commercial | Ask the owner whether a trademark search was done; check the main registries (`npm view <name>`, PyPI, crates.io) and the domain. Never declare "no conflict" yourself; report what you found. |
| trust-legal-23 | A public status page or incident channel exists and past incidents were communicated | commercial or hybrid hosted, any product others depend on | Footer or docs link to a status page; ask where the last incident was announced. Whether monitoring feeds it is `release-reliability`. |
| trust-legal-24 | If the product is software placed on the EU market commercially, the owner knows the Cyber Resilience Act duties: actively exploited vulnerabilities and severe incidents reported to ENISA from 11 Sep 2026, full obligations from 11 Dec 2027 | commercial or hybrid software sold or monetised in the EU; `na` for non-commercial open source | Owner question: who is the manufacturer, is there a vulnerability handling process, who would file a report within 24 hours. Mark `unknown` until answered. |
| trust-legal-25 | A data inventory (GDPR Art. 30 record of processing) lists each kind of personal data, its purpose and legal basis, the systems and processors that hold it, its retention, and transfers, and it matches what the product does today | all that process personal data; required in the EU for most SaaS (the under-250-staff exemption is narrow) | Look for `docs/privacy/`, a data map, a RoPA spreadsheet, or a `data-inventory.*`; else ask the owner. Compare its systems and processors with the third parties found for 07 and the datastores in the deploy config. |
| trust-legal-26 | Every kind of personal data has a retention period, and code, jobs, or storage rules enforce it: inactive accounts, logs, analytics, backups | all that store personal data | Grep for deletion jobs and TTLs (`retention`, `ttl`, `expireAfterSeconds`, `DELETE FROM .* WHERE .*_at <`, cron or scheduled tasks), log retention in infra config, object storage lifecycle rules, backup expiry. Compare with the periods the privacy policy states; a stated period nothing enforces fails. |
| trust-legal-27 | Deletion and export requests work end to end: a self-serve path or a documented contact; deletion reaches the database, files, search indexes, caches, the email and analytics tools, and processors; export is machine-readable; answers come within one month. Apps in the App Store or Google Play that allow sign-up offer deletion in the app (Google Play also wants a web link) | all with user accounts or stored personal data | Find the delete-account and export code paths (`deleteUser`, `ON DELETE CASCADE`, processors' delete APIs) and list what each misses. Find the request route in the policy and the app. Ask the owner for the last request and how long it took. Never submit a real request. |
| trust-legal-28 | The subprocessor list is kept current and customers hear before a new subprocessor is added, with time to object | same as 18 | Compare the published list with the processors found for 07 and in the code; find the change notice mechanism (email, RSS, subscribe form) and its notice period in the DPA. A list missing a processor the product uses fails. |

## Beyond the checklist

The checklist is the floor. Use your own knowledge of privacy, security, and
licensing to look further, and report extra Findings as `trust-legal-x1`,
`trust-legal-x2`, and so on. Examples worth checking when they fit: age
limits and children's data, a `.env.example` that holds real values, `security.txt` on the app host as well
as the landing, export-control or sanctions notes for crypto software, US
state privacy laws (CCPA) for a US audience, personal data copied into
staging or test fixtures, and policy pages that contradict each other.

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

When run without the `product-audit` orchestrator:

1. Build a short Product Profile from the repository and public URLs: type,
   stage, audience and where it lives, repo, URLs. Confirm it with the owner.
2. Ask the owner's Goals for the next one to three months.
3. Run the checklist and Beyond the checklist. Read only.
4. Grill the Open Questions, then the Fix Context for failed Checks, with the
   `grilling` skill (see `product-audit` for how to load it).
5. Print the Findings in the Return format, then one Fix Prompt built from
   `product-audit/fix-prompt-template.md`, ordered by the priorities in
   `product-audit` (a committed live secret or missing license on public code
   is P0). Every item that drafts legal text says it needs owner or counsel
   review before publishing.

Sources behind each Check are in [SOURCES.md](SOURCES.md).

<!-- fragment:license -->
Copyright 2026 Witold Sosnowski (copyright@wsosnowski.pl). SPDX-License-Identifier: EUPL-1.2
<!-- /fragment:license -->
