# SEO Content Cluster System - prompt workflow + content pack for **The Shvet Salon & Academy** (Vadodara)

> A reusable **prompt system** that plans and writes SEO blog **content clusters** (1 pillar + supporting
> blogs, internally linked, locally optimised) - proven on a real business:
> **[@theshvetsalon](https://www.instagram.com/theshvetsalon/) - a unisex salon & hairdressing academy in Nizampura, Vadodara.**

| | |
|---|---|
| 📦 **Deliverable** | A complete SEO Content Pack: **1 pillar + 5 supporting blogs (~10,600 words)**, keyword & intent plan, local SEO plan, structured data |
| 🧠 **System** | 12 structured prompts (master + 11-step chain) + a client-brief template - swap the brief, get a new client's cluster |
| ✅ **Verification** | A linter that checks the SEO rules and the "no invented facts" rules; JSON-LD generator; PDF pack builder |
| 📄 **Shareable file** | [`deliverables/The-Shvet-Salon-SEO-Content-Pack.pdf`](deliverables/The-Shvet-Salon-SEO-Content-Pack.pdf) (47 pages) |

**Start here →** [`clients/the-shvet-salon/SEO-CONTENT-PACK.md`](clients/the-shvet-salon/SEO-CONTENT-PACK.md) (the client-facing summary).

---

## What the assignment asked for → where it is

| Requirement | Delivered in |
|---|---|
| Choose a real business | [The Shvet Salon & Academy](clients/the-shvet-salon/client-brief.md) - facts taken from its public Instagram/Linktree, each with its source |
| **Pillar blog** (primary keyword, deep, builds authority) | [`content/pillar-best-salon-in-vadodara.md`](clients/the-shvet-salon/content/pillar-best-salon-in-vadodara.md) - *best salon in Vadodara* |
| **3-5 supporting blogs** | 5 articles: [balayage](clients/the-shvet-salon/content/supporting/01-balayage-in-vadodara.md) · [hair botox](clients/the-shvet-salon/content/supporting/02-hair-botox-in-vadodara.md) · [wedding makeup](clients/the-shvet-salon/content/supporting/03-wedding-makeup-in-vadodara.md) · [curly haircut](clients/the-shvet-salon/content/supporting/04-curly-haircut-in-vadodara.md) · [hairdressing course](clients/the-shvet-salon/content/supporting/05-hairdressing-course-in-vadodara.md) |
| **Keyword + intent explanation** | [`research/keyword-intent-map.md`](clients/the-shvet-salon/research/keyword-intent-map.md) (33 candidates, intent contract per keyword, free-tool validation protocol) |
| **Content clusters** (pillar + spokes, internal linking) | [`research/content-cluster-plan.md`](clients/the-shvet-salon/research/content-cluster-plan.md) - diagram, link ledger, cannibalisation check, publishing order, KPIs, backlog |
| **SEO blog structure** (H1-H3, internal links, readable sections, business-focused conclusions) | Every article: quick-answer block, descriptive H2/H3, tables/checklists, FAQ, one CTA - rules in [`docs/05-on-page-cheat-sheet.md`](docs/05-on-page-cheat-sheet.md) |
| **Local SEO adaptation** (city + service) | [Prompt 08](prompts/08-local-seo-adaptation.md) applied in every article · [Local SEO playbook](docs/04-local-seo-playbook.md) (GBP, NAP, reviews, citations, 90-day plan) |
| **Business goals** (leads, trust, authority) | One primary CTA per page (call/DM/booking), safety + proof sections, measurement plan |
| **Reusable prompt structure** | [`prompts/`](prompts/) + [how to reuse](docs/02-how-to-reuse-for-a-new-client.md) + a second, fictional [dental-clinic brief](clients/_example-dental-clinic/client-brief.md) |
| Documentation / ready to share | This README, [methodology](docs/01-methodology.md), [QA checklist](docs/03-quality-checklist.md), the PDF pack |

---

## How the system works

```mermaid
flowchart LR
    B["📋 Client brief<br/>(only file that changes)"] --> K["02 Keyword &<br/>intent research"]
    K --> C["03 Cluster<br/>planner"]
    C --> P["04-05 Pillar<br/>outline → draft"]
    C --> S["06-07 Supporting<br/>outlines → drafts"]
    P --> L["08 Local SEO"]
    S --> L
    L --> I["09 Internal<br/>linking"]
    I --> M["10 Meta +<br/>schema"]
    M --> Q["11 QA editor"]
    Q --> LINT["🤖 scripts/<br/>seo_lint.py"]
    LINT --> PUB["Owner fact-check<br/>→ publish"]
```

Each prompt has the same anatomy - **Role → Context (`{{CLIENT_BRIEF}}`) → Task → Rules → Output format → Self-check** -
so they chain reliably and work for any local business. Full run order and variable glossary:
[`prompts/README.md`](prompts/README.md).

### Design principles (why the output is trustworthy)

1. **Intent first.** Every page begins with an *intent contract* - what the searcher must see on the first screen.
2. **Facts only from the brief.** No invented prices, awards, ratings, hours or reviews. Gaps become
   `NEEDS-FACT` items or "here's how to check" advice - see [facts to verify](docs/06-facts-to-verify.md).
3. **One keyword → one page**, linked hub-and-spoke; the linter enforces the link rules.
4. **Local, but natural.** City + neighbourhood where a local would say them; no suburb lists, no city-swap pages.
5. **Human checkpoints** where judgement matters: owner fact-check, keyword validation in free tools, final QA.

---

## Quick start

```bash
git clone https://github.com/Dhruv-patel0506/FUTURE_PE_03.git && cd FUTURE_PE_03
pip install -r requirements.txt

# 1. Verify the content cluster (exit code 1 on any error)
python scripts/seo_lint.py clients/the-shvet-salon/content

# 2. Regenerate JSON-LD (BlogPosting + FAQPage + HairSalon)
python scripts/build_schema.py clients/the-shvet-salon                       # add --site-url https://… once known

# 3. Build the shareable pack (needs pandoc; --pdf also needs Node + Playwright)
python scripts/build_pack.py clients/the-shvet-salon --pdf
```

Expected lint output:

```
page                                        words  result
pillar-best-salon-in-vadodara.md             2834  ok
01-balayage-in-vadodara.md                   1714  ok
02-hair-botox-in-vadodara.md                 1540  ok
03-wedding-makeup-in-vadodara.md             1602  ok
04-curly-haircut-in-vadodara.md              1398  ok
05-hairdressing-course-in-vadodara.md        1492  ok
6 pages · 0 errors · 0 warnings
```

### What the linter enforces
Title ≤ 60 chars and meta 120-160 · one H1 and no skipped heading levels · primary keyword in title, meta, H1,
first 100 words and an H2 · density cap (no stuffing) · quick-answer block · FAQ with ≥ 4 questions · word count in range ·
every relative link and `#anchor` resolves · spoke → pillar exactly once in the first 40% · pillar → every spoke once ·
no orphans · no placeholders · **no prices and no banned words** (read from the client brief) · phone CTA present.
It was mutation-tested: inserting a price, a broken anchor, a placeholder, an over-long title, a removed link and a skipped
heading each produced the expected error.

---

## Repository map

```
.
├── prompts/                    # the reusable system (00 master … 11 QA, README with run order)
├── clients/
│   ├── the-shvet-salon/
│   │   ├── client-brief.md     # sourced facts + UNKNOWNs
│   │   ├── SEO-CONTENT-PACK.md # client-facing summary
│   │   ├── research/           # keyword-intent-map.md, content-cluster-plan.md
│   │   ├── content/            # pillar + supporting/ (5 articles, with SEO front matter)
│   │   └── schema/             # generated JSON-LD
│   └── _example-dental-clinic/ # fictional second brief proving reuse
├── docs/                       # methodology · reuse guide · QA checklist · local SEO playbook · cheat-sheet · facts to verify
├── scripts/                    # seo_lint.py · build_schema.py · build_pack.py
└── deliverables/               # PDF content pack
```

## About the sources and limits (read before publishing)

- **Facts** come only from the salon's public profile (Instagram bio and captions, Linktree), read on 18 Dec 2026.
  Awards are attributed as the salon's own statements. The stylist's name, street address, hours, website URL, academy
  fees and certificate details were **not public** and are therefore *not used*; they are listed in
  [`docs/06-facts-to-verify.md`](docs/06-facts-to-verify.md).
- **Keywords** are a *hypothesis map* with intent labels, not measured volumes. Search volumes and live SERPs (Google
  Autosuggest, People Also Ask, Trends, AnswerThePublic) can't be pulled programmatically, so a 45-minute
  validation protocol is included rather than invented numbers.
- **No ranking promises.** The plan defines leading indicators (impressions, position, GBP actions) and business
  indicators (calls, DMs, admissions).
- The articles are **drafts for owner review** - they were produced by following this prompt chain with Claude, then
  checked with the linter; the owner should fact-check before publishing.

## Next steps for the salon
1. Owner confirms the [facts to verify](docs/06-facts-to-verify.md).
2. Run the free keyword validation checks ([protocol](clients/the-shvet-salon/research/keyword-intent-map.md#3--validation-protocol-human-45-min-free-tools)).
3. Publish in the recommended order, add the JSON-LD, optimise Google Business Profile ([playbook](docs/04-local-seo-playbook.md)).
4. Review at 4 / 8 / 12 weeks; expand with the 10-topic backlog.
