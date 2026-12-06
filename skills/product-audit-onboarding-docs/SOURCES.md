# Sources for product-audit-onboarding-docs

The research behind each Check in [SKILL.md](SKILL.md). These notes are
background, not rules. The audited product's own conventions and Goals come
first. All sources were accessed on 2026-12-06 unless noted otherwise.

## Documentation structure

- [Diátaxis](https://diataxis.fr/), Daniele Procida.
  There are four forms of documentation (tutorial, how-to guide, reference,
  explanation), each serving a distinct user need. Organize docs around those
  needs.
  Checks: onboarding-docs-08.
- [Tutorials](https://diataxis.fr/tutorials/), Diátaxis.
  A tutorial shows visible results early, gives the exact expected output,
  and has to work for every user every time, because the author cannot step
  in to rescue the learner.
  Checks: onboarding-docs-05, onboarding-docs-06, onboarding-docs-07.
- [How-to guides](https://diataxis.fr/how-to-guides/), Diátaxis.
  How-to guides serve one practical goal for a competent user and adapt to
  real-world variation. They are not tutorials.
  Checks: onboarding-docs-08.
- [Reference](https://diataxis.fr/reference/), Diátaxis.
  Reference describes the product accurately and completely, mirrors its
  structure, and should be generated from code where possible to stay
  accurate.
  Checks: onboarding-docs-08, onboarding-docs-09.
- [Explanation](https://diataxis.fr/explanation/), Diátaxis.
  Explanation gives context and reasons, and leaves instructions and
  reference to other pages.
  Checks: onboarding-docs-08.

## READMEs and project docs

- [About the repository README file](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes),
  GitHub Docs.
  A README says what the project does, why it is useful, how to get started,
  where to get help, and who maintains it. GitHub renders it from `.github/`,
  the root, or `docs/`, in that order.
  Checks: onboarding-docs-01, onboarding-docs-02, onboarding-docs-17,
  onboarding-docs-18.
- [Make a README](https://www.makeareadme.com/).
  Recommended sections: description, installation with a requirements
  subsection, usage examples with expected output, support, contributing,
  and license.
  Checks: onboarding-docs-01, onboarding-docs-02, onboarding-docs-03,
  onboarding-docs-17.
- [A beginner's guide to writing documentation](https://www.writethedocs.org/guide/writing/beginners-guide-to-docs/),
  Write the Docs.
  Docs need the purpose, a common-case code example, short install steps
  that link to fuller ones, support, contributing, and license. Do not rely
  on an FAQ as your documentation.
  Checks: onboarding-docs-01, onboarding-docs-02, onboarding-docs-04,
  onboarding-docs-11, onboarding-docs-17.
- [Licensing a repository](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository),
  GitHub Docs.
  Without a license, default copyright applies and others cannot reuse the
  code. Projects put the license in a root `LICENSE` file or name it in the
  README.
  Checks: onboarding-docs-02.
- [Procedures](https://developers.google.com/style/procedures), Google
  developer documentation style guide.
  List the required hardware, software, and information before the steps.
  Write one action per step and state where the action happens.
  Checks: onboarding-docs-03, onboarding-docs-05.

## Time to first success

- [Why Time To First Call Is A Vital API Metric](https://nordicapis.com/why-time-to-first-call-is-a-vital-api-metric/),
  Art Anthony, Nordic APIs, November 9, 2021.
  Time to first call runs from a developer's first look at the docs or key
  sign-up to their first successful call. It shrinks with better docs, real
  use cases, sandboxes, and no manual key approval.
  Checks: onboarding-docs-06, onboarding-docs-10.
- [The importance of "Time to First Hello, World!"](https://blog.axway.com/api-management/api-program-time-first-hello-world/),
  Axway, June 28, 2018.
  The team targeted under 30 minutes from sign-up to first response. Manual
  provisioning, approval steps, and email-domain restrictions were the main
  delays.
  Checks: onboarding-docs-06, onboarding-docs-19.

## Docs as code, accuracy, and links

- [Docs as Code](https://www.writethedocs.org/guide/docs-as-code/), Write
  the Docs.
  Keep docs in version control as plain text, review them like code, and run
  automated checks on them in CI.
  Checks: onboarding-docs-07, onboarding-docs-15.
- [Building Docs like Code: Continuous Integration for Documentation](https://www.youtube.com/watch?v=4SwdVMKhbn4),
  Mason Egger, PyCon US 2020 (notes in `write-tech-core/SOURCES.md`).
  Treat incorrect docs as a product bug. Test links, code examples, and
  expected output in CI. Version docs with the software. Test procedures in
  a clean environment.
  Checks: onboarding-docs-04, onboarding-docs-07, onboarding-docs-13,
  onboarding-docs-14, onboarding-docs-15.
- [lychee](https://lychee.cli.rs/).
  A fast link checker for Markdown, HTML, and websites with JSON output,
  suited to CI.
  Checks: onboarding-docs-14.

## Versions and upgrades

- [Versions](https://docs.readthedocs.com/platform/stable/versions.html),
  Read the Docs.
  `latest` tracks the default branch and `stable` tracks the highest release
  tag. A flyout selector lists the visible versions.
  Checks: onboarding-docs-13.
- [Versioning](https://docusaurus.io/docs/versioning), Docusaurus.
  Snapshot docs per release, choose which version is served as current, and
  keep the number of versions small.
  Checks: onboarding-docs-13.
- [Semantic Versioning 2.0.0](https://semver.org/).
  A declared public API must be precise and comprehensive. Every
  backward-incompatible change requires a major version.
  Checks: onboarding-docs-09, onboarding-docs-16.
- [Upgrade your integration](https://docs.stripe.com/upgrades), Stripe
  Docs.
  An example upgrade guide: pin a target version, review the breaking
  changes that affect you, change the code, test in a sandbox, then monitor.
  Checks: onboarding-docs-16.

## In-product onboarding and help

- [Help and Documentation (Usability Heuristic #10)](https://www.nngroup.com/articles/help-and-documentation/),
  Alita Kendrick, Nielsen Norman Group, December 13, 2020.
  Help must be easy to find and built around user goals with concrete steps.
  Prefer contextual help that is easy to dismiss and reachable again later.
  Checks: onboarding-docs-11, onboarding-docs-12, onboarding-docs-18,
  onboarding-docs-21.
- [Designing Empty States in Complex Applications: 3 Guidelines](https://www.nngroup.com/articles/empty-state-interface-design/),
  Nielsen Norman Group.
  Never leave an empty state blank. Use it to explain the feature and give a
  direct action that starts the key task.
  Checks: onboarding-docs-19, onboarding-docs-20.
- [Mobile-App Onboarding: An Analysis of Components and Techniques](https://www.nngroup.com/articles/mobile-app-onboarding/),
  Alita Kendrick, Nielsen Norman Group, 2020.
  Card-deck tutorials make interfaces seem harder than they are. Use short,
  skippable, contextual tips, and fix the interface first.
  Checks: onboarding-docs-19, onboarding-docs-21.
