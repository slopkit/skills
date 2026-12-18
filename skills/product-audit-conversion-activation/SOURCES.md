# Sources

The research behind the `product-audit-conversion-activation` Checks. All
sources were accessed on 2026-12-06. They are background, not rules; the
product's own Goals and facts come first.

## Activation and time to value

- [How to determine your activation metric](https://www.lennysnewsletter.com/p/how-to-determine-your-activation),
  Lenny Rachitsky, Lenny's Newsletter, November 8, 2022. Find candidate "aha"
  moments in usage data, check that retention rises when users reach them,
  then test causality; a good activation metric causes retention. Required
  setup steps such as importing data come before it. Checks:
  conversion-activation-16, 19.
- [What is a good activation rate](https://www.lennysnewsletter.com/p/what-is-a-good-activation-rate),
  Lenny Rachitsky, Lenny's Newsletter. Benchmarks from 500+ products put the
  median activation rate around 25 percent; removing onboarding obstacles to
  shorten time to value is a main lever. Figures read through secondary
  summaries; the post is partly paywalled. Checks: conversion-activation-16, 19.
- [Define user activation moments](https://www.reforge.com/guides/define-customer-activation-moments),
  Reforge. Activation has a setup moment, an aha moment, and a habit moment;
  map the funnel to them and work backward from the habit. Getting access is
  part of setup. Read through the search summary; the page body did not
  load. Checks: conversion-activation-16, 19, 20, 25.
- [Bowling Alley Framework](https://productled.com/bowling-alley-framework),
  Wes Bush, ProductLed. Close the gap between sign-up and the promised
  outcome with a straight-line path to the first win, product bumpers in the
  app, and conversational bumpers (lifecycle email and messages) that bring
  stalled users back. A broken install command or a slow access request is
  a gutter on that path. Checks: conversion-activation-02, 11, 16, 17, 20, 25.

## Forms, sign-up, and sign-in

- [A Checklist for Registration and Login Forms on Mobile](https://www.nngroup.com/articles/checklist-registration-login/),
  Raluca Budiu, Nielsen Norman Group, June 4, 2017. Keep login optional where
  possible, explain the gain, offer social login, ask for the minimum, show
  the password and its rules up front, do not repeat fields, avoid mandatory
  email confirmation. Checks: conversion-activation-03, 04, 05, 07, 24.
- [Website Forms Usability: Top 10 Recommendations](https://www.nngroup.com/articles/web-form-design/)
  and [10 Design Guidelines for Reporting Errors in Forms](https://www.nngroup.com/articles/errors-forms-design-guidelines/),
  Nielsen Norman Group. Labels above fields, required and optional marked,
  few optional fields, errors next to the field, validated after the user
  leaves it, never by color alone. Checks: conversion-activation-03.
- [Login Walls](https://www.nngroup.com/videos/login-walls/), Nielsen Norman
  Group. Demanding an account before access is rarely justified; people
  leave rather than climb the wall. Checks: conversion-activation-01, 07.
- [SP 800-63B-4, Authenticators, 3.1.1.2 Password Verifiers](https://pages.nist.gov/800-63-4/sp800-63b/authenticators),
  NIST, final July 2025. Minimum 15 characters for a password used alone, 8
  inside multi-factor; accept at least 64; no composition rules; check a
  blocklist; allow password managers, autofill, and paste; offer show
  password. Checks: conversion-activation-04.
- [Avoid Complex Password-Creation Requirements](https://baymard.com/research-articles/password-requirements-and-password-reset),
  Baymard Institute. 82 percent of benchmarked sites have needlessly complex
  rules; password resets alone caused up to 19 percent checkout abandonment;
  state rules up front and require only a minimum length. Checks:
  conversion-activation-04.
- [Understanding SC 3.3.8 Accessible Authentication (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/accessible-authentication-minimum.html),
  W3C WAI, WCAG 2.2. No cognitive test (recall, transcription, puzzles) at
  login without an alternative; blocking paste or autofill fails; text and
  math captchas need a non-cognitive alternative. Checks:
  conversion-activation-04, 06.

## Checkout, payments, and tax

- [Cart Abandonment Rate statistics](https://baymard.com/blog/cart-abandonment-rate),
  Baymard Institute, updated October 28, 2026. Average abandonment 70.22
  percent; top reasons: extra costs (40), forced account (18), too long or
  complicated (17), total not visible up front (12), too few payment methods
  (9). Checks: conversion-activation-03, 13, 23.
- [Checkout flow average form fields](https://baymard.com/blog/checkout-flow-average-form-fields),
  Baymard Institute. Average checkout had 11.3 fields in 2024 where 8 would
  do; field count hurts usability more than step count. Checks:
  conversion-activation-03, 13.
- [Testing](https://docs.stripe.com/testing) and
  [Test your Billing integration](https://docs.stripe.com/billing/testing),
  Stripe. Test keys and test cards, declines, 3-D Secure, disputes, location
  simulation in Checkout; keep real data out of sandboxes. Checks:
  conversion-activation-12.
- [Collect taxes in Checkout](https://docs.stripe.com/payments/checkout/taxes)
  and [Email receipts and paid invoices](https://docs.stripe.com/payments/checkout/receipts),
  Stripe. Automatic tax, inclusive versus exclusive tax behavior, tax ID
  collection; receipts are sent only when enabled or `receipt_email` is set.
  Checks: conversion-activation-13, 14.
- [Pricing, payments and price discrimination in the EU](https://europa.eu/youreurope/citizens/consumers/shopping/pricing-payments/index_en.htm),
  Your Europe, European Union. Consumers must see a clear total price with
  all taxes and charges before buying; card surcharges are generally barred.
  Checks: conversion-activation-13, 23.

## Email deliverability

- [Email sender guidelines](https://support.google.com/mail/answer/81126) and
  [Email sender guidelines FAQ](https://support.google.com/mail/answer/14229414),
  Google. All senders need SPF or DKIM; bulk senders (about 5,000 a day to
  Gmail) need SPF, DKIM, and DMARC with the From domain aligned, TLS, and
  one-click unsubscribe for marketing mail; transactional mail is exempt from
  unsubscribe. Checks: conversion-activation-07, 09, 10, 11.
- [Sender best practices](https://senders.yahooinc.com/best-practices),
  Yahoo. DMARC at least `p=none` for bulk senders, SPF and DKIM, RFC 8058
  one-click unsubscribe honored within two days, complaint rate under 0.3
  percent, confirmed opt-in and no pre-checked boxes. Checks:
  conversion-activation-08, 09, 10.

## Command-line first run

- [Command Line Interface Guidelines](https://clig.dev/). Show concise help
  when run without arguments, suggest the next command to run, and keep
  success output short and useful; examples must run as shown. Checks:
  conversion-activation-17, 18.

## Cancellation, deletion, and dark patterns

- [FTC restarts negative option rulemaking after Eighth Circuit vacatur](https://gibsondunn.com/ftc-restarts-negative-option-rulemaking-after-eighth-circuit-vacatur-enforcement-under-rosca-continues/),
  Gibson Dunn, February 27, 2026, updated March 11, 2026. The FTC
  click-to-cancel rule was vacated in July 2025; the FTC opened a new ANPRM in
  March 2026; ROSCA still requires clear terms before billing, express
  informed consent, and a simple way to stop charges, and the FTC keeps
  enforcing it. No final new rule was found as of this date. Checks:
  conversion-activation-15, 21.
- [Bringing Dark Patterns to Light](https://www.ftc.gov/system/files/ftc_gov/pdf/P214800%20Dark%20Patterns%20Report%209.14.2022%20-%20FINAL.pdf),
  FTC staff report, September 2022. Names hidden fees, buried recurring
  terms, pre-checked boxes, and cancel mazes (ABCMouse: six to nine screens);
  cancel should be at least as easy as sign-up. Checks:
  conversion-activation-15, 21, 23.
- [EU targets subscription traps, addictive design and hidden fees](https://www.euronews.com/2026/11/11/eu-targets-subscription-traps-addictive-design-and-hidden-fees-with-new-digital-rules),
  Euronews, November 11, 2026. The Commission proposed the Digital Fairness
  Act: easier online cancellation, reminders before a free trial turns paid,
  conscious consent to renewals, and a ban on dark patterns. A proposal, not
  yet law. Checks: conversion-activation-15, 21, 23.
- [§ 312k BGB](https://www.gesetze-im-internet.de/bgb/__312k.html), German
  Civil Code. Websites selling consumer subscriptions need a permanently
  reachable "Verträge hier kündigen" button, a confirmation page with a
  "jetzt kündigen" button, and an immediate confirmation in text form.
  Checks: conversion-activation-21.
- [App Review Guidelines 5.1.1(v)](https://developer.apple.com/app-store/review/guidelines/#5.1.1v),
  Apple. Apps that support account creation must let users start account
  deletion inside the app. Checks: conversion-activation-22.

## Books and other literature

- *Web Form Design: Filling in the Blanks*, Luke Wroblewski, Rosenfeld Media, 2008.
  Label placement, field count, and inline validation in forms.
  Checks: conversion-activation-03.
- [*The Elements of User Onboarding*](https://www.useronboard.com/), Samuel Hulick, 2014.
  Onboarding as the path to the first success, with progress and a next step rather than a tour.
  Checks: conversion-activation-11, 16, 18, 26.
