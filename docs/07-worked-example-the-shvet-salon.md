# 07 · Worked example - one real Instagram post → a published-ready article

> **Purpose:** show, with the real salon and real files, *exactly* how a raw public post becomes SEO
> content - and how the system stops itself from saying anything the source doesn't support. Every
> excerpt below is copied from a file in this repository; every command can be re-run.

**Thread followed:** the salon's **hair botox** post → keyword plan → cluster → outline → article → checks.
Then: what the system **refused to invent**, and what the checks **caught while this repo was built**.

---

## 1 · The raw source (what the salon actually published)

Instagram post [`DgcZ_Z-TOtb`](https://www.instagram.com/p/DgcZ_Z-TOtb/) · 2 Dec 2026 · @theshvetsalon
(verbatim copy saved in [`source-snapshot-2026-12-18.json`](../clients/the-shvet-salon/research/evidence/source-snapshot-2026-12-18.json)):

> Hair Botox Treatment is here to transform your hair! ❤️
> ✔️ Reduces frizz · ✔️ Adds shine and softness · ✔️ Makes hair smoother and more manageable ·
> ✔️ Gives your hair a healthy, polished look
> 📩 DM us now to book your Hair Botox appointment! · 📍 @theshvetsalon, Vadodara.

**What this post gives us:** the service exists; four benefits *as the salon states them*; one booking route (DM).
**What it does not give us:** product or brand, ingredients, price, how long results last, safety information,
patch-test policy. A naive writer would fill those gaps with guesses. The system must not.

## 2 · Prompt 01 → the client brief records the fact *and its source*

From [`client-brief.md`](../clients/the-shvet-salon/client-brief.md):

```yaml
- name: "Hair botox treatment (frizz control, shine, smoothness)"
  source: "IG caption 2 Dec 2026 - benefits as the salon states them"
```

## 3 · Prompt 02 → keyword & intent rows (hypotheses, no invented volumes)

From [`keyword-intent-map.md`](../clients/the-shvet-salon/research/keyword-intent-map.md):

| # | Keyword | Intent | Intent contract (what the searcher must see) | Total | Mapped to |
|---|---|---|---|---|---|
| 12 | **hair botox in Vadodara** | COMM/INFO | What it is, safety, results, cost drivers, aftercare | 8 | **S2** |
| 13 | is hair botox safe | INFO | Honest safety answer + what to ask | 7 | S2 (H2) |
| 14 | hair botox vs keratin | INFO/COMM | Side-by-side difference | 7 | S2 (table) |
| 15 | hair botox treatment cost | COMM | Price drivers, where to see rates | 7 | S2 (H2) |

Note the *intent contract*: the searcher wants **safety and a comparison**, not an advert. That single sentence
decides the structure of the whole page.

## 4 · Prompt 03 → the cluster plan fixes the page's job *and its limits*

From [`content-cluster-plan.md`](../clients/the-shvet-salon/research/content-cluster-plan.md):

| Field | S2 value |
|---|---|
| Primary keyword | hair botox in Vadodara |
| Gap it fills | Honest safety + botox vs keratin |
| **Must NOT claim** | "Safe for all"; medical claims; ingredient specifics |
| Link plan | → Pillar (once, early) · sideways ↔ S1 Balayage (colour + smoothing sequencing); S4 Curly haircut links here too |

## 5 · Prompts 06-07 → the outline and article follow the intent contract

The headings of [`02-hair-botox-in-vadodara.md`](../clients/the-shvet-salon/content/supporting/02-hair-botox-in-vadodara.md):

```
H1  Hair Botox in Vadodara: What It Is, Is It Safe, and What to Ask
>   Quick answer (62 words)
H2  What Is Hair Botox?
H2  Is Hair Botox Safe?                       ← PAA-style question (keyword #13)
H2  Hair Botox vs Keratin: What Is the Difference?   ← comparison table (keyword #14)
H2  Who Is Hair Botox Right For?
H2  How Long Does Hair Botox Last?
H2  What Does Hair Botox Cost in Vadodara?    ← cost drivers, no price (keyword #15)
H2  Hair Botox Aftercare: Make It Last
H2  Should You Do Hair Botox Before or After Colour?
H2  Questions to Ask Before You Book Hair Botox
H2  FAQs About Hair Botox in Vadodara
H2  Ready to Talk About Smoother Hair?        ← one CTA
```

**The quick answer** (featured-snippet target, written to the intent contract):

> **Quick answer:** Hair botox is a cosmetic conditioning treatment used to reduce frizz and add smoothness and shine - it
> is not an injection and has nothing to do with the medical drug. Results are temporary and vary by hair type. Before
> booking hair botox in Vadodara, ask what is in the product, whether a patch test is advised, and what aftercare is needed.

## 6 · How the system handled the gaps in the source (the honesty rule in action)

The salon's post is silent on ingredients and safety, so the article does **not** claim anything about the salon's
product. It teaches the reader what to ask - which is both truthful and more useful:

> 1. **Ask what is in the product.** A reputable salon can tell you the brand and line and explain what it is meant to do.
> 2. **Ask whether the product releases formaldehyde.** Some smoothing products - particularly certain keratin treatments -
>    have been reported to release formaldehyde when heated, which is why health regulators have issued warnings about them.
> 3. **Ask about a patch test.** …
> 4. **Share your health situation.** If you are pregnant or breastfeeding, have a sensitive scalp … check with your doctor …

And where the salon *did* speak, the article credits the salon and nothing more - the register entry
([`claims-register.yml`](../clients/the-shvet-salon/research/evidence/claims-register.yml), **C12**):

```yaml
- id: C12
  claim: "Hair botox benefits as the salon states them"
  evidence:
    - {source: "post:DgcZ_Z-TOtb", quote: "Reduces frizz"}
    - {source: "post:DgcZ_Z-TOtb", quote: "Adds shine and softness"}
    - {source: "post:DgcZ_Z-TOtb", quote: "Makes hair smoother and more manageable"}
  used_in:
    - {file: "content/supporting/02-hair-botox-in-vadodara.md",
       phrase: "reducing frizz, adding shine and softness, making hair smoother and more manageable"}
```

## 7 · Prompts 08-10 → local signals, links, metadata, structured data

| Signal | Where it appears in S2 |
|---|---|
| City in title, meta, H1, first 100 words, one H2 | `Hair Botox in Vadodara: Is It Safe? Cost & Aftercare` (52 chars) · meta 159 chars |
| Local context a real Vadodara reader recognises | "Vadodara's hot summers and humid monsoon make frizz a daily battle" |
| NAP-aligned CTA | "Call 79-84804559 or DM @theshvetsalon … The Shvet Salon & Academy, Nizampura, Vadodara" |
| Internal links | Pillar (intro, 1×) · Balayage (aftercare section, sideways) |
| FAQ schema - **generated from the visible FAQ text** | below |

```json
{ "@type": "FAQPage",
  "mainEntity": [{ "@type": "Question", "name": "Is hair botox safe?",
    "acceptedAnswer": { "@type": "Answer",
      "text": "For many healthy adults, a professionally applied hair-smoothing treatment is routine, but safety depends on the product and your own hair and skin. Ask what is in it, whether it releases formaldehyde, and whether a patch test is advised. Be wary of anyone promising it is completely risk-free." }}]}
```

*(from [`schema/hair-botox-in-vadodara.jsonld`](../clients/the-shvet-salon/schema/hair-botox-in-vadodara.jsonld),
produced by `scripts/build_schema.py` - the schema text is the page text, as Google requires.)*

## 8 · The checks that prove it

```bash
python scripts/seo_lint.py clients/the-shvet-salon/content      # → 6 pages · 0 errors · 0 warnings
python scripts/verify_claims.py clients/the-shvet-salon         # → 18 claims · 34 verbatim evidence quotes · 0 failures
python -m unittest discover -s tests                            # → 18 tests, OK
```

All three also run on every push in GitHub Actions (see the badge in the [README](../README.md)).

---

## 9 · What the system refused to invent

Every item below is something a typical AI-written salon blog would state confidently. Here is what *this* repo does
instead, quoted from the articles:

| Gap in the public sources | What a naive draft would write | What the article actually says |
|---|---|---|
| **Price of balayage** | "Balayage in Vadodara costs ₹X-Y" | "We are not going to quote a number here, because any article that gives one price for everyone is guessing." + 6 price drivers + rate-card pointer ([S1](../clients/the-shvet-salon/content/supporting/01-balayage-in-vadodara.md)) |
| **Whether bridal packages / trials exist** | "Our bridal packages include a free trial" | "Ask whether a trial is available and what it includes when you reserve your date." ([S3](../clients/the-shvet-salon/content/supporting/03-wedding-makeup-in-vadodara.md)) |
| **Academy fees & certificate** | "Affordable fees, government-recognised certificate" | "Fees are not published in the academy's announcement, so we will not guess." / "Certificate details are not stated…ask what certificate is issued, by whom." ([S5](../clients/the-shvet-salon/content/supporting/05-hairdressing-course-in-vadodara.md)) |
| **Safety of hair botox** | "100% safe, no side effects" | "Be wary of anyone who says it is completely risk-free" (see §6) |
| **Reviews / ratings** | "Rated 4.9★ by 500+ clients" | Not mentioned. The brief forbids it; the schema never emits `aggregateRating`. |
| **The stylist's name & the street address** | Made-up name/address | Not used. Listed as priority items **A1/A2** in [facts to verify](06-facts-to-verify.md). |
| **Award claims** | "Award-winning, the best in Gujarat" | "…announced on its Instagram… The salon says…" - attributed, with the verbatim post in the evidence snapshot; plus the caveat that awards are "not a guarantee of your result". |

## 10 · What the checks caught *while this repo was being built*

The first full lint run on the first drafts failed - which is the point. Nothing below was cherry-picked; these are the
real first-run results, and each was fixed:

| First-run finding | Check that caught it | Fix |
|---|---|---|
| Pillar linked each spoke **twice** (overview + deep-dive sections) | Link rules (`expected exactly 1 link`) | Removed duplicate links from the overview section |
| S1 primary keyword **missing from the first 100 words** | Keyword placement | Rewrote the quick answer to lead with *balayage in Vadodara* |
| S2 used the banned words "100% safe" and "cure" (in negations) | Banned words read from the brief | Re-phrased: "completely risk-free", "repair deep damage for good" |
| S3 (1,262 words) and S5 (1,243) **under their length targets** | Length check | Added genuinely useful sections (outfit/hair coordination, group bookings, how to get the most from a 2-month course) - not padding |
| S5 meta description **161 chars**, H1 75 chars | Title/meta/H1 limits | Trimmed |
| Pillar claimed "Raaga" without a registered source (new claim check) | `verify_claims.py` sensitive-token guard | Registered the sentence against the verbatim post |
| A bug in the *checker itself* (dropped text after a horizontal rule) | Failing claim checks that shouldn't fail | Fixed the splitter; added regression tests |

## 11 · Reproduce all of it

```bash
git clone https://github.com/Dhruv-patel0506/FUTURE_PE_03.git && cd FUTURE_PE_03
pip install -r requirements.txt
python scripts/seo_lint.py clients/the-shvet-salon/content
python scripts/verify_claims.py clients/the-shvet-salon
python -m unittest discover -s tests -v
```

To see the checks **fail**, break one thing - for example, open
`clients/the-shvet-salon/content/supporting/01-balayage-in-vadodara.md`, add `Balayage costs ₹4,500.` to the end and
re-run the linter. It exits with code 1 and `price-like text found`.
