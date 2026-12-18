# Sources and research notes

These notes record the sources behind the `product-audit-community` Checks.
They are background, not rules. All sources were accessed 2026-12-06. Each
entry gives the URL, its title, one takeaway, and the Check IDs it supports.

## Open source guides

- [Building Welcoming Communities](https://opensource.guide/building-community/),
  Open Source Guides (GitHub). Thank newcomers, accept many kinds of
  contribution, label beginner issues, answer fast (a Mozilla study tied
  reviews within 48 hours to repeat contributions), credit contributors in a
  CONTRIBUTORS file, keep a backup admin, define a tiebreaker in GOVERNANCE
  before it is needed, and moderate with the code of conduct.
  Checks: community-01, community-05, community-06, community-08,
  community-10, community-13, community-16, community-18.
- [Leadership and Governance](https://opensource.guide/leadership-and-governance/),
  Open Source Guides. Define roles, list maintainers, write a GOVERNANCE file
  that explains how someone becomes a maintainer, pick a decision model (BDFL,
  meritocracy, liberal contribution), and use a fiscal sponsor if money is
  handled. Checks: community-06, community-07, community-14, community-16.
- [Best Practices for Maintainers](https://opensource.guide/best-practices/),
  Open Source Guides. Document scope, review process, and the time you can
  give; close what does not fit quickly and kindly; require templates; use
  bots such as no-response; give repeat contributors more responsibility.
  Checks: community-01, community-03, community-04, community-11, community-12.
- [Maintaining Balance for Open Source Maintainers](https://opensource.guide/maintaining-balance-for-open-source-maintainers/),
  Open Source Guides. State in public what you will and will not do and when
  you respond; keep several points of contact so the project survives a break.
  Checks: community-12, community-16.

## Forge documentation

- [About community profiles for public repositories](https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/about-community-profiles-for-public-repositories),
  GitHub Docs. The community profile checks for README, code of conduct,
  license, contributing guide, and valid issue templates (`name` plus `about`
  or `description`). Checks: community-03, community-15.
- [REST API endpoints for community metrics](https://docs.github.com/en/rest/metrics/community),
  GitHub Docs. `GET /repos/{owner}/{repo}/community/profile` returns
  `health_percentage` and which health files are present.
  Checks: community-15.
- [Creating a default community health file](https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/creating-a-default-community-health-file),
  GitHub Docs. Lists the supported health files (CODE_OF_CONDUCT,
  CONTRIBUTING, SUPPORT, FUNDING.yml, issue and discussion templates), their
  locations, and that a public org `.github` repo supplies defaults.
  Checks: community-01, community-02, community-09, community-14.
- [Configuring issue templates for your repository](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/configuring-issue-templates-for-your-repository),
  GitHub Docs. `config.yml` controls `blank_issues_enabled` and
  `contact_links`; YAML issue forms give structured fields.
  Checks: community-03.
- [Description templates](https://docs.gitlab.com/user/project/description_templates/),
  GitLab Docs. Issue templates live in `.gitlab/issue_templates/`, merge
  request templates in `.gitlab/merge_request_templates/`, on the default
  branch. Checks: community-03, community-04.
- [Encouraging helpful contributions to your project with labels](https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/encouraging-helpful-contributions-to-your-project-with-labels),
  GitHub Docs. The `good first issue` label makes issues findable and lets
  GitHub surface them to newcomers. Checks: community-05.
- [Adding support resources to your project](https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/adding-support-resources-to-your-project),
  GitHub Docs. `SUPPORT.md` is linked from the issue creation sidebar and
  tells people how to get help. Checks: community-09.
- [Displaying a sponsor button in your repository](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/displaying-a-sponsor-button-in-your-repository),
  GitHub Docs. `.github/FUNDING.yml` supports GitHub Sponsors, Open
  Collective, Liberapay, Polar, thanks.dev, and custom URLs.
  Checks: community-14.
- [Automatically generated release notes](https://docs.github.com/en/repositories/releasing-projects-on-github/automatically-generated-release-notes),
  GitHub Docs. Generated notes list contributors to the release; categories
  are set in `.github/release.yml`. Checks: community-13.
- [Quickstart for GitHub Discussions](https://docs.github.com/en/discussions/quickstart),
  GitHub Docs. Pin a welcome post, organize categories, and explain in the
  README when to open an issue and when a discussion.
  Checks: community-08, community-20, community-21.

## Codes of conduct and governance templates

- [Contributor Covenant 2.1](https://www.contributor-covenant.org/version/2/1/code_of_conduct/),
  Contributor Covenant. Projects must replace `[INSERT CONTACT METHOD]` in the
  enforcement section; enforcement runs correction, warning, temporary ban,
  permanent ban. Version 3.0 is current. Checks: community-02, community-18.
- [Contributor Covenant 3.0](https://www.contributor-covenant.org/version/3/0/code_of_conduct/),
  Contributor Covenant. Placeholders marked `[NOTE` must be filled before
  posting, including the reporting method; moderators investigate reports.
  Checks: community-02, community-18.
- [Project Templates and Resources](https://contribute.cncf.io/projects/best-practices/templates/),
  CNCF Contributor Strategy. Templates for GOVERNANCE (maintainer council,
  subprojects, elections), CONTRIBUTOR_LADDER, MAINTAINERS, REVIEWING, and
  CONTRIBUTING. Checks: community-01, community-06, community-07.
- [Emeritus Maintainers](https://contribute.cncf.io/maintainers/lifecycle/emeritus.md),
  CNCF Contributor Strategy. Move inactive maintainers to emeritus after a
  period the governance defines, so ownership lists stay accurate.
  Checks: community-07.
- [Building leadership in an open source community](https://todogroup.org/resources/guides/building-leadership-in-an-open-source-community/),
  TODO Group. Make each step from user to maintainer visible, document roles,
  mentor, and avoid a single point of failure. Checks: community-06,
  community-16.
- [All Contributors](https://allcontributors.org/en/), All Contributors.
  A spec, bot, and CLI that credit every kind of contribution in the README,
  on GitHub and GitLab. Checks: community-13.

## Health metrics

- [Time to First Response](https://chaoss.community/kb/metric-time-to-first-response/),
  CHAOSS. Time from creation of an issue, PR, or email to the first response,
  excluding bots. Checks: community-10.
- [Issue Response Time](https://chaoss.community/kb/metric-issue-response-time/),
  CHAOSS. Time to first response from someone other than the issue author,
  with bot replies excluded. Checks: community-10.
- [Contributor Absence Factor (Bus Factor)](https://chaoss.community/kb/metric-bus-factor/),
  CHAOSS. The smallest number of contributors who account for half of all
  contributions; low means fragile. Checks: community-16.
- [Starter Project Health Metrics Model](https://chaoss.community/kb/metrics-model-starter-project-health/),
  CHAOSS. Four starter metrics: time to first response, change request closure
  ratio, contributor absence factor, release frequency.
  Checks: community-11, community-23.
- [A strategy for making the most of community health metrics](https://blog.discourse.org/2022/07/a-strategy-for-making-the-most-of-community-health-metrics/),
  Discourse. Track a few forum metrics (page views, signups, DAU/MAU,
  accepted solutions) and turn each into a next action. Checks: community-23.

## Maintainer sustainability and succession

- [Concise Guide for Evaluating Open Source Software](https://best.openssf.org/Concise-Guide-for-Evaluating-Open-Source-Software),
  OpenSSF Best Practices WG. Verify more than one maintainer, ideally from
  different organizations, and significant activity in the last 12 months;
  one maintainer is a single point of failure. Checks: community-24,
  community-27.
- [npm owner](https://docs.npmjs.com/cli/v10/commands/npm-owner), npm Docs.
  `npm owner ls` lists everyone who can publish a package; there is one level
  of access, so each owner can publish and add owners. Checks: community-24.
- [Maintaining Balance for Open Source Maintainers](https://opensource.guide/maintaining-balance-for-open-source-maintainers/),
  Open Source Guides (GitHub). Burnout shows as lost motivation, focus, and
  empathy; write boundaries and availability in the README; delegate so more
  than one person can answer and maintainers can take breaks. Checks:
  community-25, community-27.
- [Finding 5: More than half of maintainers have quit or considered quitting](https://blog.tidelift.com/finding-5-more-than-half-of-maintainers-have-quit-or-considered-quitting-and-heres-why),
  Tidelift, 2023 maintainer survey. About 58% had quit or considered quitting
  a project, with burnout a leading reason; the 2024 survey found 60% unpaid,
  and unpaid maintainers more often work alone. Self-selected samples of a
  few hundred, so trends only. Checks: community-25, community-27.
- [Emeritus maintainers](https://contribute.cncf.io/maintainers/lifecycle/emeritus),
  CNCF Contributors. Define an inactivity window in governance, confirm with
  the person, record the move, remove active rights, list emeritus
  maintainers publicly with their contributions, and thank them. Checks:
  community-26.
- [OWNERS files](https://www.kubernetes.dev/docs/guide/owners/), Kubernetes
  Contributors. Inactive approvers (fewer than 10 recorded contributions in a
  year) move to `emeritus_approvers`, which keeps credit but removes approval
  rights. Checks: community-26.

## Community spaces and moderation

- [Four steps to a safer server](https://discord.com/safety/360043653152-four-steps-to-a-super-safe-server),
  Discord Safety Center. Set roles and permissions, a verification level,
  required 2FA for moderators, and the explicit image filter.
  Checks: community-19.
- [Auto Moderation in Discord](https://discord.com/safety/auto-moderation-in-discord),
  Discord Safety Center. AutoMod filters keywords and spam; send subjective
  matches to moderators for review. Checks: community-19.
- [Online community management: community moderation guidelines](https://www.higherlogic.com/blog/online-community-management-an-overview-on-community-moderation-guidelines/),
  Higher Logic. Keep rules short, place them where members see them, and say
  how violations are handled. Checks: community-18, community-20.

## Customer support and feedback programs

- [Atlassian Support Offerings](https://confluence.atlassian.com/support/atlassian-support-offerings-193299636.html),
  Atlassian. A worked example of published support tiers: severity levels,
  first-response targets, and support hours per plan. Checks: community-17.
- [Support Policy](https://www.intercom.com/legal/support-policy), Intercom.
  A public priority table with first-response targets and channels.
  Checks: community-17.
- [7 Tips to Run an Effective Customer Advisory Board](https://www.gainsight.com/blog/7-tips-to-run-an-effective-customer-advisory-board/),
  Gainsight (vendor). Align on purpose, meet regularly, survey before, keep
  the conversation going after, and recognize members. Checks: community-22.

## Background

- [The Art of Community](https://www.oreilly.com/library/view/the-art-of/9780596805357/),
  Jono Bacon, O'Reilly. Classic reference on building, measuring, and
  governing communities; its "Measuring Community" chapter supports tracking
  a few health signals on purpose. Checks: community-21, community-23.

## Books and other literature

- [*Producing Open Source Software*](https://producingoss.com/), Karl Fogel,
  O'Reilly, 2005; second edition online, 2017.
  Governance, maintainer roles, and decisions made in public, archived forums.
  Checks: community-06, 07, 26, 28.
- *Working in Public: The Making and Maintenance of Open Source Software*,
  Nadia Eghbal, Stripe Press, 2020.
  Maintainer load, single points of failure, and the cost of attention.
  Checks: community-16, 24, 27.
