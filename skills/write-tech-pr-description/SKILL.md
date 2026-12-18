---
name: write-tech-pr-description
description: Writes or revises a pull request (or merge request) description that explains the change, its reason, review boundaries, and verified evidence. Use when opening a draft, after planning, or after implementation.
license: EUPL-1.2
disable-model-invocation: true
---

# Write a pull request (or merge request) description

Read [write-tech-core](../write-tech-core/SKILL.md) first.

A description is a review aid and a durable record. It tells a reviewer what
problem the change answers, what behaviour changes, and how the result was
checked. It is not a changelog of files and it is not a copy of the diff.

Follow the repository's pull request template when one exists. Otherwise use
this shape:

```markdown
<Title: what the change does, readable on its own in a log>

**Outcome:** one sentence naming what is true after this lands.
Plan: <link>                                           (only when one exists)

## Problem
## What changes
## Acceptance criteria                                 (only when a plan or issue has them)
## Not in this PR                                      (only when a reviewer would ask)
## Proof
## Deviations from the plan                            (only when a plan exists)
```

## Sections

The **title** is a short, standalone summary of what the change does (Google
Engineering Practices, "Writing good CL descriptions").

**Outcome** names the result, not the activity: "a merge clears its status
label" rather than "handle status labels on merge".

**Plan** links the plan, issue, or spec on the branch, so the reviewer can read
it without searching. Leave it out when none exists.

**Problem** gives the symptom a reader can recognise: what breaks, who hits it,
what it costs. Evidence, not restatement of the plan. Give the context a future
reader needs: why this approach, and its known shortcomings (Google
Engineering Practices, "Writing good CL descriptions").

**What changes** states the behaviour before and after, grouped by intent. Three
to six bullets. A reviewer must be able to check each one against the diff.

**Not in this PR** names the boundary only when a reviewer would otherwise ask
for the missing piece. Leave the section out when nothing qualifies.

<!-- fragment:acceptance_template -->
## Acceptance criteria

Write each criterion as external behaviour: the actor, the starting state, the
action, and the result. Add the denial or failure path when one exists. A
developer must be able to deliver the criterion, and a reviewer must be able to
see that it holds. When the behaviour depends on state, write it as Given /
When / Then (North, "Introducing BDD").

Do not describe how the criterion is tested. Evidence belongs under Proof, and
a check is not the behaviour it checks.
<!-- /fragment:acceptance_template -->

When a plan or issue already lists acceptance criteria, use those, shortened.
Do not invent a second list for the description.

<!-- fragment:proof_template -->
## Proof

Record evidence that each acceptance criterion holds. Any form counts: a
command and its output, a log line, a screenshot, a recording, a page the
reader can open, a pipeline job. Name what you ran or where you looked, and
include the part of the result that settles the question.

Choose the evidence the behaviour needs. A narrow check does not prove a wide
behaviour, and a wide check is noise when one line settles it.
<!-- /fragment:proof_template -->

**Deviations from the plan** lists every place the diff differs from the plan,
with its reason: a risk that did not materialise, a criterion that could not be
met, a surface that had to change. Never rewrite the plan's text to match the
shipped result; a reader needs both to compare them.

## Rules

- Never list every edited file. A reviewer reads the diff for that.
- Never number implementation steps. A description is not a plan.
- Never narrate labels, status transitions, CI retries, or who opened the
  pull request.
- Never leave an empty section. Delete the heading instead.
- Whenever you name a file, link it. In a description use a blob URL on the
  pull request branch, so the link works before the merge.
- Say "not checked" plainly when a check did not run. Never claim CI is green
  when only a local command passed.

## Rules from the literature

- One pull request, one self-contained change. If the description needs more
  than one outcome, recommend a split (Google Engineering Practices, "Small
  CLs").
- For a large diff, tell the reviewer where to start reading (GitHub Docs,
  "Helping others review your changes").
- Before merge, re-read the description and update it to match what ships
  (Google Engineering Practices, "Review the description before submitting").

## Examples

A complete description:

```markdown
acorn sync reports the files it skipped

**Outcome:** a sync that skips files says how many and why, so a partial sync
no longer reads like a full one.

Plan: [plan.md](https://git.example.com/acme/acorn/-/blob/sync-skipped/docs/plans/sync-skipped.md)

## Problem

`acorn sync ./site` prints `Synced 40 files` even when it skipped 3 files it
could not read. Issue #212 reports a deploy that was missing pages although the
log said the sync succeeded.

## What changes

- The summary line counts skipped files: `Synced 40 files, skipped 3`.
- Each skipped file is listed on stderr with its reason.
- A sync that skips nothing prints the summary as before.
- Exit codes stay as they are.

## Acceptance criteria

- Given a directory with one unreadable file, when the user runs
  `acorn sync`, then the summary names one skipped file and stderr names it.
- Given a directory with no unreadable files, the output is unchanged.

## Not in this PR

Retrying unreadable files.

## Proof

- `cargo test sync::skipped` — 4 passed, including the unchanged-output case.
- Manual run on a directory with `chmod 000 page.html`:
  `Synced 40 files, skipped 1` and `skipped page.html: permission denied`.

## Deviations from the plan

The plan put the skipped list in the summary line. Long lists made the line
unreadable, so the list moved to stderr and the summary keeps only the count.
```

Never write this:

```markdown
Opened by the release bot.

Plan: `docs/plans/x.md`

## Changes

1. Edit `src/sync.rs` line 31.
2. Add a test in `tests/sync.rs`.
3. Run `cargo test`.
```

It has no problem, no outcome, no reviewable behaviour, and no evidence. The
reader learns only which files changed — which is what the diff already says.

## Verification gate

Before writing, compare every claim to the plan, the diff, or the check you
ran. Check commands, counts, links, and test status. A description that says
"verified" must name what was verified and where the result can be seen.
