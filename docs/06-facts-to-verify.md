# 06 · Facts to verify with the owner before publishing - The Shvet Salon & Academy

> **Why this file exists.** The content was written *only* from what the salon has published itself
> (Instagram bio + captions of @theshvetsalon, and its Linktree), read on 18 Dec 2026. The
> content is deliberately worded to avoid claims beyond that. This list is what the owner must
> confirm - or supply - to make the pages stronger and safe to publish.

## 1 · Claims currently in the content (confirm they are accurate and OK to publish)

| # | Claim in the content | Where used | Source | Ask the owner |
|---|---|---|---|---|
| 1 | Unisex salon for **hair, skin and makeup** | Pillar, all CTAs | IG bio | Is the skin menu offered at the salon? Which services exactly? |
| 2 | **Balayage specialist** | S1, Pillar | IG bio ("Balayage Expert") | OK to use "specialist"? |
| 3 | **Matrix Hair Color Transformer 2026 winner - Highlights, Bangkok**; "150 finalists from 50,000+ entries" | S1, S5, Pillar | IG post (29 Jul 2026) + bio | Confirm wording, category, and who the winner is. Is there a certificate/press link to cite? |
| 4 | **Raaga Professional "Skin Expert" - Zonal Winner 2026** | Pillar, S5 | IG post (9 Sep 2026) | Confirm wording; what does the title recognise? |
| 5 | Hair botox benefits (frizz, shine, softness, smoother) | S2, Pillar | IG caption (2 Dec 2026) | Which product line is used? Is it formaldehyde-free? Is a patch test offered? How long do results usually last? |
| 6 | Curly haircut described as "enhancing natural texture, creating volume, defining curls" | S4, Pillar | IG caption (16 Dec 2026) | Dry cut, wet cut or both? Any curl-care product recommendations? |
| 7 | Makeup looks: subtle, soft glam, natural, elegant; festive & wedding bookings **open** | S3, Pillar | IG captions (30 Nov, 4 Dec 2026) | Are **bridal** packages offered? Are **trials** offered? Do you travel to venues? How many people per morning? |
| 8 | **2-Month Professional Hairdressing Course**, curriculum list, "18+ years of industry experience" | S5, Pillar | IG caption (13 Dec 2026) | See §2 below |
| 9 | Booking by **call 79-84804559**, DM, Linktree "Book Your Appointment" | All | Bio + captions + Linktree | Is that the best number? WhatsApp available? Reply time? |
| 10 | **Rate card** is available from the Linktree | All cost sections | Linktree | Is the rate card current and public? |
| 11 | "Also known as The Shwet Salon" | Brief / keyword map | IG hashtag | Which spelling is the legal/preferred brand? |

## 2 · Missing facts (currently `UNKNOWN`; adding them would strengthen E-E-A-T and conversions)

**Business basics**
- [ ] Full street address, landmark, parking, Google Maps pin
- [ ] Opening hours; walk-ins vs appointment-only
- [ ] Website URL ("Our website" is on the Linktree but the address was not captured)
- [ ] Google Business Profile link and current review count/rating (only publish real, visible ratings)
- [ ] Languages spoken by the team (English/Hindi/Gujarati)
- [ ] Neighbouring areas customers come from (so the local copy can name them truthfully)

**People (E-E-A-T)**
- [ ] Name, photo, bio and training history of the lead stylist/owner (author byline for every article)
- [ ] Team size and specialisations (cutting, colour, makeup, skin)
- [ ] Years the salon has been open (the Linktree shows the salon on Linktree since Feb 2022 - not necessarily the founding date)

**Services & products**
- [ ] Full service list (men's grooming? facials? hair spa? nails?)
- [ ] Brands/product lines used (hair colour, smoothing, skin, makeup)
- [ ] Hygiene practices to cite (sanitisation, fresh capes, disposables)
- [ ] Patch-test / consultation policy

**Academy**
- [ ] Course fee and what it includes; kit costs
- [ ] Batch dates, class timings, batch size, eligibility
- [ ] Certificate: who issues it, what it states
- [ ] Hours of practical vs theory; model/mannequin practice
- [ ] Placement/career support, if any (and whether it can be claimed)

**Proof (use only with permission)**
- [ ] Before/after photos with client consent
- [ ] Written client testimonials with permission to publish names/initials
- [ ] Press mentions, certificates, competition photos

## 3 · Compliance double-checks
- [ ] No guaranteed results or medical claims anywhere in the content
- [ ] Safety notes are acceptable to the stylist (patch tests, strand tests, consultation)
- [ ] Competition/award wording matches what the organiser permits (logos, "official" claims)
- [ ] Photo/video consent for any imagery added to the blogs

## 4 · After the owner answers
1. Update [`client-brief.md`](../clients/the-shvet-salon/client-brief.md) (replace `UNKNOWN`).
2. Re-run prompts 05/07/08 on the affected pages, **or** edit by hand where simple.
3. Re-run `python scripts/seo_lint.py clients/the-shvet-salon/content`.
4. Regenerate schema: `python scripts/build_schema.py clients/the-shvet-salon --site-url <real site>`.
5. Bump `last_reviewed` in each article's front matter.
