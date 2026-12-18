# Sources and research notes

These notes record the sources behind `write-tech-changelog`. They are
background, not additional rules. Repository release policy and the verified
change take priority.

## Primary specifications

### Keep a Changelog 1.1.0

- [Keep a Changelog 1.1.0](https://keepachangelog.com/en/1.1.0/), Olivier
  Lacan.

A changelog is a curated, chronologically ordered list of notable changes for
each version. The guidance used here:

- Changelogs are for humans, not machines.
- Every version gets an entry, and the latest version comes first.
- The same types of change are grouped: `Added`, `Changed`, `Deprecated`,
  `Removed`, `Fixed`, `Security`.
- Versions and sections are linkable, and each release shows a date.
- Keep an `Unreleased` section at the top so upcoming changes are visible and
  can move into a release section at release time.
- Dates use `YYYY-MM-DD`, because the largest-to-smallest order is unambiguous
  and follows ISO 8601.
- Yanked releases stay in the file and are marked `[YANKED]`.
- A commit log is not a changelog. Commits document steps in the source; the
  changelog documents the notable difference for a user.
- Empty sections are omitted rather than kept as placeholders.
- Deprecations, removals, and breaking changes must be listed. A reader should
  be able to upgrade to a release that announces a deprecation, remove the
  deprecated use, and only then upgrade to the release that removes it.
- When creating a changelog, the file is named `CHANGELOG.md`. An existing
  `HISTORY.md`, `NEWS.md`, or docs changelog is a valid home; use it and match
  its style instead of starting a second file.

The fixed group order, the `Unreleased` section, the ISO date, and the
linkable version headings come from this source, and apply when this skill
creates a new changelog.

### Semantic Versioning 2.0.0

- [Semantic Versioning 2.0.0](https://semver.org/), Tom Preston-Werner.

`MAJOR.MINOR.PATCH` carries meaning: a major increment for an incompatible
public API change, a minor increment for backward-compatible functionality, and
a patch increment for backward-compatible fixes. The changelog uses that
meaning when it decides whether a release section describes a breaking change
and therefore needs migration instructions. A heading uses the version without
the `v` prefix; the tag may carry one.

## Open-source practice

### Common Changelog

- [Common Changelog](https://common-changelog.org/), Victor Westerlund and
  contributors.

Common Changelog is a stricter subset of Keep a Changelog. The parts applied
here:

- List breaking changes first in their group, prefixed `**Breaking:**`.
- Communicate the impact of a change, not the activity that produced it.
- Skip changes that a consumer of the distributed software cannot observe:
  dotfiles, development-only dependencies, formatting, and minor documentation
  edits.
- Merge related commits into one entry, and skip changes that cancel each other
  out before a release.
- Do not copy commits or pull requests verbatim. Rephrase them for the reader.
- Keep one change on one line so a reader can scan a list of releases.
- Put the guidance for a breaking upgrade beside the release, rather than
  hiding it in a commit message.
- Sort releases latest-first by version, not by publication date.

Common Changelog prefers imperative entries (`Add`, `Fix`) and drops the
`Deprecated` and `Security` groups. This skill keeps the Keep a Changelog
groups and uses past tense (`Added`, `Fixed`) because the pack describes work
that has already landed. The `Migration` block is a local addition: Common
Changelog marks breaking changes inline, while this skill gives the reader one
place to find the required action.

### Release notes

- [Managing releases in a repository](https://docs.github.com/en/repositories/releasing-projects-on-github/managing-releases-in-a-repository),
  GitHub Docs.

Release notes and a changelog overlap but are not the same artifact. A release
page can carry assets, contributor mentions, and generated notes; the
repository changelog remains the portable, versioned record. Do not use a
hosted release page as the only changelog, and do not assume generated release
notes are curated enough to copy into `CHANGELOG.md` without editing.
