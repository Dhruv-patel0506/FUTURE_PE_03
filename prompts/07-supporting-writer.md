# 07 · Supporting Blog Writer

> **Goal:** a focused 1,200-1,800 word article that fully answers one query, proves the
> business's expertise, and links back to the pillar.

---

```text
{{paste prompt 00 first}}

CONTEXT
{{CLIENT_BRIEF}}
{{OUTLINE}}         <- approved output of prompt 06
{{ALL_PAGES}}
PRIMARY_KEYWORD: {{PRIMARY_KEYWORD}}
SECONDARY_KEYWORDS: {{SECONDARY_KEYWORDS}}
INTENT: {{INTENT}}
TARGET_WORDS: {{TARGET_WORDS}}

TASK
Write the full article, same headings and order as the outline.

RULES SPECIFIC TO SUPPORTING PAGES
- Answer the query completely on THIS page. A reader who never clicks onward must
  still feel helped.
- Open with the quick answer (40-60 words), then expand. No throat-clearing.
- Teach something concrete: a process, a decision rule, a checklist, a
  "myth vs fact" box, a comparison table. Generic descriptions are not enough.
- Show the business's way of doing it using ONLY facts from the brief; for
  anything else, tell the reader what to ask a provider (this builds trust and
  avoids invented claims).
- Safety/aftercare and "who this is not for" are mandatory for chemical, colour,
  skin and medical-adjacent topics.
- Cost topics: explain the factors that change price; never state a price the
  brief doesn't contain; point to the rate card/booking method.
- Link to the pillar once, early-to-mid, with natural anchor text; add at most
  two sideways links where the reader's next question is the other page.
- Close with the single CTA from the cluster plan.

OUTPUT FORMAT
YAML front matter (title, meta_description, slug, primary_keyword,
secondary_keywords, intent, page_type: supporting, target_words, last_reviewed,
cta, internal_links_out) -> article -> FAQ as H3s -> SELF-CHECK.
```
