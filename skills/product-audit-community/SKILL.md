---
name: product-audit-community
description: Use when auditing the people around a product and how they are welcomed and managed — CONTRIBUTING.md, code of conduct and its enforcement contact, issue and PR templates, good first issue labels, governance and maintainers, succession and emeritus process, maintainer time and funding, burnout signals, discussion channels, first-response times, stale backlog, contributor recognition, funding, bus factor, support channels and SLAs, forum or Discord moderation, onboarding, announcements, customer advisory boards, community health metrics. Part of product-audit; also runs on its own.
license: EUPL-1.2
---

# Product audit: community

This Category asks whether people who show up around the product are welcomed,
answered, and kept: contributors and maintainers of open source, members of a
forum or chat, and customers who need support or want a say. It covers the
community health files, triage and response times, governance and bus factor,
recognition and funding, channels and their moderation, and the human feedback
loops with customers. `SECURITY.md`, vulnerability reporting, CLA and DCO
belong to `trust-legal`; launch posts, social accounts, and newsletters to
`launch-distribution`; product analytics, in-app feedback widgets, and NPS to
`analytics-feedback`; the README as a first-success guide to
`onboarding-docs`; release cadence to `release-reliability`.

## Inputs

- The Product Profile: type (open source, commercial, internal, hybrid),
  stage, audience, repository path and forge (GitHub, GitLab, other), public
  URLs, and any community URLs (forum, Discord, Matrix, Slack, Discussions).
- On a re-run, the previous Findings for this Category; set `previousStatus`.

Run on its own, build a short Profile first (see "On its own").

## Checklist

Look for community files at the root, `.github/`, `docs/`, and `.gitlab/`. On
GitHub, an org-level `.github` repository supplies defaults to every repo
that lacks its own file; count those as present and cite where they live.
"Taking contributions" means the project accepts outside issues or PRs; a
read-only mirror is `na` for the contribution Checks, with the README line
that says so as evidence.

| ID | Check | Applies to | How to verify |
|---|---|---|---|
| community-01 | A contributing guide exists and says how to set up, what kinds of contribution are welcome, how to submit, and what review to expect | open source, hybrid taking contributions | `ls CONTRIBUTING* .github/CONTRIBUTING* docs/CONTRIBUTING*`; read it for setup steps, scope, PR flow, and review expectations. A stub that only says "PRs welcome" fails. |
| community-02 | A code of conduct exists and its reporting contact is filled in, private, and reaches a person | open source, hybrid; any product with a public community space | `ls CODE_OF_CONDUCT*`; `grep -nE '\[INSERT\|\[NOTE\|CONTACT METHOD' CODE_OF_CONDUCT*`. The contact is an email or form, not "open an issue". Ask the owner who reads it. |
| community-03 | Issue templates or forms exist, blank issues are routed, and questions go to a support channel instead of the tracker | open source, hybrid taking issues | GitHub: `.github/ISSUE_TEMPLATE/*.yml\|*.md` with `name` and `description`/`about`, and `config.yml` with `contact_links`. GitLab: `.gitlab/issue_templates/*.md`. |
| community-04 | A PR or merge request template exists and asks for the linked issue, a test note, and a checklist | open source, hybrid taking PRs | `.github/pull_request_template.md` or `.github/PULL_REQUEST_TEMPLATE/`; `.gitlab/merge_request_templates/*.md`. |
| community-05 | Newcomer labels exist and are in use: `good first issue` and `help wanted` (or the GitLab equivalents) on open issues | open source, hybrid taking contributions; launched or mature | `gh label list --search "good first"`; `gh issue list --label "good first issue" --state open --json number --jq length`. Labels with zero open issues fail. |
| community-06 | Governance is written: who decides, how ties are broken, and how a contributor becomes a maintainer | open source, hybrid with more than one maintainer or a company behind it | `GOVERNANCE.md`, `CONTRIBUTOR_LADDER.md`, or a README section. For a single-maintainer project a one-line "BDFL" statement passes. (Fogel, *Producing Open Source Software*) |
| community-07 | Maintainers are listed and code ownership is mapped | open source, hybrid | `MAINTAINERS*`, `OWNERS`, `.github/CODEOWNERS`, `CODEOWNERS`, or a team page. Names in it have commits or reviews in the last 12 months (`git log --since="12 months ago" --format=%an \| sort -u`); departed ones are moved to emeritus. (Fogel, *Producing Open Source Software*) |
| community-08 | A discussion channel exists, is linked from the README or site, and the README says when to use it instead of the tracker | all with an external audience | README and landing links to Discussions, forum, Discord, Matrix, Slack, or a mailing list; `gh api repos/{owner}/{repo} --jq .has_discussions`; `curl -sSIL` each link: invites must not be expired. |
| community-09 | A support file or page says where to get help and what response to expect | open source, hybrid, commercial | `SUPPORT.md` (shows in the GitHub issue sidebar) or a support page on the site; it names channels and response expectations. |
| community-10 | New issues and PRs get a human first response quickly | open source, hybrid taking contributions; launched or mature | Median time to first response from someone other than the author, bots excluded, over the last 90 days (see "Measuring response"). Fail when issue median exceeds the stated target or, with none stated, 7 days; or PR median exceeds 7 days; or more than 25% got no response at all. Report both medians and the sample size. |
| community-11 | The backlog is triaged, not abandoned: stale open items are few, and PRs close about as fast as they open | open source, hybrid; launched or mature | Open issues and PRs with no update in 90 days (`gh issue list --state open --search "updated:<$(date -d '-90 days' +%F)" --json number --jq length`, same with `gh pr list`); PRs opened vs closed in the last 90 days (Change Request Closure Ratio). Fail when more than half the open backlog is stale or the ratio is below 0.5. |
| community-12 | A triage process exists: type and status labels, who triages, and the scope and availability maintainers commit to | open source, hybrid; launched or mature | `gh label list`; CONTRIBUTING, GOVERNANCE, or README for a triage rotation, scope ("what we will not merge"), and stated response times. Automation (stale or no-response bot) counts only if its messages are polite and documented. |
| community-13 | Contributors are recognized in public | open source, hybrid taking contributions | Release notes credit authors (GitHub generated notes, `.github/release.yml`, or a changelog with names); `.all-contributorsrc`, `CONTRIBUTORS`, `AUTHORS`, or thank-you posts. |
| community-14 | If the maintainers want money, there is a visible way to give it | open source, hybrid; `na` when the owner says funding is not wanted | `.github/FUNDING.yml` (GitHub Sponsors, Open Collective, Liberapay, Polar, custom), a sponsor link in README or site, or a fiscal host page. |
| community-15 | The forge's community profile is complete | open source, hybrid on GitHub or GitLab | GitHub: `gh api repos/{owner}/{repo}/community/profile --jq '{health_percentage, files: (.files \| map_values(. != null)), description}'`; fail below 100 with the missing items named. GitLab: check the same files and the project description by hand. |
| community-16 | The project survives a person leaving: Contributor Absence Factor of 2 or more, and at least two people hold admin and release rights | open source, hybrid; launched or mature | Bus factor from the last 12 months (see "Measuring response"); `gh api orgs/{org}/members?role=admin --jq length`, or ask. A personal-account repo with one admin fails. (Eghbal, *Working in Public*) |
| community-17 | Support channels and response commitments are stated for customers, per plan if plans differ | commercial, hybrid; internal (a named channel and owner) | Support or pricing page: channels (email, chat, forum), hours, first-response target per severity or plan. Internal tools: README or wiki names the channel and owning team. |
| community-18 | Every community space has written rules, named moderators, a way to report, and a known escalation path | any with a forum, chat, or Discussions | Rules page, pinned post, or Discord rules screening; moderator list; report link. Ask the owner who moderates and how often. |
| community-19 | Moderation tooling is configured on each platform | any with a forum, chat, or Discussions | Owner question or screenshot: Discord verification level, AutoMod, 2FA required for moderators, role permissions; Discourse trust levels and flags; GitHub Discussions moderators and interaction limits. Mark `unknown` until answered. |
| community-20 | New members are onboarded: a welcome post or channel tells them where to start, how to ask, and where the rules are | any with a forum, chat, or Discussions | Pinned welcome Discussion (`gh api graphql` for pinned discussions, or the Discussions page), Discord welcome screen or onboarding, forum "start here" topic. |
| community-21 | Announcements reach the community on a steady cadence | any with a community space; launched or mature | An announcements channel, Discussions category, or forum category with a post in the last 90 days; owner states the intended cadence. Release posts themselves belong to `launch-distribution`. |
| community-22 | Customers have a human channel to shape the product: advisory board, user group, beta program, or regular customer calls, and they hear back what changed | commercial, hybrid with paying customers; launched or mature | Owner question: which program, how often it meets, who runs it, and how members learn what came of their input. Feedback analytics belong to `analytics-feedback`. |
| community-23 | The owner tracks a few community health metrics on purpose | open source, hybrid, any with a community space; launched or mature | Owner question: which metrics (e.g. CHAOSS starter model: time to first response, change request closure ratio, contributor absence factor, release frequency; or forum DAU/MAU, accepted answers), where they live, and when they were last looked at. |
| community-24 | Everything needed to ship or take over the project has at least two trusted holders, and a written succession note says who takes over: package registry owners, signing keys, the domain and DNS, CI secrets, the forge org. Extends 16 | open source, hybrid; launched or mature | `npm owner ls <pkg>`; `curl -s -A product-audit https://crates.io/api/v1/crates/<crate>/owners`; the PyPI project page's maintainers; look for succession in `GOVERNANCE.md` or `MAINTAINERS*`; ask about the domain, signing keys, and secrets. Any single holder fails. (Eghbal, *Working in Public*) |
| community-25 | Maintainers say in public how much time they give and who pays for it: who is paid to maintain and by whom, roughly how many hours, and where donated money goes. Extends 14 | open source, hybrid; launched or mature | README, `GOVERNANCE.md`, a funding page, or a fiscal host ledger (Open Collective budget); the company page for company-backed projects. Ask the owner if nothing is written. |
| community-26 | A written emeritus process: the inactivity window, how rights are removed, how former maintainers are credited, and evidence it was used (an emeritus list) | open source, hybrid with more than one maintainer, now or in the past | `GOVERNANCE.md`, `MAINTAINERS*`, `OWNERS` (`emeritus_approvers`). Compare the active list with the 12-month activity from 07; people inactive for over a year still holding rights fail. (Fogel, *Producing Open Source Software*) |
| community-27 | No single responder: in the last 90 days no one person gave more than two thirds of first responses and reviews, and maintainers' boundaries (review days, scope, what they will not do) are written down | open source, hybrid taking contributions; launched or mature | From the data in "Measuring response", count first responders and reviewers by login. Read README, CONTRIBUTING, or SUPPORT for stated availability. Ask the owner how many hours a week the main responder spends. (Eghbal, *Working in Public*) |
| community-28 | Design decisions are made in public, archived channels, and the outcome of any private discussion is written back to the issue or pull request | open source with outside contributors | Sample recent closed design issues and large PRs: does the thread carry the reasoning, or does it end with "discussed offline"? Ask where maintainers decide. (Fogel, *Producing Open Source Software*) |

### Measuring response

Run these read-only. Replace `OWNER/REPO`; use GNU `date` or adjust.

```console
$ since=$(date -d '-90 days' +%F)
$ gh issue list -R OWNER/REPO --state all --search "created:>=$since" --limit 300 \
    --json number,createdAt,author,comments > issues.json
$ gh pr list -R OWNER/REPO --state all --search "created:>=$since" --limit 300 \
    --json number,createdAt,author,comments,reviews > prs.json
$ git log --no-merges --since="12 months ago" --format=%ae | sort | uniq -c | sort -rn
```

First response is the earliest comment or review whose author is not the
item's author and whose login is not a bot (`[bot]` suffix, `is_bot`, or a
known automation account). Compute the median in hours with `jq` or a short
script; keep the script in your scratch space, not the product repo. On
GitLab, use `glab api "projects/:id/issues?created_after=$since&per_page=100"`
and each item's `notes`. Bus factor: sort contributors by commit count and
count how many it takes to pass half of all commits.

## Beyond the checklist

The checklist is the floor. Use your own knowledge of open source maintenance
and community management to look further, and report extra Findings as
`community-x1`, `community-x2`, and so on. Examples worth checking when they
fit: first-time contributor PRs that were never merged, review load on one
person, hostile or dismissive replies in recent threads, a Discord with no
moderator online in the users' time zones, Discussions or a forum full of
unanswered questions, docs that send people to a dead channel, mentorship
programs (GSoC, LFX, Outreachy), office hours or community calls, events and
meetups, a public roadmap, translations of the contributing guide, an
accessibility note for community spaces, and whether company staff and outside
contributors get the same review treatment.

## Open Questions

Ask only what files, URLs, and CLIs cannot tell you.

- Who reads the code of conduct reports today, and has anyone ever used it?
- Which community spaces exist, including private ones (Slack Connect,
  customer channels, a WhatsApp group), and who moderates each?
- What verification, AutoMod, and permission settings are on the Discord or
  forum?
- Does the project want outside contributors, and of what kind?
- Is funding wanted, and is there a fiscal host or company behind it?
- Who holds admin rights on the forge org, package registries, and domains?
- What support response does the company promise customers, in contracts or
  in sales calls, and is it written anywhere?
- Is there a customer advisory board, user group, or beta program today?
- Which community metrics, if any, does someone look at, and where?
- Who holds the registry, domain, signing, and CI credentials, and who would
  take over each if the main maintainer stopped tomorrow?

## Fix Context

Ask a question only when a related Check failed. Follow the answers deeper.

- Who answers new issues, PRs, and questions today, how many hours a week do
  they really have for it, and what gets dropped when they are busy?
- What kind of contributors do you want: drive-by fixes, long-term
  maintainers, docs writers, translators, companies? What would you turn away?
- What have you decided you will not do for the community (support channels,
  feature requests, hours, platforms), and how do you want to say no?
- Tell me about the moderation incidents you have had: what happened, who
  handled it, what you wish had been written down beforehand.
- Which channels exist and why each one: who asked for it, who is in it, which
  ones you would close if you could?
- How are decisions made today when maintainers disagree, and who would you
  trust to take over if you stepped away for three months?
- Who can be named as a code of conduct contact or moderator, and are they
  willing to have their name or an alias published?
- What do you want contributor recognition to look like, and which tools or
  bots are you willing to install on the repository?
- How should money flow if someone wants to sponsor the project: to a person,
  a company, or a fiscal host? What would the money be spent on?
- For customers: what support can the team actually staff, in which hours and
  time zones, and what has a customer complained about before?
- Which tools may an agent use to change labels, templates, repository
  settings, or community platforms, and what needs your approval first?
- Who is paid for this work today, how many hours does each maintainer
  really have, and what would you stop doing first if one of you burned out?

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

When run without the `product-audit` orchestrator:

1. Build a short Product Profile from the repository and public URLs: type,
   stage, audience, repo and forge, community URLs. Confirm it with the owner.
2. Ask the owner's Goals for the next one to three months.
3. Run the checklist and Beyond the checklist. Read only.
4. Grill the Open Questions, then the Fix Context for failed Checks, with the
   `grilling` skill (see `product-audit` for how to load it).
5. Print the Findings in the Return format, then one Fix Prompt built from
   `product-audit/fix-prompt-template.md`, ordered by the priorities in
   `product-audit` (a public community space with no way to report abuse is
   P0 or P1). Any fix that names a person as contact or moderator waits for
   that person's consent.

Sources behind each Check are in [SOURCES.md](SOURCES.md).
