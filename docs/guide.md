# Skills guide

Personal skills for technical writing and SlopKit Push deploys.

## Included skills

- `write-tech-core`
- `write-tech-blog-post`
- `write-tech-getting-started`
- `write-tech-how-to`
- `write-tech-reference`
- `write-tech-readme`
- `write-tech-pr-comment`
- `write-tech-pr-description`
- `write-tech-pr-description-docs`
- `write-tech-spec`
- `write-tech-epic-plan`
- `write-tech-task-plan`
- `write-tech-commit-message`
- `write-tech-changelog`
- `write-tech-landing`
- `slopkit-landing`
- `refining-skills`
- `skill-retrieval`
- `slopkit-push`
- `analytics-page`
- `analytics-instrument`
- `ask`
- `mem`
- `quickpage`
- `slopkit-release`
- `cram`
- `forge-release`
- `release-website`
- `slopkit-website`
- `hunt`
- `jetlag`
- `pile`
- `product-audit`, with one `product-audit-<category>` skill per audit
  Category: `seo`, `agent-readiness`, `positioning`, `onboarding-docs`,
  `community`, `launch-distribution`, `analytics-feedback`, `trust-legal`,
  `release-reliability`, `supply-chain-security`, `accessibility`,
  `performance`, `conversion-activation`

Each write-tech skill is user-invoked. Name the skill when you want the agent
to apply it. The focused skills load the shared evidence and style rules from
`write-tech-core`.

`refining-skills` is for improving an existing skill from a bad example and a
comment.

`skill-retrieval` gets a skill that another skill needs but is not installed:
it checks what is loaded, installs with `npx skills add` (pinned or from
`skills-lock.json`), fetches the folder directly when the CLI cannot, and
reads the skill before following it.

`write-tech-landing` is for a public product pitch. It loads
`write-tech-getting-started`, `write-tech-reference`, `frontend-design`,
and `grilling` for product values.

`slopkit-landing` layers the SlopKit specifics on top of `write-tech-landing`:
the self-hosted positioning frame, claim words that must stay apart, `/start/`
and `/docs/`, and the `@slopkit/brand` theme.

`slopkit-website` holds the rules every SlopKit product site shares: chrome,
voice and analytics from `@slopkit/brand`, claims and glossary terms from the
product source, `/start/` run for real with a verified note, docs pinned to a
release tag, `.well-known/cram` left to the release job, GitHub-only repository
links, and a static `deploy.nix` without resources. Each site's `AGENTS.md`
keeps only its product's facts.

`write-tech-spec`, `write-tech-epic-plan`, and `write-tech-task-plan` cover the
planning artifacts: a spec states the problem and the outcome, an epic plan
cuts the work into dependent tasks, and a task plan states the behaviour in
scope, its acceptance criteria, and its proof. None of them chooses files for
the developer.

`write-tech-pr-description` writes a pull or merge request description:
outcome, problem, what changes, acceptance criteria, proof, and deviations from
the plan when one exists. `write-tech-pr-description-docs` covers documentation MRs, including
what was deliberately not documented.

`write-tech-changelog` writes or revises a repository changelog. It uses the
file the repo already has (`CHANGELOG.md`, `CHANGELOG`, `HISTORY.md`, `NEWS.md`,
a docs changelog, or the file the contributing guide names) and matches its
structure, headings, dates, links, tense, and tone. It never renames, converts,
or duplicates that file. When a generator produces the file (changesets,
conventional commits, a release tool), the skill adds the source entry the
generator expects instead of editing the output. When no changelog exists, it
creates a root `CHANGELOG.md` with the Keep a Changelog structure, a fixed group
order, past-tense bullets that name the user-visible effect, and link
definitions for every version.

## Fragments

Rules that several skills must carry live in `fragments/`. A skill holds a
`<!-- fragment:NAME -->` marker, and `scripts/render-skills.mjs` writes the
fragment body there, so the same rule appears in every skill byte for byte.

```bash
node scripts/render-skills.mjs          # rewrite the blocks
node scripts/render-skills.mjs --check  # fail when a block is stale
```

CI runs `--check` in the `skills:check` job. Edit `fragments/NAME.md`, render,
and commit the result; never edit a generated block by hand.

`slopkit-push` is for `deploy.nix`, the GitLab catalog component, and k3s
deploys. The agent applies it when that work starts.

`hunt` is for end-to-end tests written with SlopKit Hunt: exploring with
`hunt explore`, Features in product language, Step definitions, Screens and
Snapshots, Stubs and Clock Shifts for Controlled Environments, and reading a
failed run. `reference.md` has the Step API, `hunt.toml` and the flags;
`pitfalls.md` has the mistakes that failed runs before.

`jetlag` is for tests that would have to wait: it shifts a process's clock with
SlopKit Jetlag, says which clocks and files move and which stay real, and asks
for a run of the old version as proof.

`pile` is for code that lives on a SlopKit Pile server: starting or joining a
Thread, waiting for Checks, handing on a Stage, asking a person, and landing. It
has a table for agents that know `glab`.

`product-audit` finds what a product still lacks and turns it into a
prioritized list of prompts for agents. It dispatches one subagent per
Category, grills the owner with `grilling` on the gaps the audit cannot
settle, and writes a Run folder, `docs/product-audit/YYYY-MM-DD/`, with
`audit.json`, an offline `report.html`, a `prompt-<category>-fixes.md` per
Category, and an optional `prompt-meta.md` that orchestrates all fixes. Each
`product-audit-<category>` skill also runs on its own. The vocabulary is in
[`skills/product-audit/GLOSSARY.md`](../skills/product-audit/GLOSSARY.md).
The website renders every Check the Categories run as one checklist.

`analytics-page` and `analytics-instrument` are for SlopKit Analytics panel
pages and new event or metric names.

`mem` keeps the session log current: flush from the transcript, write durable
facts with uppercase IDs, keep the plan in `mem now`, and hand notes to a later
session with `mem export` and `mem import`. It applies from the first turn and
after every decision or hurdle.

`ask` is for sessions with the `ask` tool, where a shared agent that has read a
product's docs and `--help` answers questions: when to ask and when to search,
how to write the question, and which answers to check.

`quickpage` publishes and updates MDX pages on quickpage.slopkit.dev with a git
push: where to put the file, the commit identity that routes reader comments to
the session, what renders (tables, maths, code colours, diagrams, maps), and
how to answer a comment. It applies when you are asked to share a write-up.

`slopkit-release` releases a version of a project: it fills a release sheet,
then runs the work as waves of subagent lanes (setup, prepare, site sweep, tag,
forge release, artifact, website, verify), each with a gate that is checked on a
public URL. It loads three supporting skills, and each also works on its own:
`forge-release` (the annotated tag, the tag pipeline, release notes taken from
the changelog), `cram` (`cram.toml`, the release job, `.well-known` update
pointers, promote and rollback, verifying a published artifact), and
`release-website` (finding the site and its hosting, sweeping it against the
changelog, publishing and verifying it live). `release-website` is generic;
the SlopKit hosting table lives in `slopkit-release`.

## Literature

Each writing, release, and process skill names the professional literature
behind its rules inline, for example "(Humble & Farley, *Continuous
Delivery*)", and lists new rules under `## Rules from the literature`.
Audit Checks name their book source in the "How to verify" cell. Each skill's
`SOURCES.md` (for the writing skills, `write-tech-core/SOURCES.md`) holds the
full reference and a one-line note.

## Install

Install all skills into `.agents/skills`:

```bash
npx skills add https://github.com/slopkit/skills.git \
  --skill '*' \
  --yes
```

After install, the project has:

```text
.agents/skills/write-tech-core
.agents/skills/slopkit-push
```

and the rest of the pack under the same directory.

## Website

[skills.slopkit.dev](https://skills.slopkit.dev) is an Astro site in
`website/` built with `@slopkit/brand`. It reads `skills/*/SKILL.md` at build
time, so each skill page, the skill index and the product audit checklist come
from the pack itself. It also serves each skill raw at
`/skills/<name>/SKILL.md` and lists them in `/llms.txt`.

| Path | Source |
|---|---|
| `/` | `website/src/pages/index.astro` |
| `/start/` | `website/src/content/docs/start.md` |
| `/skills/` | `website/src/pages/skills/index.astro` |
| `/skills/<name>/` | `website/src/pages/skills/[name]/index.astro` |
| `/skills/product-audit/checks/` | `website/src/pages/skills/product-audit/checks.astro` |

Skill groups and the audit Categories are listed in `website/src/skills.ts`;
a skill missing from `GROUPS` builds with a warning.

```bash
cd website
bun install
bun run dev
```

In the slopkit-goulash `landing-pages` pot stack, `pot up` runs the site with
`@slopkit/brand` linked from the thread's `site` checkout. Push deploys it
from `website/deploy.nix`: CI runs `bun install --frozen-lockfile && bun run
build` in `website/` and uploads `dist/`.

## Sources

The research and source notes live in
[`skills/write-tech-core/SOURCES.md`](../skills/write-tech-core/SOURCES.md).
They include the supplied articles, current Diataxis guidance, documentation
style guides, commit and review guidance, and notes from Mason Egger's
"Building Docs like Code" slides and transcript.
