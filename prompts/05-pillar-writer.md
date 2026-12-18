# 05 · Pillar Blog Writer (long-form)

> **Goal:** turn the approved outline into a 2,500-3,200 word, human-sounding, trustworthy pillar
> article that earns rankings *and* enquiries.

---

```text
{{paste prompt 00 first}}

CONTEXT
{{CLIENT_BRIEF}}
{{OUTLINE}}              <- approved output of prompt 04
{{ALL_PAGES}}            <- slugs + titles of the supporting pages (for links)
PRIMARY_KEYWORD: {{PRIMARY_KEYWORD}}
SECONDARY_KEYWORDS: {{SECONDARY_KEYWORDS}}
INTENT: {{INTENT}}
TARGET_WORDS: {{TARGET_WORDS}}

TASK
Write the full article, following the outline exactly (same headings, same order).

WRITING STANDARD
OPENING (first 100 words)
  - Name the reader's situation in one sentence.
  - Contain the primary keyword once, naturally.
  - Give the "quick answer" block, then promise what the page will help them do.
BODY
  - Each H2 starts with the direct answer, then the detail.
  - Use first-hand, business-specific detail from the brief (services, training,
    process, location) instead of generic filler. If the brief lacks a fact,
    teach the reader how to check it themselves ("ask to see the rate card").
  - Include: one checklist, one comparison table or "what to ask" list, and
    one short "what to expect at your first visit" walkthrough.
  - Mention safety (patch test, consultation, aftercare) wherever chemical,
    colour or skin treatments are discussed.
  - Add the supporting-page links where the outline says (descriptive anchor
    text, never "click here").
LOCAL
  - City in the H1 and first paragraph; neighbourhood in a dedicated "Visit"
    section; nearby areas only where a real customer would mention them.
TRUST
  - Say plainly what the business does well AND who it may not be right for.
  - Credit awards/claims as the business's own statements unless the brief
    gives an independent source.
CONCLUSION
  - 3-4 sentences recapping the decision criteria, then ONE primary CTA with the
    booking method(s) from the brief.

STYLE
  - Reading level Grade 7-9; sentences <= 22 words on average; paragraphs 1-3
    sentences; use "you". Spelling locale: {{spelling_locale}}.
  - No clichés ("in today's world", "game-changer", "look no further").
  - No superlatives without evidence; "best" appears only as the keyword and
    in the criteria framing, never as an unsupported brag.

OUTPUT FORMAT
1. YAML front matter: title, meta_description, slug, primary_keyword,
   secondary_keywords, intent, page_type: pillar, target_words, last_reviewed,
   cta, internal_links_out (list of slugs)
2. The article in Markdown (one H1)
3. FAQ section as H3 questions with direct answers
4. SELF-CHECK (word count, keyword placements, links used, NEEDS-FACT items)
```

---

### Sample output
[`clients/the-shvet-salon/content/pillar-best-salon-in-vadodara.md`](../clients/the-shvet-salon/content/pillar-best-salon-in-vadodara.md)
