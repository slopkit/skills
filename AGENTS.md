# Skills: agent rules

`docs/guide.md` covers the skills, the shared fragments (edit `fragments/`, render, commit) and the website.

## Pack docs and site copy

- The pack is agent-agnostic: install docs point at the universal `./.agents/skills/` path, and no doc or page names a specific agent's tooling (Cursor included).
- Show terminal or TUI output as a simulated command or file sample, never narrate it in prose, and leave out list chrome such as "Project Skills" or "Agents: Cursor".
- Site copy follows `VOICE.md` in `@slopkit/brand`.

## Website

- Skill pages, descriptions, counts and Checks come from `skills/*/SKILL.md` at build time: never hand-write skill text on a page.
- Header, footer, head tags and theme come from `@slopkit/brand`: change them in `slopkit/site` (`packages/brand`), never copy them into this repo.
