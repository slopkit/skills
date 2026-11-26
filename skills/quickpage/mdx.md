# Writing a quickpage page

A page is Markdown with JSX. No import is needed or possible for anything
below, and nothing on a page loads from another host: do not add `<script>`,
external images, fonts or iframes. The site compiles it; you cannot compile it locally, so write
conservatively and read the error if a push is refused.

## What renders

| You write | You get |
| --- | --- |
| `# Title` first | the page title and the sidebar name |
| `\| a \| b \|` rows with a `\| - \| - \|` line | a table |
| `- [x] done`, `- [ ] todo`, `~~old~~`, `[^1]` | task list, strike-through, footnote |
| ` ```ts ` ` ```rust ` ` ```sh ` ` ```json ` ` ```diff ` fences | coloured code; an unknown language is shown uncoloured |
| `> [!NOTE]` then the text on the next `> ` lines; also `[!TIP]`, `[!IMPORTANT]`, `[!WARNING]`, `[!CAUTION]` | a coloured callout box with an icon and a title. A plain `>` stays a quote. Use it for a warning or a key takeaway, not for every paragraph |
| `$$e^{i\pi}+1=0$$` or a `$$` block | maths. One `$` is plain text, so `$5` is safe |
| a ` ```mermaid ` fence | a diagram (flowchart, sequence, gantt, class, state ...) that follows the light/dark theme |
| `<Map center={[52.52, 13.405]} zoom={5} />` | a map on a bundled world outline (works offline) |
| `## Heading` | a heading with an `#anchor` id |
| `[docs](https://example.com)` | a link that opens in a new tab |

Map props: `markers={[{ position: [lat, lng], label: "Berlin" }]}` drops
labelled points; `geojson={{ ... }}` draws GeoJSON; with markers or GeoJSON and
no `center` the map fits them; `zoom` is 1 (world) to 7; `height={420}` sets the
pixel height. The base map is country outlines served by the site, so a page
never loads anything from another host. Do not set `tiles`: it points the map
at an outside tile server.

````mdx
> [!WARNING]
> The import job drops rows older than 30 days.

| tier  | connections |
| ----- | ----------- |
| small | 10          |

```mermaid
graph TD
  A[Push] --> B{Builds?}
  B -- yes --> C[Live]
  B -- no --> D[Rejected]
```
````

## Files beside the page

Put an image, video, CSS or HTML file in the page's folder and refer to it by
its absolute path:

```mdx
![latency chart](/p/2026-11-26/capacity-limits/latency.png)
```

A page that has files is a folder: `pages/2026-11-26/capacity-limits/index.mdx`
with `latency.png` next to it. Keep files small (a few hundred KB). A relative
path (`latency.png`, `./latency.png`) does not resolve.

## Characters that break the build

MDX reads `<` and `{` as code, not text. The push is refused with
`remote: build failed:` and the line of the error.

| In prose | Write |
| --- | --- |
| `a<b`, `load<80` | `a&lt;b`, or put it in a code span: `` `a<b` `` |
| `{ "retries": 3 }` | a code span `` `{ "retries": 3 }` `` or a fenced block |
| `<!-- note -->` | `{/* note */}`, or leave it out |
| `<br>`, `<img src="x">` | self-closing: `<br />`, `<img src="x" alt="" />` |
| `class="x"`, `style="color:red"` | `className="x"`, `style={{ color: "red" }}` |
| a stray `</div>` | every tag opened is closed |

Code spans and fenced blocks are safe for any character. When in doubt, put it
in one.

## Not available

No providers, queries, datasets, charts of data, or imports from other files.
`Chart`, `Kpi` and `DataTable` read query results and show nothing here. For a
chart, use a mermaid diagram, an image file, or an HTML table.
