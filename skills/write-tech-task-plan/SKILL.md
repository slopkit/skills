---
name: write-tech-task-plan
description: Writes or revises a task plan — the problem and its evidence, the behaviour in scope, the risks and dependencies that change the work, acceptance criteria, and proof. Use when a task needs its plan written or deepened, before any code exists.
license: EUPL-1.2
disable-model-invocation: true
---

# Write a task plan

Read [write-tech-core](../write-tech-core/SKILL.md) first.

A task plan is an agreement between the human, the planner, and the developer.
It says what becomes true, what could change the approach, what must land
first, and how the result will be judged. It does not decide the diff.

The developer owns the implementation, including which files change and how.
A plan that lists every edited file has done the developer's job badly, and it
is wrong the moment the first file turns out to be unnecessary.

## Before writing

- Read the spec and the parent epic plan. The task argues from them; it does
  not repeat them.
- Read the code the task touches, enough to know which surfaces are involved
  and which risk is real.
- Ask the human only what the repository cannot answer. Ask where the work is
  tracked, one focused question at a time.

## Template

```markdown
# <Outcome, as a sentence>

**Outcome:** what is true after this lands.
**Spec:** <link to the spec>, item N.                   (only when one exists)

## Problem and evidence
## In scope
## Out of scope
## Risks and unknowns
## Dependencies
## Approach
## Acceptance criteria
## Proof
## Open decisions
```

## Problem and evidence

Name the symptom and where it was observed: a failing job, a log line, a
report, a command's output. Say what it costs or what it blocks. A reader who
has never seen the ticket must recognise the problem.

For a defect, name the file where it lives and the faulty behaviour, with a
link. Stop there. Do not describe the fix, the new helper, or the branch that
should be added — that is the developer's decision to make after reading the
code.

```markdown
`[src/errors.ts](../../../src/errors.ts)` prints the status and an empty body,
so a `403` from the group endpoint reads the same as a `403` from the project
endpoint.
```

## In scope and Out of scope

Both lists name behaviour. Out of scope is not optional: it is the part a
reviewer uses to reject a diff that grew.

## Risks and unknowns

Only the risks that could change the plan: a body read twice, a migration that
cannot be reversed, an ordering assumption, a check that already passes for the
wrong reason. For each, give the check that would expose it and the fallback.

If nothing could change the plan, write `None identified` rather than inventing
risks.

When reading the code cannot settle an unknown, plan a time-boxed spike first.
Keep its answer, not its code (Beck, *Extreme Programming Explained*).

## Dependencies

What must land first, and what can run in parallel. Name the other plan or MR
when one exists. Write `None` explicitly when the task can start immediately; a
blank section hides whether anyone considered the order.

## Approach

How the change is shaped and why: which module or interface carries it, what
alternative was rejected. Name a file or symbol only when it identifies a
surface the developer would not find alone, or when a dependency crosses it.

This section is not a diff outline. "Add `describeFailure` beside `errorMessage`
and route the non-ok branches through it" belongs here; "change line 31 of
`cleanup-projects.ts`" does not.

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

<!-- fragment:proof_template -->
## Proof

Record evidence that each acceptance criterion holds. Any form counts: a
command and its output, a log line, a screenshot, a recording, a page the
reader can open, a pipeline job. Name what you ran or where you looked, and
include the part of the result that settles the question.

Choose the evidence the behaviour needs. A narrow check does not prove a wide
behaviour, and a wide check is noise when one line settles it.
<!-- /fragment:proof_template -->

## Rules from the literature

- Cover the key examples: the main path, at least one boundary, and one
  failure (Adzic, *Specification by Example*).
- The task is small and testable. If it is not, send it back to the epic plan
  for a split (Wake, "INVEST in Good Stories").

## What a task plan never contains

- A table of files with a column for what changes in each.
- Pasted implementations, full test code, or step-by-step commits.
- Micro-steps such as "write the failing test", "run it", "commit".
- `TBD`, "implement later", "add appropriate error handling", "similar to
  task 2".
- A restatement of the spec or the parent epic.
- Acceptance criteria that name a test, a command, or a pipeline instead of a
  behaviour.

## Example

```markdown
# acorn sync reports the files it skipped

**Outcome:** a sync that skips files says how many and why, so a partial sync
no longer reads like a full one.
**Spec:** [sync-reporting.md](../specs/sync-reporting.md), item 2.

## Problem and evidence

`acorn sync ./site` prints `Synced 40 files` even when it skipped files it
could not read. Issue #212 shows a deploy missing three pages after a log that
said the sync succeeded.

## In scope

- The summary line counts skipped files.
- Each skipped file is named on stderr with its reason.

## Out of scope

- Retrying unreadable files.
- Any change to exit codes.

## Risks and unknowns

A permission error and a vanished file take different error paths. A test that
covers only one proves nothing about the other; the check is a run with both.
Fallback: report both as "unreadable" with the raw error text.

## Dependencies

None.

## Approach

Collect skips in the walker and print them once after the copy loop, so the
summary and the list come from the same count. Rejected: printing each skip as
it happens, which interleaves with progress output.

## Acceptance criteria

- Given a directory with one unreadable file, when the user runs `acorn sync`,
  then the summary reads `Synced N files, skipped 1` and stderr names the file.
- Given a file that disappears during the sync, then it is counted as skipped
  with its reason.
- Given a directory with no unreadable files, the output is unchanged.
- Exit codes keep their current meaning.

## Proof

- `cargo test sync::skipped`: the new cases pass and the existing output tests
  are unchanged.
- A manual run with `chmod 000 page.html` prints the new summary.

## Open decisions

- Whether to cap the stderr list for very large skips: the maintainer, only if
  a real report shows the need.
```

## Self-check

1. Does every acceptance criterion describe behaviour rather than a check?
2. Does each risk name the check that would reveal it?
3. Is there any sentence that only restates the spec?
4. Does any section say what changes in a specific file?
5. Could a developer who has never seen this conversation start work without
   asking a question that the plan should have answered?
