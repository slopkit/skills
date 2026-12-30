---
name: analytics-page
description: Use when adding or changing a SlopKit Analytics panel page — MDX under pages/, named SQL in queries/, charts from existing events, metrics, catalog, or queries. Do not invent event or metric names. Explore infer, catalog, and existing queries first.
license: EUPL-1.2
---

# Analytics page

Add a report in the panel repo. Invoke from the **product** repo (the app that already POSTs to a collector).

The panel is gawk. The panel repo is the product’s pages git: the directory with `config.yaml`, `pages/`, `queries/` and `catalog/`. `rat init` makes one with the pages `events`, `metrics` and `infer`; `rat panel` serves it. Every page is `pages/**/*.mdx`, served under `/p`. Optional `pages/root.mdx` is `/`.

Vocabulary: collector, panel, instance, catalog, cache. Do not write tenant or namespace.

## Do not invent names

Do not create a new `track` name, metric name, or catalog file. If the name does not already exist, stop and use `analytics-instrument`.

Explore, then use what you found:

1. `catalog/events/*.struct` and `catalog/metrics/*.struct`. The filename stem is the name.
2. `queries/*.sql` and named SQL fences already in MDX.
3. Existing `pages/**/*.mdx`.
4. Infer, if a panel is running: `http://127.0.0.1:7411/p/infer`, or `GET /api/cache/infer` for the names and fields and `GET /api/catalog` for the catalog.

## SQL

- Authored SQL is `FROM events` or `FROM metrics`. A name with a catalog file also has a typed view: `ev_<name>` for an event, `m_<name>` for a metric, in lower case with `_` for everything that is no letter or digit (`Signed Up` is `ev_signed_up`). Read its fields as `properties.plan` or `attributes.step`.
- Without a catalog file, cast each field: `properties.plan::VARCHAR`.
- `properties`, `context` and `attributes` are `VARIANT`. To show one whole, select `properties::JSON AS properties`.
- A person is `coalesce(user_id, anonymous_id)`.

## Page

- One question per page. Title names the question, not “Overview” or “Dashboard”.
- File: `pages/<slug>.mdx` (or a folder with `index.mdx`). Route is `/p/<slug>`.
- Front matter: `title`.
- Charts and tables use named queries. Use gawk's `Chart`, `Kpi`, `DataTable` and `Tile`: they need no import and no build. A page that imports a component of its own needs the page build of `gawk init`.
- Add `queries/<name>.sql` only when no existing query answers the question. Reuse `events_counts`, `events_daily`, `metrics_quantiles`, and friends when they already fit.

## Do not clone the generic pages

`/p/events` and `/p/metrics` already list every name, daily volume, and a recent log. Do not add another all-events bar chart or all-metrics table.

A product page slices **one** existing name (or a join you can prove from existing columns): a property, a time window, an identity cut that the catalog actually has.

## Check

The new MDX and SQL are in the panel repo. Query names in the page exist as files. Every event or metric name on the page exists in catalog or infer. With a panel running, `GET /cache/index.json` shows `"status":"ok"` for each query.
