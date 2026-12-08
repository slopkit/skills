## Learned User Preferences
- Do not mention Cursor in pack docs or site copy; this pack is not Cursor-specific.
- Focus install docs on the universal `./.agents/skills/` path.
- Do not narrate terminal or TUI output in prose; show a simulated command or file sample instead.
- Do not describe list chrome such as "Project Skills" or "Agents: Cursor".
- In SlopKit Push `deploy.nix`, omit `resources` and `replicas` unless the user asked or there is a strong reason (heavy service, gradual rollout).

## Learned Workspace Facts
- This repo is the SlopKit skills pack (GitLab `slopkit/skills`); the public landing is https://skills.slopkit.dev.
- Rules that several skills must carry live in `fragments/`; `scripts/render-skills.mjs` writes them into each skill between `<!-- fragment:NAME -->` markers, and CI runs `--check`. Edit the fragment, render, commit the skill files.
- Skills are agent-agnostic; the universal install path is `./.agents/skills/`.
- The site lives under `website/`: Astro, static output, bun, with the shared header, footer, head tags and rose `skills` theme from `@slopkit/brand` (published from `slopkit/site`). Do not copy chrome into this repo; change it in `slopkit/site` (`packages/brand`).
- Every skill page, description, count and Check on the site is read from `skills/*/SKILL.md` at build time (`website/src/content.config.ts`, `website/src/skills.ts`). A new skill needs only a place in `GROUPS` in `website/src/skills.ts`; never hand-write skill text on a page.
- Site copy follows `VOICE.md` in `@slopkit/brand`: sentence case, no hype words.
