# 03 · Pre-publish quality checklist

Use for every page. Items marked 🤖 are enforced by [`scripts/seo_lint.py`](../scripts/seo_lint.py);
items marked 🧑 need a human.

## A. Intent & usefulness
- [ ] 🧑 The first screen delivers the page's *intent contract* (answer, not preamble).
- [ ] 🤖 A 40-60 word quick-answer block sits directly under the H1 (no links inside it).
- [ ] 🧑 A reader who never converts would still feel helped.
- [ ] 🧑 The page is clearly different from every other page in the cluster (one keyword → one page).

## B. On-page SEO
- [ ] 🤖 Title ≤ 60 characters, contains primary keyword, unique in the cluster.
- [ ] 🤖 Meta description 120-160 characters, contains primary keyword, unique, no double quotes.
- [ ] 🤖 One H1 containing the primary keyword; no skipped heading levels; no duplicate H2s.
- [ ] 🤖 Primary keyword in the first 100 words and in at least one H2.
- [ ] 🤖 Keyword density below the stuffing threshold.
- [ ] 🤖 FAQ section with ≥ 4 question headings, answers 25-90 words.
- [ ] 🤖 Word count within the page's target range.
- [ ] 🧑 Slug short and keyword-based; URL pattern matches the site.
- [ ] 🧑 Images: descriptive file names and alt text, compressed, no text-only screenshots.

## C. Internal links
- [ ] 🤖 Spoke → pillar exactly once, in the first 40% of the page.
- [ ] 🤖 Pillar → each spoke exactly once.
- [ ] 🤖 ≤ 2 sideways links; no "click here"; no links in H1 or quick answer.
- [ ] 🤖 Every relative link and `#anchor` resolves; no orphans.

## D. Local SEO
- [ ] 🧑 City in H1/title and first paragraph; neighbourhood in the "visit/book" block.
- [ ] 🧑 Local mentions are natural (no suburb lists, no city-swap duplicates).
- [ ] 🤖 Phone CTA present in the closing section; 🧑 NAP identical to Google Business Profile.
- [ ] 🧑 JSON-LD generated and added (`scripts/build_schema.py`).

## E. Integrity & safety
- [ ] 🤖 No placeholders (`TODO`, `[VERIFY`, `NEEDS-FACT`, `{{ }}`).
- [ ] 🤖 No prices when the brief forbids them; no banned words.
- [ ] 🧑 Every award/credential is attributed to the business's own statement (or an independent source).
- [ ] 🧑 Chemical/colour/skin content includes patch-test / consultation / aftercare language.
- [ ] 🧑 No medical claims; no guarantees; no unconsented client photos or testimonials.
- [ ] 🧑 Owner has signed off the [facts-to-verify list](06-facts-to-verify.md).

## F. Conversion
- [ ] 🧑 One primary CTA (call / DM / booking link), repeated near the end; secondary CTA optional.
- [ ] 🧑 UTM-tagged links in place (`utm_source=blog&utm_medium=seo&utm_campaign=<slug>`).
- [ ] 🧑 Rate-card / booking links work on mobile.

## G. After publishing
- [ ] Submit URL in Google Search Console; confirm it is indexed.
- [ ] Add to the Linktree and Google Business Profile post.
- [ ] Add internal links *from* any existing site pages.
- [ ] Calendar a review at 4, 8 and 12 weeks (see the [measurement plan](../clients/the-shvet-salon/research/content-cluster-plan.md#6--measurement-plan)).
- [ ] Set `last_reviewed` in the front matter whenever facts are rechecked.
