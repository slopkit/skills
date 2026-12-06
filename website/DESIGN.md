# DESIGN.md — SlopKit Skills

Extracted from the site as it shipped (rose accent, Bricolage Grotesque
display, the shared `vk-navbar` from `ui.slopkit.dev`), then tightened into
tokens. The tokens live at the top of `skills.css`.

## 1. Aesthetic Point of View

- **Reference World**: a workshop parts cabinet. Drawers are sorted by trade
  (the skill groups), every drawer has a printed label in monospace (the skill
  name) and one line saying what is inside. The product-audit card is the one
  drawer with one labelled compartment per audit Category.
- **Surface Polarity**: Architectural Dark only. Every page calls
  `setTheme("dark")` and sets `data-vk-theme="dark"`, like the sibling
  SlopKit landings. There is no light mode to maintain.
- **Density**: Balanced Product. The pack has 36 skills, so the home page and
  the skill index are lists to scan, not a showcase: hairline-separated rows,
  three columns of skills on wide screens, one on phones.

## 2. Color Tokens (90% Neutral / 10% Accent)

- `--bg-canvas`: `#0a0c10` — page background
- `--bg-surface`: `#12151c` — the product-audit card, code blocks, the hero group index
- `--bg-subtle`: `#181c25` — row hover, recessed wells
- `--fg-primary`: `#e8e8ec` — headings, skill names (16.0:1 on canvas)
- `--fg-secondary`: `#a3aab6` — body copy and one-line descriptions (8.4:1 canvas, 7.8:1 surface)
- `--fg-muted`: `#8b92a0` — counts and metadata (6.3:1 canvas, 5.8:1 surface)
- `--border-hairline`: `#252a36` — 1px dividers and panel borders
- `--border-subtle`: `#1e232d` — dividers inside a panel
- `--accent`: `#e11d48` — identity rose: logo, the rule above a group heading, large display text only (4.2:1 on canvas, passes for large text and UI boundaries only)
- `--accent-ink`: `#fb7185` — rose for small text: current nav link, hover, counts in the index (7.3:1 canvas, 6.8:1 surface)
- `--accent-fill`: `#be123c` — button fill; `--accent-fg` `#fff7f8` on it is 6.0:1. White on `#e11d48` is 4.45:1 and fails, so the identity rose is never a text background.
- `--focus`: `#fb7185` — 2px focus ring, 2px offset

Every `--vk-color-*` variable of `slopkit-ui.css` is mapped onto these under
`html:root[data-vk-theme]`, so `vk-navbar`, `.vk-btn` and focus rings follow the
same palette. A plain `:root` is not enough: slopkit-ui sets its indigo palette
under `:root:not([data-vk-theme="light"])` for dark-mode systems, which
outranks it.

## 3. Typography & Optical Rules

- **Display Font**: Bricolage Grotesque 700–800 (Google Fonts, `opsz` axis),
  tracking `-0.035em`, line-height 1.08. Page titles and group headings only.
- **Body / UI Font**: the `--vk-font-family` stack from `slopkit-ui.css`
  (Geist, then system UI), 400 and 600, line-height 1.55, measure 64ch.
- **Monospace Font**: `ui-monospace, SFMono-Regular, Menlo, monospace` for
  skill names, Category names, commands and counts, with `tabular-nums`.
- **Rendered sizes**: `--text-xs` 0.8rem, `--text-sm` 0.9rem, `--text-base`
  1rem, `--text-lg` 1.15rem, `--text-xl` clamp(1.4–1.9rem),
  `--text-display` clamp(2.2–3.6rem).
- **Weights**: 400, 600, 700, 800.

## 4. Spatial Grid & Geometry

- **Max Container**: 72rem (matches `--vk-navbar-max-width`), gutter
  `clamp(1rem, 4vw, 1.5rem)`.
- **Primary Layout Motif**: each skill group is a row: a 14rem label column
  (heading, count, one plain line) beside the skills, with a 2px rose rule
  across the top of the group like a drawer label. Skills sit in an
  auto-fill grid of hairline-topped cells, not boxed cards.
- **Spacing scale**: 4px base: 0.25, 0.5, 0.75, 1, 1.5, 2, 3, 4rem
  (`--space-1` to `--space-8`).
- **Corner Radius Scale**: `--radius-sm` 6px (buttons, inline code wells),
  `--radius-md` 12px (panels, code blocks). Nested panels use the smaller one.
- **Blur Budget**: none. The navbar's own styling is left as the shared
  component ships it.

## 5. Motion & Affordances

- **Curve & Timing**: `cubic-bezier(0.22, 1, 0.36, 1)`, 150ms for colour and
  background changes. Nothing moves position; no scroll or entrance animation.
- **Interactive States**: hover tints the row with `--bg-subtle` and turns the
  skill name `--accent-ink`; `:focus-visible` is a 2px `--focus` outline at 2px
  offset; `aria-current` nav links use `--accent-ink`. All transitions are
  removed under `prefers-reduced-motion: reduce`.

## 6. Anti-Patterns Specific to This Brand

- Do not call a skill group a "category". Category means one audit area inside
  `product-audit`.
- Do not hand-write skill descriptions on the home page or the index. The one
  line comes from the skill's `SKILL.md` through `render-skill-pages.py`, so
  the site cannot drift from the pack.
- Do not narrate terminal output in prose or name a particular agent product.
  Show the command or the file tree instead, and point at `./.agents/skills/`.
