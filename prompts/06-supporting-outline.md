# 06 · Supporting Blog Outlines (cluster spokes)

> **Goal:** one tight outline per supporting page. Each supports the pillar, targets one
> specific query, and nudges the reader to one next step.

---

```text
{{paste prompt 00 first}}

CONTEXT
{{CLIENT_BRIEF}}
{{CLUSTER_PLAN}}
PAGE: {{SLUG}} | PRIMARY: {{PRIMARY_KEYWORD}} | SECONDARY: {{SECONDARY_KEYWORDS}}
INTENT: {{INTENT}} | INTENT_CONTRACT: {{INTENT_CONTRACT}}
PEOPLE_ALSO_ASK: {{PEOPLE_ALSO_ASK}}

TASK
Produce the outline for this one supporting page.

PATTERN BY INTENT
  INFO  -> definition/answer first, how it works, who it suits / doesn't, risks
           and safety, aftercare or next steps, FAQ.
  COMM  -> decision criteria, comparison table, cost drivers (no invented
           prices), how to evaluate providers, what we do, FAQ.
  TRANS -> who it's for, what's included, step-by-step process, what to bring,
           how to book, FAQ, strong CTA near the top AND the bottom.

REQUIREMENTS
1. H1 with the primary keyword + a benefit; <= 70 chars preferred.
2. 40-60 word "quick answer" directly under the H1.
3. 5-8 H2s; H3s only for parallel items. Include 1 question-style H2 and the
   primary keyword in one H2.
4. One H2 titled for the pillar relationship (e.g. "How this fits into choosing
   the best salon in <city>") so the pillar link is contextual.
5. 4-6 FAQ questions (from People-Also-Ask).
6. Pre-assign: link to pillar (1), sideways links (<= 2), CTA (1 primary).
7. Word budget per H2; total must meet the cluster plan.

OUTPUT FORMAT
Same table-per-heading format as prompt 04, then title-tag + meta options,
then the "Do not say" list, then SELF-CHECK.
```
