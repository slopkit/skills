# Run Checklist: {{product}} {{date}}

Mode: {{multi-agent | single-agent}}. Tick a line only when its result is in
`audit.json`. Never tick ahead. If the session restarts, resume at the first
unticked line.

## 0. Setup

- [ ] Run folder `docs/product-audit/{{date}}/` created; this file copied in
- [ ] Previous Run: asked the owner whether to read it (answer: {{yes | no | none exists}})
- [ ] Previous Run: if yes, asked whether to re-verify Checks that passed (answer: {{yes | no}})
- [ ] `grilling` loaded (by name | installed | fetched from URL)
- [ ] Product Profile drafted from the repo and URLs

## 1. Audit dispatch

One line per Category. Single-agent mode: run them in this order, one at a
time, and grill between them.

| Category | Dispatched | Returned | Follow-up dispatched | Follow-up returned | Merged |
|---|---|---|---|---|---|
| seo | [ ] | [ ] | [ ] n/a | [ ] n/a | [ ] |
| agent-readiness | [ ] | [ ] | [ ] n/a | [ ] n/a | [ ] |
| positioning | [ ] | [ ] | [ ] n/a | [ ] n/a | [ ] |
| onboarding-docs | [ ] | [ ] | [ ] n/a | [ ] n/a | [ ] |
| community | [ ] | [ ] | [ ] n/a | [ ] n/a | [ ] |
| launch-distribution | [ ] | [ ] | [ ] n/a | [ ] n/a | [ ] |
| analytics-feedback | [ ] | [ ] | [ ] n/a | [ ] n/a | [ ] |
| trust-legal | [ ] | [ ] | [ ] n/a | [ ] n/a | [ ] |
| release-reliability | [ ] | [ ] | [ ] n/a | [ ] n/a | [ ] |
| supply-chain-security | [ ] | [ ] | [ ] n/a | [ ] n/a | [ ] |
| accessibility | [ ] | [ ] | [ ] n/a | [ ] n/a | [ ] |
| performance | [ ] | [ ] | [ ] n/a | [ ] n/a | [ ] |
| conversion-activation | [ ] | [ ] | [ ] n/a | [ ] n/a | [ ] |

## 2. Grill: independent of Findings

- [ ] Product Profile gaps (type, hosted or distributed, stage, audience, URLs, accounts)
- [ ] Goals (primary goal, horizon, hard dates, out of scope)
- [ ] Profile and Goals written to `audit.json`

## 3. Grill: Findings

- [ ] Every Category's Open Questions put to the owner
- [ ] Answers merged; Checks they settle updated
- [ ] Follow-up audits dispatched for Checks the answers reopened (marked in the table above)
- [ ] Run is Complete: no Finding is `unknown`; every remaining gap is an Accepted Unknown

## 4. Grill: Fix Context

- [ ] Fix Context asked for every Category with a failed Check
- [ ] Owner asked whether to write a Meta-Prompt (answer: {{yes | no}})
- [ ] If yes: Meta-Prompt context gathered (host, workflow, approvals, tools, parallelism, verification)

## 5. Plan and outputs

- [ ] Action Plan built: priorities set, dependencies ordered, every failed or Accepted Unknown Finding covered by one item
- [ ] `audit.json` validates against `audit.schema.json`
- [ ] One `prompt-<category>-fixes.md` per Category with plan items
- [ ] `prompt-meta.md` written (or n/a)
- [ ] `report.html` written from the template with `audit.json` embedded
- [ ] `report.html` opened from `file://` and renders
- [ ] Owner shown the summary and the folder path
