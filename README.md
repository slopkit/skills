# SlopKit skills

Personal skills for technical writing with coding agents.

## Included skills

- `write-tech-core`
- `write-tech-blog-post`
- `write-tech-getting-started`
- `write-tech-how-to`
- `write-tech-reference`
- `write-tech-readme`
- `write-tech-pr-comment`
- `write-tech-pr-description`
- `write-tech-commit-message`
- `refining-skills`

Each write-tech skill is user-invoked. Name the skill when you want the agent
to apply it. The focused skills load the shared evidence and style rules from
`write-tech-core`.

`refining-skills` is for improving an existing skill from a bad example and a
comment.

## Install

Install all skills globally for Cursor:

```bash
npx skills add https://gitlab.techtailors.net/slopkit/skills.git \
  --global \
  --agent cursor \
  --skill '*' \
  --yes
```

List the installed skills:

```bash
npx skills list --global --agent cursor
```

## Sources

The research and source notes live in
[`skills/write-tech-core/SOURCES.md`](skills/write-tech-core/SOURCES.md).
They include the supplied articles, current Diataxis guidance, documentation
style guides, commit and review guidance, and notes from Mason Egger's
"Building Docs like Code" slides and transcript.
