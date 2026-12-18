---
name: write-tech-pr-description-docs
description: Writes a documentation merge request description that records what was documented, what was deliberately not documented, and why. Use when opening or updating a docs merge request after a feature merge.
license: EUPL-1.2
disable-model-invocation: true
---

# Write a documentation merge request description

Read [write-tech-core](../write-tech-core/SKILL.md) first.

A docs description answers three questions for the reviewer: what pages
changed, what you decided not to document, and how the claims were checked.
The second question is the one readers miss. A merge that documents nothing is
a decision, and it needs its reason written down.

## Template

```markdown
Documents <feature> after <source PR>.
or
Documentation follow-up for <source PR>.

## What was documented
## What was not documented
## Verified
```

## What was documented

One bullet per page or section that changed, linked, with the behaviour it now
explains. Group by reader need, not by file.

```markdown
- [Sync targets](docs/sync-targets.md) now explains how one run covers every
  configured target and what a `failed` line in the summary means.
- [Troubleshooting](docs/troubleshooting.md) lists the skipped-file reasons a
  sync can print and how to fix each.
```

## What was not documented

Name what a reader might expect and what you decided to leave out, with the
reason. Each of these is a real decision:

- Already covered elsewhere — link the page that covers it.
- No behaviour a user can see — say which behaviour was checked.
- Out of the docs MR's scope — name the follow-up, if one exists.
- Could not verify — say which fact is missing and who can supply it.

If you surveyed the docs and found nothing to change, say that, and say what
you read to decide it. A docs MR that changes no page still carries this
reason.

## Verified

How each claim was checked: the source file and revision, the command that
demonstrated the behaviour, the deployed page that was opened. Docs claims are
evidence too; do not repeat a value from the brief without checking it.

## Rules from the literature

- Name the documentation type of each changed page (tutorial, how-to,
  reference, explanation) and flag a page that mixes them (Diátaxis).
- Docs ship with the change they document; every "not documented" item names
  its follow-up issue or its reason (Gentle, *Docs Like Code*).
- Run the repository's docs checks before review, such as Vale, markdownlint,
  or a link checker, when they exist (Gentle, *Docs Like Code*).

## Rules

- Never narrate the code change; the source merge request does that.
- Never list files without saying what the reader gains from the page.
- Never say a page was updated when the claim came from another document.
- Whenever you name a file, link it with a blob URL on the branch.
- No empty sections: delete a heading that would carry nothing.

## Example

```markdown
Documentation follow-up for #231 (sync to every target).

## What was documented

- [Sync targets](docs/sync-targets.md) gains the multi-target run and a
  section on what the summary line reports per target.
- The configuration reference now names `targets.<name>.optional`, because a
  failed optional target no longer changes the exit code.

## What was not documented

- The internal retry queue: no user-visible behaviour changed and it has no
  page.
- The ordering of targets: still undecided in #233, so documenting it would
  record a guess.

## Verified

`src/sync/targets.rs` and `src/config.rs` at `f2e9277`: the per-target summary
format, the `optional` key, and the exit code table. `acorn sync` run against a
two-target config printed both summary lines.
```
