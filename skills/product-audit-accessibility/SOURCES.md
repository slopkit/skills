# Sources and research notes

These notes record the sources behind the `product-audit-accessibility`
Checks. They are background, not rules. All were accessed on 2026-12-06.
Standards and laws get new versions; when a source and the current version
disagree, the current version wins.

## The standard

- [Web Content Accessibility Guidelines (WCAG) 2.2](https://www.w3.org/TR/WCAG22/),
  W3C Recommendation, 12 December 2024.
  The AA bar: 1.4.3 contrast 4.5:1 (3:1 large), 1.4.11 non-text contrast
  3:1, 1.4.1 use of color, 1.4.10 reflow at 320 CSS px, 1.4.4 resize to 200%,
  2.1.1 keyboard, 2.1.2 no trap, 2.4.1 bypass blocks, 2.4.2 page titled,
  2.4.7 focus visible, 2.4.11 focus not obscured, 1.3.1 info and
  relationships, 3.1.1 language of page, 3.3.1 and 3.3.2 errors and labels,
  1.3.5 input purpose, 3.3.7 redundant entry, 3.3.8 accessible
  authentication, 2.5.7 dragging, 4.1.2 name, role, value, 4.1.3 status
  messages, 2.2.2 pause, stop, hide, 2.3.1 three flashes, 1.2.2 captions,
  1.2.5 audio description. 4.1.1 Parsing is obsolete.
  Checks: accessibility-02 to accessibility-19.
- [Understanding SC 2.5.8: Target Size (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html),
  W3C WAI.
  Targets are at least 24 by 24 CSS px, or spaced so a 24 px circle around
  each does not overlap another; exceptions for inline links, equivalent
  controls, and browser-drawn controls.
  Checks: accessibility-16.
- [Understanding SC 1.4.10: Reflow](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html),
  W3C WAI.
  320 CSS px wide equals a 1280 px viewport at 400% zoom; content should not
  need scrolling in two directions, except data tables, maps, and code.
  Checks: accessibility-15, accessibility-19.
- [WCAG2ICT: Applying WCAG 2.2 to non-web ICT](https://www.w3.org/TR/wcag2ict-22/),
  W3C Group Note, 11 December 2025.
  Explains how WCAG A and AA apply to non-web documents (PDFs, emails) and
  software, and treats command-line tools as text applications whose
  accessibility depends on how the terminal and assistive tech render text.
  Checks: accessibility-20, accessibility-21, accessibility-22.

## Testing

- [axe-core](https://github.com/dequelabs/axe-core), Deque.
  Rules for WCAG 2.0, 2.1, and 2.2 at A and AA plus best practices; finds
  "on average 57% of WCAG issues automatically"; the rest needs manual
  review.
  Checks: accessibility-01, accessibility-04, accessibility-07,
  accessibility-10, accessibility-11, accessibility-12, accessibility-16,
  accessibility-19.
- [@axe-core/cli](https://github.com/dequelabs/axe-core-npm/tree/develop/packages/cli),
  Deque.
  `axe <urls> --tags wcag2aa --exit` runs tagged rules in headless Chrome and
  exits 1 on violations; comma-separated URLs; not a crawler.
  Checks: accessibility-01, accessibility-24.
- [pa11y-ci](https://github.com/pa11y/pa11y-ci), Pa11y.
  CI runner over a URL list or sitemap, config in `.pa11yci`, runners `axe`
  and `htmlcs`, exit code 2 when pages fail.
  Checks: accessibility-01, accessibility-24.
- [Lighthouse accessibility scoring](https://developer.chrome.com/docs/lighthouse/accessibility/scoring),
  Chrome for Developers.
  The score is a weighted average of axe-based audits; manual audits do not
  count, so a high score does not prove the page is accessible.
  Checks: accessibility-01.
- [Easy Checks: A First Review of Web Accessibility](https://www.w3.org/WAI/test-evaluate/easy-checks/),
  W3C WAI.
  Quick manual checks for alt text, titles, headings, contrast, skip link,
  visible focus, language, zoom, captions, labels, and required fields; a
  page can pass them and still have serious barriers.
  Checks: accessibility-02, accessibility-03, accessibility-07,
  accessibility-09, accessibility-12, accessibility-15, accessibility-18.
- [Testing for accessibility](https://www.gov.uk/service-manual/helping-people-to-use-your-service/testing-for-accessibility),
  GOV.UK Service Manual.
  Automated tools miss issues; combine them with manual keyboard, contrast,
  link text, and label checks, testing with screen readers and speech
  recognition, and research with disabled users.
  Checks: accessibility-08, accessibility-24, accessibility-25.
- [The WebAIM Million, 2026 report](https://webaim.org/projects/million/),
  WebAIM.
  95.9% of the top million home pages have detectable WCAG failures, 56.1 on
  average; the most common are low contrast (83.9%), missing alt (53.1%),
  missing labels (51%), empty links (46.3%), empty buttons (30.6%), and
  missing `lang` (13.5%). These set the order of the first Checks.
  Checks: accessibility-02, accessibility-04, accessibility-07,
  accessibility-10, accessibility-12.

## Patterns

- [ARIA Authoring Practices Guide: Read Me First](https://www.w3.org/WAI/ARIA/apg/practices/read-me-first/),
  W3C WAI.
  "No ARIA is better than bad ARIA": a role is a promise of behavior; the
  APG patterns define the keyboard behavior of dialogs, menus, tabs, and
  comboboxes.
  Checks: accessibility-08, accessibility-11.
- [prefers-reduced-motion](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion),
  MDN.
  The media feature reports the operating system setting to reduce
  non-essential motion; sites should honor it.
  Checks: accessibility-17.
- [Making Audio and Video Media Accessible](https://www.w3.org/WAI/media/av/),
  W3C WAI.
  Captions, transcripts, and audio description, how to produce them, and the
  need to review automatic captions.
  Checks: accessibility-18.

## Command-line tools

- [NO_COLOR](https://no-color.org/).
  CLI software that adds ANSI color by default should not add it when
  `NO_COLOR` is set to any non-empty value; config files and flags may
  override it.
  Checks: accessibility-20.
- [Command Line Interface Guidelines](https://clig.dev/).
  Disable color when a stream is not a TTY, `NO_COLOR` is set, `TERM=dumb`,
  or `--no-color` is passed; no animations when stdout is not a TTY; offer
  `--plain` output for tables.
  Checks: accessibility-20, accessibility-21.
- [Building a more accessible GitHub CLI](https://github.blog/engineering/user-experience/building-a-more-accessible-github-cli/),
  GitHub Blog, May 2025.
  Redrawn braille spinners and redrawing prompts confuse speech screen
  readers; GitHub replaced the spinner with a static text indicator, moved to
  a screen-reader-friendly prompter, and used the 4-bit ANSI palette so the
  terminal theme controls contrast.
  Checks: accessibility-20, accessibility-21.

## Law and conformance

- [Directive (EU) 2019/882, the European Accessibility Act](https://eur-lex.europa.eu/eli/dir/2019/882/oj/eng),
  EUR-Lex.
  Applies from 28 June 2025 to products and services including e-commerce,
  consumer banking, e-books, electronic communications, and passenger
  transport services; Article 4(5) exempts microenterprises providing
  services; Annex V requires published information on how a service meets the
  requirements.
  Checks: accessibility-26.
- [European Accessibility Act guidelines for microenterprises](https://www.ccpc.ie/business/enforcement/accessibility/european-accessibility-act-guidelines-for-microenterprises/),
  Competition and Consumer Protection Commission (Ireland).
  A microenterprise has fewer than 10 staff and annual turnover or balance
  sheet total of at most EUR 2 million; the exemption covers services only.
  Checks: accessibility-26.
- [European Accessibility Act](https://commission.europa.eu/strategy-and-policy/policies/justice-and-fundamental-rights/disability/union-equality-strategy-rights-persons-disabilities-2021-2030/european-accessibility-act_en),
  European Commission.
  Lists the covered products and services.
  Checks: accessibility-26.
- [ETSI EN 301 549](https://www.etsi.org/deliver/etsi_en/301500_301599/301549/04.01.00_20/en_301549v040100ev.pdf),
  ETSI, draft V4.1.0 (2025-11).
  The harmonised European standard: V3.2.1 (2021) maps to WCAG 2.1 AA for web
  (clause 9), documents (10), and software (11); V4.1 moves references to
  WCAG 2.2 and adds an EAA mapping. Whether V4.1 is cited in the Official
  Journal was not confirmed on the access date.
  Checks: accessibility-22, accessibility-26.
- [Developing an Accessibility Statement](https://www.w3.org/WAI/planning/statements/),
  W3C WAI.
  A statement includes contact information for reporting problems and is
  easy to find; the route is useful even where no statement is required.
  Checks: accessibility-23, accessibility-25.

## Books and other literature

- [What we found when we tested tools on the world's least-accessible webpage](https://accessibility.blog.gov.uk/2017/02/24/what-we-found-when-we-tested-tools-on-the-worlds-least-accessible-webpage/),
  Government Digital Service, 24 February 2017.
  Automated tools found only a minority of the planted barriers; a clean scan is not an accessible product.
  Checks: accessibility-01, 24.
- *A Web for Everyone: Designing Accessible User Experiences*, Sarah Horton and
  Whitney Quesenbery, Rosenfeld Media, 2014.
  Accessibility built into design and process with personas who have disabilities, not tested in at the end.
  Checks: accessibility-25, 27.
