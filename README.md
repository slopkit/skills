# Skills

Skills is a pack of agent skills for technical writing, releases, end-to-end tests, product audits and SlopKit deploys.

[![Skills: workflows for coding agents](https://skills.slopkit.dev/og-image.png)](https://skills.slopkit.dev/)

Each skill is a folder with a `SKILL.md` that a coding agent loads when a task matches, or when you name it. The writing skills (`write-tech-*`) load only when named.

## Install

Requires `npx`. Run this in the project the agent works on:

```console
$ npx skills add https://github.com/slopkit/skills.git --skill '*' --yes
```

The command writes one folder per skill into `.agents/skills/`. To install one skill, name it instead of `'*'`:

```console
$ npx skills add https://github.com/slopkit/skills.git --skill write-tech-readme --yes
```

A skill that loads another, such as `write-tech-landing` loading `write-tech-core`, needs that one installed too.

## Use

Name a writing skill in your request, for example: "write the commit message with write-tech-commit-message". Other skills, such as `hunt` or `slopkit-push`, apply when the agent's task matches their description.

## Documentation

- [skills.slopkit.dev/skills](https://skills.slopkit.dev/skills/): every skill, rendered from `skills/*/SKILL.md`.
- [Get started](https://skills.slopkit.dev/start/): install the pack and use a skill.
- [docs/guide.md](docs/guide.md): what each skill covers, shared fragments and the website.
- [skills/write-tech-core/SOURCES.md](skills/write-tech-core/SOURCES.md): the research behind the writing rules.

## License

[EUPL-1.2](LICENSE)
