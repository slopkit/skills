---
name: product-audit-conversion-activation
description: Use when auditing what happens after someone decides to try a product, until first value — call to action targets, sign-up and waitlist forms, password, social login and captcha friction, email verification, checkout and test mode, tax and receipts, trial terms, transactional and welcome email deliverability, first run to the activation moment, install to first command, drop-off and re-engagement, cancel and account deletion paths, and the flow on a phone. Part of product-audit; also runs on its own.
license: EUPL-1.2
---

# Product audit: conversion and activation

This Category walks every primary path from the call to action to first
value, end to end, and checks that each hand-off works and costs the user as
little as possible: the form, the verification email, the waitlist answer, the
checkout, the welcome email, the first run, and the way out again (cancel,
delete). It owns the flow between its siblings. `positioning` owns the call to
action label and the pricing page (positioning-04, 11 to 13) and the contact
domain's mail records (positioning-24). `onboarding-docs` owns the docs, the
install steps, the quickstart, and the in-app screens (onboarding-docs-04, 06,
19 to 21). `analytics-feedback` owns defining and tracking activation and the
funnel (analytics-feedback-03, 05, 06). `trust-legal` owns whether terms,
privacy, and deletion are lawful. Cite their Findings as evidence; do not
repeat their Checks. Words follow `product-audit/GLOSSARY.md`; sources are in
[SOURCES.md](SOURCES.md).

## Inputs

- The Product Profile: type, hosted or distributed, stage, audience,
  repository path, public URLs (landing, pricing, sign-up, app, checkout),
  and the activation moment from `analytics-feedback-03` when known.
- On a re-run, the previous Findings for this Category; set `previousStatus`.
  On its own, build a short Profile first (see "On its own").

## Walking the flow

Read the flow first: routes, form components, auth config, email templates,
payment and webhook code. Then walk it live with `curl -sSL` and a headless
browser (`agent-browser`, Playwright) at 1280x800 and 375x812, stopping
before any submit that would create a real account, purchase, subscription, or
waitlist entry in production. Submit only when the owner allows it and gives a
test path: a staging host, a payment test mode, a test inbox or plus-address.
Never enter real card data. Record each step as `url` or `command` evidence and
the step count from the call to action to the activation moment.

## Checklist

| ID | Check | Applies to | How to verify |
|---|---|---|---|
| conversion-activation-01 | Every primary call to action (hero, nav, pricing plans, README badge or button) reaches a working first step that matches its label: no 404, no login wall before a sign-up, plan and campaign parameters carried through | public | `curl -sSIL -o /dev/null -w '%{http_code} %{url_effective}\n'` each target from `positioning-04`'s list; open each in the browser and name the first screen |
| conversion-activation-02 | No dead ends between steps: after verify, login, or payment the user returns to where they were going (return URL, chosen plan, invite), and every error page offers a way forward | hosted | Read auth and checkout redirect code (`redirect`, `returnTo`, `callbackUrl`, `success_url`, `cancel_url`); walk each hand-off you can reach safely |
| conversion-activation-03 | The sign-up or waitlist form is low friction: fewest fields, labels above inputs, required and optional marked, no repeated email or password field, `type` and `autocomplete` set, errors inline next to the field after leaving it | hosted; pre-launch with a waitlist | List every field and attribute from the form source or rendered HTML; count fields; trigger one validation error in the browser without submitting (Wroblewski, *Web Form Design*) |
| conversion-activation-04 | Password rules follow length, not composition: minimum 8 (15 when the password is the only factor), at least 64 allowed, spaces and paste allowed, rules shown before typing, a show-password toggle, a breached-password blocklist; or passwordless sign-in | hosted with passwords | Read the validation schema and auth provider config; grep for `onPaste`, `maxLength`, regexes requiring classes of characters |
| conversion-activation-05 | Sign-in options fit the audience (GitHub for developers, Google or Microsoft for business, SSO or SAML when sold to companies, passkeys where offered) and a second method with the same email links to one account rather than failing | hosted | Read the auth provider config and buttons; ask the owner what happens when a Google user later tries email and password |
| conversion-activation-06 | Bot protection does not stop humans: no text-transcription or puzzle captcha without a non-cognitive alternative; invisible or risk-based checks preferred; works on mobile and with assistive tech | hosted with a captcha | Grep for `recaptcha`, `hcaptcha`, `turnstile`, `friendlycaptcha`; read its mode; load the form at 375 px and note what is shown |
| conversion-activation-07 | Email verification arrives within a minute, lands in the inbox, its link works on another device and in a mobile mail app, can be resent, and does not block first value longer than the product needs | hosted with verification | Read the verification template, token expiry, and gating middleware; ask the owner for a delivery-time sample or a test inbox, and send to it only when allowed |
| conversion-activation-08 | After joining the waitlist, the page and a confirmation email say what happens next: when, how they will be contacted, and what they can do meanwhile; consent to marketing is a separate, unchecked choice | pre-launch, waitlist | Read the success state and email template; quote the next-step sentence; fail on a bare "Thanks!" |
| conversion-activation-09 | Transactional mail is sent from the product's own domain, and that sending domain passes SPF and DKIM aligned with the From address and has a DMARC record (contact mail is `positioning-24`) | hosted | Find the From address and provider in the mail config; `dig +short TXT <sending-domain>`, `dig +short TXT <selector>._domainkey.<domain>`, `dig +short TXT _dmarc.<domain>`; ask the owner for the raw headers of one real message (`Authentication-Results`) |
| conversion-activation-10 | Lifecycle and marketing mail carries one-click unsubscribe (`List-Unsubscribe` plus `List-Unsubscribe-Post`) and a visible link, and is kept apart from transactional mail (stream or subdomain) | hosted with lifecycle mail | Read the mail client setup and templates for the headers and the stream or sender split |
| conversion-activation-11 | A welcome email goes out right after sign-up, from an address a person can reply to, and names the one next step toward activation with a deep link | hosted | Read the template and its trigger; quote the subject and the call to action; `noreply@` with no other contact fails (Hulick, *The Elements of User Onboarding*) |
| conversion-activation-12 | Checkout runs in a test mode that mirrors live (same products, prices, tax, webhooks), and the whole paid path has been walked there, including a declined card and 3-D Secure | commercial with self-serve payment | Find test and live key handling in config (names only, never values); read webhook handlers; ask the owner when the test path was last walked and walk it when they give access |
| conversion-activation-13 | Checkout shows the total with tax or VAT, currency, and every fee before the pay button; offers payment methods the audience uses; collects a VAT ID and billing address for business buyers | commercial | Read the checkout config (`automatic_tax`, `tax_id_collection`, `payment_method_types`, Paddle or Lemon Squeezy settings); screenshot the test checkout; consumer prices in the EU must include VAT |
| conversion-activation-14 | After payment the buyer gets a receipt or invoice by email and a self-serve place to download invoices and change the card | commercial | Read receipt settings and webhook mail; look for a customer portal link in the app source |
| conversion-activation-15 | Trial and renewal terms are shown at the point of consent (length, card needed, price after, how to cancel), and a reminder is sent before the first charge or renewal | commercial with trials or subscriptions | Quote the sign-up or checkout text near the button; read scheduled jobs or billing webhooks for a trial-ending email (`trial_will_end`) |
| conversion-activation-16 | A new user can reach the activation moment in one sitting: the walk from first screen to the activation event has no missing step, broken state, or required outside help | hosted past idea stage | Walk it on the test path and count steps and minutes; otherwise trace routes from sign-up to the activation event's code; cite `onboarding-docs-19` for screen quality (Hulick, *The Elements of User Onboarding*) |
| conversion-activation-17 | The install command on the landing and README copies cleanly: the copy button holds exactly the command (no `$`, no prompt, no wrapped lines), and the package name exists on the registry | distributed | Read the copy button's source text; `npm view <pkg> name`, `pip index versions <pkg>`, `brew info <formula>` |
| conversion-activation-18 | After install, the first run tells the user the next command or the docs link, and the common first errors say how to fix them | distributed with a CLI or installer | Run `<cli>` with no args and `<cli> --help` in a scratch directory under the `onboarding-docs` install rules; read post-install scripts and first-run code (Hulick, *The Elements of User Onboarding*) |
| conversion-activation-19 | The owner knows where people leave this flow, step by step, with numbers, and has acted on the worst step | all past launch | Ask the owner for the funnel from `analytics-feedback-06` by step and the last change made because of it |
| conversion-activation-20 | Users who stall get a nudge: an email or in-app message for sign-ups that did not activate within a set time, and for abandoned checkouts, with an opt-out | hosted past launch | Read scheduled jobs and lifecycle tool config (Customer.io, Loops, Resend audiences, Intercom); ask the owner which triggers exist |
| conversion-activation-21 | Cancel and downgrade are self-serve, online when sign-up was online, reachable from account settings, no harder than signing up, and confirmed by email; in Germany a "Verträge hier kündigen" button | commercial with subscriptions | Trace the cancel route in the app or billing portal config; count steps and retention screens; lawfulness of terms goes to `trust-legal` |
| conversion-activation-22 | A user can delete their account themselves, or the path is documented; iOS apps offer deletion inside the app | hosted with accounts | Find a delete-account route or setting; for iOS, find it in the app source; data deletion law goes to `trust-legal` |
| conversion-activation-23 | No dark patterns in the flow: pre-checked add-ons or consent boxes, hidden fees added late, fake countdowns or scarcity, confirmshaming, a trial that converts silently | hosted, commercial | List each checkbox default, urgency element, and decline-button label from the source and screenshots; quote them |
| conversion-activation-24 | The whole flow completes on a phone: forms fit at 375 px, correct keyboards, autofill and wallet pay work, verification links open in the mobile browser or app, no desktop-only step | hosted | Walk the flow at 375x812; check `scrollWidth` against `innerWidth` on each step; note `inputmode` and `autocomplete` |
| conversion-activation-25 | Internal tools have a clear access path: how a new colleague requests access, who approves, how fast, and what they see first | internal | Ask the owner for the access request route; read the portal or README entry from `positioning-26` |
| conversion-activation-26 | The first-run screen shows progress toward activation and the next step (a checklist or an empty state with one call to action); a product tour is not the only guidance | products with a sign-up or first-run screen | Sign up as a new user and record the first screen. Fail on a blank screen, or when dismissing the tour leaves no visible next step. (Hulick, *The Elements of User Onboarding*) |

Pre-launch products usually mark 12 to 16 and 19 to 22 `na`. A trial that
charges without terms at consent (15) or a cancel maze (21) is `impact: high`.

## Beyond the checklist

The checklist is the floor. Use your own knowledge of conversion, growth, and
lifecycle email to look further: invite and team flows that break for the
second user, sales-led paths where "book a demo" waits days, plan upgrades
that lose data, locale or currency mismatches, a sign-up that fails in Safari,
magic links eaten by corporate link scanners, an app store listing that leads
to a web-only sign-up. Report each as `conversion-activation-x1`,
`conversion-activation-x2`, and so on, with the same evidence rules.

## Open Questions

- What is the activation moment, how long does a new user take to reach it,
  and which step loses the most people?
- Is there a staging host, a payment test mode, or a test inbox the audit may
  use, and which submits are allowed there?
- Which email provider sends transactional and lifecycle mail, from which
  addresses, and can you share the raw headers of one welcome email?
- What trial, renewal, refund, and cancel terms are promised, in which
  countries are paying users, and which lifecycle messages fire today?

## Fix Context

Ask only for Checks that failed:

- Walk me through what a new user does from the button on the landing page to
  the moment they first get value. Where have you seen people give up, and
  what did they say? (01, 02, 16, 19)
- Which parts of sign-up are fixed by security, compliance, or a provider
  (fields, verification, captcha, password rules), and who decided that? (03
  to 07)
- How is email sent today: provider, domains, who controls DNS, and who
  writes and approves templates? What has gone to spam before? (07 to 11, 20)
- How are payments set up: provider, test mode access, tax registration,
  invoice requirements, and who may change prices or checkout settings? (12 to
  15)
- What retention or cancel flow exists, and what would the business accept
  losing to make cancel one click? Who signs off on that? (21 to 23)
- How is the product installed and first run, and which platforms can a
  fixing agent test on? (17, 18)
- Which devices do users sign up on, and can an agent test on real phones
  or only an emulator? (24)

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

When run without the orchestrator:

1. Build a short Profile from the repository and public URLs: type, hosted or
   distributed, stage, audience, and every call to action. Ask what you cannot
   find, including a safe test path.
2. Ask the Goals: what the owner wants from new users in the next one to
   three months.
3. Walk the flow under the rules above and run every Check, plus your own `x`
   Findings.
4. Load the `grilling` skill (see `product-audit` for how to install it) and
   grill the Open Questions, then the Fix Context for every failed Check.
5. Print the JSON in the Return format, then one Fix Prompt built from
   `product-audit/fix-prompt-template.md`. Order broken hand-offs (01, 02,
   07, 09) before friction and polish.

Never change the product or submit real sign-ups during the audit.
