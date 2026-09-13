## Learned User Preferences
- Do not mention Cursor in pack docs or site copy; this pack is not Cursor-specific.
- Focus install docs on the universal `./.agents/skills/` path.
- Do not narrate terminal or TUI output in prose; show a simulated command or file sample instead.
- Do not describe list chrome such as "Project Skills" or "Agents: Cursor".
- In SlopKit Push `deploy.nix`, omit `resources` and `replicas` unless the user asked or there is a strong reason (heavy service, gradual rollout).

## Learned Workspace Facts
- This repo is the SlopKit skills pack (GitLab `slopkit/skills`); the public landing is https://skills.slopkit.dev.
- Skills are agent-agnostic; the universal install path is `./.agents/skills/`.
- The static site lives under `website/` and deploys with Push like other SlopKit landings.
- Sibling landings share `vk-navbar`; this site's identity color is rose (`#e11d48`).
