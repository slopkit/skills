---
name: product-audit-accessibility
description: Use when auditing whether people with disabilities can use a product's landing page, docs, app, and CLI — WCAG 2.2 AA, axe-core, pa11y, or Lighthouse scans, color contrast, keyboard and focus, landmarks and headings, alt text, form labels and errors, accessible names, reduced motion, zoom and reflow, captions, docs code blocks, NO_COLOR and screen-reader-friendly CLI output, accessible emails and PDFs, an accessibility feedback route, a11y checks in CI, European Accessibility Act scope; or when someone asks "is our site accessible". Part of product-audit; also runs on its own.
license: EUPL-1.2
---

# Product audit: accessibility

This Category checks whether people who use screen readers, keyboards, voice
control, magnification, or captions can use the product: landing page, docs,
web app, emails and PDFs, and CLI. The bar is WCAG 2.2 Level AA. The
accessibility statement as a legal page belongs to `trust-legal`
(trust-legal-21); this Category checks the product behind it and whether the
European Accessibility Act applies. Words follow `product-audit/GLOSSARY.md`;
sources for every Check are in [SOURCES.md](SOURCES.md).

## Inputs

- The Product Profile: type, stage, audience (and where they live),
  repository path, public URLs (landing, docs, app sign-in, a test account if
  the owner gives one), and whether the product ships a CLI or TUI.
- On a re-run, the previous Findings for `accessibility`; set `previousStatus`.

Run on its own, build a short Profile first (see "On its own").

In the table, **web** means any landing, docs, or app the product serves;
**app** is a web app behind sign-in; **CLI** is a distributed command-line or
terminal UI tool. Internal products are not exempt: employees use assistive
tech too. Key pages are the home page, one docs page, pricing, sign-up or
sign-in, and the main app screen.

## Checklist

Automated tools find only part of the barriers (axe-core claims about 57% of
issues on average; a clean Lighthouse score proves less). Say so in the
`summary`. Pick what runs here, in this order, and name the tool and version
in the evidence:

```console
$ npx @axe-core/cli <url1>,<url2> --tags wcag2a,wcag2aa,wcag21a,wcag21aa,wcag22aa --exit
$ npx pa11y --runner axe --standard WCAG2AA <url>
$ npx lighthouse <url> --only-categories=accessibility --output=json --chrome-flags=--headless
```

With no browser, fall back to source heuristics and say the evidence is from
source. Manual-only Checks (accessibility-08, 09, 14, 15, 17, 21) need a
keyboard walk in a headless browser such as Playwright: Tab through each key
page, record the focused element and whether a focus ring shows, try Enter and
Escape on menus and dialogs, screenshot at 320 px wide. Without one, mark them
`unknown` with an Open Question. Never pass a manual-only Check from a scan.

| ID | Check | Applies to | How to verify |
|---|---|---|---|
| accessibility-01 | An automated WCAG 2.2 AA scan of the key pages has no critical or serious violations | web | Run the scan above on each key page; list rule ids, counts, and impact; without a browser, mark `unknown` and fall back to the source Checks below (GDS, "What we found when we tested tools on the world's least-accessible webpage") |
| accessibility-02 | `<html lang>` is set to a valid code that matches the content on every page and in the app shell; passages in another language carry their own `lang` | web | `curl -sSL <url> \| grep -io '<html[^>]*>'` on each host; grep the root layout or `index.html` in the repo |
| accessibility-03 | Pages have landmarks (`header`, `nav`, `main`, `footer`), one `h1`, headings that do not skip levels, a skip link or other bypass, and app routes set a descriptive `<title>` | web | Fetch key pages and list landmarks and the heading outline; grep the layout for `<main` and a skip link; in a SPA, check the router updates `document.title` |
| accessibility-04 | Text contrast is at least 4.5:1 (3:1 for large text) in every theme, including placeholders, links, muted text, and text on images | web | axe `color-contrast`; read the color tokens or Tailwind config and compute ratios for foreground and background pairs in light and dark themes |
| accessibility-05 | Control borders, focus indicators, icons that carry meaning, and chart lines reach 3:1 against what is next to them | web | Read input, button, and focus styles in the tokens or CSS; compute ratios; screenshot if a browser is available |
| accessibility-06 | Color is never the only signal: links in body text are underlined or otherwise marked, errors and statuses have text or an icon, required fields say so, and charts have labels or patterns | web | Read body link styles (`text-decoration`), form error and status components, and chart code; check a screenshot in grayscale if a browser is available |
| accessibility-07 | Images have `alt` that says what they convey, decorative images have `alt=""` or `aria-hidden`, and screenshots of code or terminals have the text nearby | web | axe `image-alt`, `svg-img-alt`; `grep -rn '<img'` in templates for missing or filename-like `alt`; check key screenshots in docs |
| accessibility-08 | Everything works by keyboard in a logical order with no trap; menus, dialogs, tabs, and comboboxes follow the WAI-ARIA APG pattern (focus moves into a dialog, Escape closes it, focus returns) | web | Keyboard walk on key pages and one app flow; else grep for `div`/`span` with `onClick` and no `role`, `tabIndex`, and key handler; `unknown` without a walk |
| accessibility-09 | Focus is always visible and never hidden behind sticky headers, cookie banners, or chat widgets | web | Keyboard walk with screenshots; grep CSS for `outline: none` or `outline: 0` without a `:focus-visible` replacement |
| accessibility-10 | Every control has an accessible name: icon-only buttons and links, inputs, toggles, and the logo link; no empty links or buttons; link text makes sense out of context | web | axe `button-name`, `link-name`, `label`; grep icon button components for `aria-label` or visually hidden text; list "click here" and "read more" links |
| accessibility-11 | Native elements come first and ARIA is valid: no `aria-hidden` on focusable content, roles carry their required states, and no invented roles | web | axe `aria-*` rules; grep for `role=` and `aria-hidden` |
| accessibility-12 | Form inputs have programmatic labels (not placeholder only); errors are shown in text, tied to the field with `aria-describedby`, and announced; personal-data fields use `autocomplete` | web with forms (sign-up, contact, checkout, settings) | axe `label`, `autocomplete-valid`; read the form and field components; submit an empty form in a browser and watch focus and messages |
| accessibility-13 | Sign-in and sign-up allow paste and password managers, offer a path around cognitive tests (puzzle CAPTCHA, retyping codes), and never ask twice for data already given in the same flow | app with sign-in | Read the auth pages for `onPaste` blocking, `autocomplete="current-password"`/`one-time-code`, and the CAPTCHA vendor and its fallback |
| accessibility-14 | Status changes are announced without moving focus: toasts, async save results, search result counts, and loading states use a live region or `role="status"`; SPA route changes move focus or announce the new page | app; web with search | grep for `aria-live`, `role="status"`, `role="alert"` and the toast component; route change handling in the router; manual-only for the announcement itself |
| accessibility-15 | Content reflows at 320 CSS px wide (400% zoom) with no sideways scroll except tables and code, text scales to 200%, and the viewport meta does not block zoom | web | `curl -sSL <url> \| grep -io '<meta[^>]*viewport[^>]*>'` for `user-scalable=no` or `maximum-scale=1`; screenshot at 320 px; else `unknown` |
| accessibility-16 | Pointer targets are at least 24 by 24 CSS px or spaced so a 24 px circle fits; nothing needs a drag or a path gesture without a single-pointer alternative | web | axe `target-size`; read icon button and pagination sizes in CSS; look for drag-only reorder or sliders |
| accessibility-17 | Motion respects the user: non-essential animation, parallax, and autoplaying video stop under `prefers-reduced-motion`; anything that moves for more than 5 s can be paused; nothing flashes more than three times a second | web | grep CSS and JS for `prefers-reduced-motion`, `autoplay`, animation libraries; manual check of the hero and carousels |
| accessibility-18 | Videos have accurate captions (auto-captions reviewed), demo videos have a transcript or narration that describes what is shown, and players work by keyboard | web with video or audio | List `<video>`, `<iframe>` embeds, and `<track kind="captions">`; open the hosted video page; owner question on how captions are made |
| accessibility-19 | Docs code blocks are real text, scrollable code regions are reachable by keyboard, the syntax theme meets contrast, copy buttons have a name, and tables have header cells | docs | axe `scrollable-region-focusable`; read the code block component and highlight theme; grep docs for images of code |
| accessibility-20 | The CLI never conveys meaning by color alone and turns color off for `NO_COLOR` (any non-empty value), `--no-color`, `TERM=dumb`, and non-TTY streams; colors come from the 16-color ANSI palette the terminal can theme | CLI | `NO_COLOR=1 <cli> <cmd> \| cat -v` and `<cli> <cmd> > out.txt; grep -c $'\e\[' out.txt`; grep source for `NO_COLOR`, `isatty`, the color library, hard-coded truecolor |
| accessibility-21 | CLI output works with a screen reader: no spinner or progress redraws when not a TTY and a way to turn them off in a TTY, prompts have flag equivalents, and tables have a plain or JSON mode | CLI | `<cli> <long-cmd> 2>&1 \| cat -v` for `\r` and cursor codes; read help for `--json`, `--plain`, `--yes`, `--no-input`; grep for the spinner library and its TTY guard |
| accessibility-22 | Emails and PDFs the product sends or publishes are usable: emails have `lang`, real text, `alt`, contrast, and a plain-text part; PDFs are tagged or have an HTML version | products that send email or publish PDFs (invoices, reports, whitepapers) | Read email templates in the repo; `pdfinfo <file> \| grep -i tagged`; owner question for emails sent by a third-party tool |
| accessibility-23 | People can report an accessibility barrier through a named route (email, form, or issue label) reachable from the site footer or docs, and someone answers it | web | Find the link in the footer, `/accessibility`, or docs; `gh label list \| grep -iE 'a11y\|accessib'` or `glab label list`; owner question on who answers |
| accessibility-24 | Automated accessibility checks run in CI on pull requests and fail the build on new violations (axe in Playwright or Cypress tests, pa11y-ci, Lighthouse CI assertions, or a JSX, Vue, or Svelte a11y lint) | web with CI | Read CI config and `package.json` for `axe`, `pa11y-ci`, `.pa11yci`, `lighthouserc`, `eslint-plugin-jsx-a11y`, `vuejs-accessibility`; check rules are errors, not warnings (GDS, "What we found when we tested tools on the world's least-accessible webpage") |
| accessibility-25 | Someone has tested key flows by hand with a keyboard and a screen reader, or with disabled users, within the last year; business buyers can get an ACR (VPAT) or audit report | commercial or hybrid, stage launched | Owner question; look for an audit report, ACR, or testing notes in the repo or docs (Horton & Quesenbery, *A Web for Everyone*) |
| accessibility-26 | The owner knows whether the European Accessibility Act applies (consumer e-commerce, banking, e-books, communications, or transport in the EU; not a microenterprise of under 10 staff and at most EUR 2 million) and, if it does, the product meets EN 301 549 (WCAG AA) since 28 June 2025 | commercial or hybrid with consumers in the EU | Owner question on sector, company size, and EU customers; the statement itself is trust-legal-21 |
| accessibility-27 | Accessibility is part of the definition of done: design review and the pull or merge request template include an accessibility step, and personas include people with disabilities | all with a team or outside contributors | Read the PR or MR template, the contributing guide, and design docs for an accessibility item; ask the owner whether designs are reviewed for keyboard, contrast, and screen reader use before build. Fail when accessibility is only checked after release. (Horton & Quesenbery, *A Web for Everyone*) |

## Beyond the checklist

The checklist is the floor. Use your own knowledge of accessibility to look
further: canvas or WebGL UIs with no text equivalent, data tables built from
divs, time limits on sessions or checkouts, rich text editors and code editors
in the app, drag-and-drop builders, third-party widgets (chat, cookie banner,
payment) that trap focus, an overlay widget sold as a fix, native or desktop apps, documentation in video only,
or an accessibility regression in recent commits. Report each as an extra
Finding with ID `accessibility-x1`, `accessibility-x2`, and so on.

## Open Questions

- Who uses the product with assistive tech today, and what have they reported?
- Which test account and app flows can be walked, and which must not be touched?
- Has anyone tested by hand or with disabled users, and what came of it?
- Does the product sell to EU consumers, public sector buyers, or businesses
  that ask for an ACR? Headcount and turnover band?
- Which tool sends the product's emails, and which PDFs go to users?

## Fix Context

Ask a question only when one of the Checks it names failed.

- accessibility-01, 24: Walk me through how UI changes are tested before they
  ship today. Which browsers, test runners, and CI minutes are there, and what
  would make a new failing check unwelcome?
- accessibility-04 to 11, 16: Who owns the design system or component library,
  where do colors and focus styles come from, and which brand colors or
  components are off limits to change? Is any of it a vendor library you
  cannot patch?
- accessibility-08, 12 to 14: Which flows matter most to users and revenue,
  how are forms and auth built (in-house or a provider), and what has been
  tried when keyboard or screen reader problems came up?
- accessibility-17, 18: Who makes the videos and animations, with which tools,
  and how are captions produced and reviewed today?
- accessibility-20, 21: Which libraries draw the CLI's colors, prompts, and
  spinners, which output do scripts and users depend on, and what must stay
  backward compatible?
- accessibility-22: Who owns the email templates and PDF generation, and what
  does the sending tool allow you to change?
- accessibility-23, 25, 26: Who would answer accessibility reports, what legal
  or contract pressure exists (EAA, public sector tenders, customer
  questionnaires), and what budget or people exist for an external audit?

<!-- fragment:audit_finding_format -->
## Return format

Return one JSON object and nothing after it. The `product-audit` orchestrator
merges it into `audit.json`; when you run on your own, you read it back to the
owner. Words follow `product-audit/GLOSSARY.md`.

```json
{
  "category": "seo",
  "skill": "product-audit-seo",
  "summary": "Two sentences: the state of this Category for this product.",
  "findings": [
    {
      "id": "seo-03",
      "check": "robots.txt does not block pages that should rank",
      "status": "fail",
      "evidence": [
        { "kind": "url", "ref": "https://example.org/robots.txt", "excerpt": "Disallow: /" }
      ],
      "impact": "high",
      "effort": "S",
      "blocks": ["seo-07"],
      "fix": "Allow crawling of public pages; keep /admin disallowed."
    }
  ],
  "openQuestions": [
    {
      "id": "seo-q1",
      "checks": ["seo-07"],
      "question": "Is the domain verified in Google Search Console, and which pages does it report as not indexed?",
      "why": "Coverage data is only in Search Console."
    }
  ],
  "fixContextQuestions": [
    {
      "id": "seo-fc1",
      "checks": ["seo-03"],
      "question": "Walk me through how a change to robots.txt reaches production today, and who can approve it."
    }
  ],
  "followUps": ["What another pass could settle with the answers above."]
}
```

- `status` is `pass`, `fail`, `na`, or `unknown`. Every Check in your
  checklist appears once. `na` names the Product Profile fact that rules the
  Check out. `unknown` has an Open Question that would settle it.
- `evidence` is required for `pass`, `fail`, and `na`. `kind` is `file`
  (path and line), `url`, `command` (what you ran), or `owner` (an answer from
  the grill). `excerpt` is the part that settles the Check, not a summary.
- `impact` is `high`, `medium`, or `low` for this product and its Goals
  (Nielsen, "Severity Ratings for Usability Problems").
  `effort` is `S` (under an hour), `M` (a day), or `L` (more). Set both only
  on `fail` and `unknown`.
- `blocks` lists Check ids that cannot pass until this one does.
- `fix` is one sentence of what to change. Do not change anything: the audit
  reads, it never writes to the product.
- `openQuestions` ask for facts only the owner has: accounts, dashboards,
  intent, people. Never ask for what a file, a URL, or a CLI can tell you.
- `fixContextQuestions` are open-ended. Ask how things work, who owns them,
  what has been tried, and what is off limits, so an agent can fix every
  failed Check without coming back. Ask one only when a related Check failed.
- Never put a secret in any field. Record that a credential exists and where
  it lives, never its value.
<!-- /fragment:audit_finding_format -->

## On its own

1. Build a short Product Profile from the repository and the public URLs:
   type, stage, audience, hosts, whether there is an app, docs, video, a CLI.
   Ask the owner for what is missing.
2. Ask the Goals: who must be able to use the product in the next one to three
   months, hard dates (a tender, the EAA, a customer audit), and what is out of
   scope.
3. Run every Check and look beyond the checklist. Read only; change nothing.
4. Grill the Open Questions and then the Fix Context with the `grilling`
   skill (see `product-audit` for how to load it) until no Finding is
   `unknown` or the owner accepts it as unknown.
5. Print the Findings in the Return format, then one Fix Prompt built from
   `product-audit/fix-prompt-template.md`, items in priority order: barriers
   that block sign-up, sign-in, or the main task first (keyboard, labels,
   names), then contrast and focus, then CI checks that keep fixes from
   regressing, then media, CLI, documents, and polish.
