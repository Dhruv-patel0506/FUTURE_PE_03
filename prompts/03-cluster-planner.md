# 03 · Content Cluster Planner (pillar + supporting)

> **Goal:** decide *which* pages to build, *what each one targets*, and *how they link*.
> This is the step that separates "a pile of blogs" from a ranking-focused content system.

---

```text
{{paste prompt 00 first}}

CONTEXT
{{CLIENT_BRIEF}}
{{KEYWORD_MAP}}   <- the human-validated output of prompt 02

TASK
Design a topic cluster: ONE pillar page and 3-5 supporting pages (default 5).

SELECTION LOGIC
PILLAR  = the broad, high-value query that a first-time local customer would
          type when choosing a provider (usually "best <business type> in
          <city>" or "<service> in <city>"). It must be able to link out to
          every supporting page naturally.
SUPPORTING PAGES = one each for:
  - the business's strongest provable specialism (highest ability-to-win)
  - the most common "is it safe / does it work / what is it" question
  - a seasonal or event-driven revenue driver
  - a problem-specific searcher (e.g. a hair type, a skin concern)
  - a secondary revenue stream (e.g. training, memberships, packages)
Reject any page whose primary keyword is the same intent as another page.

FOR EACH PAGE OUTPUT
  slug | working title | primary keyword | 3-5 secondary keywords | intent |
  intent contract | target reader | target word count | business goal |
  primary CTA | why this page exists (the gap it fills) | proof points from
  the brief it can use | facts it must NOT claim

THEN OUTPUT
A. HUB-AND-SPOKE LINK PLAN
   - Pillar -> every supporting page (descriptive anchor, in a relevant section)
   - Every supporting page -> pillar (anchor = pillar's primary keyword variant)
   - Supporting <-> supporting ONLY where the reader's next question is the
     other page (max 2 sideways links per page)
   - A Mermaid flowchart of the cluster
B. CANNIBALISATION CHECK  - confirm no two pages share a primary keyword/intent
C. PUBLISHING ORDER       - which page first and why (usually: supporting pages
                            with the strongest proof first, pillar once 2+
                            spokes are live, or pillar first if the site has
                            nothing - state your choice)
D. MEASUREMENT PLAN       - per page: the 2-3 metrics that prove it works
                            (impressions/clicks for primary keyword in Search
                            Console, Google Business Profile calls/directions,
                            DMs or form fills tagged with UTM)
E. BACKLOG                - 8-10 next-wave topics for the following quarter

RULES
- Every page must be justified by a real business outcome in the brief.
- Word counts follow intent: INFO guides 1,200-1,800; pillar 2,500-3,200;
  TRANS pages shorter and scannable. Never pad to hit a number.

OUTPUT FORMAT
Markdown tables + one Mermaid diagram + SELF-CHECK.
```

---

### Output for the sample client
[`clients/the-shvet-salon/research/content-cluster-plan.md`](../clients/the-shvet-salon/research/content-cluster-plan.md)
