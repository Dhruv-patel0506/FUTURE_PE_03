# 11 · QA Editor (independent second pass)

> **Goal:** audit a finished page against the brief and the SEO rules, and return *specific,
> line-level fixes* - not vague advice. Run this in a **fresh chat** so the editor has not seen the
> writer's reasoning.

---

```text
{{paste prompt 00 first}}

CONTEXT
{{CLIENT_BRIEF}}
{{DRAFT}}
PRIMARY_KEYWORD: {{PRIMARY_KEYWORD}}   INTENT: {{INTENT}}

TASK
Audit the page. Be strict. Quote the exact text you are criticising.

SCORECARD (0-5 each, with one-sentence justification)
 1. Intent match         - does the first screen deliver the intent contract?
 2. Factual integrity    - every claim traceable to the brief? List any
                           unsupported claim verbatim (prices, awards, stats,
                           guarantees, review numbers, medical claims).
 3. Helpfulness / depth  - would a reader who never converts still be helped?
 4. E-E-A-T signals      - first-hand specifics, honest limits, safety notes,
                           author/brand identity, verifiable pointers.
 5. On-page SEO          - primary keyword in H1, first 100 words, one H2, meta
                           title/description; no stuffing; heading hierarchy.
 6. Local SEO            - city/neighbourhood natural; NAP present; no thin
                           city-swap content.
 7. Structure & scan     - short paragraphs, headings answer questions, lists
                           and tables used well, quick-answer block present.
 8. Internal linking     - link rules from prompt 09 satisfied.
 9. Conversion           - one clear CTA, matches booking methods in brief,
                           CTA near the top and the end.
10. Voice & readability  - brand voice, Grade 7-9, no clichés, no hype.

OUTPUT
A. Scorecard table + total /50 (publish at >= 42 with zero factual-integrity
   failures)
B. FACT-CHECK LIST for the owner (every checkable claim, with the question to
   ask them)
C. FIX LIST - numbered, each: location | problem | exact replacement text
D. Keyword/heading audit table (placement of primary keyword)
E. Risks (YMYL-adjacent claims, legal, over-promising)
F. PASS / REVISE verdict

Do not rewrite the whole article. Output fixes only.
```

---

### Automated pre-check
Before running the LLM editor, run the deterministic linter:

```bash
python scripts/seo_lint.py clients/the-shvet-salon/content
```

It checks the mechanical rules (one H1, heading order, title/meta length, keyword placement,
internal links resolve, no leftover placeholders, FAQ present, word count within budget) so the
LLM pass can focus on judgement.
