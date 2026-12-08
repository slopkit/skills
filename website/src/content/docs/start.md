---
title: Get started
description: Install the SlopKit skills into ./.agents/skills/ so any agent that reads that folder can use them.
path: /start/
order: 1
---

You need `npx` on your `PATH`.

## Install the pack

Run this in the project the agent works on:

```sh
npx skills add https://github.com/slopkit/skills.git --skill '*' --yes
```

The command writes one folder per skill into `./.agents/skills/`.

## Check the files

```text
.agents/skills
├── hunt
├── product-audit
├── product-audit-seo
├── slopkit-push
├── write-tech-core
└── ...
```

Each folder holds a `SKILL.md`, and some hold reference files the skill points to.

## Install one skill

Name it instead of `'*'`:

```sh
npx skills add https://github.com/slopkit/skills.git --skill write-tech-commit-message --yes
```

A skill that loads another, such as `write-tech-landing` loading `write-tech-core`, needs that one installed too. `skill-retrieval` fetches a missing skill when another skill asks for it.

## Use a skill

Most skills apply on their own: the agent reads each skill's description and loads it when the task matches. The writing skills do not. Name the one you want, for example "write the commit message with write-tech-commit-message".

[Skills](/skills/) lists every skill, says which kind it is, and shows its full `SKILL.md`.
