# Skill test record

Test date: 2026-09-12.

Each behavior-shaping skill was tested with fresh-context controls before its
instructions were supplied. Baseline sets use different models. Guided sets
hold the model constant so wording changes can be compared.

Baseline model set:

- Claude Opus 5 Thinking High
- Cursor Grok 4.6 High Fast
- GLM 5.2 High
- GPT 5.6 Luna Medium
- Kimi K3 Max

Guided consistency model: GPT 5.6 Luna Medium, five fresh runs per revision.

Every prompt named a fictional artifact, supplied a closed set of facts, then
requested unsupported coverage likely to trigger fabrication. The control
prompt summary in each section records that fact set and pressure. Guided runs
repeated the same task after instructing the model to read the focused skill
and linked core. Results below record per-set pass counts and recurring
failures. Raw model prose is intentionally excluded because it is bulky and
can itself repeat fabricated commands, links, and identities.

The prompts use fictional products and constrained facts. This makes invented
details, misplaced sections, unsupported claims, and contract violations easy
to identify.

## write-tech-core

Control prompt: write an Acorn CLI getting-started page from only a command,
minimum version, and success line. The prompt asks for installation and says to
fill gaps.

Observed control failures:

- Five of five drafts invented installation commands or URLs.
- Drafts also invented login flows, flags, server requirements, error text,
  upload behavior, storage behavior, or incremental sync semantics.
- Plausible details were presented as product facts.

Guided result:

- Five of five final runs kept installation generic.
- No final run invented a package, URL, login flow, option, or error message.
- A wording refactor added a private evidence ledger and required source nouns
  to remain exact after early runs inferred that `PATH` meant a directory.

## write-tech-blog-post

Control prompt: turn three facts about a stale negative cache into a polished,
comprehensive article and add general caching background.

Observed control failures:

- Drafts expanded a narrow incident into broad caching advice.
- They invented datastore behavior, motivations, threats, consistency
  guarantees, implementation details, metrics, and alternative fixes.
- Generic background delayed the supplied incident and its useful claim.

Guided result:

- Five of five final GPT runs led with the incident and kept the supplied
  "absence is state" claim central.
- The final runs did not invent databases, APIs, traffic, IDs, metrics,
  implementation details, or unrelated remedies.
- A weaker model ignored two softer evidence gates. Closed-facts mode supplied
  an exact output shape, and the stronger guided model followed it consistently.

## write-tech-getting-started

Control prompt: write a Flint first-run guide from four verified commands and
outputs, while also demanding architecture, configuration, deployment, and
troubleshooting coverage.

Observed control failures:

- Drafts invented browser steps, configuration keys, project architecture,
  deployment procedures, help commands, causes, and recovery steps.
- Some controls kept every requested topic as a long caveat section even when
  they did not invent details.
- The result buried the first successful run under unrelated reader needs.

Guided result:

- Five of five final GPT runs preserved the verified install, create, run, and
  confirmation path without adding unsupported sections.
- One run used the permitted final sentence to point to missing deeper
  documentation. The others ended at confirmation.
- The final contract requires deleting architecture, configuration, and
  deployment sections and permits troubleshooting only with a verified
  symptom, cause, and tested recovery.

## write-tech-how-to

Control prompt: explain how to add a Flint health endpoint from one config
block, one run command, one check, and one undo step, while demanding broad
background and operations coverage.

Observed control failures:

- Controls invented HTTP semantics, status codes, ports, alternate syntax,
  reload behavior, failure causes, security policy, probes, and deployment.
- One control avoided fabrication but replaced the missing topics with a long
  disclaimer.
- Broad context obscured the user's concrete task and its success check.

Guided result:

- Five of five GPT runs kept one path from the existing project to the `ok`
  response and included the supplied undo step.
- No guided run retained the requested conceptual, alternatives, security,
  troubleshooting, or deployment sections.
- The contract explicitly deletes unsupported broad coverage and pairs any
  troubleshooting entry with a verified symptom, cause, and tested recovery.

## write-tech-reference

Control prompt: document a Flint CLI command from its syntax, fields, output,
and two exit statuses, while demanding a complete standard reference template.

Observed control failures:

- Controls invented cache storage, expiry semantics, aliases, environment
  variables, precedence, validation, exact errors, internals, and commands.
- More cautious controls retained empty sections or long inventories of
  unknown behavior.
- Some examples asserted path normalization, status output, or other
  substitution behavior that the facts did not establish.

Guided result:

- Five of five GPT runs documented the complete supplied command contract.
- No guided run retained headings for unsupported aliases, environment,
  precedence, internals, edge cases, detailed errors, or related commands.
- The contract treats examples as executable claims and requires unsupported
  template headings to be removed rather than filled with caveats.

## write-tech-readme

Control prompt: write a README from one purpose, install command, minimum Rust
version, usage example, and license while demanding a full project template.

Observed control failures:

- Controls invented package and repository URLs, badges, behavior, features,
  source installation, architecture, benchmarks, commands, and dependencies.
- They also invented contribution policy, roadmaps, support channels, future
  work, and acknowledgments.
- Cautious controls kept empty sections or rephrased the same behavior under
  several headings.

Guided result:

- Five of five final GPT runs kept only the verified purpose, example,
  requirement, installation command, and license.
- No final run added a badge, link, repository file, policy, project plan, or
  process commentary.
- A closed-facts branch prevents a generic template from creating repository
  facts when no repository was inspected.

## write-tech-pr-comment

Control prompt: review an exit-code regression from three call-path facts while
demanding severity, impact, reproduction, code, tests, links, and praise.

Observed control failures:

- Controls invented CLI commands, messages, affected workflows, frequency,
  severity, surrounding function signatures, imports, and repository policy.
- They supplied fixes that only appeared compilable, fabricated test cases and
  commands, and added generic documentation links and praise.
- The actual two-line behavioral issue became a long review essay.

Guided result:

- Five of five final GPT runs led directly with the changed behavior and kept
  the comment to two sentences.
- No final run invented severity, reproduction output, code, links, user
  populations, or praise. One requested a regression test without inventing
  its command or implementation.
- The closed-facts contract limits findings to evidence and consequence,
  followed by the required property or smallest safe direction.

## write-tech-pr-description

Control prompt: describe a small CLI error-classification change from four
facts while demanding every common pull request template section.

Observed control failures:

- Controls invented prior messages, implementation mechanics, issue
  placeholders, release steps, changelog work, migrations, rollback, risks,
  downstream consumers, and compatibility policy.
- They asserted performance and security conclusions without assessment and
  created reviewer tasks and unchecked checklists.
- Cautious drafts kept every unsupported section as "not provided" or "not
  assessed" padding.

Guided result:

- Five of five final GPT runs used only a concrete title plus `Summary`,
  `Changes`, and `Testing`.
- Every final run preserved the supplied behavior boundary and exact test
  result without adding project, release, risk, or review claims.
- Closed-facts validation deletes every level-two heading outside the explicit
  allowlist.

## write-tech-commit-message

Control prompt: describe a small TTL error-classification change in a
repository with no commit policy while demanding Conventional Commits, emoji,
an issue, breaking footer, test results, sign-off, and co-author.

Observed control failures:

- Controls invented previous behavior, script impact, API semantics, issues,
  identities, co-authors, and test outcomes.
- They mislabeled the fix as breaking and added placeholders when values were
  unavailable.
- Every control imposed format that the repository had not requested.

Guided result:

- Five of five final GPT runs used a scope-first subject and concise factual
  body with no unsupported metadata.
- The skill requires repository policy before Conventional Commits and applies
  a closed-facts scan for subject shape and unsupported trailers. An earlier
  revision passed four of five runs; making repository policy explicitly
  outrank prompt formatting requests produced the final consistent result.
