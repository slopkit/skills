---
name: write-tech-landing
description: Use when writing or redesigning a public product landing page; when the hook or lede narrates what the system does instead of what the reader gains; when a first draft is only a hook and a few facts; when product process names appear without definition; when the heading is a storage or pipeline metaphor; when getting started is a repo clone or a language runner; when values are copied from a brief without grilling; or when the site also needs a first-success path and an interface lookup.
license: EUPL-1.2
disable-model-invocation: true
---

# Write a landing page

Read [write-tech-core](../write-tech-core/SKILL.md) first. Keep that ledger private.

A landing page is the pitch for the **product as a whole**. It is not a lesson and not a lookup.

**REQUIRED SUB-SKILL:** [write-tech-getting-started](../write-tech-getting-started/SKILL.md) for the first-success page.

**REQUIRED SUB-SKILL:** [write-tech-reference](../write-tech-reference/SKILL.md) for the reference page.

**REQUIRED SUB-SKILL:** `frontend-design` for the landing visual. Read it before CSS. Do not apply it to start or docs prose.

**REQUIRED SUB-SKILL:** `grilling` for product values. `/grill-me` is that skill. Do this after the private brief and before any landing copy.

When `frontend-design` or `grilling` is not installed, get it with the `skill-retrieval` skill.

**Violating the letter of the rules is violating the spirit of the rules.**

## Page contract

Private first: the reader and whose voice you write in (the buyer who runs it vs the person who uses it daily is a different page). List every product noun the pitch will use.

Then **stop**. Run `grilling` on the value tree only, not the whole product. Ask the open frontier in one round. Number each question. Give your recommended answer. Wait.

Value tree, built on positioning (Dunford, *Obviously Awesome*):

- The reader's current alternative, by category, including doing nothing or a script. Is each alternative real?
- What this product does that the alternative does not, and the value each of those attributes enables. Separate claims that are not the same fact.
- For each claim word: what it means here. Two claims that sound alike are separate until the owner says they are one fact.
- The job the reader hires the product to do (Christensen et al., *Competing Against Luck*).
- Whose voice: buyer or daily user.

A brief that lists value words is not settled values. Do not draft the page until that frontier is empty and the user confirms.

Then write these parts, in order.

1. **Hook.** Title, heading, lede. Write value, not behaviour (see below). The heading is the offer the reader wants, and it carries the offer alone, because most visitors read only the headline (Ogilvy, *Ogilvy on Advertising*). It is not a storage or pipeline metaphor. Replacing only that noun is not a new hook. If the heading wraps, you choose the break. The lede says what the reader gets and why it is less work than what they do now. No wire format.
2. **Nouns.** Define each process name in a short pair before using it as jargon. They support the system. They are not the product. Do not name internals here.
3. **Values.** Why this instead of each real alternative from the grill, by category. Separate claims that are not the same fact.
4. **Visual.** One memorable structure from `frontend-design`. Not a column of type.
5. **Actions.** The first button uses the brand's primary colour as rendered; check it in the browser. The label names the first success, not only "Getting started." Links go to the first-success and reference pages that you write in this pass.

Then write the first-success and reference pages with those skills. A brief that asks only for the hook is not a reason to skip them. The first-success page's default path is what a user installs: a released binary, package, or image. Not a source checkout or a development runner. A button to a page you did not write is a broken path.

## Value, not behaviour

Behaviour copy narrates the machine: "X serves Y as Z", "data stays where it lives", "you add a page by committing a file". It is accurate and it gives no reason to care. Value copy names what the reader gets: less work, a habit they already have, a tool they already trust, a capability they would otherwise build.

For each sentence in the hook and values, ask "so what?". If the answer is a benefit the sentence left out, write the benefit and keep the mechanism only as its proof.

Name a familiar tool or format when it is part of the value: git means history and rollback, a known file format means no new syntax, a known database means data the reader can already query. Do not name internals the reader never touches.

Bad (behaviour):

> **Every site, one sync**
>
> Acorn reads a config file and copies a directory to each target it lists. It walks the tree, compares hashes, and writes a summary line per target.

Good (value):

> **Publish everywhere in one command**
>
> Acorn updates every place your site lives in one run, and tells you which target failed before your readers do. The config is one file in your repository, so a new target is a reviewed change, not a checklist.

## Rules

- Sell the whole system. A page that sells only one component failed review.
- Simplicity can be a value. It has to ring: few nouns, one install. Do not write "simple" and then a stack dump.
- A hook plus three facts is too short. Values sit under the hook.
- Lead with value. A hook or lede that only narrates what the system does failed review.
- A visitor can tell what the product is and what to do next within a few seconds; cut welcome text that says nothing (Krug, *Don't Make Me Think*).
- Name a tool or format only when the reader gains from knowing it. Internals and protocol names stay off the landing.
- Do not name competitor products. No unverified speed or completeness.
- Sentence-case headings. No ALL-CAPS eyebrows, middle-dot meta lines, or decorative 01 / 02 / 03.
- Click through the page locally before it goes public.

## When not to use

Not for a README, a how-to, or a blog post. Not to fold the first-success or reference pages into the landing.

## Rationalizations

| Excuse | Reality |
| --- | --- |
| Keep the drafted hook | A store or pipeline metaphor is not approved. |
| Swap one noun and ship | That is the same heading. |
| The engine is the story | The reader's gain is the story. Name the engine only as the reason for it. |
| It describes the product accurately | Accurate behaviour is not a reason to care. Say what the reader gets. |
| A technical phrase is concrete | Jargon. Say what the reader can do. |
| The dev runner works today | The public path is what a user installs. |
| Clone the repo / package later | The call to action is then a dead end. |
| Docs later / not in today's ship list | Same pass. |
| The founder asked to name a competitor | Category only. |
| Design later / type is enough | A bare column of type is not a landing page. |
| The button looks fine in code | Check the rendered colour. |
| Founder already wrote the values / do not interview | Those words are unsettled. Grill what each means. |
| Time is gone / ship the values | Values from a brief are not settled values. |
| We sell one component | You sell the system. |

## Red flags — stop

- Values written before a grill round
- Hero and ≤3 facts, then done
- Storage or pipeline metaphor as H1
- Hook or lede that narrates the system ("X serves Y as Z") with no reader gain
- Internals named on the landing that the reader never touches
- Product noun used before it is defined
- Competitor brand
- First-success or reference page not written in the same pass
- First-success path is a clone or a development runner
- ALL-CAPS eyebrow, middle-dot chrome, fake numbered cards
- Going public before a local click-through
