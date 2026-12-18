# Sources and research notes

These notes record the sources behind the `write-tech-*` skills. They are
background, not rules. Project conventions and current product behavior take
priority.

## Documentation models and style

### Diataxis

- [The Documentation System](https://docs.divio.com/documentation-system/),
  Daniele Procida for Divio. This is the supplied, older presentation of the
  model.
- [Diataxis](https://diataxis.fr/), Daniele Procida. This is the current
  authority and replaces older details where the two versions differ.

Diataxis separates documentation by reader need:

- A tutorial creates a successful learning experience.
- A how-to guide helps a competent reader complete a real task.
- Reference describes the product accurately and consistently.
- Explanation builds understanding and connects ideas.

Do not blend these forms by default. Link between them instead. A README is a
deliberate exception because it acts as a landing page with small slices of
orientation, setup, and governance.

The old Divio material says how-to guides must be ordered steps. Current
Diataxis allows branching and judgment when the real task requires them.

### Developer documentation style

- [Technical Writing for Developers](https://css-tricks.com/technical-writing-for-developers/),
  Eluda, CSS-Tricks, July 11, 2022.
- [Google developer documentation style guide](https://developers.google.com/style),
  Google.
- [Style guide highlights](https://developers.google.com/style/highlights),
  Google, updated April 2, 2025 when researched.
- [Top 10 tips for Microsoft style and voice](https://learn.microsoft.com/en-us/style-guide/top-10-tips-style-voice),
  Microsoft.
- [How to write software documentation](https://www.writethedocs.org/guide/writing/beginners-guide-to-docs/),
  Write the Docs community.

Shared findings:

- Define the reader, their goal, their starting knowledge, and their
  environment before drafting.
- Use active voice, direct verbs, stable terminology, sentence-case headings,
  descriptive links, and meaningful names.
- Put a condition before the action it controls.
- Use numbered lists for sequences and bullets for parallel facts.
- Write for a global audience. Avoid idioms, unexplained acronyms, memes, and
  claims that a task is "easy" or "simple."
- Use real examples. Replace `foo` and `bar` with names from the domain.
- Treat passive voice as a review signal, not a mechanical ban.
- Do not force one reading-grade target on every technical document. Precise
  reference material may require specialized terms.

### Documentation that developers use

- [An Engineer's Best Tips for Writing Documentation Devs Love](https://thenewstack.io/an-engineers-best-tips-for-writing-documentation-devs-love/),
  David Cassel, The New Stack, June 26, 2022. This secondary article reports
  Mason Egger's PyCon 2022 talk.
- [Building Docs Like a Product](https://emschwartz.me/building-docs-like-a-product/),
  Evan Schwartz, January 29, 2026.

Egger recommends stating the reader's goal, using real problems, writing for
scanning, avoiding exclusionary language, and testing instructions in another
environment. "The only thing worse than no documentation is incorrect
documentation" captures the cost of unverified instructions.

Schwartz treats documentation as part of the product. Live examples, real
components, editable settings, typed links, and user feedback can reduce drift.
Use progressive enhancement: the essential text, commands, and examples must
remain readable, copyable, searchable, and portable without the interactive
layer.

## Docs as code video

- [Building Docs like Code: Continuous Integration for Documentation](https://www.youtube.com/watch?v=4SwdVMKhbn4),
  Mason Egger, PyCon US 2020. Published April 22, 2020. Runtime 34:39.
- [Public slide deck](https://mason.dev/speaking/docs/building-docs.pdf).
- [Speaker archive](https://mason.dev/speaking/building-docs-like-code-continuous-integration-for-documentation/).
- [PyCon session](https://us.pycon.org/2020/schedule/presentation/98/).

The public PDF and YouTube automatic captions were retrieved on September 12,
2026. Obvious caption errors such as "docks," "McDuck," and "human tation"
were checked against the slides and normalized to "docs," "MkDocs," and
"documentation." No official human-edited transcript was found. Egger says he
changed the slides between deliveries, so the public PDF may not be identical
to the PyCon recording.

Timestamped outline:

- 00:00 to 04:46: audience and why documentation becomes an afterthought.
- 04:46 to 09:12: keep docs near code; version, review, test, and publish them.
- 09:12 to 12:35: team examples and a workflow where code and docs change
  together.
- 12:35 to 16:19: CI/CD for docs and the split between guides and functional
  reference.
- 16:19 to 21:59: tool cost, MkDocs, editable diagram sources, Sphinx, doctest,
  and ronn.
- 21:59 to 30:56: a Cookiecutter, MkDocs, Travis CI, and GitHub Pages demo.
- 30:56 to 34:39: conclusions and closing.

Durable guidance:

- Write documentation with the feature or fix.
- Store editable source in version control.
- Require a documentation update or an explicit reason that none is needed.
- Review documentation with the same care as code.
- Treat incorrect documentation as a product bug.
- Build a complete preview for each change.
- Test links, code examples, expected output, and rendered artifacts.
- Manually test procedures that automation cannot cover.
- Publish approved docs without a separate handoff.
- Version documentation with the software.
- Keep generated diagrams and similar assets as editable source.
- Choose the simplest tool that meets the output requirements.

The Travis CI configuration, broad personal access token, and missing demo
repository are 2020 artifacts. They are not current implementation templates.
Use provider-neutral CI advice and narrowly scoped credentials.

Notable transcript points:

- [03:55](https://youtu.be/4SwdVMKhbn4?t=235): developers often dislike the
  documentation workflow, not writing itself.
- [07:35](https://youtu.be/4SwdVMKhbn4?t=455): documentation mistakes should
  be treated as bugs.
- [07:59](https://youtu.be/4SwdVMKhbn4?t=479): a code change should include
  docs or explain why docs do not change.
- [13:22](https://youtu.be/4SwdVMKhbn4?t=802): documentation versions should
  match code versions.
- [21:26](https://youtu.be/4SwdVMKhbn4?t=1286): executable documentation can
  catch bugs missed by unit tests.
- [31:24](https://youtu.be/4SwdVMKhbn4?t=1884): do not make documentation a
  punishment.

## Articles and examples

- [Blog about what you've struggled with](https://jvns.ca/blog/2021/05/24/blog-about-what-you-ve-struggled-with/),
  Julia Evans, May 24, 2021.
- [Some blogging myths](https://jvns.ca/blog/2023/06/05/some-blogging-myths/),
  Julia Evans, June 5, 2023.
- [Patterns in confusing explanations](https://jvns.ca/blog/confusing-explanations/),
  Julia Evans, August 19, 2021.
- [Teaching by filling in knowledge gaps](https://jvns.ca/blog/2021/09/20/teaching-by-filling-in-knowledge-gaps/),
  Julia Evans, September 20, 2021.
- [Write good examples by starting with real code](https://jvns.ca/blog/2021/07/08/writing-great-examples/),
  Julia Evans, July 8, 2021.

Write for one recognizable person or a past version of yourself. Address one
knowledge gap. A struggle, bug, or surprising result often gives the article a
specific reason to exist. Start examples from real code, then remove unrelated
details. State uncertainty honestly. A focused short article is better than an
unfinished attempt to explain everything.

## READMEs

- [About the repository README file](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes),
  GitHub Docs.
- [Readme Driven Development](https://tom.preston-werner.com/2010/08/23/readme-driven-development),
  Tom Preston-Werner, August 23, 2010.

A README tells a new visitor what the project does, why it is useful, how to
start, where to get help, and who maintains it. Keep it as a concise landing
page and link to longer documentation. Prefer relative links so they work in a
clone. Writing the README early can expose an unclear product or interface.

## Pull requests and review comments

- [Helping others review your changes](https://docs.github.com/en/pull-requests/concepts/helping-others-review-your-changes),
  GitHub Docs.
- [Merge request workflow](https://docs.gitlab.com/development/contributing/merge_request_workflow/),
  GitLab Docs.
- [Code review guidelines](https://docs.gitlab.com/development/code_review/),
  GitLab Docs.
- [How to write code review comments](https://google.github.io/eng-practices/review/reviewer/comments.html),
  Google Engineering Practices.

Keep pull requests focused. Give reviewers the problem, chosen approach, user
effect, validation evidence, risks, and a useful review order. Update the
description when the change moves.

Comment on code and behavior, not the author. State whether a finding blocks
merge. Explain why it matters and give a practical next step. Separate
unrelated findings. Distinguish facts, questions, and preferences. Summarize a
review after batching line comments. Do not invent findings to appear thorough.

## Commit messages

### Supplied sources

- [How to Write a Git Commit Message](https://cbea.ms/git-commit/), Chris
  Beams, August 31, 2014.
- [On commit messages](http://who-t.blogspot.com/2009/12/on-commit-messages.html),
  Peter Hutterer, December 28, 2009.
- [Stop Using Conventional Commits](https://sumnerevans.com/posts/software-engineering/stop-using-conventional-commits/),
  Sumner Evans, June 2, 2026.

### Primary specifications and project guidance

- [Git SubmittingPatches](https://git-scm.com/docs/SubmittingPatches).
- [git-commit](https://git-scm.com/docs/git-commit).
- [Linux kernel submitting patches](https://www.kernel.org/doc/html/latest/process/submitting-patches.html).
- [Conventional Commits 1.0.0](https://www.conventionalcommits.org/en/v1.0.0/).

Durable agreement:

- One commit should contain one logical change.
- Separate the subject and body with a blank line.
- Follow local contribution rules and recent history.
- Name the affected area and the observable change.
- Use the body for the problem, rationale, high-level approach, and effects.
- Keep the message useful without requiring the reader to open a link.
- Do not paraphrase every changed line or claim tests that were not run.
- Include only verified issue references and trailers.

Conventions differ:

- Beams and Git treat 50 characters as a useful subject target. Linux and
  GitLab allow about 72 characters. Use the repository limit; otherwise aim
  for 50 and cap at 72 without deleting essential meaning.
- Beams capitalizes an unscoped subject. Git uses lowercase after `area:`.
- Imperative mood fits the subject. The body can describe prior behavior and
  resulting effects in normal prose.
- Conventional Commits offers machine-readable types and breaking-change
  markers. Scope-first conventions put the area before the outcome. Do not
  impose either on a repository with its own rules.

The fallback for a repository with no convention is a scope-first subject:

```text
parser: reject unterminated escape sequences
```

Use Conventional Commits only when repository policy requires it. Configured
release tooling can be evidence of that policy. Commit history and release
notes serve different readers; do not assume a commit log can produce a useful
changelog without editorial work.

## Books and other literature

Sources behind the "Rules from the literature" sections and the inline
citations in the `write-tech-*` skills.

### Prose and style

- *Style: Lessons in Clarity and Grace*, Joseph M. Williams and Joseph Bizup,
  12th edition, Pearson, 2016.
  Characters as subjects, actions as verbs, old information before new, and
  the point at the end of the introduction. Used in: core, blog post.
- *The Pyramid Principle*, Barbara Minto, 3rd edition, Pearson, 2009.
  Situation, complication, question, answer as the shape of an opening. Used
  in: blog post.
- *On Writing Well*, William Zinsser, 30th anniversary edition, Harper
  Perennial, 2006.
  Clutter: every word must do work. Used in: blog post.
- *ISO 24495-1:2023, Plain language — Part 1: Governing principles and
  guidelines*, International Organization for Standardization, 2023.
  A reader can find, understand, and use the information. Used in: core.
- [Write for a global audience](https://developers.google.com/style/translation),
  Google developer documentation style guide.
  Short sentences, no idioms, keep words that aid parsing. Used in: core.
- [Voice and tone](https://developers.google.com/style/tone), Google developer
  documentation style guide.
  Second person, present tense, active voice. Used in: core.

### Documentation types

- [Tutorials](https://diataxis.fr/tutorials/), [How-to guides](https://diataxis.fr/how-to-guides/),
  and [Reference](https://diataxis.fr/reference/), Diátaxis, Daniele Procida.
  Reliability of a tutorial, goal-named how-tos, reference that mirrors the
  machinery. Used in: getting started, how-to, reference, docs PR description.
- *The Nurnberg Funnel: Designing Minimalist Instruction for Practical Computer
  Skill*, John M. Carroll, MIT Press, 1990.
  Real tasks first, little reading. Used in: getting started.
- "Principles and heuristics for designing minimalist instruction", Hans van
  der Meij and John M. Carroll, *Technical Communication* 42(2), 1995.
  Support error recognition and recovery. Used in: getting started.
- [Procedures](https://developers.google.com/style/procedures), Google developer
  documentation style guide.
  An introductory sentence, and the location before the action in each step.
  Used in: how-to.
- [Procedures and instructions](https://learn.microsoft.com/en-us/style-guide/procedures-instructions/),
  Microsoft Writing Style Guide.
  Keep procedures to about seven steps. Used in: how-to.
- [man-pages(7)](https://man7.org/linux/man-pages/man7/man-pages.7.html),
  Linux man-pages project.
  Conventional section order for command reference. Used in: reference.
- [Utility Conventions](https://pubs.opengroup.org/onlinepubs/9799919799/basedefs/V1_chap12.html),
  POSIX.1-2024 Base Definitions, chapter 12.
  Synopsis notation for optional and repeated arguments. Used in: reference.
- [Document command-line syntax](https://developers.google.com/style/code-syntax)
  and [API reference code comments](https://developers.google.com/style/api-reference-comments),
  Google developer documentation style guide.
  Synopsis placeholders, and type, requirement, and default per parameter.
  Used in: reference.
- [About the repository README file](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes),
  GitHub Docs.
  What a README answers, and truncation over 500 KiB. Used in: README.
- [Standard Readme](https://github.com/RichardLitt/standard-readme), Richard
  Littauer.
  Section order and required sections. Used in: README.
- *Docs Like Code*, Anne Gentle, 3rd edition, Just Write Click, 2022.
  Docs reviewed and tested with the code they describe. Used in: docs PR
  description.

### Landing pages

- *Obviously Awesome*, April Dunford, Ambient Press, 2019.
  Positioning from competitive alternatives to market category. Used in:
  landing.
- *Competing Against Luck*, Clayton M. Christensen, Taddy Hall, Karen Dillon,
  and David S. Duncan, Harper Business, 2016.
  The job a customer hires a product to do. Used in: landing.
- *Don't Make Me Think, Revisited*, Steve Krug, 3rd edition, New Riders, 2014.
  A self-evident page, without happy talk. Used in: landing.
- *Ogilvy on Advertising*, David Ogilvy, Crown, 1983.
  The headline carries the offer. Used in: landing.

### Commits and review

- [Writing good CL descriptions](https://google.github.io/eng-practices/review/developer/cl-descriptions.html),
  [Small CLs](https://google.github.io/eng-practices/review/developer/small-cls.html),
  and [How to handle reviewer comments](https://google.github.io/eng-practices/review/developer/handling-comments.html),
  Google Engineering Practices.
  First line, context, one change per CL, clarify code rather than reply.
  Used in: PR description, PR comment.
- [Helping others review your changes](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/getting-started/helping-others-review-your-changes),
  GitHub Docs.
  Guide the reviewer through a large diff. Used in: PR description.
- [Describe your changes](https://www.kernel.org/doc/html/latest/process/submitting-patches.html#describe-your-changes)
  and [Separate your changes](https://www.kernel.org/doc/html/latest/process/submitting-patches.html#separate-your-changes),
  Linux kernel documentation.
  A self-contained message, one logical change per patch. Used in: commit
  message.

### Specs and plans

- [INVEST in Good Stories, and SMART Tasks](https://xp123.com/articles/invest-in-good-stories-and-smart-tasks/),
  Bill Wake, 2003; *User Stories Applied*, Mike Cohn, Addison-Wesley, 2004.
  Story quality criteria. Used in: spec, task plan.
- *Software Requirements*, Karl Wiegers and Joy Beatty, 3rd edition, Microsoft
  Press, 2013; *ISO/IEC/IEEE 29148:2018*, Requirements engineering.
  Unambiguous, verifiable requirement statements. Used in: spec.
- *Specification by Example*, Gojko Adzic, Manning, 2011.
  Key examples, including boundaries and failures. Used in: spec, task plan.
- [Documenting Architecture Decisions](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions),
  Michael Nygard, 2011.
  Record each decision with the alternatives and reasons. Used in: spec.
- [The Humanizing Work Guide to Splitting User Stories](https://www.humanizingwork.com/the-humanizing-work-guide-to-splitting-user-stories/),
  Richard Lawrence and Peter Green.
  Splitting patterns. Used in: epic plan.
- *Crystal Clear*, Alistair Cockburn, Addison-Wesley, 2004; *Growing
  Object-Oriented Software, Guided by Tests*, Steve Freeman and Nat Pryce,
  Addison-Wesley, 2009.
  The walking skeleton. Used in: epic plan.
- *User Story Mapping*, Jeff Patton, O'Reilly, 2014.
  Order along the user's journey. Used in: epic plan.
- *Continuous Delivery*, Jez Humble and David Farley, Addison-Wesley, 2010.
  An always-releasable mainline. Used in: epic plan.
- [Introducing BDD](https://dannorth.net/introducing-bdd/), Dan North, 2006.
  Given / When / Then. Used in: the acceptance criteria fragment.
- *Extreme Programming Explained*, Kent Beck, 2nd edition, Addison-Wesley,
  2004.
  Time-boxed spikes. Used in: task plan.
