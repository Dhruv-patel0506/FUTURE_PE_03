# 10 · Meta, Snippet & Schema Package

> **Goal:** the on-SERP "ad copy" (title + description), social previews, FAQ block and
> structured-data fields for each page.

---

```text
{{paste prompt 00 first}}

CONTEXT
{{CLIENT_BRIEF}}
{{DRAFT}}
PRIMARY_KEYWORD: {{PRIMARY_KEYWORD}}   INTENT: {{INTENT}}

TASK
Produce the SEO package for this page.

1. TITLE TAG - 3 options, each <= 60 characters, primary keyword near the front,
   one benefit or differentiator, brand last (optional if it breaks the limit).
   Mark the recommended option and say why (CTR logic).
2. META DESCRIPTION - 2 options, 120-158 characters, contains the primary
   keyword once, states the benefit, ends with a soft CTA. No quotation marks
   (Google truncates them badly), no keyword lists.
3. SLUG - lowercase, hyphenated, <= 5 words, primary keyword, no dates/stop words.
4. OPEN GRAPH / SOCIAL - og:title (<= 60), og:description (<= 110), suggested
   image concept (text for a designer; no fabricated photos).
5. IMAGE ALT TEXT - for 3 suggested images; describe the image first, add the
   keyword only if it truly describes the image.
6. FAQ BLOCK - 4-8 Q&As taken from the draft or People-Also-Ask; answers 40-80
   words; plain text (no links) so they can be reused in schema.
7. STRUCTURED DATA PLAN - which JSON-LD types apply and which fields come from the
   brief: `BlogPosting` (+ author/publisher/datePublished), `BreadcrumbList`,
   `FAQPage`, and a sitewide `HairSalon`/`LocalBusiness` (or the correct
   type for the industry).
   NOTE: Google now shows FAQ rich results only for a limited set of sites;
   keep the FAQPage markup because it is valid and clarifies content, but do not
   promise a rich result to the client.
8. SNIPPET TARGETS - which paragraph/list/table is built to win a featured
   snippet, and the exact query it targets.

RULES
- Never put a claim in meta text that the page doesn't deliver.
- Titles must be unique across the cluster; descriptions too.

OUTPUT FORMAT
Markdown sections matching the numbered items + SELF-CHECK.
```

---

The repository also generates the JSON-LD automatically from each article's front matter and FAQ
section:

```bash
python scripts/build_schema.py clients/the-shvet-salon
```
