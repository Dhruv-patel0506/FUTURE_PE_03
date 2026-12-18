# 04 · Local SEO Playbook - The Shvet Salon (Nizampura, Vadodara)

On-page local adaptation is in [prompt 08](../prompts/08-local-seo-adaptation.md). This playbook covers
everything *around* the blog posts that makes local search work. Items marked 🔎 depend on facts to confirm
(see [facts to verify](06-facts-to-verify.md)).

## 1 · The local keyword grid

Service × location combinations, mapped to the page that owns them. One page per intent - never clone pages per suburb.

| Service | City term | Neighbourhood term | Owner page |
|---|---|---|---|
| general salon | best salon in Vadodara · unisex salon in Vadodara | salon in Nizampura Vadodara | Pillar |
| hair colour / balayage | balayage in Vadodara · hair colour in Vadodara | colour appointment, Nizampura | S1 |
| hair botox / frizz | hair botox in Vadodara | - | S2 |
| makeup | wedding makeup in Vadodara · bridal makeup in Vadodara | makeup in Nizampura | S3 |
| curls | curly haircut in Vadodara | - | S4 |
| academy | hairdressing course in Vadodara · hair academy Vadodara | The Shvet Academy Nizampura | S5 |

Also test Hindi/Gujarati phrasing and "Baroda" in Google Autosuggest; add variants that appear.

## 2 · Google Business Profile (GBP) checklist 🔎

The map pack drives most "near me" calls; the blog supports it, it does not replace it.

- [ ] Claim/verify the profile (the Linktree already has a "Review Us On Google" link - confirm which profile it points to).
- [ ] **Name = real business name** ("The Shvet Salon & Academy"). Never add keywords or city to the name - it violates Google's guidelines.
- [ ] **Primary category:** Hair salon (or Beauty salon, whichever represents the main revenue). **Additional:** Makeup artist, Beauty salon, Hair colouring service (only categories that truly apply), and consider a separate listing/category approach for the academy after checking Google's rules on multiple listings at one address.
- [ ] **Address & service area:** exact street address 🔎 (not yet public in the brief) + map pin. Do not list a service area unless the business travels to clients.
- [ ] **Phone:** 79-84804559 - same format everywhere (see NAP below).
- [ ] **Hours** 🔎, **website** 🔎 (link the pillar or home), **booking link** (Linktree "Book Your Appointment").
- [ ] **Services list** - hair colour, balayage, highlights, hair botox, curly haircut, makeup, skin; each with a one-line description (no prices unless the owner wants them).
- [ ] **Description** (≤ 750 chars): who you are, what you're known for, where you are, how to book. Mention Nizampura, Vadodara once. No claims you cannot support.
- [ ] **Photos:** storefront, interior, team, work samples, academy classroom (with client consent for faces).
- [ ] **Posts:** weekly - link each new blog to GBP posts with UTM tags.
- [ ] **Q&A:** seed 5 real questions the team gets (e.g. "Do you do men's haircuts?" "Do I need an appointment for balayage?") and answer them.
- [ ] **Messaging / call tracking:** decide the one primary response channel (call vs DM) and stick to it.

## 3 · NAP consistency (Name · Address · Phone)

Use **exactly** this block everywhere the salon is listed (website footer, GBP, directories, schema):

```
The Shvet Salon & Academy
Nizampura, Vadodara, Gujarat, India   ← replace with the full street address once confirmed 🔎
79-84804559  (+91 79848 04559)
```

Mismatched names/numbers across directories confuse Google's local entity matching.

## 4 · Reviews (the strongest local prominence signal)

- Send every happy client the **Google review link** (already on the Linktree) after the service - in person, by WhatsApp or by DM.
- **Never** buy, fake or "gate" reviews (only asking happy clients) - it breaks Google's policy and Indian consumer-protection norms.
- **Reply to every review** within 48 hours: thank, name the service, never share private details.
- Ask clients to mention the *service* ("balayage", "wedding makeup") in their own words - this helps relevance naturally.
- Track: number of new reviews/month, average rating, response rate.

## 5 · Citations & profiles

Priority list (verify each is relevant and free to claim): Google Business Profile → Bing Places → Apple Business Connect → Facebook page (already on Linktree) → Instagram profile (already live) → India-wide directories the salon's clients actually use (e.g. Justdial, Sulekha, Magicpin) → local Vadodara business listings. Keep NAP identical. Ignore low-quality bulk "citation packages".

## 6 · Website & structured data

- Footer NAP + embedded map + click-to-call on mobile.
- Add the generated [`local-business.jsonld`](../clients/the-shvet-salon/schema/local-business.jsonld) sitewide; add address street, geo, hours and `url` once confirmed. **Do not add `aggregateRating` unless real, visible reviews exist on the page.**
- Add each article's JSON-LD from [`clients/the-shvet-salon/schema/`](../clients/the-shvet-salon/schema/).
- Page speed on mobile (most local searchers are on phones), HTTPS, readable fonts.

## 7 · Bridging Instagram → blog → booking

The salon's audience lives on Instagram (~2.3K followers). Turn that into search authority:

1. Put each new blog in the **Linktree** (and the bio link for the pillar).
2. Turn each Reel into a **blog embed** (the same work, explained in depth).
3. Keep **location + service in captions** (the salon already uses "Nizampura, Vadodara" and hashtags like #HairColorVadodara) - maintain the consistency.
4. Add **UTM parameters**: `?utm_source=instagram&utm_medium=social&utm_campaign=<slug>`.
5. Use "link in bio → rate card" for price-curious viewers; it keeps pricing policy intact.

## 8 · 90-day local plan

| Week | Action |
|---|---|
| 1 | Confirm facts; claim/optimise GBP; fix NAP everywhere; publish S3 (wedding) + S1 (balayage) |
| 2 | Publish pillar; add schema; submit sitemap/URLs in Search Console |
| 3 | Publish S5 (academy); first GBP posts with UTMs; start review requests |
| 4-5 | Publish S2 + S4; seed GBP Q&A; add photos |
| 6-8 | Review Search Console: queries, impressions, CTR; refresh titles/FAQ with real PAA |
| 9-12 | Start backlog (skin, men's grooming, monsoon hair care); collect 10+ real reviews; seasonal refresh before the next wedding season |

## 9 · Metrics sheet (monthly)

| Metric | Source |
|---|---|
| Impressions / clicks / avg position per page | Search Console |
| GBP views, calls, direction requests, message clicks | GBP Insights |
| Linktree clicks (rate card, booking) | Linktree analytics |
| DMs mentioning blog / "found you on Google" | Manual tag |
| New reviews, rating, response rate | GBP |
| Academy enquiries | Call/DM log |
