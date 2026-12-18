# SEO Content Cluster System - prompts + content pack for **The Shvet Salon & Academy** (Vadodara)

[![verify-content](https://github.com/Dhruv-patel0506/FUTURE_PE_03/actions/workflows/ci.yml/badge.svg)](https://github.com/Dhruv-patel0506/FUTURE_PE_03/actions/workflows/ci.yml)

> A reusable **prompt system** that plans and writes SEO blog **content clusters** (1 pillar + supporting blogs,
> internally linked, locally optimised) - proven on a real business:
> **[@theshvetsalon](https://www.instagram.com/theshvetsalon/) - a unisex salon & hairdressing academy in Nizampura, Vadodara.**

| | |
|---|---|
| 📦 **Deliverable** | **1 pillar + 5 supporting blogs (~10,600 words)**, keyword & intent plan, local SEO plan, structured data |
| 🧠 **System** | 12 structured prompts (master + 11-step chain) + one client-brief template - swap the brief, get a new client's cluster |
| 🔍 **Proof** | Every salon claim traced to a **verbatim public source**; linter + claim checker + 18 tests run in CI - [see below](#-proof-it-works-using-the-real-salon) |
| 📄 **Shareable file** | [`deliverables/The-Shvet-Salon-SEO-Content-Pack.pdf`](deliverables/The-Shvet-Salon-SEO-Content-Pack.pdf) |

**Jump to:** [Proof](#-proof-it-works-using-the-real-salon) · [**Step-by-step guide**](#-step-by-step-guide-how-to-use-this-repo-correctly) · [Assignment checklist](#what-the-assignment-asked-for--where-it-is) · [Repo map](#repository-map) · [Limits](#about-the-sources-and-limits-read-before-publishing)

---

## 🔍 Proof it works, using the real salon

Anyone can claim "AI-generated SEO content". This repo shows its work, using the salon's own public posts.

**1. One real post → one published-ready article, every stage shown.**
[`docs/07-worked-example-the-shvet-salon.md`](docs/07-worked-example-the-shvet-salon.md) follows the salon's
hair-botox Instagram post through brief → keyword row → cluster plan → outline → article → schema → checks, and lists
what the system **refused to invent** (prices, bridal packages, academy fees, ratings, the stylist's name, the address).

**2. Every salon claim is traceable to the salon's own words.**

| Raw public source (verbatim, saved in [`source-snapshot`](clients/the-shvet-salon/research/evidence/source-snapshot-2026-12-18.json)) | What the article says | Register entry |
|---|---|---|
| Post [`DbXIeW0zczi`](https://www.instagram.com/p/DbXIeW0zczi/): *"Out of 50,000+ Hair Transformer entries and 150 incredible finalists, I am beyond grateful to be crowned the Matrix Hair Color Transformer 2026 Winner in Bangkok"* | "…the salon says the competition had 150 finalists chosen from more than 50,000 entries." *(attributed, never stated as fact)* | [C05, C06](clients/the-shvet-salon/research/evidence/claims-register.yml) |
| Post [`Dghr52liKYu`](https://www.instagram.com/p/Dghr52liKYu/): *"Bookings are now OPEN for the festive & wedding season"* | "The Shvet Salon has opened bookings for the festive and wedding season" | C14 |
| Post [`Dg4XRV_s3tY`](https://www.instagram.com/p/Dg4XRV_s3tY/): *"Introducing our 2-Month Professional Hairdressing Course"* | "…runs a **2-Month Professional Hairdressing Course** in Nizampura" | C08 |
| Post [`DgcZ_Z-TOtb`](https://www.instagram.com/p/DgcZ_Z-TOtb/): *"Reduces frizz · Adds shine and softness"* | "The salon describes the benefits as reducing frizz, adding shine and softness…" | C12 |

`python scripts/verify_claims.py clients/the-shvet-salon` re-checks all of it: **18 claims · 34 verbatim evidence quotes ·
6 articles · 0 failures**. It also fails if an article mentions an award, brand or number (e.g. *Matrix, Raaga, Bangkok,
50,000, 18+*) that no registered claim covers.

**3. The checks are proven to fail when they should.** [`tests/`](tests/) holds 18 tests: the real content must pass,
and 12 deliberate mutations (a price, a banned word, a placeholder, an over-long title, a skipped heading, a broken
anchor, a removed link, a missing keyword, a duplicate meta description, a fabricated quote, an edited claim, an unregistered
award) must each be **rejected**. GitHub Actions runs everything on every push (badge above).

**4. Honest about what's still open.** The stylist's name and street address are not public, so they are *not used* - they
are the top-priority items in [`docs/06-facts-to-verify.md`](docs/06-facts-to-verify.md). The data also exposed a
conflict in the salon's own material (academy post: "18+ years"; academy bio: "14+ years"), flagged for the owner
rather than silently picked.

---

## 🧭 Step-by-step guide: how to use this repo correctly

### Which path is yours?

| I am… | I want to… | Go to | Time |
|---|---|---|---|
| **A reviewer / the salon owner** | Read and judge the work | [Path A](#path-a---read-and-judge-in-your-browser-no-install) | 10 min |
| **A reviewer / developer** | Verify the claims and checks myself | [Path B](#path-b---verify-everything-on-your-computer) | 10 min |
| **The salon / an SEO team** | Publish the content | [Path C](#path-c---publish-the-salons-content) | 1 day |
| **An agency** | Reuse the system for another client | [Path D](#path-d---reuse-the-system-for-a-new-client) | 15 min + 1-2 h per page |
| **A contributor** | Edit content and keep the checks green | [Path E](#path-e---edit-content-safely) | - |

### Path A - Read and judge in your browser (no install)

1. Open **[`clients/the-shvet-salon/SEO-CONTENT-PACK.md`](clients/the-shvet-salon/SEO-CONTENT-PACK.md)** - the one-page summary (what was built, keywords & intent, local SEO, publishing order, QA).
   *Prefer a file? Download [the PDF](deliverables/The-Shvet-Salon-SEO-Content-Pack.pdf).*
2. Read the **pillar**: [`content/pillar-best-salon-in-vadodara.md`](clients/the-shvet-salon/content/pillar-best-salon-in-vadodara.md). Look at the top YAML block (title, meta, keyword, intent) and the quick-answer box under the H1.
3. Skim **one supporting blog**, e.g. [hair botox](clients/the-shvet-salon/content/supporting/02-hair-botox-in-vadodara.md) - note it never quotes a price and tells the reader what to ask instead.
4. See the **thinking**: [keyword & intent map](clients/the-shvet-salon/research/keyword-intent-map.md) → [cluster plan](clients/the-shvet-salon/research/content-cluster-plan.md).
5. See the **proof**: [worked example](docs/07-worked-example-the-shvet-salon.md) and the [claims register](clients/the-shvet-salon/research/evidence/claims-register.yml).
6. See the **system**: [`prompts/README.md`](prompts/README.md) (run order) and [`00-master-system-prompt.md`](prompts/00-master-system-prompt.md).
7. Check the green **✅ badge** at the top of this page: GitHub ran the checks on the latest commit.

### Path B - Verify everything on your computer

**Prerequisites:** Git and Python 3.10+ (check: `python3 --version`; on Windows use `py --version`).
*Optional for the PDF only:* [pandoc](https://pandoc.org/installing.html) and Node.js with Playwright.

1. **Clone and install**
   ```bash
   git clone https://github.com/Dhruv-patel0506/FUTURE_PE_03.git
   cd FUTURE_PE_03
   pip install -r requirements.txt
   ```
   *(Windows PowerShell: use `py -m pip install -r requirements.txt`, and `py` instead of `python3` below.)*

2. **Run the SEO linter** - checks headings, keyword placement, title/meta length, links, length, no prices/banned words
   ```bash
   python3 scripts/seo_lint.py clients/the-shvet-salon/content
   ```
   Expected ending: `6 pages · 0 errors · 0 warnings`

3. **Verify every claim against its source**
   ```bash
   python3 scripts/verify_claims.py clients/the-shvet-salon
   ```
   Expected ending: `18 claims · 34 verbatim evidence quotes · 6 articles · 0 failures` - and it prints the **open issues** it found but deliberately did not use.

4. **Run the tests** (real content passes, 12 deliberate breakages must be rejected)
   ```bash
   python3 -m unittest discover -s tests -v
   ```
   Expected ending: `Ran 18 tests … OK`

5. **See a check fail** (the best proof a check works): add this line to the end of
   `clients/the-shvet-salon/content/supporting/01-balayage-in-vadodara.md`: `Balayage costs ₹4,500.`
   Re-run step 2 → `ERROR price-like text found` and exit code 1. Undo with `git checkout -- clients/`.

6. **Regenerate structured data and the PDF (optional)**
   ```bash
   python3 scripts/build_schema.py clients/the-shvet-salon          # JSON-LD → clients/the-shvet-salon/schema/
   python3 scripts/build_pack.py clients/the-shvet-salon --pdf      # needs pandoc + Node/Playwright
   ```

### Path C - Publish the salon's content

> The articles are **drafts for owner review**. Do these in order - skipping step 1 is the most common mistake.

1. **Get the missing facts from the owner** - start with the two priority items in
   [`docs/06-facts-to-verify.md`](docs/06-facts-to-verify.md): **A1 the stylist's name/role/bio** and **A2 the full street address + PIN code**
   (plus A3 "18+ vs 14+ years" and A4 "is shvetsalon.in the live site?"). The file contains a copy-paste message for the owner.
2. **Enter them in the brief** - edit the `UNKNOWN` fields (`street_address`, `postal_code`, `lead_stylist.*`) in
   [`client-brief.md`](clients/the-shvet-salon/client-brief.md).
3. **Regenerate the structured data** - the address and the `Person` author appear automatically:
   `python3 scripts/build_schema.py clients/the-shvet-salon --site-url https://<the-real-site>`
4. **Add a byline** under each H1 (*"By <name>, <role>, The Shvet Salon & Academy"*) and the address to the pillar's "Visit or book" block.
5. **Validate keywords (45 min, free tools)** - run the checklist in the
   [keyword map §3](clients/the-shvet-salon/research/keyword-intent-map.md#3--validation-protocol-human-45-min-free-tools): Google Autosuggest, People Also Ask, Google Trends, AnswerThePublic. Add any new PAA questions to the matching FAQ.
6. **Re-verify** - `seo_lint.py` and `verify_claims.py` must both finish with zero errors. If you reword a sourced sentence, update its phrase in the [claims register](clients/the-shvet-salon/research/evidence/claims-register.yml).
7. **Publish in this order** (reasons in the [cluster plan](clients/the-shvet-salon/research/content-cluster-plan.md#5--publishing-order)): wedding makeup → balayage → pillar → academy → hair botox → curly haircut. Convert the `.md` links to your site URLs (each article's `url_path` field gives the slug).
8. **Add the JSON-LD** from `clients/the-shvet-salon/schema/` to each page (`local-business.jsonld` sitewide).
9. **Do the off-page work** - Google Business Profile, NAP consistency, reviews: [local SEO playbook](docs/04-local-seo-playbook.md) (90-day plan inside).
10. **Measure** at 4 / 8 / 12 weeks using the [measurement plan](clients/the-shvet-salon/research/content-cluster-plan.md#6--measurement-plan).

### Path D - Reuse the system for a new client

1. `mkdir -p clients/<client>/{research/evidence,content/supporting,schema}` and copy
   [`prompts/01-client-brief-template.md`](prompts/01-client-brief-template.md) to `clients/<client>/client-brief.md`.
2. **Fill the brief using only sourced facts**; write `UNKNOWN` for the rest. Set the `price_policy` and `words_to_avoid` - the linter reads them.
3. Save the source material (bios, captions, site text) as `research/evidence/source-snapshot-<date>.json` - the format is in the Shvet Salon example.
4. Open a fresh AI chat, paste [`prompts/00-master-system-prompt.md`](prompts/00-master-system-prompt.md).
5. Run prompts **02 → 03** ([research](prompts/02-keyword-intent-research.md), [cluster](prompts/03-cluster-planner.md)); **pause to validate keywords** with free tools.
6. Run **04 → 05** for the pillar and **06 → 07** for each supporting page, then **08** (local), **09** (links), **10** (meta/schema).
7. Save each article under `clients/<client>/content/` with the YAML front matter the writer prompts produce.
8. Create `research/evidence/claims-register.yml` (copy the Shvet Salon one) so every client-specific claim has a quote.
9. **Verify:** `seo_lint.py`, `verify_claims.py`, `build_schema.py` (same commands, new folder), then run [prompt 11](prompts/11-qa-editor.md) in a *fresh* chat and apply its fix list.
10. The owner fact-checks, you publish. A worked second example brief: [`clients/_example-dental-clinic/`](clients/_example-dental-clinic/client-brief.md).

Full guide: [`docs/02-how-to-reuse-for-a-new-client.md`](docs/02-how-to-reuse-for-a-new-client.md).

### Path E - Edit content safely

1. Edit the article (keep the YAML front matter valid and the structure: one H1, quick-answer box, FAQ).
2. **If you add or change a statement about the salon** (an award, number, service, date): add/adjust its entry in the
   [claims register](clients/the-shvet-salon/research/evidence/claims-register.yml) with a **verbatim quote** from the snapshot - or leave it out.
3. `python3 scripts/seo_lint.py clients/the-shvet-salon/content` → fix every error.
4. `python3 scripts/verify_claims.py clients/the-shvet-salon` → must say `0 failures`.
5. `python3 scripts/build_schema.py clients/the-shvet-salon` - the schema test fails if committed JSON-LD is stale.
6. `python3 -m unittest discover -s tests` → `OK`.
7. Commit and push - GitHub Actions re-runs all three.

### Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| `ModuleNotFoundError: yaml` | Dependencies not installed | `pip install -r requirements.txt` |
| Lint: `meta description is 16x chars` | Meta over 160 characters | Shorten it (target 140-158) |
| Lint: `pillar link at xx% of the page` | Pillar link too late in a supporting page | Move the link into the first 40% of the text |
| Lint: `expected exactly 1 link to …` | Pillar links a spoke twice or not at all | One link per spoke, in the section that discusses it |
| Lint: `broken anchor` | Heading text changed | GitHub anchors are the lower-cased heading with punctuation removed; update the link |
| Claims: `phrase not found` | You reworded a sourced sentence | Update the `used_in.phrase` in the register (or restore the wording) |
| Claims: `sensitive token 'X' appears but no registered claim covers it` | New award/number/brand in an article | Register it with a verbatim quote from the source, or remove it |
| Claims: `quote not found` | The source snapshot doesn't contain that text | Quote exactly as published (or re-fetch the snapshot) |
| Schema test: `… is stale` | Article changed, JSON-LD not regenerated | Run `build_schema.py` and commit the output |
| `build_pack.py --pdf` fails | pandoc / Node / Playwright missing | Install them, or skip `--pdf` (the HTML is still written to `dist/`) |

---

## What the assignment asked for → where it is

| Requirement | Delivered in |
|---|---|
| Choose a real business | [The Shvet Salon & Academy](clients/the-shvet-salon/client-brief.md) - facts from its public Instagram/Linktree, each with a [verbatim source](clients/the-shvet-salon/research/evidence/source-snapshot-2026-12-18.json) |
| **Pillar blog** | [`content/pillar-best-salon-in-vadodara.md`](clients/the-shvet-salon/content/pillar-best-salon-in-vadodara.md) - *best salon in Vadodara* |
| **3-5 supporting blogs** | 5 articles: [balayage](clients/the-shvet-salon/content/supporting/01-balayage-in-vadodara.md) · [hair botox](clients/the-shvet-salon/content/supporting/02-hair-botox-in-vadodara.md) · [wedding makeup](clients/the-shvet-salon/content/supporting/03-wedding-makeup-in-vadodara.md) · [curly haircut](clients/the-shvet-salon/content/supporting/04-curly-haircut-in-vadodara.md) · [hairdressing course](clients/the-shvet-salon/content/supporting/05-hairdressing-course-in-vadodara.md) |
| **Keyword + intent explanation** | [`research/keyword-intent-map.md`](clients/the-shvet-salon/research/keyword-intent-map.md) (33 candidates, intent contract each, validation protocol) |
| **Content clusters** | [`research/content-cluster-plan.md`](clients/the-shvet-salon/research/content-cluster-plan.md) - diagram, link ledger, cannibalisation check, order, KPIs, backlog |
| **SEO blog structure** (H1-H3, internal links, conclusions) | Every article: quick-answer block, descriptive H2/H3, tables/checklists, FAQ, one CTA - [cheat-sheet](docs/05-on-page-cheat-sheet.md) |
| **Local SEO adaptation** | [Prompt 08](prompts/08-local-seo-adaptation.md) applied everywhere · [Local SEO playbook](docs/04-local-seo-playbook.md) |
| **Business goals** | One primary CTA per page, safety + proof sections, [measurement plan](clients/the-shvet-salon/research/content-cluster-plan.md#6--measurement-plan) |
| **Reusable prompt structure** | [`prompts/`](prompts/) + [reuse guide](docs/02-how-to-reuse-for-a-new-client.md) + fictional [dental-clinic brief](clients/_example-dental-clinic/client-brief.md) |
| **Public GitHub repo with prompts, content, documentation** | This repository |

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
    Q --> LINT["🤖 seo_lint.py<br/>verify_claims.py<br/>tests · CI"]
    LINT --> PUB["Owner fact-check<br/>→ publish"]
```

Each prompt has the same anatomy - **Role → Context (`{{CLIENT_BRIEF}}`) → Task → Rules → Output format → Self-check** -
so they chain reliably for any local business. Run order and variables: [`prompts/README.md`](prompts/README.md).

**Design principles:** (1) intent first - every page starts from an *intent contract*; (2) facts only from the brief, each
with a source - gaps become "how to check" advice; (3) one keyword → one page, hub-and-spoke linking enforced by script;
(4) local but natural - no suburb lists or city-swap pages; (5) human checkpoints for facts, keyword validation and final QA.

---

## Repository map

```
.
├── prompts/                     # the reusable system (00 master … 11 QA; README = run order)
├── clients/
│   ├── the-shvet-salon/
│   │   ├── client-brief.md      # sourced facts + UNKNOWNs (incl. stylist name / address slots)
│   │   ├── SEO-CONTENT-PACK.md  # client-facing summary
│   │   ├── research/
│   │   │   ├── keyword-intent-map.md · content-cluster-plan.md
│   │   │   └── evidence/        # source-snapshot-*.json (verbatim posts) · claims-register.yml
│   │   ├── content/             # pillar + supporting/ (5 articles with SEO front matter)
│   │   └── schema/              # generated JSON-LD
│   └── _example-dental-clinic/  # fictional second brief proving reuse
├── docs/                        # 01 methodology · 02 reuse · 03 QA checklist · 04 local SEO · 05 cheat-sheet
│                                # 06 facts to verify · 07 worked example (the proof)
├── scripts/                     # seo_lint.py · verify_claims.py · build_schema.py · build_pack.py
├── tests/                       # 18 tests: real content passes, deliberate breakages fail
├── .github/workflows/ci.yml     # runs lint + claims + tests on every push
└── deliverables/                # PDF content pack
```

## About the sources and limits (read before publishing)

- **Facts** come only from the salon's public profile (Instagram bio and captions, the academy's bio, Linktree), read on
  18 Dec 2026. Awards are attributed as the salon's own statements. **Not public, so not used:** the stylist's name, street
  address, opening hours, academy fees and certificate details - listed in [`docs/06-facts-to-verify.md`](docs/06-facts-to-verify.md).
- **Keywords** are a hypothesis map with intent labels, not measured volumes - Google Autosuggest, People Also Ask, Trends and
  AnswerThePublic are interactive, so a 45-minute validation protocol is included instead of invented numbers.
- **No ranking promises.** The plan defines leading indicators (impressions, position, GBP actions) and business indicators (calls, DMs, admissions).
- **Drafts, not final copy.** The articles were produced by following this prompt chain with Claude, then checked by the
  scripts above; the owner must fact-check before publishing. The claim checker proves *traceability to the salon's own
  statements*, not that those statements are true.
