# Owner questions: product-audit-performance

Open Questions settle `unknown` Checks. Fix Context questions go to the grill
for failed Checks.

## Open Questions

Typical facts only the owner has:

- Is there a CrUX API or PageSpeed Insights key, or access to the Search
  Console Core Web Vitals report? Where is it stored?
- Which routes matter most to users and revenue, and how can an agent reach
  the ones behind login?
- Where do real-user performance numbers and API latency dashboards live, and
  what targets were set?
- Which regions and devices do most users come from?
- Which third-party scripts are contractually or commercially required?

## Fix Context

Ask a question only when a Check it names failed. Ask open-ended:

- Walk me through how a page reaches the user today: framework, rendering
  mode, build, hosting, CDN, and who can change each. (01 to 05, 08, 12)
- What do you already know about the slow parts, what has been tried, and
  what happened to the numbers after? (01 to 05, 17, 18)
- How are images, fonts, and other static assets produced and served, and
  who owns the design that decides them? (07, 09 to 11)
- Who added each third-party script, what does it pay for, and who must sign
  off before one is removed, delayed, or replaced? (13)
- How do headers and caching get set (framework, proxy, CDN rules), and what
  must never be cached? (06, 07, 14)
- What does CI look like, how long may it take, and how would the team want
  to hear that a change made things slower? (15, 16)
- How is the API deployed and observed, which endpoints carry the most
  traffic, and what latency do clients or contracts expect? (17)
- How is the CLI or package built and published, which dependencies are
  load-bearing, and what would break for users if the entry point changed?
  (18 to 20)
- Which moments in the app do users complain about waiting for, and how does
  the UI handle a slow or failed save today? (21)
