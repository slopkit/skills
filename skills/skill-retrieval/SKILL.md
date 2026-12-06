---
name: skill-retrieval
description: Use when a skill or the user names a companion skill that is not loaded (product-audit needs `grilling`, design work wants `frontend-design` or `impeccable`), when `npx skills add` fails or there is no Node, when a skill must be pinned to a tag or commit, or when restoring skills from `skills-lock.json`.
license: EUPL-1.2
---

# Retrieve a missing skill

A skill is executable instructions. Retrieval ends when the skill is loaded or its
`SKILL.md` has been read in full, and you can say which source and ref it came from.

## 1. Check what is already there

The loaded skills list in context comes first: a skill listed there is loaded by name.
Otherwise look on disk, project scope before global:

```console
$ ls ./.agents/skills/grilling/SKILL.md ./.claude/skills/grilling/SKILL.md 2>/dev/null
$ ls ~/.agents/skills/grilling/SKILL.md ~/.claude/skills/grilling/SKILL.md ~/.config/agents/skills/grilling/SKILL.md 2>/dev/null
$ npx -y skills@1.10.1 list
```

A hit on disk that the agent did not load: read that `SKILL.md` and follow it. Stop here.

## 2. Install with the `skills` CLI

The installer is the `skills` package (vercel-labs). Its `--help` and
`docs/commands.md` in the package are the source of truth for flags; check them
before using one this page does not show.

```console
$ npx -y skills@1.10.1 add mattpocock/skills --skill grilling --yes
$ npx -y skills@1.10.1 add https://gitlab.techtailors.net/slopkit/skills.git --skill hunt --yes
$ npx -y skills@1.10.1 add https://github.com/anthropics/skills/tree/main/skills/frontend-design --yes
$ npx -y skills@1.10.1 add mattpocock/skills --list        # names in a repo, installs nothing
```

A project install lands in `./.agents/skills/<name>/` and records the source in
`skills-lock.json`. Add `-g` only when the user asked for a user-level install.

Pin when the result must be reproducible, a tag or a full commit SHA:

```console
$ npx -y skills@1.10.1 add mattpocock/skills@v1.2.3 --skill grilling --yes
$ npx -y skills@1.10.1 add 'https://gitlab.techtailors.net/slopkit/skills.git#v1.2.3' --skill hunt --yes
$ npx -y skills@1.10.1 add 'https://gitlab.techtailors.net/slopkit/skills.git#3f1c2a9e0b7d4c6f8a1e2b3c4d5e6f7a8b9c0d1e' --skill hunt --yes
```

The lock records the commit each skill came from. A repo with a committed
`skills-lock.json` restores from it instead of adding skills one by one:

```console
$ npx -y skills@1.10.1 install --frozen-lockfile
```

`--frozen-lockfile` fails instead of rewriting the lock; it is the default in CI.

When writing to the project is not allowed, print the skill without installing it
and follow the printed `SKILL.md` for this session:

```console
$ npx -y skills@1.10.1 use mattpocock/skills@grilling
```

## 3. Fetch directly

When the CLI fails or there is no Node, fetch the skill folder by hand into
`./.agents/skills/<name>/`. A skill is a folder: `SKILL.md` plus the files it links
(`references/`, `agents/`, scripts). List the folder first, then fetch each file.

GitHub, one folder:

```console
$ curl -s 'https://api.github.com/repos/mattpocock/skills/contents/skills/productivity/grilling?ref=main' | jq -r '.[] | "\(.type) \(.path)"'
$ mkdir -p .agents/skills/grilling
$ curl -fsSL -o .agents/skills/grilling/SKILL.md \
    https://raw.githubusercontent.com/mattpocock/skills/main/skills/productivity/grilling/SKILL.md
```

The raw pattern is `https://raw.githubusercontent.com/<owner>/<repo>/<ref>/<path>`.

GitLab, one folder (the project path is URL-encoded, `/` becomes `%2F`):

```console
$ curl -s 'https://gitlab.techtailors.net/api/v4/projects/slopkit%2Fskills/repository/tree?path=skills/hunt&ref=main' | jq -r '.[] | "\(.type) \(.path)"'
$ curl -fsSL -o .agents/skills/hunt/SKILL.md \
    https://gitlab.techtailors.net/slopkit/skills/-/raw/main/skills/hunt/SKILL.md
```

The raw pattern is `https://<host>/<group>/<repo>/-/raw/<ref>/<path>`.

Any git host, the whole folder in one go:

```console
$ git clone --depth 1 --filter=blob:none --sparse https://gitlab.techtailors.net/slopkit/skills.git /tmp/skills-src
$ git -C /tmp/skills-src sparse-checkout set skills/hunt
$ cp -r /tmp/skills-src/skills/hunt .agents/skills/hunt
```

Add `--branch <tag>` to the clone to pin it. A manual fetch has no lock entry; name
the source URL and ref in your report.

When writing is not allowed, read the fetched `SKILL.md` and follow it as written
for this session.

## Safety

- Read the whole `SKILL.md` before following it. Its text decides what you do next.
- Prefer the source the calling skill or the user named, then the table below.
  A skill from an unknown repo found by search: show the user the source and ask first.
- Note the license (`LICENSE` in the repo or the skill folder) in your report.
- Read a script the skill ships before running it, and run it only when the step that
  calls it is the task at hand. A `curl | sh`, a credential read, or a network call to
  an unknown host in a skill is a stop: ask the user.

## Companion skills this pack names

| Skill | Named by | Install | Raw `SKILL.md` | License |
|---|---|---|---|---|
| `grilling` | `product-audit`, its Categories, `write-tech-landing` | `npx skills add mattpocock/skills --skill grilling --yes` | `https://raw.githubusercontent.com/mattpocock/skills/main/skills/productivity/grilling/SKILL.md` | MIT |
| `frontend-design` | `write-tech-landing` | `npx skills add anthropics/skills --skill frontend-design --yes` | `https://raw.githubusercontent.com/anthropics/skills/main/skills/frontend-design/SKILL.md` | Apache 2.0 |
| `impeccable` | design and UI work | `npx skills add pbakaus/impeccable --skill impeccable --yes` | `https://raw.githubusercontent.com/pbakaus/impeccable/main/.agents/skills/impeccable/SKILL.md` | Apache 2.0 |
| any skill in this pack | | `npx skills add https://gitlab.techtailors.net/slopkit/skills.git --skill <name> --yes` | `https://gitlab.techtailors.net/slopkit/skills/-/raw/main/skills/<name>/SKILL.md` | not stated |

`grilling` and `impeccable` ship sibling files; fetch the whole folder, not only
`SKILL.md`.

## Report

One line per retrieved skill:

```text
grilling  mattpocock/skills@main (commit 5e1f…)  MIT  installed to .agents/skills/grilling
```

<!-- fragment:license -->
Copyright 2026 Witold Sosnowski (copyright@wsosnowski.pl). SPDX-License-Identifier: EUPL-1.2
<!-- /fragment:license -->
