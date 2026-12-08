# Push builds the Astro site in this directory and uploads dist/. The build
# reads ../skills/*/SKILL.md, so every skill page comes from the pack itself.
{
  app = {
    name = "slopkit-skills";
    type = "static";
    domain = "skills.slopkit.dev";

    build.command = "bun install --frozen-lockfile && bun run build";
    staticRoot = "dist";
  };
}
