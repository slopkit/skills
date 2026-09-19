# SlopKit skills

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
- `write-tech-commit-message`
- `write-tech-landing`
- `refining-skills`
- `slopkit-push`
- `analytics-page`
- `analytics-instrument`

Each write-tech skill is user-invoked. Name the skill when you want the agent
to apply it. The focused skills load the shared evidence and style rules from
`write-tech-core`.

`refining-skills` is for improving an existing skill from a bad example and a
comment.

`write-tech-landing` is for a public product pitch. It loads
`write-tech-getting-started`, `write-tech-reference`, `frontend-design`,
and `grilling` for product values.

`slopkit-push` is for `deploy.nix`, the GitLab catalog component, and k3s
deploys. The agent applies it when that work starts.

`analytics-page` and `analytics-instrument` are for SlopKit Analytics panel
pages and new event or metric names.

## Install

Install all skills into `.agents/skills`:

```bash
npx skills add https://gitlab.techtailors.net/slopkit/skills.git \
  --skill '*' \
  --yes
```

After install, the project has:

```text
.agents/skills/write-tech-core
.agents/skills/slopkit-push
```

and the rest of the pack under the same directory.

## Sources

The research and source notes live in
[`skills/write-tech-core/SOURCES.md`](skills/write-tech-core/SOURCES.md).
They include the supplied articles, current Diataxis guidance, documentation
style guides, commit and review guidance, and notes from Mason Egger's
"Building Docs like Code" slides and transcript.
