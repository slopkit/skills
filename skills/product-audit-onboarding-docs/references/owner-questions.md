# Owner questions: product-audit-onboarding-docs

Open Questions settle `unknown` Checks. Fix Context questions go to the grill
for failed Checks.

## Open Questions

Ask only what files, URLs, and CLIs cannot tell you:

- Who is the first-time user, and what do they consider a first success?
- Is time to first success measured? What is it, and where does the data live?
- Which platforms, runtimes, and versions are supported, and which only
  happen to work?
- Which major versions are still supported, and for how long?
- Where are the docs hosted, and is any docs content outside the repository
  (a wiki, a CMS, a help-center product)?
- What does a new SaaS user see right after sign-up? A recording or a test
  account the owner provides settles `onboarding-docs-19` to
  `onboarding-docs-21`.
- Which questions do support and community channels hear most from new users?
- Which non-English markets do the Goals target, and who translates and
  reviews docs for them?

## Fix Context

Ask only for Checks that failed. These are open-ended on purpose:

- Describe the person who arrives at the product for the first time: what
  they know, what they are trying to do that day, and what would make them
  give up.
- Where do new users get stuck today, and how do you know? Which support
  threads, issues, or session recordings show it?
- Walk me through how the docs are written, built, previewed, deployed, and
  versioned today. What breaks when a release ships?
- Who reviews docs changes, and who decides what the quickstart promises?
- Which parts of onboarding can change (sign-up fields, approval steps,
  sandbox keys), and which are fixed by sales, legal, or security?
- What docs tooling is already chosen or ruled out, and which generators,
  link checkers, or test runners can run in CI?
- Which writing skills or style guides should a fixing agent follow? The
  `write-tech-readme`, `write-tech-getting-started`, `write-tech-reference`,
  and `write-tech-how-to` skills cover the matching page types.
- Which platforms can a fixing agent actually test an install on?
- How do translations get made and reviewed today, who notices when a
  translated page falls behind, and which locales would you drop rather than
  keep half-current?
