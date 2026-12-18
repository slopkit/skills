---
name: write-tech-spec
description: Writes or revises a spec for a work item — the problem, the intended outcome, user-visible stories, decisions already made, and what is out of scope. Use when a work item needs its spec written or corrected, before any plan exists.
license: EUPL-1.2
disable-model-invocation: true
---

# Write a spec

Read [write-tech-core](../write-tech-core/SKILL.md) first.

A spec records what to build and why. It does not choose files, plan the
implementation, or repeat the codebase. Write it at the size the work deserves:
a tiny change earns a short spec, not a product brief.

## Before writing

- Read the code the change touches, the domain glossary, and any ADR in that
  area. The spec uses the words the codebase already uses.
- Read the brief that started the work. If the brief and the repository
  disagree, say so; do not smooth it over.
- Ask the human only what the repository cannot answer, where the work is
  tracked, one focused question at a time. Keep the spec a draft until they
  agree.

## Template

```markdown
## Problem Statement
## Solution
## User Stories
## Implementation Decisions
## Testing Decisions
## Out of Scope
## Further Notes
```

### Problem Statement

The problem from the user's side: who hits it, what they cannot do, what it
costs. Evidence first — a report, a failing job, a measured number. Not the
architecture that will fix it.

### Solution

The outcome from the user's side, in a short paragraph. Say what becomes
possible. Leave the mechanism to Implementation Decisions.

### User Stories

A numbered list, each in the form "As an <actor>, I want <feature>, so that
<benefit>". Each story meets INVEST: independent, negotiable, valuable,
estimable, small, testable (Wake, "INVEST in Good Stories"; Cohn, *User
Stories Applied*). Scale the count to the size: about two to five for tiny work,
enough to cover a medium feature without padding, full coverage for agreed
large scope. Do not invent stories for metadata, README, accessibility, or
polish unless the brief asked for them.

A story is an outcome, not a task. "As a site owner, I want a sync to refuse
an unsigned config, so a tampered file cannot publish pages" belongs here. "As
a developer, I want a `verifySignature` helper" does not.

### Implementation Decisions

The decisions already made: modules to build or change, their interfaces,
schema and API contracts, interactions, technical clarifications. No file
paths and no code snippets — they go stale before the work starts.

One exception: when a prototype produced a shape that prose cannot carry — a
state machine, a reducer, a schema, a type — inline the decision-rich part and
say it came from a prototype.

### Testing Decisions

What makes a good test here, which modules get one, and the seam each test
uses. Prefer an existing seam over a new one, and the highest seam available;
fewer seams across the codebase is better. State the prior art the tests should
follow.

This is not a list of test cases. It says where the behaviour is observed, not
which assertions to write.

### Out of Scope

Required. Name what a reader would reasonably expect to be included and is
not, so the boundary is visible before anyone builds past it.

### Further Notes

Only what the sections above cannot hold: a rejected alternative and why
(Nygard, "Documenting Architecture Decisions"), a constraint from outside the
repository, a question that must be answered
before a plan is written.

## Rules

- Never name a file, a function, or a line as the place to change. If you must
  name a file for evidence, link it and say what it does today.
- Never break the work into tasks. The epic or task plans decide the split.
- Never write acceptance criteria here. The user stories carry the outcomes;
  acceptance criteria belong to the plans that deliver them.
- Whenever you name a file, link it: relative to the document, so the reader
  can open it.

## Rules from the literature

- Write each statement so it has one reading and can be verified. Replace
  "fast", "easy", "user-friendly", "etc.", and "and/or" with a measured or
  named value (Wiegers & Beatty, *Software Requirements*; ISO/IEC/IEEE 29148).
- When a business rule could be read two ways, illustrate it with one concrete
  key example. The example is not an acceptance criterion (Adzic,
  *Specification by Example*).

## Example

```markdown
## Problem Statement

A site owner who syncs to three targets runs `acorn sync` once per target and
compares three logs by hand. Issue #198 reports a release where one target
failed and nobody noticed for a day.

## Solution

One `acorn sync` run covers every configured target and ends with one summary
that names each target's result.

## User Stories

1. As a site owner, I want one command to sync every target, so I stop
   repeating the run per target.
2. As a site owner, I want one summary with each target's result, so a failed
   target is visible at once.
3. As a site owner, I want a failed target not to stop the others, so one
   outage does not block the whole release.
```

## Self-check

1. Does the Problem Statement cite observed evidence, not a theory?
2. Could a reader who has never seen the ticket understand the outcome?
3. Does any section name a file, a function, or a test case?
4. Is Out of Scope non-empty?
5. Does every user story pass INVEST?
