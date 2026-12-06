# Product Audit

The vocabulary of a product audit: finding what a product still lacks and
turning it into prioritized work for agents.

## The audit

**Run**:
One pass of the product audit over one product, from Product Profile to Action
Plan.
_Avoid_: session, scan

**Product Profile**:
What the product is: its type (open source, commercial, internal, hybrid),
whether it is hosted, distributed, or both,
stage, audience, repository, and public URLs.
_Avoid_: project info, context

**Goals**:
What the owner wants from the product in the next one to three months, with
hard dates and what is out of scope.
_Avoid_: objectives, OKRs

**Category**:
One area of a product's readiness that a single category skill audits, such as
SEO or community.
_Avoid_: section, area, domain

**Check**:
One concrete question a Category asks of a product, with the Product Profiles
it applies to.
_Avoid_: rule, test, item

**Finding**:
The result of one Check on one product: pass, fail, not applicable, or unknown,
with its evidence.
_Avoid_: issue, result

**Open Question**:
Something a Check needs that only the owner can answer or supply.
_Avoid_: blocker, gap

**Accepted Unknown**:
An Open Question the owner chose to leave unanswered; it becomes a verify item
in the Action Plan.
_Avoid_: skipped, ignored

**Complete**:
A Run is Complete when every applicable Check is pass, fail, not applicable, or
an Accepted Unknown.

## The output

**Action Plan**:
The prioritized list of Prompts a Run produces.
_Avoid_: todo list, roadmap, backlog

**Prompt**:
A self-contained instruction a fresh agent can carry out as one change, with
its goal, place, constraints, and acceptance check.
_Avoid_: task, ticket, action item

**Fix Prompt**:
The single Prompt for one Category that holds all its failed items in priority
order, with the Fix Context an agent needs to fix them.
_Avoid_: category prompt, fix list

**Fix Context**:
What the owner told the grill about how a Category's failures can be fixed:
access, accounts, tools, people, and constraints.
_Avoid_: credentials, setup info

**Meta-Prompt**:
A Prompt for an orchestrating agent that works through the whole Action Plan.
_Avoid_: master prompt, orchestrator prompt

**Report**:
The rich HTML document a Run writes, holding the Profile, Goals, Findings, and
Action Plan.
_Avoid_: dashboard, output

**Run Checklist**:
The ordered list of steps the orchestrating agent ticks off during a Run so no
Category or phase is lost.
_Avoid_: progress file, tracker
