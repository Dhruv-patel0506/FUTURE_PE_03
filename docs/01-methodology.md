# 01 · Methodology - how this content system works

## The idea in one paragraph

Agencies don't publish random blogs. They pick **one pillar topic** a customer searches when choosing a
provider, surround it with **supporting pages** that each answer one specific question, and **link them
together** so search engines (and readers) see the business as the obvious authority on the topic. This
repository turns that workflow into a **reusable prompt chain** plus **verification scripts**, and proves it
on a real business: [The Shvet Salon & Academy](https://www.instagram.com/theshvetsalon/), Nizampura, Vadodara.

## 1. Topic clusters (pillar + spokes)

```mermaid
flowchart LR
    subgraph Cluster
      P(("PILLAR<br/>broad, high-value,<br/>choosing a provider"))
      S1[Spoke: strongest specialism]
      S2[Spoke: safety / how it works]
      S3[Spoke: seasonal revenue driver]
      S4[Spoke: problem-specific]
      S5[Spoke: secondary revenue]
    end
    P <--> S1 & S2 & S3 & S4 & S5
```

| Page | Job | Typical intent | Length |
|---|---|---|---|
| **Pillar** | Win the broad local query; guide the decision; route readers to spokes | Commercial + local | 2,800-3,200 words |
| **Spoke** | Win one specific query completely; prove expertise; push back to the pillar | Informational / commercial / transactional | 1,300-1,800 words |

**One keyword → one page.** If two pages could rank for the same query, they cannibalise each other;
the cluster plan checks this explicitly.

## 2. Search intent comes first

| Intent | The searcher wants… | Page pattern |
|---|---|---|
| Informational | to understand | Direct answer → how it works → risks → next step |
| Commercial investigation | to compare / choose | Criteria → comparison table → cost drivers → proof |
| Transactional | to book / enrol | Who it's for → process → how to book (CTA top and bottom) |
| Navigational | this specific business | Clear NAP + booking links (GBP, Linktree, site) |
| Local | a provider nearby | Location, map-pack signals, "how to find / book" |

Every outline starts from an **intent contract** - one sentence describing what the searcher must see on the
first screen - and every article opens with a 40-60 word **quick answer** to serve featured snippets and
AI-generated summaries.

## 3. Helpful, trustworthy content (E-E-A-T in practice)

Search engines reward content that is *created for people*. The prompts enforce this with concrete
behaviours, not slogans:

| Principle | How the prompts force it |
|---|---|
| **Experience** | Use the business's *real* services, process and training; where facts are missing, teach the reader how to check |
| **Expertise** | Explain *why* (e.g. dark hair lifts through warm tones; curls shrink) - not just *what* |
| **Authoritativeness** | Credit awards as the business's own statements; link cluster pages logically |
| **Trust** | No invented prices, ratings or guarantees; safety, patch-test and "who this isn't for" sections; clear contact + booking path |
| **Helpfulness** | Each page fully answers its query even if the reader never converts |

Beauty content is adjacent to health ("Your Money or Your Life" territory) - hence mandatory safety notes
for chemical, colour and skin services and no medical claims.

## 4. On-page SEO rules (all machine-checked)

- Primary keyword in: title tag, meta description, H1, first 100 words, ≥ 1 H2 - **placement, not density**.
- Title ≤ 60 characters; meta description 120-160; slug short and keyword-based.
- One H1; no skipped heading levels; descriptive H2/H3s; question-style headings for snippets.
- Quick-answer block under the H1; FAQ section (4-8 Q&As, 25-90 word answers).
- Internal links: spoke → pillar once (first 40%); pillar → every spoke once; ≤ 2 sideways links; descriptive anchors; no orphans.
- No stuffing (density cap), no placeholder text, no prices when the brief forbids them, no banned words.

Run them: `python scripts/seo_lint.py clients/<client>/content`.

## 5. Local SEO

Local search is decided by **relevance, distance and prominence**. Content can only influence relevance and
prominence, so the playbook has two layers:

1. **On-page** ([prompt 08](../prompts/08-local-seo-adaptation.md)): city, neighbourhood, service+location
   pairs, NAP block, local context, local CTA, `HairSalon` structured data.
2. **Off-page** ([local SEO playbook](04-local-seo-playbook.md)): Google Business Profile, reviews, citations,
   photos, Q&A, UTM tracking.

## 6. What this project deliberately does **not** do

| Not done | Why |
|---|---|
| Quote search volumes / keyword difficulty | They cannot be measured from this environment; invented numbers would mislead the client. A validation protocol is provided instead. |
| Publish prices, hours, ratings, reviews | None are in the salon's public profile; the content teaches *how to check* instead. |
| Use competitors' names or attack them | Not necessary, and risky. |
| Promise rankings | Rankings depend on site authority, competition and time; the plan defines leading indicators instead. |
| Keyword-stuff city names | Hurts readability and can look spammy; local signals are placed where a local would say them. |

## 7. Measuring success

Leading indicators (4-8 weeks): impressions and average position in Google Search Console for each page's
primary keyword; indexing status; Google Business Profile views and direction requests.
Business indicators (8-16 weeks): calls, DMs and booking-link clicks tagged with UTM; "how did you find
us?" answers; academy admission enquiries. Details per page are in the
[cluster plan](../clients/the-shvet-salon/research/content-cluster-plan.md#6--measurement-plan).
