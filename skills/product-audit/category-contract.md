# Category skill contract

Every `product-audit-<category>` skill has this shape, so the orchestrator can
dispatch any of them the same way. Read this before adding or changing a
Category.

## Files

```text
skills/product-audit-<category>/
  SKILL.md     # the skill
  SOURCES.md   # cited sources behind each Check
```

## SKILL.md

Frontmatter:

```yaml
---
name: product-audit-<category>
description: Use when auditing <what> for a product — <concrete triggers>. Part of product-audit; also runs on its own.
---
```

Sections, in this order:

1. **Title and scope.** One paragraph: what this Category covers and what it
   leaves to which sibling Category.
2. **Inputs.** What the skill expects from the orchestrator: the Product
   Profile (type, stage, audience, repo, URLs) and, on a re-run, the previous
   Findings for this Category. On its own, it builds a short Profile first.
3. **Checklist.** A table with one row per Check:
   `| ID | Check | Applies to | How to verify |`. IDs are `<category>-01`,
   `<category>-02`, and so on, and never renumbered once published; retire an
   ID instead of reusing it. "Applies to" names Profile values (type, stage,
   audience) or "all". "How to verify" is the concrete file, URL, command, or
   owner question that settles it. Each Check is traceable to `SOURCES.md`.
   The site renders this table into the checklist at
   https://skills.slopkit.dev/skills/product-audit/checks/, so keep exactly
   four columns and escape `|` inside a cell as `\|`.
4. **Beyond the checklist.** The checklist is the floor. Tell the agent to use
   its own knowledge of the field to look further and report extra Findings
   with IDs `<category>-x1`, `<category>-x2`, and so on.
5. **Open Questions.** Typical facts only the owner has for this Category.
6. **Fix Context.** Open-ended questions for the grill, asked only when a
   related Check failed. They ask how things work, who owns them, what has been
   tried, what is off limits. Not yes/no questions.
7. **Return format.** The `audit_finding_format` fragment marker, with no heading of its own (the fragment brings `## Return format`), rendered by
   `scripts/render-skills.mjs`:

   ```markdown
   <!-- fragment:audit_finding_format -->
   ```

8. **On its own.** When run without the orchestrator: build a short Profile,
   ask the Goals, audit, grill the Open Questions and Fix Context with the
   `grilling` skill (see `product-audit` for how to load it), then print the
   Findings and a single Fix Prompt using
   `product-audit/fix-prompt-template.md`.

## Rules for every Category skill

- The audit reads and never changes the product.
- Live checks use the product's own URLs (`curl -sSIL`, `curl -sSL`), the
  repository, and CLIs that are already authenticated (`gh`, `glab`). No web
  search at audit time; the research lives in `SOURCES.md`.
- A Check that cannot be settled is `unknown` with an Open Question, never a
  guess.
- Keep the skill under 250 lines, counting the rendered fragment. Move long reference material to a sibling
  file and link it.
