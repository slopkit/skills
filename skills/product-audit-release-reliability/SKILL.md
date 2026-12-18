---
name: product-audit-release-reliability
description: Use when auditing whether a product can ship safely and stay up — CI on every change, tests and lint in CI, branch protection, semantic versioning and tags, the release and deploy process, signed artifacts and provenance, dependency updates, rollback, health checks, uptime and error monitoring, backups and restores, on-call and postmortems. Part of product-audit; also runs on its own.
license: EUPL-1.2
---

# Product audit: release reliability

This Category asks two things: can the product ship a change safely, and does
it stay up once shipped. It covers CI, tests, branch protection, versioning,
the release and deploy process, artifact provenance, dependency updates,
rollback, health checks, monitoring, backups, on-call, and incident practice.
It leaves changelogs and release notes to `launch-distribution`; SECURITY.md,
security headers, secret scanning, and the public status page to
`trust-legal`; and user-submitted bug reports and feedback channels to
`analytics-feedback`. Production error monitoring stays here.

## Inputs

- The Product Profile: type, stage, audience, repository, public URLs.
- On a re-run, the previous Findings for this Category, to set
  `previousStatus`.

From the Profile, settle two facts before auditing; most Checks depend on
them, and they can both be true:

- **Hosted**: the product runs as a service at a URL that users or other
  systems depend on (web app, API, SaaS backend). A static landing page
  alone counts as hosted only for 14 and 15.
- **Distributed**: the product ships an artifact people install or pull
  (package on npm, PyPI, crates.io; binary; container image; desktop or
  mobile app).

Find the forge from the remote (`git remote -v`) and use `gh` for GitHub or
`glab` for GitLab. If neither CLI is authenticated, Checks that need it are
`unknown` with an Open Question.

## Checklist

| ID | Check | Applies to | How to verify |
|---|---|---|---|
| release-reliability-01 | CI is configured and runs on every push and every pull or merge request. | all with a repository | Look for `.github/workflows/*.yml` (`on: push`, `pull_request`), `.gitlab-ci.yml` (no `rules` that skip MRs), or other CI config (`.circleci/`, `.buildkite/`, `Jenkinsfile`). `gh run list --limit 20 --json event,headBranch` or `glab ci list` shows both branch and MR events. (Humble & Farley, *Continuous Delivery*) |
| release-reliability-02 | The default branch is green and stays green. | all with a repository | `gh run list --branch <default> --limit 20 --json conclusion,workflowName,createdAt` or `glab ci list --ref <default>`. Fail if the latest run failed, or more than a quarter of the last 20 failed. Note how long the last red stretch lasted. (Humble & Farley, *Continuous Delivery*) |
| release-reliability-03 | Automated tests exist and CI runs them. | all with code | Find test files and the test script (`package.json` `scripts.test`, `pytest`, `cargo test`, `go test`). Confirm a CI job runs it, and that the job is not marked `continue-on-error` or `allow_failure`. A test script that only echoes counts as missing. (Humble & Farley, *Continuous Delivery*) |
| release-reliability-04 | Lint, format, and type checks run in CI and fail the build. | all with code | Find the linter or type-checker config (`eslint`, `biome`, `ruff`, `clippy`, `tsc --noEmit`, `mypy`) and the CI step that runs it. Fail if they only run locally or in a pre-commit hook. (Humble & Farley, *Continuous Delivery*) |
| release-reliability-05 | The default branch is protected: no direct or force pushes, and the CI checks are required before merge. | all with a repository; team or open source projects most | GitHub: `gh api repos/<o>/<r>/branches/<b>/protection` and `gh api repos/<o>/<r>/rules/branches/<b>` (rulesets add up with classic rules). GitLab: `glab api projects/<id>/protected_branches` (`push_access_levels`, `allow_force_push`) and the project's "pipelines must succeed" setting (`glab api projects/<id>` `only_allow_merge_if_pipeline_succeeds`). A 404 or 403 is `unknown`, not `fail`. (Humble & Farley, *Continuous Delivery*) |
| release-reliability-06 | Versions follow semantic versioning, every release has a tag, and tags match the published versions. | distributed; open source; any product with a public API | `git tag --sort=-v:refname \| head -20`; compare with `gh release list` or `glab release list` and the registry (`npm view <pkg> versions`, `pip index versions <pkg>`, `cargo search <crate>`). Check the version in the manifest at the latest tag. Pre-1.0 is fine if the owner accepts that anything may change. |
| release-reliability-07 | Releasing is documented and automated: a tag or one command runs a pipeline that builds and publishes, and the latest release pipeline succeeded. | distributed; hosted | Find `RELEASING.md`, a release section in `CONTRIBUTING.md` or the README, or a release tool config (`release-please`, `semantic-release`, `changesets`, `goreleaser`, `cargo-release`). Find the CI job triggered by tags. `gh run list --event push --branch <latest tag>` or `glab ci list --ref <latest tag>` shows it passed. Fail if releases are published from a laptop. (Humble & Farley, *Continuous Delivery*) |
| release-reliability-08 | Published artifacts are signed or carry build provenance that users can verify. | distributed | npm: `npm view <pkg> --json` (look for `dist.attestations`), or `npm audit signatures` in a project that depends on it. GitHub artifacts: `gh attestation verify <file> -R <o>/<r>`. Images and blobs: `cosign verify` or `cosign verify-blob` with the expected identity. Look for `.sig`, `.sigstore.json`, `.intoto.jsonl` assets on the release, or a SLSA generator in the release workflow. |
| release-reliability-09 | Builds are repeatable: a lockfile is committed, the toolchain is pinned, and CI actions or images are pinned. | all with code | Lockfile in the repo (`package-lock.json`, `pnpm-lock.yaml`, `uv.lock`, `Cargo.lock`, `go.sum`, `flake.lock`). Toolchain pin (`.nvmrc`, `.tool-versions`, `rust-toolchain.toml`, `packageManager`, a Nix flake). CI `uses:` pinned to a SHA or at least a version; images pinned to a tag or digest, not `latest`. |
| release-reliability-10 | Dependency updates are automated and the update PRs actually get merged. | all with dependencies | Find `renovate.json` (or `.github/`, `.gitlab/`, `.renovaterc*` variants) or `.github/dependabot.yml`. Then `gh pr list --author app/renovate --state all --limit 20` (or `app/dependabot`, or `glab mr list --author renovate-bot`) and check that some were merged recently and few are stale. |
| release-reliability-11 | Supported versions and end of life are stated: which majors get fixes, and for how long. | distributed with users on older versions; libraries; self-hosted products | Look for a "Supported versions" or "Release policy" section in the docs, README, or a `RELEASES.md`. Compare with what `git branch -r` shows for maintenance branches. |
| release-reliability-12 | Deploying is documented and automated, and only CI or a named deploy tool can change production. | hosted | Find the deploy job (`deploy` stage, `environment:` in GitLab CI or GitHub Actions, `deploy.nix`, `fly.toml`, `vercel.json`, Helm or Kubernetes manifests, Terraform). Find the doc that says how a change reaches production. Ask who else can deploy by hand. `gh api repos/<o>/<r>/deployments` or `glab api projects/<id>/deployments` shows the recent cadence. (Humble & Farley, *Continuous Delivery*) |
| release-reliability-13 | There is a rollback path that someone has used or rehearsed. | hosted; distributed | Hosted: a documented way back to the previous release (redeploy an earlier tag, `kubectl rollout undo`, platform rollback, feature flag) and whether database migrations can go backward. Distributed: how a bad version is pulled (`npm deprecate`, PyPI yank, an update channel pointer). Ask when it was last used. (Humble & Farley, *Continuous Delivery*) |
| release-reliability-14 | A health endpoint reports whether the service can serve, and the orchestrator or load balancer uses it. | hosted | `curl -sS -o /dev/null -w '%{http_code}' <url>/health` (also try `/healthz`, `/livez`, `/readyz`, `/api/health`, `/up`). Find the route in the code and its use in probes (`livenessProbe`, `readinessProbe`, `healthcheck` in Compose or the platform config). A check that also touches the database is better than a static 200. |
| release-reliability-15 | Uptime monitoring probes the public URLs from outside and alerts a person, including on TLS expiry. | hosted | Look for monitor config in the repo (Uptime Kuma, Gatus, Checkly, Blackbox exporter, Terraform for a monitoring provider) or ask which service watches which URLs. Check cert expiry with `curl -sSvI <url> 2>&1 \| grep -i 'expire'`. Fail if nothing outside the hosting provider would notice an outage. |
| release-reliability-16 | Errors in production are captured, grouped, and reach someone. | hosted; distributed apps with a UI | Find an error-monitoring SDK and its init (`@sentry/*`, `sentry-sdk`, Bugsnag, Rollbar, Honeybadger, OpenTelemetry exporters) with the DSN read from the environment. Ask where alerts go and whether releases are tagged in it. |
| release-reliability-17 | Data is backed up automatically, off the primary host, and a restore has been tested. | hosted with user or business data | Find backup config (managed database settings, `pg_dump` cron, Velero, restic, Litestream, snapshot policies in IaC). Ask for the date of the last restore test and how long it took. A backup that was never restored is `fail`. |
| release-reliability-18 | Someone is named to respond when production breaks, and alerts route to them. | hosted, stage launched or later | Ask who gets paged and how (PagerDuty, Opsgenie, Grafana OnCall, a phone push, a chat channel someone watches). Look for a runbook or `docs/oncall*`, `RUNBOOK.md`. For a solo project, a phone alert to the owner passes; an email nobody reads fails. |
| release-reliability-19 | Incidents are written up and their action items tracked. | hosted, stage launched or later | Look for `docs/incidents/`, `postmortems/`, an incident template, or issues labeled `incident`. Ask about the last outage and whether it has a write-up. |
| release-reliability-20 | End-to-end or smoke tests run against a production-like environment, and after each deploy. | hosted | Find e2e suites (Playwright, Cypress, Gherkin `.feature` files, Hurl) and where CI points them: preview or staging URL, or production after deploy. Fail if e2e runs only on a laptop or only against mocks. (Humble & Farley, *Continuous Delivery*) |
| release-reliability-21 | OpenSSF Scorecard agrees, as a cross-check. | open source on GitHub | `curl -sS https://api.scorecard.dev/projects/github.com/<o>/<r>` and read Branch-Protection, CI-Tests, Dependency-Update-Tool, Pinned-Dependencies, Signed-Releases, Token-Permissions, Dangerous-Workflow. A 404 means the repo is not scanned: `unknown`, and mention the Scorecard Action. Report disagreements with your own Findings as evidence, not a separate verdict. |
| release-reliability-22 | The four key delivery metrics are known at least roughly and reviewed: deployment frequency, lead time for changes, change failure rate, and time to restore service | hosted; distributed with regular releases | Derive frequency and lead time from tags and merge times (`gh release list`, `glab release list`, merged PR timestamps); ask how failed changes and restores are counted and when the numbers were last looked at. (Forsgren, Humble & Kim, *Accelerate*) |
| release-reliability-23 | Calls to external dependencies have timeouts and bounded retries with backoff, and a failing dependency degrades one feature rather than the whole service (circuit breaker or bulkhead) | hosted | `git grep -niE 'timeout\|retry\|backoff\|circuit'` near HTTP, database, and queue clients; check client defaults that wait forever. Ask what happened in the last outage of a dependency. (Nygard, *Release It!*) |

## Beyond the checklist

The checklist is the floor. Use what you know about shipping and running
software to look further, and report extra Findings as
`release-reliability-x1`, `release-reliability-x2`, and so on. Places worth
looking: CI duration and flakiness (reruns that pass), workflows with
`pull_request_target` or broad token permissions, database migrations that
lock tables or run outside the deploy, a single host or region with no
failover, deploy keys or registry tokens owned by one person, release jobs
that need a manual secret paste, cron jobs and queues no one monitors, log
retention too short to debug last week, SLOs that exist on paper only, and
DORA numbers (deploy frequency, change lead time, change fail rate, failed
deployment recovery time) when the owner tracks them. Give each extra Finding
the same evidence standard as a listed Check.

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

Without the orchestrator:

1. Build a short Product Profile from the repository and its public URLs, and
   settle Hosted and Distributed.
2. Ask the owner's Goals for the next one to three months.
3. Run every Check above, then look beyond the checklist.
4. Grill the Open Questions, then the Fix Context for failed Checks, with the
   `grilling` skill (see `product-audit` for how to load it).
5. Print the Findings in the Return format, then one Fix Prompt built from
   `product-audit/fix-prompt-template.md`, items in priority order: anything
   that leaves production unwatched, unrecoverable, or shipping red builds
   comes first.

Sources behind each Check: [SOURCES.md](SOURCES.md).
