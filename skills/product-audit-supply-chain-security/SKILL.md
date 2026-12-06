---
name: product-audit-supply-chain-security
description: Use when auditing the integrity of what a product depends on and what it ships — CI token permissions, pull_request_target and script injection, actions and CI components pinned by SHA, protected secrets and environments, OIDC instead of cloud keys, frozen lockfile installs, dependency review on PRs, SBOMs in SPDX or CycloneDX, verifiable provenance and SLSA level, trusted publishing and 2FA on npm, PyPI, and crates.io, maintainer access review, security advisories and CVEs, OpenSSF Scorecard, container base images, and Cyber Resilience Act vulnerability handling. Part of product-audit; also runs on its own.
license: EUPL-1.2
---

# Product audit: supply chain security

This Category asks whether an attacker could slip code into the product
through its pipeline, its dependencies, or its publishing accounts, and
whether users can check that what they install is what the project built. It
covers CI/CD hardening, dependency pinning and review, SBOMs, provenance
verification and SLSA level, registry and forge account security, access
review, and the vulnerability response process after a report arrives.

It leaves the rest to its neighbours. `release-reliability` checks that CI
runs, that a lockfile is committed and pins exist (09), that dependency
updates are automated (10), that artifacts carry signatures or provenance at
all (08), branch protection (05), and a Scorecard cross-check of its own
Checks (21). `trust-legal` checks the license, `SECURITY.md` and private
reporting (12, 13), scanning of the default branch for known vulnerabilities
(14), committed secrets (15), and whether the owner knows the Cyber
Resilience Act applies (24). Here the same ground is checked one level
deeper: pins must be immutable, installs must honor the lockfile, provenance
must verify against an expected identity, and a report must turn into a
published advisory. Words follow `product-audit/GLOSSARY.md`. Sources for
every Check are in [SOURCES.md](SOURCES.md).

## Inputs

From the orchestrator:

- the Product Profile: type, hosted or distributed, stage, audience,
  repository path and forge, public URLs, and registry pages (npm, PyPI,
  crates.io, container registry);
- on a re-run, the previous Findings for `supply-chain-security`, to set
  `previousStatus`;
- the `trust-legal-24` Finding when it is in, to decide supply-chain-security-23.

Run on its own, build that short Profile first (see "On its own").

Settle these facts before auditing; "Applies to" uses them:

- **CI**: the repository has pipeline config (`.github/workflows/*.yml`,
  `.gitlab-ci.yml`, other CI files).
- **Distributed**: the product ships a package, binary, image, or app people
  install. **Hosted**: it runs as a service others depend on.
- **Image**: the product builds or publishes a container image.
- **Public repo**: anyone can open a pull or merge request.

Find the forge from `git remote -v`; use `gh` for GitHub and `glab` for
GitLab. A 403 or 404 from a settings endpoint is `unknown` with an Open
Question, never `fail`. `<o>/<r>` is the GitHub repository; `<id>` the GitLab
project id or URL-encoded path.

## Checklist

People can tick these Checks off by hand at [https://skills.slopkit.dev/skills/product-audit/checks/#supply-chain-security](https://skills.slopkit.dev/skills/product-audit/checks/#supply-chain-security).

| ID | Check | Applies to | How to verify |
|---|---|---|---|
| supply-chain-security-01 | The CI token is least privilege: the default `GITHUB_TOKEN` is read-only, every workflow sets a top-level `permissions:` block, and only the jobs that need it get `contents: write`, `packages: write`, or `id-token: write`. On GitLab the CI/CD job token allowlist holds only the projects that need access. | CI | `gh api repos/<o>/<r>/actions/permissions/workflow` (`default_workflow_permissions` is `read`, `can_approve_pull_request_reviews` false); `grep -L '^permissions:' .github/workflows/*.yml`; `grep -n 'write-all\|: write' .github/workflows/*.yml`. GitLab: `glab api projects/<id>/job_token_scope` (`inbound_enabled` true) and `.../job_token_scope/allowlist` plus `.../groups_allowlist`. |
| supply-chain-security-02 | No pwn request: workflows on `pull_request_target` or `workflow_run` never check out, build, or execute the pull request head or its artifacts with secrets or a write token in scope | CI on GitHub, public repo | `grep -ln 'pull_request_target\|workflow_run' .github/workflows/*.yml`; in each, look for `actions/checkout` with `ref: ${{ github.event.pull_request.head.sha }}` (or `head.ref`, `refs/pull/`), `download-artifact` followed by a run step, or `npm install` and build scripts after such a checkout. Any hit with secrets or write permissions is high. |
| supply-chain-security-03 | No script injection: untrusted event fields (PR or issue title and body, comment body, `head_ref`, commit messages, branch names) are never interpolated with `${{ }}` into `run:` or `github-script` code; they go through `env:` and are quoted | CI | `grep -nE '\$\{\{ *github\.(event\.(issue\|pull_request\|comment\|review\|head_commit\|commits\|pages)\|head_ref)' .github/workflows/*.yml` and read each hit inside `run:` or `script:`. GitLab: look for MR title, branch, or commit message variables passed to `eval`, `sh -c`, or unquoted. |
| supply-chain-security-04 | Third-party actions, reusable workflows, and CI components are pinned to a full commit SHA from the upstream repository (a version comment is fine), and the update bot keeps those pins fresh. Stricter than release-reliability-09, which accepts a version tag. | CI | `grep -hnE 'uses: *[^ ]+@' .github/workflows/*.yml .github/actions/*/action.y*ml \| grep -vE '@[0-9a-f]{40}( \|$)' \| grep -v 'uses: *\./'`; `gh api repos/<o>/<r>/actions/permissions` (`sha_pinning_required`, `allowed_actions`). GitLab: `include:` entries use a full SHA or a protected tag; no `remote:` includes. Check that Renovate or Dependabot covers `github-actions` or the CI file. |
| supply-chain-security-05 | Images used by CI jobs and every Dockerfile `FROM` are pinned by digest (`@sha256:`), and the update bot bumps the digests | CI or image | `grep -nE '^\s*FROM ' $(git ls-files '*Dockerfile*' '*Containerfile*')`; `grep -nE 'image:\|container:' .github/workflows/*.yml .gitlab-ci.yml`; flag refs without `@sha256:`. Renovate `pinDigests` or Dependabot `docker` ecosystem covers them. |
| supply-chain-security-06 | Publish and deploy credentials are reachable only from protected refs: GitHub environments with required reviewers or branch and tag rules hold them, or GitLab variables are protected, masked, and hidden; fork PRs never see them | CI, distributed or hosted | `gh api repos/<o>/<r>/environments` (protection rules, deployment branch policy); `grep -n 'secrets\.' .github/workflows/*.yml` and check each publish or deploy job names an `environment:`. GitLab: `glab api projects/<id>/variables` (`protected`, `masked`, `hidden`; names only, never values). Secrets in a workflow-level `env:` fail. |
| supply-chain-security-07 | CI reaches clouds through OIDC short-lived tokens, not stored access keys, and the trust policy is scoped to this repository and a protected ref or environment | CI that deploys to or publishes into a cloud account | `grep -rnE 'AWS_ACCESS_KEY_ID\|AWS_SECRET_ACCESS_KEY\|GOOGLE_CREDENTIALS\|GCP_SA_KEY\|AZURE_CREDENTIALS\|ARM_CLIENT_SECRET' .github/ .gitlab-ci.yml`; look for `id-token: write` with a cloud login action, or GitLab `id_tokens:`. Find the trust policy in IaC (`token.actions.githubusercontent.com:sub`, `project_path`, `ref_protected`) or ask the owner. |
| supply-chain-security-08 | Untrusted pull requests cannot reach self-hosted runners, and workflows from outside contributors wait for approval | public repo with CI | `grep -n 'runs-on:.*self-hosted' .github/workflows/*.yml` and check which triggers reach those jobs; `gh api repos/<o>/<r>/actions/permissions/fork-pr-contributor-approval`. GitLab: fork MR pipelines run in the parent project, with its runners and variables, only when a maintainer starts them after reading the diff. |
| supply-chain-security-09 | Pipeline and release config cannot change without review by an owner: CODEOWNERS covers `.github/workflows/`, `.gitlab-ci.yml`, release scripts, and lockfiles, and code owner review is required | CI, repos with more than one writer or with bots that open PRs | Read `CODEOWNERS` (root, `.github/`, `docs/`, `.gitlab/`); `gh api repos/<o>/<r>/branches/<b>/protection --jq .required_pull_request_reviews` or the ruleset; GitLab `glab api projects/<id>/approval_rules`. Solo projects: `na` with the Profile fact. |
| supply-chain-security-10 | CI and release builds install exactly the lockfile (`npm ci`, `pnpm install --frozen-lockfile`, `yarn install --immutable`, `uv sync --locked`, `pip install --require-hashes`, `cargo build --locked`, `go mod verify`), no dependency comes from a git branch or bare URL, and install scripts are restricted where the ecosystem allows | all with dependencies | `grep -rnE 'npm (i\|install)( \|$)\|pnpm install\|yarn install\|pip install\|uv (sync\|pip)\|cargo (build\|test\|install)' .github/ .gitlab-ci.yml Dockerfile*` and check the flags; grep manifests for `git+`, `github:`, `http` sources, `branch =`; `.npmrc` `ignore-scripts` or pnpm `onlyBuiltDependencies`. |
| supply-chain-security-11 | Every PR that adds or changes a dependency is checked before merge: a dependency review gate (vulnerabilities, licenses, malware), and update bots wait a cooldown of a few days before proposing a new release | all with dependencies, more than one contributor or bots | `grep -rln 'dependency-review-action\|osv-scanner\|socket' .github/workflows/`; GitLab dependency scanning with a merge request approval policy; Renovate `minimumReleaseAge` or Dependabot `cooldown`. Confirm the check is required. Default-branch scanning is trust-legal-14. |
| supply-chain-security-12 | Each release publishes an SBOM in SPDX or CycloneDX, generated from the build output, listing components with version, purl or other identifier, hash, license, and supplier, plus the generating tool | distributed; commercial sold to businesses or in CRA scope; `na` for a hosted-only product unless buyers ask | Release assets (`gh release view <tag> --json assets`, `glab release view <tag>`) for `*.spdx.json`, `*.cdx.json`, `bom.*`; SBOM attestations (`gh attestation verify <file> -R <o>/<r> --predicate-type <the SBOM predicate the workflow uses>`); generator in CI (`syft`, `cdxgen`, `cyclonedx-*`, `anchore/sbom-action`). Open one and check the fields with `jq`. |
| supply-chain-security-13 | Provenance verifies against the expected source repository and workflow, reaches at least SLSA Build L2 (hosted builder, signed provenance), and users are told how to verify. release-reliability-08 checks that provenance exists; this Check checks that it verifies and at what level. | distributed | Download the latest artifact and run `gh attestation verify <file> -R <o>/<r> --signer-workflow <o>/<r>/.github/workflows/<release>.yml --source-ref refs/tags/<tag>`, `cosign verify <image>@<digest> --certificate-identity-regexp '^https://github.com/<o>/<r>/' --certificate-oidc-issuer https://token.actions.githubusercontent.com`, or `slsa-verifier verify-artifact`. npm: `npm view <pkg>@<v> --json` (`dist.attestations`). PyPI: `curl -sS https://pypi.org/integrity/<pkg>/<v>/<file>/provenance` names the publisher. GitHub: `gh release verify <tag>` on immutable releases. L3 needs isolated builds where user steps cannot reach the signing key (reusable workflows, `slsa-github-generator`). |
| supply-chain-security-14 | Packages are published through trusted publishing (OIDC), not long-lived registry tokens stored in CI, and the npm package disallows token publishing | distributed to npm, PyPI, crates.io, RubyGems | `grep -rnE 'NPM_TOKEN\|NODE_AUTH_TOKEN\|PYPI_API_TOKEN\|TWINE_PASSWORD\|CARGO_REGISTRY_TOKEN\|GEM_HOST_API_KEY' .github/ .gitlab-ci.yml` (a token minted by `crates-io-auth-action` passes); `gh secret list -R <o>/<r>` or `glab variable list` for registry token names; PyPI integrity API `publisher` field; npm trusted publisher and "Require two-factor authentication and disallow tokens" setting: owner question or screenshot. |
| supply-chain-security-15 | Every account that can change code, CI, or releases uses 2FA, enforced at the organization or group, and registry accounts require it to publish | all | `gh api orgs/<org> --jq .two_factor_requirement_enabled` (needs org owner) or `glab api groups/<group>` (`require_two_factor_authentication`); `npm profile get --json` shows `tfa` for the logged-in account only; npm package MFA setting, PyPI, crates.io: owner question. A personal-account repo is an owner question about each maintainer. |
| supply-chain-security-16 | Who can push, release, or publish is a short, current list that someone reviewed in the last year: no departed people, no stale deploy keys or apps with write access, and more than one registry owner where the bus factor matters | all | `gh api 'repos/<o>/<r>/collaborators?affiliation=all' --jq '.[] \| [.login, .role_name] \| @tsv'`; `gh api repos/<o>/<r>/keys`; `gh api repos/<o>/<r>/installation` and org app installations; `npm owner ls <pkg>`; PyPI and crates.io owners on the project page; GitLab `glab api projects/<id>/members/all` and `.../deploy_keys`. Ask when access was last reviewed. |
| supply-chain-security-17 | A written vulnerability response process covers what happens after a report: who triages, how severity is scored, target times to fix, how the fix is built under embargo (private fork or confidential MR), and who publishes. The reporting channel itself is trust-legal-12 and 13. | distributed; open source; hosted commercial | `SECURITY.md`, `docs/security*`, a maintainer handbook, or an incident runbook; ask who did what for the last report. |
| supply-chain-security-18 | Fixed vulnerabilities that reached users are published as advisories with a CVE or GHSA id, exact package names, affected and patched version ranges, so scanners alert users | distributed with past security fixes | `gh api repos/<o>/<r>/security-advisories --jq '.[] \| [.ghsa_id, .cve_id, .state] \| @tsv'`; `curl -sS https://api.osv.dev/v1/query -d '{"package":{"name":"<pkg>","ecosystem":"npm"}}'` (or `PyPI`, `crates.io`, `Go`); compare with changelog entries that say "security". trust-legal-13 only notes whether advisories exist. |
| supply-chain-security-19 | The forge blocks secrets at push time: GitHub push protection or GitLab secret push protection is on. History is trust-legal-15. | all on GitHub or GitLab; `na` when the plan does not offer it | `gh api repos/<o>/<r> --jq .security_and_analysis` (`secret_scanning`, `secret_scanning_push_protection`); GitLab (Ultimate): `glab api projects/<id>/security_settings` (`secret_push_protection_enabled`; older versions `pre_receive_secret_detection_enabled`). |
| supply-chain-security-20 | Published images are scanned in CI and on a schedule, rebuilt when the base image updates, and the latest tag has no fixable critical vulnerabilities | image | Scanner in CI (`trivy`, `grype`, `docker scout`, GitLab container scanning) and a `schedule:` trigger; run `trivy image --severity CRITICAL --ignore-unfixed <image>` or `grype <image>` if installed; image age from `docker buildx imagetools inspect <image>` or the registry page. |
| supply-chain-security-21 | OpenSSF Scorecard's security checks that release-reliability-21 does not read are clean (Binary-Artifacts, Code-Review, SAST, Vulnerabilities, Webhooks, Maintained, Fuzzing), and the Scorecard Action runs on a schedule so the score stays current | open source on GitHub | `curl -sS https://api.scorecard.dev/projects/github.com/<o>/<r> \| jq '.checks[] \| {name, score, reason}'`; `grep -rl 'ossf/scorecard-action' .github/workflows/`. A 404 is `unknown`. Report a low score with the reason, then confirm it yourself before calling it a fail. |
| supply-chain-security-22 | Releases and tags cannot be rewritten: release tags are protected, GitHub releases are immutable or registry versions cannot be overwritten, and published artifacts are never replaced in place | distributed | `gh api repos/<o>/<r>/rulesets --jq '.[] \| select(.target=="tag")'`; `gh release view <tag> --json isImmutable`; GitLab `glab api projects/<id>/protected_tags`. Ask whether an asset was ever replaced after release. |
| supply-chain-security-23 | Where trust-legal-24 finds the Cyber Resilience Act applies, the vulnerability handling duties of Annex I Part II have evidence: a machine-readable SBOM (12), a coordinated disclosure policy and contact, security fixes shipped free and apart from feature updates where feasible, a declared support period, and a runbook to send ENISA an early warning within 24 hours of an actively exploited vulnerability (reporting applies from 11 Sep 2026) | commercial or hybrid software placed on the EU market; `na` when trust-legal-24 is `na` | Link each duty to a file, page, or owner answer: `SECURITY.md`, a disclosure policy page, a support period statement, release notes that separate security fixes, a reporting runbook. `unknown` until trust-legal-24 is settled. Not legal advice; name the duty that lacks evidence. |

## Beyond the checklist

The checklist is the floor. Use your own knowledge of supply chain attacks to
look further, and report extra Findings as `supply-chain-security-x1`,
`supply-chain-security-x2`, and so on, with the same evidence rules. Places
worth looking: `curl | sh` or unchecked downloads in CI and install scripts,
caches shared between untrusted and release jobs (cache poisoning),
artifacts passed from a PR workflow into a privileged one, `actions/checkout`
leaving credentials in `.git/config` (`persist-credentials`), typosquatted or
abandoned dependencies, vendored code with no upstream record, a Nix
`flake.lock` with inputs pinned to a mutable branch, binaries or minified
bundles committed to the repo, release jobs on self-hosted runners, webhooks
without a secret, signed commits and tags where the project claims them, and
packages whose tarball holds files not in the repository.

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

Without the orchestrator:

1. Build a short Product Profile from the repository, its CI config, and the
   registry pages: type, hosted or distributed, images, public repo, stage,
   audience. Ask the owner for what is missing.
2. Ask the Goals: releases, launches, customer reviews, or compliance dates
   in the next one to three months, and what is out of scope.
3. Run every Check and look beyond the checklist. Read only; change nothing,
   and never print a secret value.
4. Grill the Open Questions and then the Fix Context with the `grilling`
   skill (see `product-audit` for how to load it) until no Finding is
   `unknown` or the owner accepts it as unknown.
5. Print the Findings in the Return format, then one Fix Prompt built from
   `product-audit/fix-prompt-template.md`, items in priority order: pwn
   requests, script injection, and exposed publish credentials first; then
   token permissions, 2FA, and trusted publishing; then pinning and
   dependency review; then SBOMs, provenance, and advisories.

<!-- fragment:license -->
Copyright 2026 Witold Sosnowski (copyright@wsosnowski.pl). SPDX-License-Identifier: EUPL-1.2
<!-- /fragment:license -->
