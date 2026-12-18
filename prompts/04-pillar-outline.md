# 04 · Pillar Blog Outline (H1-H3)

> **Goal:** a ranking-focused skeleton - every heading has a job (match intent, win a
> featured snippet, answer a People-Also-Ask question, support a link, or drive an enquiry).

---

```text
{{paste prompt 00 first}}

CONTEXT
{{CLIENT_BRIEF}}
{{CLUSTER_PLAN}}   <- use the PILLAR row only
{{PEOPLE_ALSO_ASK}} <- questions the human collected (optional but better)

TASK
Create the full outline for the pillar page.

STRUCTURE REQUIREMENTS
1. H1 - contains the primary keyword; promises a benefit; <= 70 characters
   preferred; reads like a human headline, not a keyword string.
2. "Quick answer" block directly under the H1 (40-60 words) that answers the
   core query - this is the featured-snippet / AI-overview target.
3. H2 sequence that follows the reader's decision journey:
     understand the criteria -> see the options -> trust the provider
     -> know the cost drivers -> know how to book -> clear doubts (FAQ)
4. At least ONE H2 phrased as the primary keyword variant and ONE as a
   question; H3s only where a list of parallel items exists (criteria,
   services, steps) - never H3 for decoration.
5. A dedicated H2 for each supporting page of the cluster, written so the
   internal link reads as the reader's natural "tell me more".
6. A "Visit / book" H2 with local specifics from the brief
   (neighbourhood, how to book, who to ask for).
7. FAQ H2 with 6-10 H3 questions drawn from People-Also-Ask + the intent
   contracts; each answer budgeted at 40-80 words.
8. Closing H2 with a business-focused conclusion and the primary CTA.

FOR EVERY HEADING OUTPUT
  level | heading text | purpose (intent / snippet / link / trust / CTA) |
  keyword placement (primary / secondary / none) | word budget |
  evidence to use (from brief) | internal link target (slug) if any

EXTRAS
  - Total word budget (must match the cluster plan)
  - 3 title-tag options (<= 60 chars) + 2 meta-description options (<= 155)
  - Table / checklist / comparison opportunities (list 2-3)
  - "Do not say" list (claims the brief cannot support)

RULES
- No heading may be a bare keyword string.
- No two headings may be near-duplicates.
- Primary keyword appears in H1 and in at most 2 H2s.

OUTPUT FORMAT
Markdown outline with a table per H2 block, then the extras, then SELF-CHECK.
```

---

### How the sample pillar maps to this outline
[`clients/the-shvet-salon/content/pillar-best-salon-in-vadodara.md`](../clients/the-shvet-salon/content/pillar-best-salon-in-vadodara.md)
