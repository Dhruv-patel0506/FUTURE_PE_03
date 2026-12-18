# 09 · Internal Linking Engine

> **Goal:** wire the cluster so authority flows to the pillar, readers move to their next
> question, and every link is explainable.

---

```text
{{paste prompt 00 first}}

CONTEXT
{{CLIENT_BRIEF}}
{{ALL_PAGES}}   <- slug | title | primary keyword | intent for every page
{{DRAFT}}       <- the page to link (run once per page)

TASK
Insert internal links into the draft and produce a link ledger.

LINK RULES
1. Every supporting page links to the pillar ONCE in the first 40% of the body,
   anchor = a natural variant of the pillar's primary keyword
   (e.g. "best salon in Vadodara", "how to choose a Vadodara salon").
2. The pillar links to EVERY supporting page ONCE, inside the H2 section where
   that topic is discussed, anchor = descriptive phrase containing that page's
   primary keyword or a close variant.
3. Sideways links: max 2 per supporting page, only when the next question of the
   reader is the other page (e.g. balayage -> aftercare/hair botox).
4. Anchors are descriptive, 2-6 words, varied; never "click here" / "read more";
   never the exact same anchor to the same target twice on a page.
5. No link in the H1, in the quick-answer block or inside a FAQ answer's first
   sentence. Links in the conclusion allowed only to the CTA/booking target.
6. External links: only to authoritative, relevant sources if needed
   (manufacturer guidance, dermatology bodies). Open none by default.
7. Total internal links per page: pillar 6-9, supporting 3-5.

OUTPUT FORMAT
1. The draft with Markdown links added (relative path form:
   `[anchor](../supporting/<file>.md)` so links work on GitHub; the publishing
   script converts these to site URLs).
2. LINK LEDGER table: from | anchor text | to | reason (reader intent) | location
3. ORPHAN CHECK: confirm no page has zero inbound links
4. SELF-CHECK
```

---

### Sample ledger
See the table in [`clients/the-shvet-salon/research/content-cluster-plan.md`](../clients/the-shvet-salon/research/content-cluster-plan.md#link-plan).
