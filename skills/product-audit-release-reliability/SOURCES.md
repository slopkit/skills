# Sources for release reliability

The research behind each Check in [SKILL.md](SKILL.md). All sources were
accessed on 2026-12-06. Check IDs drop the `release-reliability-` prefix.

## Delivery and operations practice

- [DORA's software delivery performance metrics](https://dora.dev/guides/dora-metrics/),
  DORA. Five metrics in two groups: throughput (change lead time, deployment
  frequency, failed deployment recovery time) and instability (change fail
  rate, deployment rework rate). Fast, frequent, recoverable delivery is the
  goal. Checks: 02, 07, 12, 13, x-findings on DORA numbers.
- [Capabilities: Continuous integration](https://dora.dev/capabilities/continuous-integration/),
  DORA. Every commit triggers a build and automated tests that report back
  within minutes; fixing a broken build comes before other work, and a change
  that breaks it is reverted. Checks: 01, 02, 03.
- [Capabilities: Test automation](https://dora.dev/capabilities/test-automation/),
  DORA. The pipeline runs the automated tests on every change and may run
  other checks such as static analysis; failures stop the change. Checks: 03,
  04, 20.
- [Release Engineering](https://sre.google/sre-book/release-engineering/),
  Google SRE book, chapter 8. Releases should be self-service and automated,
  frequent, built hermetically with pinned tools and dependencies, and gated
  by review and access control. Checks: 07, 09, 12, 13.
- [Monitoring Distributed Systems](https://sre.google/sre-book/monitoring-distributed-systems/),
  Google SRE book, chapter 6. Watch latency, traffic, errors, and saturation;
  page on user-visible symptoms; every page must be actionable. Checks: 15,
  16, 18.
- [Being On-Call](https://sre.google/sre-book/being-on-call/), Google SRE
  book, chapter 11. Response time follows from the availability target; on-call
  needs clear escalation paths, incident procedures, and blameless
  postmortems. Checks: 18, 19.
- [Postmortem Culture: Learning from Failure](https://sre.google/sre-book/postmortem-culture/),
  Google SRE book, chapter 15. Write a postmortem for user-visible downtime,
  data loss, on-call intervention such as a rollback, or a monitoring failure;
  keep it blameless and track its actions. Checks: 19.
- [Data Integrity: What You Read Is What You Wrote](https://sre.google/sre-book/data-integrity/),
  Google SRE book, chapter 26. "No one really wants to make backups; what
  people really want are restores." Only a tested restore proves recovery.
  Checks: 17.
- [The Twelve-Factor App: Build, release, run](https://12factor.net/build-release-run).
  Every release has a unique, immutable ID, which is what makes rollback to a
  previous release possible. Checks: 06, 12, 13.
- [The Twelve-Factor App: Dev/prod parity](https://12factor.net/dev-prod-parity).
  Keep development, staging, and production as similar as possible to enable
  continuous deployment. Checks: 12, 20.
- [Liveness, Readiness, and Startup Probes](https://kubernetes.io/docs/concepts/configuration/liveness-readiness-startup-probes/),
  Kubernetes docs. Liveness tells the platform when to restart a container;
  readiness tells it when the container may take traffic. Checks: 14.

## Versioning and support

- [Semantic Versioning 2.0.0](https://semver.org/). Software must declare a
  public API; MAJOR.MINOR.PATCH signals compatibility; `0.y.z` means anything
  may change; `v1.2.3` is a tag name around the version `1.2.3`. Checks: 06.
- [Node.js Releases](https://nodejs.org/en/about/previous-releases), Node.js.
  A model support policy: named phases (Current, Active LTS, Maintenance,
  EOL) with published dates per major. Checks: 11.

## Supply chain and provenance

- [SLSA Security levels](https://slsa.dev/spec/v1.1/levels), SLSA v1.1
  (v1.2 is current). Build L1: provenance exists; L2: a hosted build platform
  signs it; L3: a hardened platform isolates builds and keeps signing keys
  from build steps. Checks: 08, 09.
- [Verifying Signatures](https://docs.sigstore.dev/cosign/verifying/verify/),
  Sigstore docs. `cosign verify` and `cosign verify-blob --bundle` check a
  signature against an expected certificate identity and OIDC issuer.
  Checks: 08.
- [Generating provenance statements](https://docs.npmjs.com/generating-provenance-statements),
  npm Docs. `npm publish --provenance` from GitHub Actions or GitLab CI, or
  trusted publishing, attaches a provenance attestation; `npm audit
  signatures` verifies it. Checks: 07, 08.
- [Using artifact attestations to establish provenance for builds](https://docs.github.com/en/actions/security-for-github-actions/using-artifact-attestations/using-artifact-attestations-to-establish-provenance-for-builds),
  GitHub Docs. The `attest` action signs build provenance;
  `gh attestation verify <file> -R <owner>/<repo>` checks it. Checks: 08.

## Repository controls and automation

- [REST API endpoints for protected branches](https://docs.github.com/en/rest/branches/branch-protection),
  GitHub Docs. `GET /repos/{owner}/{repo}/branches/{branch}/protection` and
  its `required_status_checks` sub-resource. Checks: 05.
- [About rulesets](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets),
  GitHub Docs. Rulesets layer with classic branch protection and the
  strictest rule wins, so both must be read; anyone with read access can see
  active rulesets. Checks: 05.
- [Protected branches API](https://docs.gitlab.com/api/protected_branches/),
  GitLab Docs. `GET /projects/:id/protected_branches` returns
  `push_access_levels`, `merge_access_levels`, and `allow_force_push`.
  Checks: 05.
- [Configuration options](https://docs.renovatebot.com/configuration-options/),
  Renovate Docs. Renovate reads `renovate.json` and its `.github/`,
  `.gitlab/`, and `.renovaterc*` variants from the default branch. Checks: 10.
- [Dependabot options reference](https://docs.github.com/en/code-security/dependabot/dependabot-version-updates/configuration-options-for-the-dependabot.yml-file),
  GitHub Docs. `dependabot.yml` needs `version: 2` and an `updates` entry per
  ecosystem with a directory and schedule. Checks: 10.

## Cross-check

- [Scorecard checks](https://github.com/ossf/scorecard/blob/main/docs/checks.md),
  OpenSSF. Automated checks including Branch-Protection, CI-Tests,
  Dependency-Update-Tool, Pinned-Dependencies, Signed-Releases,
  Token-Permissions, and Dangerous-Workflow. Checks: 01, 03, 05, 08, 09, 10,
  21.
- [OpenSSF Scorecard](https://github.com/ossf/scorecard), OpenSSF. Results
  for scanned repositories are public at
  `https://api.scorecard.dev/projects/github.com/{owner}/{repo}`. Checks: 21.

## Books and other literature

- *Continuous Delivery*, Jez Humble and David Farley, Addison-Wesley, 2010.
  Deployment pipeline, always-releasable mainline, automated deploys, rollback, and smoke tests.
  Checks: release-reliability-01, 02, 03, 04, 05, 07, 12, 13, 20.
- *Accelerate*, Nicole Forsgren, Jez Humble, and Gene Kim, IT Revolution, 2018.
  The four key delivery metrics.
  Checks: release-reliability-22.
- *Release It!*, second edition, Michael T. Nygard, Pragmatic Bookshelf, 2018.
  Stability patterns: timeouts, circuit breakers, bulkheads.
  Checks: release-reliability-23.
