# 06 · Facts to verify with the owner before publishing - The Shvet Salon & Academy

> **Why this file exists.** The content was written *only* from what the salon has published itself
> (Instagram bio + captions of @theshvetsalon, and its Linktree), read on 18 Dec 2026. The
> content is deliberately worded to avoid claims beyond that. This list is what the owner must
> confirm - or supply - to make the pages stronger and safe to publish.

## 0 · Priority inputs - the stylist's name and the salon's address

These two are the most valuable missing facts: the name gives every article a real **author byline** (a core
E-E-A-T signal) and the address is what makes the Google Business Profile, the footer NAP block and the
`HairSalon` schema complete. **Neither is published in any source we could reach**, so neither is invented.

| # | Needed | Status | What the public sources do show | Where it goes |
|---|---|---|---|---|
| **A1** | **Lead stylist / owner - full name, role, 2-line bio, photo (with permission)** | ❌ **Not found.** The salon's bio, captions and Linktree never name them; the award posts are written in the first person ("I am beyond grateful…"). | Credentials the stylist/academy *claim*: Matrix Hair Color Transformer 2026 winner (C05) · Raaga Professional Skin Expert zonal winner (C07) · academy bio: "14+ years", "Trained 22k+ student @L'O'rèal India", "Best technical educator in 2015, Paris" (C98/C99, unverified) | `lead_stylist.*` in [`client-brief.md`](../clients/the-shvet-salon/client-brief.md) → article bylines + `Person` author in JSON-LD |
| **A2** | **Full street address, PIN code, Google Maps link** | ❌ **Not found.** Only "NIZAMPURA, VADODARA" is published. | Instagram attached a **map pin** named "The Shvet Salon" (lat 22.30293, lng 73.19746) to one post - a *lead*, not an address. Reverse-geocoding that pin (OpenStreetMap Nominatim, 2026-12-19) returned only the nearest road - **Kharivav Road, Nava Bazaar, Vadodara 390001** - which is a road, not the salon's door, and the area differs from the published "Nizampura". Treat as a hint to check, never as the address | `street_address`, `postal_code` in the brief → footer NAP, GBP, `streetAddress` in JSON-LD |
| **A3** | **Which experience claim is current: "18+ years" or "14+ years"?** | ⚠️ **Conflict in the salon's own data.** The academy's Dec 2026 post says "18+ years of industry experience"; the academy's Instagram bio says "14+ years of experience". | Both quotes are verbatim in the [evidence snapshot](../clients/the-shvet-salon/research/evidence/source-snapshot-2026-12-18.json) | Pillar + S5 currently quote the newer post, attributed to the academy. Fix or drop the number once confirmed. |
| **A4** | **Is `https://shvetsalon.in/` the live website?** | ⚠️ Found as the academy's Instagram bio link; could not be opened from the research environment (retried on 2026-12-19 after the host was allowed: the connection still failed with a gateway error, so the site may be down or the domain may differ). | - | `website` in the brief (already used as `url` in `local-business.jsonld`) |

### Copy-paste request for the owner

```text
Hi! To finish your SEO content we need three details - please reply with:
1. Your full name (as you want it shown), your title (e.g. Founder & Lead Colourist),
   a 2-line bio, and OK to use a profile photo?  (yes / no)
2. The salon's full street address and PIN code (as it appears on Google Maps), plus the Maps link.
3. Is it "18+ years" or "14+ years" of experience for the academy - which is current?
Also: is shvetsalon.in your live website?
```

### Then apply it (2 minutes)

1. Edit `clients/the-shvet-salon/client-brief.md` - replace the `UNKNOWN` values for `street_address`, `postal_code`
   and `lead_stylist.name / role / bio`.
2. Regenerate structured data - the address and `Person` author appear automatically:
   ```bash
   python scripts/build_schema.py clients/the-shvet-salon
   ```
3. Add a one-line byline under each article's H1 (e.g. *"By <name>, <role> at The Shvet Salon & Academy"*), and put the
   address in the NAP block of the pillar's "Visit or book" section.
4. Re-verify and rebuild the PDF:
   ```bash
   python scripts/seo_lint.py clients/the-shvet-salon/content
   python scripts/verify_claims.py clients/the-shvet-salon
   python scripts/build_pack.py clients/the-shvet-salon --pdf
   ```

---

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
| 8 | **2-Month Professional Hairdressing Course**, curriculum list, "18+ years of industry experience" | S5, Pillar | IG caption (13 Dec 2026) | Resolve the 18+/14+ conflict (A3); fees, batch dates, certificate (§2 below) |
| 9 | Booking by **call 79-84804559**, DM, Linktree "Book Your Appointment" | All | Bio + captions + Linktree | Is that the best number? WhatsApp available? Reply time? |
| 10 | **Rate card** is available from the Linktree | All cost sections | Linktree | Is the rate card current and public? |
| 11 | "Also known as The Shwet Salon" | Brief / keyword map | IG hashtag | Which spelling is the legal/preferred brand? |

## 2 · Missing facts (currently `UNKNOWN`; adding them would strengthen E-E-A-T and conversions)

**Business basics**
- [ ] **Full street address + PIN code + Google Maps pin - see A2 above**; also landmark and parking
- [ ] Opening hours; walk-ins vs appointment-only
- [ ] Website - `https://shvetsalon.in/` found via the academy bio but unverified (see A4)
- [ ] Google Business Profile link and current review count/rating (only publish real, visible ratings)
- [ ] Languages spoken by the team (English/Hindi/Gujarati)
- [ ] Neighbouring areas customers come from (so the local copy can name them truthfully)

**People (E-E-A-T)**
- [ ] **Name, photo, bio and training history of the lead stylist/owner - see A1 above** (author byline for every article)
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
