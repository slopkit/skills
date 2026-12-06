# Sources and research notes

These notes record the sources behind the `product-audit-supply-chain-security`
Checks. They are background, not rules. All were accessed on 2026-12-06.
Forges and registries change their settings and APIs often; when a source and
live behavior disagree, the live behavior and the current version of the
source win.

## Frameworks

- [SLSA v1.2 specification](https://slsa.dev/spec/v1.2/) and
  [Build track basics](https://slsa.dev/spec/v1.2/build-track-basics),
  OpenSSF.
  v1.2 is current and adds a Source track beside the Build track. Build L1:
  provenance exists; L2: a hosted platform generates and signs it, and
  consumers must validate it; L3: runs are isolated and user steps cannot
  reach the signing secret.
  Checks: supply-chain-security-13, supply-chain-security-22.
- [OpenSSF Scorecard checks](https://github.com/ossf/scorecard/blob/main/docs/checks.md),
  OpenSSF.
  Twenty checks with risk levels; Dangerous-Workflow and Webhooks are
  critical; Binary-Artifacts, Code-Review, Maintained, Token-Permissions,
  Vulnerabilities, and Signed-Releases are high; Pinned-Dependencies, SAST,
  SBOM, and Fuzzing are medium. Results are served at `api.scorecard.dev`.
  Checks: supply-chain-security-01 to 05, supply-chain-security-12,
  supply-chain-security-21.
- [Concise Guide for Developing More Secure Software](https://best.openssf.org/Concise-Guide-for-Developing-More-Secure-Software),
  OpenSSF Best Practices WG.
  MFA for every privileged developer; evaluate and monitor dependencies, with
  a cooldown of about three days for non-security updates; sign releases;
  publish accurate advisories with a CVE; improve the Scorecard score;
  reach a SLSA level; publish an SBOM in SPDX or CycloneDX.
  Checks: supply-chain-security-11, 12, 13, 15, 16, 17, 18, 21.
- [Concise Guide for Evaluating Open Source Software](https://best.openssf.org/Concise-Guide-for-Evaluating-Open-Source-Software),
  OpenSSF Best Practices WG.
  Before adding a dependency, check authenticity and typosquatting,
  maintenance, Scorecard, known vulnerabilities, and the project's security
  response; this is what a dependency review gate automates.
  Checks: supply-chain-security-11.

## CI/CD hardening

- [Secure use reference for GitHub Actions](https://docs.github.com/en/actions/reference/security/secure-use),
  GitHub Docs.
  Default the token to read-only and raise per job; pass untrusted context
  through environment variables, never inline `${{ }}`; pin actions to a
  full-length SHA from the upstream repo; avoid `pull_request_target` and
  never check out untrusted code under it; no self-hosted runners for public
  repos; OIDC over stored cloud secrets; environments with required
  reviewers; rotate and audit credentials regularly; CODEOWNERS on
  `.github/workflows`.
  Checks: supply-chain-security-01 to 04, 06 to 09, 16.
- [Keeping your GitHub Actions and workflows secure: preventing pwn requests](https://securitylab.github.com/resources/github-actions-preventing-pwn-requests/),
  GitHub Security Lab.
  Checking out the PR head under `pull_request_target`, or running PR
  artifacts under `workflow_run`, gives attacker code write access and
  secrets.
  Checks: supply-chain-security-02.
- [REST API endpoints for GitHub Actions permissions](https://docs.github.com/en/rest/actions/permissions),
  GitHub Docs.
  `actions/permissions` returns `allowed_actions` and `sha_pinning_required`;
  `actions/permissions/workflow` returns `default_workflow_permissions` and
  `can_approve_pull_request_reviews`; `fork-pr-contributor-approval` returns
  the approval policy for outside contributors.
  Checks: supply-chain-security-01, 04, 08.
- [OpenID Connect in cloud providers](https://docs.github.com/en/actions/how-tos/secure-your-work/security-harden-deployments/oidc-in-cloud-providers),
  GitHub Docs.
  `id-token: write` lets a job request a token without granting other
  writes; a trust condition is mandatory so other repositories cannot
  obtain cloud tokens; protect the environments the policy names.
  Checks: supply-chain-security-07.
- [Pipeline security](https://docs.gitlab.com/ci/pipeline_security/),
  GitLab Docs.
  Keep sensitive values in a secrets manager or in masked, hidden, protected
  variables; pin images by digest; install from lock files; pin `include`
  refs to a full SHA, protected tag, or component version; avoid remote
  includes.
  Checks: supply-chain-security-04, 05, 06, 10.
- [CI/CD job token](https://docs.gitlab.com/ci/jobs/ci_job_token/) and
  [Project job token scopes API](https://docs.gitlab.com/api/project_job_token_scopes/),
  GitLab Docs.
  The job token allowlist should hold only the projects that need access;
  `GET /projects/:id/job_token_scope` reports `inbound_enabled`, with
  `allowlist` and `groups_allowlist` sub-resources.
  Checks: supply-chain-security-01.
- [ID token authentication](https://docs.gitlab.com/ci/secrets/id_token_authentication/),
  GitLab Docs.
  `id_tokens:` issues short-lived JWTs per audience; cloud trust policies
  should match stable claims such as `project_id`, `ref_protected`, and
  environment fields.
  Checks: supply-chain-security-07.

## Dependencies and images

- [About dependency review](https://docs.github.com/en/code-security/supply-chain-security/understanding-your-software-supply-chain/about-dependency-review),
  GitHub Docs.
  `actions/dependency-review-action` fails a PR that adds vulnerable
  versions and can allow or deny licenses; free on public repos, needs Code
  Security on private ones; it blocks merge only as a required check.
  Checks: supply-chain-security-11.
- [Docker build best practices](https://docs.docker.com/build/building/best-practices/),
  Docker Docs.
  Pinning a base image to a digest guards against a replaced tag but opts out
  of automatic fixes, so pair it with Dependabot or Renovate digest updates
  and rebuild images regularly.
  Checks: supply-chain-security-05, supply-chain-security-20.

## SBOM

- [2025 Minimum Elements for a Software Bill of Materials](https://www.cisa.gov/resources-tools/resources/2025-minimum-elements-software-bill-materials-sbom),
  CISA. Finalised with international partners as the
  [2026 Minimum Elements](https://www.cyber.gov.au/business-government/supplier-cyber-risk-management/managing-cyber-supply-chains/2026-minimum-elements-for-a-software-bill-of-materials)
  (July 2026).
  The 2025 update to the NTIA baseline adds component hash, license, tool
  name, and generation context to supplier, name, version, and identifiers.
  The 2026 text was not opened in full; read it before citing exact fields.
  Checks: supply-chain-security-12.
- [CycloneDX specification overview](https://cyclonedx.org/specification/overview/),
  OWASP CycloneDX.
  Current version 1.7 (October 2025), standardised as ECMA-424; covers SBOM,
  SaaSBOM, and HBOM.
  Checks: supply-chain-security-12.
- [SPDX specifications](https://spdx.dev/use/specifications/),
  SPDX / Linux Foundation.
  SPDX 3.0 is current; SPDX 2.2.1 is ISO/IEC 5962:2021.
  Checks: supply-chain-security-12.

## Provenance, signing, and publishing

- [gh attestation verify](https://cli.github.com/manual/gh_attestation_verify),
  GitHub CLI manual.
  `--repo` or `--owner` is required; `--signer-workflow`, `--signer-repo`,
  `--cert-identity`, `--source-ref`, and `--deny-self-hosted-runners` pin the
  expected identity; the default predicate is SLSA provenance v1.
  Checks: supply-chain-security-12, supply-chain-security-13.
- [Immutable releases are now generally available](https://github.blog/changelog/2025-10-28-immutable-releases-are-now-generally-available/)
  and [Immutable releases](https://docs.github.com/en/code-security/concepts/supply-chain-security/immutable-releases),
  GitHub.
  Immutable releases lock tag and assets and get a release attestation that
  `gh release verify` and `gh release verify-asset` check.
  Checks: supply-chain-security-13, supply-chain-security-22.
- [Verifying signatures](https://docs.sigstore.dev/cosign/verifying/verify/),
  Sigstore.
  Keyless `cosign verify` must pin `--certificate-identity` and
  `--certificate-oidc-issuer`; a signature without an expected identity
  proves nothing about who built the artifact.
  Checks: supply-chain-security-13.
- [Generating provenance statements](https://docs.npmjs.com/generating-provenance-statements),
  npm Docs.
  `npm publish --provenance` from GitHub Actions or GitLab CI on hosted
  runners; trusted publishing adds provenance automatically; consumers run
  `npm audit signatures`.
  Checks: supply-chain-security-13, supply-chain-security-14.
- [Trusted publishing for npm packages](https://docs.npmjs.com/trusted-publishers),
  npm Docs.
  OIDC publishing from GitHub Actions, GitLab CI/CD (hosted runners), and
  CircleCI; needs npm 11.5.1+; the package setting "Require two-factor
  authentication and disallow tokens" removes token publishing; no CLI shows
  the setting.
  Checks: supply-chain-security-14, supply-chain-security-15.
- [npm access](https://docs.npmjs.com/cli/v11/commands/npm-access),
  npm Docs.
  `npm access set mfa=none|publish|automation` sets the package MFA rule;
  there is no `get mfa`, so reading it is an owner question.
  Checks: supply-chain-security-15.
- [Trusted Publishers](https://docs.pypi.org/trusted-publishers/),
  [Attestations](https://docs.pypi.org/attestations/), and
  [Integrity API](https://docs.pypi.org/api/integrity/), PyPI Docs.
  OIDC exchange for a 15-minute token; GitHub Actions, GitLab CI/CD, and
  Google Cloud publishers can attach attestations;
  `GET /integrity/<project>/<version>/<filename>/provenance` returns the
  bundles and the publisher identity, 404 when none exist.
  Checks: supply-chain-security-13, supply-chain-security-14.
- [crates.io development update, July 2025](https://blog.rust-lang.org/2025/07/11/crates-io-development-update-2025-07)
  and [crates-io-auth-action](https://github.com/rust-lang/crates-io-auth-action),
  Rust project.
  crates.io trusted publishing from GitHub Actions: the action trades the
  OIDC token for a short-lived token passed to `cargo publish`; the first
  release is still published by hand.
  Checks: supply-chain-security-14.

## Vulnerability response

- [About repository security advisories](https://docs.github.com/en/code-security/security-advisories/working-with-repository-security-advisories/about-repository-security-advisories),
  GitHub Docs.
  GitHub is a CNA and assigns CVEs on request; published advisories feed the
  Advisory Database and Dependabot alerts; without a patched version users
  get alerts with no safe upgrade.
  Checks: supply-chain-security-17, supply-chain-security-18.
- [About push protection](https://docs.github.com/en/code-security/secret-scanning/introduction/about-push-protection),
  GitHub Docs, and
  [Secret push protection](https://docs.gitlab.com/user/application_security/secret_detection/secret_push_protection/),
  GitLab Docs.
  Repository push protection is off by default on GitHub and needs Secret
  Protection; GitLab's is Ultimate and is read through
  `security_settings` (`secret_push_protection_enabled`, renamed from
  `pre_receive_secret_detection_enabled` in 17.11).
  Checks: supply-chain-security-19.
- [Regulation (EU) 2024/2847, Cyber Resilience Act](https://eur-lex.europa.eu/eli/reg/2024/2847/oj/eng),
  EUR-Lex.
  Annex I Part II lists eight vulnerability handling duties: a
  machine-readable SBOM of at least top-level dependencies, prompt fixes
  separate from feature updates where feasible, regular testing, public
  disclosure after a fix, a coordinated disclosure policy, a reporting
  contact, secure update distribution, and free security updates with
  advisories. Article 14 requires an early warning to the CSIRT and ENISA
  within 24 hours of becoming aware of an actively exploited vulnerability;
  it applies from 11 September 2026, the rest from 11 December 2027
  (Article 71).
  Checks: supply-chain-security-12, supply-chain-security-17,
  supply-chain-security-23.
