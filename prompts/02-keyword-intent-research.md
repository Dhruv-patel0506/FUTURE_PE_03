# 02 · Keyword & Search-Intent Research

> **Goal:** turn the client brief into a *hypothesis* keyword map with an intent label per
> keyword, plus the exact checks a human must run in free tools to validate it.
> **Honesty note:** an LLM cannot see live search volumes. This prompt therefore produces
> *candidates + intent + validation steps*, never invented volume numbers.

---

```text
{{paste prompt 00 first}}

CONTEXT
{{CLIENT_BRIEF}}

TASK
Build a keyword and search-intent map for this business.

STEP 1 - SEEDS
List 8-12 seed topics from the services and audiences in the brief. For each seed,
generate keyword candidates in these families:
  A. Service + city            ("hair colour in Vadodara")
  B. Service + neighbourhood   ("salon in Nizampura")
  C. Best / top / near me      ("best salon in Vadodara", "unisex salon near me")
  D. Problem / question        ("is hair botox safe", "balayage vs highlights")
  E. Cost / comparison         ("balayage cost in Vadodara", "hair botox vs keratin")
  F. Event / season            ("wedding makeup in Vadodara", "festive makeup")
  G. Career / education        ("hairdressing course in Vadodara")
Spelling and phrasing must reflect how customers in the brief's locale actually
type (e.g. "colour" vs "color", "parlour" vs "salon").

STEP 2 - INTENT LABEL
For each candidate assign ONE primary intent:
  INFO  = wants to understand (guide, how-to, "is it safe")
  COMM  = comparing/choosing (best, vs, cost, reviews)
  TRANS = ready to book/enrol (book, price, near me, appointment)
  NAV   = looking for this specific business
  LOCAL = map-pack style ("salon near me", "<service> in <area>")
Also write, in one sentence, WHAT THE SEARCHER WANTS TO SEE on the page
(the "intent contract"). This sentence drives the outline later.

STEP 3 - PRIORITY (qualitative, no invented volumes)
Score each candidate 1-3 on: Business value (does it lead to revenue?),
Specificity (long-tail, easier to win), Ability-to-win (does the business have
real proof/expertise for it?). Sort by total.

STEP 4 - VALIDATION PROTOCOL (for the human)
For the top 15 candidates output a checklist of free checks:
  - Google Autosuggest: type the stem + each letter a-z, record new suggestions.
  - "People also ask": record the first 6 questions; they become FAQ/H2 ideas.
  - Google Trends (trends.google.com): compare 2-3 variants in the region
    (e.g. "hair botox" vs "keratin treatment"), check seasonality
    (wedding / festival peaks).
  - AnswerThePublic: run the 2-3 best question stems.
  - SERP check: who ranks (directories, chains, blogs, Instagram)? What do the
    top 3 pages NOT answer?  -> "gap"
  - Cannibalisation check: does the client already have a page for it?

STEP 5 - GAP HYPOTHESES
List 5 content gaps typical for this niche + city (e.g. "directory pages list
the salon but explain nothing about process, safety or cost drivers").

RULES
- No search-volume or difficulty numbers. Use "validate" instead.
- One primary keyword per future page (no two pages chase the same query).
- Keep branded/NAV queries separate from generic ones.

OUTPUT FORMAT
1. Table: keyword | family | intent | intent contract | value | specificity |
   ability | total | notes
2. Validation checklist (Step 4) as Markdown checkboxes
3. Gap hypotheses (Step 5)
4. SELF-CHECK
```

---

### Where this prompt's output lives for the sample client
[`clients/the-shvet-salon/research/keyword-intent-map.md`](../clients/the-shvet-salon/research/keyword-intent-map.md)
