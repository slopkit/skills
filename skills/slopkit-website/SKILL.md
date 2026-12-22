---
name: slopkit-website
description: Use when editing a SlopKit product site (`<product>-website` repo, `*.slopkit.dev`) — docs, `/start/`, copy, links, deploy.nix, `.well-known/cram` pointers, or the release the docs are pinned to.
license: EUPL-1.2
---

# SlopKit product site

A product site documents one released version of one SlopKit product. The rules
below hold for every site. The site's own `AGENTS.md` adds what belongs to its
product: the glossary, the pinned release, the repository it may link, and the
claims that are easy to overstate. Read it before you edit.

For landing copy and positioning, load
[slopkit-landing](../slopkit-landing/SKILL.md). After a release, sweep the site
with [release-website](../release-website/SKILL.md).

## Brand and voice

- `@slopkit/brand` (published from `slopkit/site`, `packages/brand`) supplies the
  header, footer, head tags, theme, analytics, `/llms.txt` and the raw
  `/<doc>.md` pages. Change any of them in `packages/brand`; the site repo holds
  its pages only.
- Analytics is the brand layout's script with one shared write key. A site adds
  no tracking script or key of its own.
- Copy follows `node_modules/@slopkit/brand/VOICE.md`: sentence case, its banned
  words, the product capitalised in prose and lower case as a command. The
  product's section there has its tagline.

## Claims

- The product repository at the pinned release is the source: its README, docs,
  CHANGELOG and code. Claim only what it states, including platforms, defaults
  and limits.
- Use the terms of the product's glossary (`CONTEXT.md` or `GLOSSARY.md`, named
  in the site's `AGENTS.md`), spelled and capitalised as it defines them. Define
  a term on the page before the landing relies on it.
- A number (a time, a count, a size) appears only when it was measured, with its
  source.

## `/start/` is run for real

- Run every command on `/start/` against the release artifact, downloaded from
  its public URL as a reader would, and paste the exact output. A changed
  command is run again.
- End `src/content/docs/start.md` with what was run, on what machine, and what
  was not run: a `<!-- verified: ... -->` comment, or the `## Verified` section
  where the site already has one. Other docs pages with runnable examples carry
  their own.
- Landing illustrations quote the same runs. Screenshots, casts, stats and
  terminal output exist only when they were produced for real.

## Pinned release

The docs describe the release tag that the site's `AGENTS.md` names. When a new
release changes what the docs say, update the docs, every version string, and
the tag in `AGENTS.md` together. Compare the pin with the product's tags:

```console
$ git -C ../<product> fetch --tags && git -C ../<product> tag --sort=-v:refname | head -3
```

## Files a release job writes

`public/.well-known/cram/` belongs to the product's release job
(`slopkit/cram/release` with `website_project: slopkit/<product>-website` and
`website_root: public`). Leave it as committed. A missing or stale pointer means
the release wiring is broken; fix it in the product repo with
[cram](../cram/SKILL.md).

## Links

- A product repository is linked only as `https://github.com/slopkit/<repo>`,
  and only when that mirror exists: the product's `github` field in
  `node_modules/@slopkit/brand/src/registry.ts` is set exactly when the source
  is public. Without it, the site links no repository.
- GitLab URLs (package registry, installer download, git dependency, a
  GitLab-only repo to clone) stay as text in code blocks, never as links.

## Deploy

`deploy.nix` is a static [Push](../slopkit-push/SKILL.md) app. It sets no
`resources` and no `replicas`.
