# Owner questions: product-audit-accessibility

Open Questions settle `unknown` Checks. Fix Context questions go to the grill
for failed Checks.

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
