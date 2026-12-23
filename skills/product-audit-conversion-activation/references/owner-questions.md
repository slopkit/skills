# Owner questions: product-audit-conversion-activation

Open Questions settle `unknown` Checks. Fix Context questions go to the grill
for failed Checks.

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
