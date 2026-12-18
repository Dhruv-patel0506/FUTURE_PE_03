# Content Cluster Plan - The Shvet Salon (Vadodara)

> Output of [prompt 03](../../../prompts/03-cluster-planner.md). Inputs: the
> [client brief](../client-brief.md) and the [keyword & intent map](keyword-intent-map.md).

## 1 · The cluster at a glance

```mermaid
flowchart TD
    P["PILLAR<br/>Best Salon in Vadodara<br/>(how to choose + what to expect)"]
    S1["S1 · Balayage in Vadodara<br/>colour specialism"]
    S2["S2 · Hair Botox in Vadodara<br/>is it safe? aftercare"]
    S3["S3 · Wedding & Festive Makeup<br/>planning guide"]
    S4["S4 · Curly Haircut in Vadodara<br/>problem-specific"]
    S5["S5 · Hairdressing Course<br/>Academy admissions"]
    P --> S1 & S2 & S3 & S4 & S5
    S1 --> P
    S2 --> P
    S3 --> P
    S4 --> P
    S5 --> P
    S1 -. "frizz after colour?" .-> S2
    S2 -. "colour + smoothing" .-> S1
    S4 -. "frizz vs curls" .-> S2
    S5 -. "learn balayage" .-> S1
```

## 2 · Page specifications

| | **Pillar** | **S1** | **S2** | **S3** | **S4** | **S5** |
|---|---|---|---|---|---|---|
| **File** | [`pillar-best-salon-in-vadodara.md`](../content/pillar-best-salon-in-vadodara.md) | [`01-balayage-in-vadodara.md`](../content/supporting/01-balayage-in-vadodara.md) | [`02-hair-botox-in-vadodara.md`](../content/supporting/02-hair-botox-in-vadodara.md) | [`03-wedding-makeup-in-vadodara.md`](../content/supporting/03-wedding-makeup-in-vadodara.md) | [`04-curly-haircut-in-vadodara.md`](../content/supporting/04-curly-haircut-in-vadodara.md) | [`05-hairdressing-course-in-vadodara.md`](../content/supporting/05-hairdressing-course-in-vadodara.md) |
| **Primary keyword** | best salon in Vadodara | balayage in Vadodara | hair botox in Vadodara | wedding makeup in Vadodara | curly haircut in Vadodara | hairdressing course in Vadodara |
| **Secondary** | unisex salon in Vadodara; salon in Nizampura Vadodara; hair salon in Vadodara | balayage vs highlights; balayage cost in Vadodara; hair colour in Vadodara | is hair botox safe; hair botox vs keratin; hair botox cost | bridal makeup in Vadodara; soft glam makeup; makeup trial | curly hair salon near me; how to cut curly hair; best haircut for curly hair | hair academy in Vadodara; hair stylist course; balayage course |
| **Intent** | COMM / LOCAL | COMM / INFO | INFO → COMM | COMM / TRANS | COMM / LOCAL | COMM / TRANS |
| **Target reader** | First-time or switching client choosing a salon | Colour-curious client afraid of damage and wrong tone | Frizz-fighter weighing treatments | Bride or guest with a fixed date | Curly-haired client burned by past cuts | Aspiring stylist (and parent) |
| **Words** | 2,800-3,200 | 1,500-1,800 | 1,500-1,800 | 1,500-1,800 | 1,300-1,600 | 1,400-1,700 |
| **Business goal** | Calls/DMs; brand trust | Colour consultations | Treatment bookings (with safety trust) | Early makeup bookings | Haircut bookings | Academy enquiries |
| **Primary CTA** | Call / DM to book a consultation | Book a colour consultation | Book a hair consultation | Reserve your date + trial | Book a curly-cut consultation | Call to ask about admissions |
| **Gap it fills** | Decision guide, not a directory listing | Process + safety + cost drivers | Honest safety + botox vs keratin | A *planning timeline* | Method + what to say to a stylist | Who it's for + what to ask |
| **Must NOT claim** | "Best" without criteria; prices; ratings | Prices; guaranteed tone; "no damage" | "Safe for all"; medical claims; ingredient specifics | Bridal packages (unconfirmed); prices; availability | Hair-type guarantees | Fees; certificate body; placement/job guarantees |

## 3 · Link plan

<a id="link-plan"></a>

### Hub-and-spoke rules applied
- Pillar → each supporting page once, in the section where it is discussed.
- Each supporting page → pillar once, early-to-mid, anchor = a natural variant of "best salon in Vadodara".
- Sideways links: only where the reader's next question is the other page (dotted lines above), max 2 per page.

### Link ledger (planned → built; verified by `scripts/seo_lint.py`)

| From | Anchor text (examples) | To | Reader intent behind the link |
|---|---|---|---|
| Pillar | "balayage in Vadodara" | S1 | "Tell me more about colour" |
| Pillar | "hair botox in Vadodara" | S2 | "Is it safe? what is it?" |
| Pillar | "wedding makeup in Vadodara" | S3 | "I have a wedding" |
| Pillar | "curly haircut in Vadodara" | S4 | "My curls are tricky" |
| Pillar | "hairdressing course in Vadodara" | S5 | "I want to learn" |
| S1-S5 | "best salon in Vadodara" / "how to choose a salon in Vadodara" | Pillar | "How do I pick a salon at all?" |
| S1 | "hair botox" | S2 | Colour often brings frizz questions |
| S2 | "balayage" | S1 | Smoothing + colour sequencing |
| S5 | "balayage" | S1 | Academy teaches balayage → proof by example |
| S3 | - | (pillar only) | Keeps the booking funnel simple |
| S4 | "hair botox" | S2 | Smoothing treatments can change how curls form |

**Orphan check:** every page has ≥ 1 inbound link from the pillar and the pillar has 5 inbound links from the spokes. ✅

## 4 · Cannibalisation check

| Pair | Risk | Resolution |
|---|---|---|
| Pillar vs S1 ("hair colour in Vadodara" vs "balayage in Vadodara") | Medium | Pillar's colour section stays at overview level and links to S1; "hair colour in Vadodara" is only a *secondary* of the pillar, *not* of S1's H1/title. |
| S2 vs S4 (frizz vs curls) | Low | S4 is about *cutting for curl pattern*; S2 is about *chemical smoothing*; each warns about the other (sideways mention, no overlap of primary keyword). |
| S5 vs S1 (balayage course vs balayage service) | Low | Different intent (enrol vs book). S5 mentions colour as curriculum only. |

## 5 · Publishing order

| Wave | Pages | Why |
|---|---|---|
| 1 (now) | **S3 Wedding makeup** | Wedding season is live (bookings already open on the salon's Instagram, Dec 2026) - the clock is ticking. |
| 1 | **S1 Balayage** | Strongest proof (the salon's colour win) → fastest authority. |
| 1 | **Pillar** | Publish with S1 + S3 live so its links are not dead ends; update as spokes follow. |
| 2 | **S5 Academy** | Admissions are open now; independent revenue stream. |
| 2 | **S2 Hair botox**, **S4 Curly haircut** | Evergreen; ship within 2-3 weeks. |

## 6 · Measurement plan

| Page | Leading indicators (Search Console) | Business indicators |
|---|---|---|
| Pillar | Impressions & avg. position for "best salon in Vadodara", "unisex salon in Vadodara", "salon in Nizampura" | Calls & direction requests on Google Business Profile; DMs mentioning "saw your blog" |
| S1 | Clicks for "balayage in Vadodara" + cost/vs queries | Colour-consultation bookings; Linktree "rate card" clicks |
| S2 | Impressions for "is hair botox safe" (PAA/snippet) | Treatment enquiries |
| S3 | Impressions rising Oct→Feb; trial bookings | Makeup bookings with dates |
| S4 | Local-intent clicks | Haircut bookings from curly-hair searchers |
| S5 | Clicks for "hairdressing course in Vadodara" | Admission calls / DMs |

**Tagging:** use UTM links in the Linktree/Instagram bio and in-article CTAs
(`?utm_source=blog&utm_medium=seo&utm_campaign=<slug>`), and ask new clients "How did you find us?"

## 7 · Next-quarter backlog (8-10 topics)

| # | Topic | Primary keyword (hypothesis) | Needs first |
|---|---|---|---|
| 1 | Facial / skin treatment guide | facial in Vadodara | Verified skin menu |
| 2 | Hair colour shades for Indian skin tones | hair colour for Indian skin tone | - |
| 3 | Balayage aftercare & purple-shampoo guide | balayage maintenance | - |
| 4 | Haircut for men in Vadodara | men's haircut in Vadodara | Confirm men's services |
| 5 | Hair spa vs hair botox vs keratin | hair spa in Vadodara | - |
| 6 | Pre-wedding skin & hair timeline (3 months) | pre-wedding prep | - |
| 7 | Monsoon hair care in Vadodara | monsoon hair care | Publish Jun |
| 8 | How to become a hairstylist in India | how to become a hairstylist | Academy details |
| 9 | Best haircut for face shape | haircut for face shape | - |
| 10 | Salon hygiene checklist | salon hygiene | - |
