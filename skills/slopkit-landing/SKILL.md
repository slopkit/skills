---
name: slopkit-landing
description: Use when writing or redesigning the landing page of a SlopKit product (a `<product>-website` repo or a `*.slopkit.dev` site), together with write-tech-landing; when its values blur self-hosting, local-first, isolation or code-first claims; or when its start page, theme button or hostname is about to change.
license: EUPL-1.2
---

# SlopKit product landing

Load [write-tech-landing](../write-tech-landing/SKILL.md) and follow it. This
skill adds what is specific to SlopKit products and their sites. Where the two
differ, this one wins for SlopKit sites.

## Positioning frame

SlopKit products are self-hosted. In the value tree, the alternatives are:

- a popular cloud stack: which claims, and which are the same fact? Category,
  never a brand;
- another self-hosted box: is that alternative real? If yes, which claims?

Whose voice: the hosted owner who runs it, or the field user who uses it.

## Claim words that are not the same fact

Grill each claim word against these distinctions before writing values:

- Independence of deployment is not "you choose the schema."
- Local-first is not "there is no vendor."
- Offline event keeping is reliability for the field device.
- Isolation of products or components is context isolation. It is not
  multi-tenancy marketing.
- Code-first means a report or dashboard is a file you commit. If an agent can
  add that file, say so.
- A collector, a shipper, or a store is one component. Sell the system.

## Site conventions

- The first-success page is `/start/` and the reference is `/docs/`.
- The start path is the published binary or image: an install script, a
  compiled CLI, or a container. Not a source checkout, not `bun run`, not
  `npm i -g` or `bun install -g` of the repo package.
- The first button uses the painted theme primary from `@slopkit/brand`.
  Override shared-kit tokens if they win, and check the colour in the browser.
- Shared header, footer, and theme come from `@slopkit/brand` in
  `slopkit/site`. Do not copy chrome into the product site.
- Click through the local UI before changing any public hostname.

## Example

Bad (behaviour):

> **Dashboards you commit, over data you already have**
>
> Gawk serves a git repository as a live dashboard site. Each page is a
> Markdown file with charts, tables and key numbers, drawn from data that stays
> where it already lives, such as GitLab. You or an agent add a dashboard by
> committing a file.

Good (value):

> **Dashboards as code**
>
> A Gawk dashboard is one MDX file, so it lives in git with history and
> rollback like the rest of your code. Collectors bring your data into DuckDB
> for you, and when the built-in charts are not enough, you write your own
> component. A new dashboard is one file and one `git push`.
