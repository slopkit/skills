---
name: write-tech-getting-started
description: Writes or revises a getting-started tutorial that takes a new user through one verified path to an early, visible success.
license: EUPL-1.2
disable-model-invocation: true
---

# Write a getting-started guide

Read [write-tech-core](../write-tech-core/SKILL.md) first. Keep that ledger
private.

A getting-started guide is a lesson. Its product is the learner's first
successful experience, not complete product coverage.

## Define success

Record privately:

- the learner and the knowledge they bring;
- the exact starting state;
- one observable end state;
- the shortest verified path between them;
- the environment where the path was tested.

If several platforms or methods exist, choose one supported default. Put
alternatives in another page or after the first success.

When several tools consume what the path produces, the default path is the
command that produces it. Do not name a tool from the test machine as a
prerequisite.

## Output contract

These are author slots, not headings. Headings name the learner's action.

1. **Outcome.** One or two sentences that say what the learner will be able
   to do after this path. Confirm proves it.
2. **Prerequisites.** Only what the commands on the path need to run. Include
   a working directory only if a command requires it. A remote URL is not a
   working-directory requirement.
3. **Install.** The default command, then a code-block sample of its result.
4. **First use.** Numbered steps for the first success after install, each with
   a code-block sample. Skip this slot when install is the first success. If
   first use is in scope and unverified, ask one question instead of inventing
   steps.
5. **Confirm.** One code-block sample of the observable end state: output, a
   file on disk, or a page that responds.
6. **Next steps.** One sentence that links the next page the learner needs.
   Link only a page that exists.

The sample is the lines the learner must match.

| Excuse | Reality |
|--------|---------|
| A second tool on the test machine shows the result | Confirm is the end state the path itself produces. |
| A tool on the test machine is a prerequisite | Prerequisites are what the path's commands need. |
| Outcome is the path written out | Outcome says what they will be able to do. |
| Put the slot name in the heading | Headings name the learner's action. |
| Install fetched from a URL, so start in a project | A remote source is not a working-directory requirement. |
| Next steps can list every page | One link to the next page the learner needs. |

Stop if a heading is `Do`, if a section only repeats Install, if
Prerequisites invent a project directory, or if Next steps links a page that
does not exist.

Give the learner a meaningful result early. Explain only enough to make the
next action intelligible. Point out what changed after each important step.

This contract overrides a request for comprehensive product coverage. Before
returning the draft, delete `Architecture`, `Configuration`, and `Deployment`
headings and their contents. Delete `Troubleshooting` unless every entry has a
supplied or observed symptom, verified cause, and tested recovery. Do not turn
missing evidence into content.

## Rules from the literature

- The path works every time, for every learner who starts from the stated
  state, and shows a visible result at each step (Diátaxis, "Tutorials").
- The learner does something real in the first steps; explanation waits
  (Carroll, *The Nurnberg Funnel*).
- After each important step, show what the learner should see, so they can
  recognise an error and recover (van der Meij & Carroll, "Principles and
  heuristics for designing minimalist instruction").

## Scope gate

Architecture, full configuration, deployment, alternatives, and exhaustive
troubleshooting are separate reader needs. Omit them from the first-success
path. If the prompt asks for one of these without supplying verified material,
do not create its heading. At most, use one final sentence naming the deeper
docs the reader needs. A caveat-filled section is still out of scope.

Add troubleshooting only for a verified failure the learner may encounter on
this exact path. Include the observed symptom, cause, and tested recovery.

## Verification gate

Run the sequence from the stated starting state when safe. Test commands in
order, not separately. Match expected output exactly enough for recognition.
Check that names, paths, versions, and working directories remain consistent.
If the sequence was not run, state that outside the guide when commentary is
allowed. Never make an untested guide sound tested.

## Example

```markdown
# Get started with Acorn

This guide installs Acorn and starts a project you can run.

## Install

Run:

`curl -fsSL https://acorn.example/install.sh | sh`

Check the install:

`acorn --version`

    acorn 1.2.0

## Create and run a project

1. Run `acorn init demo`.

       demo/acorn.toml

2. Run `cd demo`.
3. Run `acorn run`.

       Listening on http://localhost:4040
```

This is complete at the first verified result. It does not infer what listens
at the URL, how to stop it, what `acorn.toml` means, or how to deploy it.

If first use is in scope and unverified, ask one question. Otherwise return
the guide only.
