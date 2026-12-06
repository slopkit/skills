# Fix {{category title}} for {{product}}

You are fixing the {{category title}} gaps a product audit found in
{{product}} ({{one-liner}}). You have no other context; everything you need
is below. If something here is wrong or missing, stop and ask the owner
instead of guessing.

## The product

- Repository: {{repo}}
- Public URLs: {{urls by role}}
- Type and stage: {{type}}, {{stage}}; audience: {{audience}}
- The owner's goal: {{goals.primary}} {{hard dates}}
- Out of scope: {{goals.outOfScope}}

## What the owner told us

{{Fix Context for this Category, as question and answer pairs. Keep the
owner's words. Include access, accounts, tools, people, and limits.}}

## Items, in order

Do them in this order. An item lists what it waits for; do not start it before
that is done. Each item is one change: one commit or one merge request.

### {{A-01}} [{{P0}}] {{title}}

- Why: {{why, with the evidence: file and line, URL and excerpt}}
- Change: {{what to change, concretely}}
- Waits for: {{dependsOn or "nothing"}}
- Done when: {{acceptance check: a command, a URL, an observable result}}

{{repeat per item}}

## Rules

- Follow the repository's own instructions (`AGENTS.md`, `CLAUDE.md`,
  `CONTRIBUTING.md`) over this file when they conflict.
- Prove each item with its "Done when" check and record what you ran and what
  it returned.
- Ask the owner before anything that spends money, publishes in their name,
  changes DNS, or touches production data, unless the owner's answers above
  already allow it.
- Never write a secret into the repository or into your report.
- When an item turns out to be wrong for this product, skip it and say why.

## Report back

For each item: done, skipped (why), or blocked (on what), with the proof.
