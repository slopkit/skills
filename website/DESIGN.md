# DESIGN.md: SlopKit Skills

The site uses the shared SlopKit system from `@slopkit/brand`: its header,
footer, head tags, docs layout, buttons and the `skills` theme from slopkit/ui
(rose, `#e11d48` in the product registry). This file covers only what the
Skills pages add on top.

## Point of view

A workshop parts cabinet. Drawers are sorted by trade (the skill groups), each
drawer has a printed label in monospace (the skill name) and one line saying
what is inside. The product-audit card is the one drawer with one labelled
compartment per audit Category.

## Colour and type

- Colours come from the theme through the `--sk-*` tokens (`--sk-ink`,
  `--sk-ink-2`, `--sk-ink-3`, `--sk-line`, `--sk-raised`, `--sk-accent`). No
  hex values in page styles. Light and dark both follow the theme.
- The accent marks the drawer label: a 2px `--sk-accent` rule above each skill
  group, and above each Category on the checklist. Links use
  `--vk-color-link`.
- Skill names, Category names, counts and Check ids are monospace
  (`--sk-font-mono`); headings use the theme's display face.

## Layout

- Home: hero with the install command beside the drawer index (skill groups
  with counts), then one row per group: a 14rem label column beside an
  auto-fill grid of hairline-topped cells, not boxed cards. The product-audit
  card spans the row and lists its Categories.
- Skill index, skill pages and the checklist use the brand docs layout (side
  contents, breadcrumb, lede) through `src/components/RefPage.astro`.
- A skill page renders the SKILL.md body inside a bordered well so its own
  headings read as part of the file, not the page.

## Anti-patterns

- Do not call a skill group a "category". Category means one audit area inside
  `product-audit`.
- Do not hand-write skill descriptions, counts or Checks. They come from the
  skill files through `src/skills.ts`, so the site cannot drift from the pack.
- Do not narrate terminal output in prose or name a particular agent product.
  Show the command or the file tree instead, and point at `./.agents/skills/`.
