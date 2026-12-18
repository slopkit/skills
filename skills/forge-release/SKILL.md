---
name: forge-release
description: Use when tagging a release commit, creating a GitLab or GitHub release with the changelog as its description, or checking that a tag's pipeline finished before announcing a version.
license: EUPL-1.2
---

# Tag and forge release

The tag names one commit on the default branch. The forge release is that tag plus its
notes. The tag pipeline does the building and publishing; its result, not a local
build, says whether the version exists. Ship the artifact that pipeline built; never
rebuild it by hand (Humble & Farley, *Continuous Delivery*).

## Before the tag

All four hold, each checked with a command:

```console
$ git fetch origin && git merge-base --is-ancestor HEAD origin/main && echo "release commit is on main"
$ git tag --sort=-creatordate | head -3          # the pattern and tag type to copy
$ rg -n '^version' Cargo.toml package.json         # every version file shows the new version
$ rg -n '^## \[2.1.0\] - ' CHANGELOG.md          # the changelog section exists, dated
```

A protected default branch means the release commit lands through a merge request; tag
the merge commit after it lands, never the branch commit.

## Tag

Copy the previous tag's name pattern and tag type. Release tags are annotated unless the
repository already uses lightweight ones (git-tag(1)); an annotated tag gets the message
`<name> <version>`. When earlier tags are signed or releases carry provenance, sign this
one too (`git tag -s`) and keep the provenance step (SLSA, "Build provenance"):

```console
$ git tag -a acorn-v2.1.0 -m "acorn 2.1.0" origin/main
$ git push origin acorn-v2.1.0
```

Push the tag alone. A pushed tag stays where it is; a mistake is fixed by the next
patch version, unless the user asks for a retag (SemVer 2.0.0, item 3).

## Watch the tag pipeline

```console
$ glab ci status --branch acorn-v2.1.0 --live       # GitHub: gh run watch
```

Done when every job of that pipeline passed. Read a failure with `glab ci trace <job>`
and report it with the job name and the failing line.

## Release notes

The description is the changelog section for this version, copied verbatim. Extract the
section into a file and hand the file over:

```console
$ awk '/^## \[2.1.0\]/{f=1;next} /^## \[/{f=0} f' CHANGELOG.md > /tmp/notes-2.1.0.md
$ glab release create acorn-v2.1.0 --name "acorn 2.1.0" --notes-file /tmp/notes-2.1.0.md
$ gh release create acorn-v2.1.0 --verify-tag --title "acorn 2.1.0" --notes-file /tmp/notes-2.1.0.md
```

`glab release create` makes the tag from the default branch when it is missing. Push the
tag first so the release sits on the commit you chose. Use `--name`, not the bare tag,
so the title matches the previous releases (`glab release list`).

Done when the release page shows the notes:

```console
$ glab release view acorn-v2.1.0
```
