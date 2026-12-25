---
name: ask
description: Use when a session has the `ask` tool and you need to know how a SlopKit product or CLI works - a flag, a config key, a workflow, what an error means - before you open its docs or run `--help`; also when `ask` answers that the docs do not say something, or that it is not available.
license: EUPL-1.2
---

# ask

`ask` puts your question to an oracle: another agent that has already read all
of a product's docs and `--help`. It costs less than reading them yourself, and
the reading stays out of your context.

The tool takes a `corpus` (what to ask about; its description lists the ones
there are) and a `question`. Your harness may add a prefix to its name, such as
`mcp__ask__ask`.

## Ask or search

| You need | Do |
| --- | --- |
| How something works, which command or setting to use, how parts fit together | `ask` |
| An exact string, a line to edit, every place a name occurs | Search the files |
| Source code, or a branch that is not released | Read the code: the oracle has the docs of the last release and nothing else |
| What the program does right now | Run it |

## Write the question

- One question at a time, in full sentences. Two questions get two calls.
- Say what you want to do, and give the exact command or error. The oracle sees
  neither your files nor your terminal.
- You can follow up: it remembers what you asked.
- Never put a secret in a question. Other agents share the same oracle.

## Use the answer

- The answer names the docs it comes from. Open the one it names when you are
  about to do something that is hard to undo.
- **Check every "the docs do not say".** The oracle sometimes misses a passage.
  Before you act on something not existing, search the docs for it or run
  `--help`.
- When the answer and the running program disagree, trust the program and report
  the docs as wrong.

## When it does not answer

If the tool is missing, or says that nothing is published for a corpus or that
it cannot reach the runtime, read the docs yourself and go on with the task. Do
not look for a token.
