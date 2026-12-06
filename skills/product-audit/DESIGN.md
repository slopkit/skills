# DESIGN.md — Product audit Report

The visual direction of `report-template.html`, the Report a Run writes as
`report.html`. The Report describes the audited product, not SlopKit, so it
carries no SlopKit branding, no rose, and no `vk-navbar`. Archetype: `ledger`,
adapted. The tokens live at the top of the template's `<style>` block.

## 1. Aesthetic Point of View

- **Reference World**: an auditor's working papers in a ruled ledger. Blue
  ruled lines, a narrow reference column on the left where each entry gets its
  code (`A-03`, `seo-01`), and a totals block before the detail. Every plan
  item is an entry in that ledger; its priority sits in the reference column
  like a ledger code, not as a coloured pill.
- **Surface Polarity**: Dual with Light Default. Light and dark follow
  `prefers-color-scheme`. Print always uses the light tokens.
- **Density**: High-Density Operational on screen, document-like in print. The
  owner scans the Action Plan, copies Prompts, then reads the appendix when a
  finding is disputed. One column of prose, tables where the data is a grid.

## 2. Color Tokens (90% Neutral / 10% Accent)

Light (default and print):

- `--bg-canvas`: `#f4f6f5` — page
- `--bg-surface`: `#fbfcfb` — plan entries, prompt blocks, tables
- `--bg-subtle`: `#e9eeeb` — recessed wells, the score track, hover
- `--fg-primary`: `#14201b` — headings, body (15.5:1 canvas, 14.3:1 subtle)
- `--fg-secondary`: `#3b4a43` — supporting copy (8.6:1 canvas, 8.0:1 subtle)
- `--fg-muted`: `#56645d` — metadata, labels (5.7:1 canvas, 5.3:1 subtle)
- `--border-hairline`: `#d3dbd7` — 1px rules
- `--border-control`: `#6d7a73` — control boundaries (4.1:1, non-text 3:1 floor)
- `--accent`: `#1f4f8f` — ledger blue: links, focus, the selected filter (7.5:1 canvas)
- `--accent-fg`: `#fbfcfb` — text on accent fills (7.9:1)

Dark:

- `--bg-canvas` `#0e1412`, `--bg-surface` `#141b18`, `--bg-subtle` `#1b2420`
- `--fg-primary` `#e3e9e6` (15.1:1), `--fg-secondary` `#b2beb8` (9.7:1),
  `--fg-muted` `#93a19a` (6.9:1 canvas, 5.9:1 subtle)
- `--border-hairline` `#26312c`, `--border-control` `#6f7d76` (4.3:1)
- `--accent` `#8fb5ea` (8.8:1), `--accent-fg` `#0e1412` (8.8:1)

Status fills (marks only, never text; text stays in ink with a swatch
beside it):

| Status | Light | Dark | Secondary encoding |
|---|---|---|---|
| pass | `#18755f` | `#2a9a7c` | solid |
| fail | `#c4372b` | `#e0564b` | solid |
| unknown | `#b8901a` | `#c99b22` | solid |
| accepted-unknown | `#b8901a` | `#c99b22` | 45° hatch on surface |
| na | `#a3ada8` | `#4f5b55` | neutral |

Validated with the `dataviz` validator (`--pairs all`): light worst CVD ΔE 8.9,
dark 8.8; normal-vision floor ≥ 17. Amber sits under 3:1 on the light surface,
so every bar has its numbers in the same table row.

Priority is never a hue. P0 is an inverted ink chip, P1 a 2px ink outline, P2 a
1px hairline outline, P3 muted text in a hairline outline.

## 3. Typography & Optical Rules

The file must work offline from `file://`, so there are no web fonts.

- **Display Font**: `"Iowan Old Style", "Charter", "Bitstream Charter", "Sitka Text", Cambria, Georgia, serif`,
  600, tracking `-0.02em`, line-height 1.1. The product name and section
  headings only; it is what makes the page read as a document.
- **Body / UI Font**: `system-ui, -apple-system, "Segoe UI", Roboto, "Noto Sans", sans-serif`,
  400 and 600, line-height 1.55, measure 68ch for prose.
- **Monospace Font**: `ui-monospace, "SFMono-Regular", "Cascadia Mono", "JetBrains Mono", Menlo, Consolas, monospace`
  for IDs, priorities, counts, evidence refs, and Prompts, with `tabular-nums`.
- **Rendered sizes**: 0.78rem (labels), 0.875rem (meta, mono), 1rem (body),
  1.2rem (h3), 1.6rem (h2), `clamp(2rem, 5vw, 2.75rem)` (h1).
- **Weights**: 400, 600.

## 4. Spatial Grid & Geometry

- **Max Container**: 76rem, gutter `clamp(1rem, 3vw, 2rem)`. From 72rem
  viewport width a 12rem contents column sits beside the report.
- **Primary Layout Motif**: the ledger entry. Each plan item is a two-column
  row: a 5.5rem reference column (ID, priority chip) and the body. Under
  36rem the reference column folds into a single line above the body.
  Hairlines separate entries; there are no cards.
- **Spacing scale**: 4px base: 0.25, 0.5, 0.75, 1, 1.5, 2, 3, 4rem.
- **Corner Radius Scale**: 2px chips, 4px controls and prompt blocks. No
  radius on entries.
- **Blur Budget**: none.

## 5. Motion & Affordances

- **Curve & Timing**: `cubic-bezier(0.22, 1, 0.36, 1)`, 140ms for colour and
  border changes only. Nothing animates in or out. `prefers-reduced-motion`
  removes the transitions.
- **Interactive States**: hover shifts the surface to `--bg-subtle`; pressed
  controls use `aria-pressed` with an accent fill; focus is a 2px accent
  outline with 2px offset. The Copy button changes its label to "Copied" for
  two seconds and announces it through a live region.

## 6. Print

- A4, 16mm × 14mm margins. Contents column, filters, and buttons are hidden.
- Each top-level section starts on a new page. Plan entries and findings avoid
  breaking inside their header.
- Every Prompt prints expanded and in full, wrapped (`pre-wrap`), never
  clipped. Status fills print with `print-color-adjust: exact`.

## 7. Anti-Patterns Specific to This Report

- No product logos, screenshots, or brand colours of the audited product; the
  Report must look the same for every product.
- No score out of 100, grade, or traffic-light "health" badge. The Report
  shows counts; the owner judges.
- No status or priority shown by colour alone, and no data inserted as HTML.
