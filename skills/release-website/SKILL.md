---
name: release-website
description: Use after a release, changelog entry or version change, when a product's website, docs, install script or README may still describe the old version; also when asked where a product's site is hosted and how it deploys.
license: EUPL-1.2
---

# Website after a release

A site goes stale in two ways: it names the old version, and it makes claims the new
version broke. The changelog lists the second kind. Finish with the live site fetched
and the old claims gone.

## 1. Locate the site

Use evidence, in this order, and write down the line that proved each fact:

| Fact | Where it is written |
| --- | --- |
| domain | the product's README, package metadata (`homepage`), deploy config |
| website repo | a link in the product's `AGENTS.md` or README, a CI variable that names it, a sibling directory; confirm with `git remote get-url origin` |
| hosting | the site repo's CI and deploy files name the host |
| deploy trigger | the site's CI: on the default branch, on a tag, or by hand |

When the product's own skill or `AGENTS.md` names where its site lives, use that
first.

Done when the domain answers and the repo you found declares that domain:

```console
$ curl -fsSI https://acorn.example.com | head -1
$ rg -n 'acorn.example.com' ../acorn-website
```

Read the site's `AGENTS.md` before editing. It holds house rules (what may be claimed,
cache-busting, shared chrome).

## 2. Sweep: changelog entry by entry

For every entry of the new version, name the nouns it changes (command, flag, config
key, dependency, requirement, platform) and search the site for each. Add the old
version string as one more search.

```console
$ rg -n -F '2.0.0' ../acorn-website --glob '!node_modules'
$ rg -n -i 'sync-all|--targets' ../acorn-website
```

Write one table row per hit:

```
place                 claim on the page                          changelog entry               action
start/index.html:76   "run acorn sync once per target"          one run syncs every target     reword
install.sh:4          ACORN_VERSION default 2.0.0               release                        bump, needs sha256
```

Places that repeat the version: install script (version and **sha256 of the published
artifact**), structured data (`softwareVersion`), the start and docs pages, README,
`AGENTS.md`, `llms.txt`. Done when every changelog entry has a row or the note "the
site says nothing about this".

## 3. Edit

Describe what shipped and nothing more. A changelog entry that says a feature is partly
done gets a page that says the same. The sha256 comes from the artifact you downloaded
from its public URL, which exists only after the artifact was published (SLSA,
"Verifying artifacts").

Files that a release job writes into the site (update pointers, manifests) belong to
that job. Leave them alone; if they are missing, the release wiring is broken.

## 4. Publish and verify

The website repo may get commits from CI as well. Fetch and rebase first, then land the
change by the repo's own flow (merge request when `main` is protected), and wait for the
deploy job:

```console
$ git fetch origin && git rebase origin/main
$ glab ci status --branch main --live       # GitHub: gh run watch
```

Verify from the public URL, as a smoke test of the deploy (Humble & Farley,
*Continuous Delivery*): each new string is present, each old claim is gone, and the
install script carries the artifact's sha256.

```console
$ curl -fsS https://acorn.example.com/install.sh | rg 'VERSION|SHA256'
$ curl -fsS https://acorn.example.com/start/ | rg -i 'once per target' || echo gone
```

A page that names the new version goes live only after the artifact downloads from its
public URL: an installer that points at a missing file breaks every install.
