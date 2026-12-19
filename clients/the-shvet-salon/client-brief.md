# Client Brief - The Shvet Salon & Academy (@theshvetsalon)

> Filled from the [template](../../prompts/01-client-brief-template.md).
> **Source of every fact:** the salon's own public Instagram profile and captions
> (@theshvetsalon, @theshvetacademy) and its public Linktree
> (`linktr.ee/theshvetsalon`), read on **18 Dec 2026**. Anything not found there is marked
> `UNKNOWN` and is deliberately *not* used as a fact in the content.

```yaml
# ─────────────  1. IDENTITY  ─────────────
business_name: "The Shvet Salon & Academy"       # IG display name; handle @theshvetsalon
alt_spellings_seen: ["The Shwet Salon", "Shvet Salon"]   # used by the salon itself in a hashtag -> brand-search variants
business_type: "Unisex salon (hair, skin, makeup) with a hairdressing academy (@theshvetacademy)"
handle_or_website:
  instagram: "https://www.instagram.com/theshvetsalon/"
  academy_instagram: "@theshvetacademy"
  link_hub: "https://linktr.ee/theshvetsalon"      # lists: rate card, book appointment, Google review link, Facebook, Instagram, "our website"
  website: "https://shvetsalon.in/"                 # from the ACADEMY's Instagram bio link; could not be fetched from the research environment -> owner to confirm it is live
phone_public: "79-84804559 (+91 7984804559)"        # published in IG bio and captions
address_public: "Nizampura, Vadodara"               # published in IG bio; street address UNKNOWN
street_address: UNKNOWN                             # REQUIRED before publishing (see docs/06-facts-to-verify.md, item A2)
postal_code: UNKNOWN
instagram_location_pin:                             # LEAD ONLY - a map pin on a post, not a postal address
  name: "The Shvet Salon"
  lat: 22.302930
  lng: 73.197460
  source: "post:DbXIeW0zczi (research/evidence/source-snapshot-2026-12-18.json)"
  status: "unconfirmed - owner to confirm the postal address and Google Maps pin"
  reverse_geocode_hint: "Nearest road per OpenStreetMap (2026-12-19): Kharivav Road, Nava Bazaar, Vadodara 390001 - a road, not the salon; area differs from published Nizampura. DO NOT publish."
lead_stylist:                                       # REQUIRED for author bylines / Person schema (item A1)
  name: UNKNOWN
  role: UNKNOWN                                     # e.g. founder & lead colourist
  bio: UNKNOWN
  credentials_claimed:                              # statements found in public sources - not yet confirmed by the owner
    - "Matrix Hair Color Transformer 2026 winner, Highlights, Bangkok (claims-register C05)"
    - "Raaga Professional Skin Expert zonal winner 2026 (C07)"
    - "Academy bio: 14+ yrs experience, 'Trained 22k+ student @L'O'rèal India', 'Best technical educator in 2015, Paris' (C98/C99 - unverified, conflicts with the '18+ years' in C09)"
city: "Vadodara"                                    # also known as Baroda
neighbourhood: "Nizampura"
nearby_areas: UNKNOWN                               # do not list areas in content until the owner confirms
state_country: "Gujarat, India"
languages_customers_use: ["English", "Hindi", "Gujarati"]   # assumption for a Vadodara audience - confirm
spelling_locale: "en-IN"                            # colour, centre, programme

# ─────────────  2. OFFER  ─────────────
services:
  - name: "Hair colour - balayage, highlights, brunette & cool-tone shades, custom colour"
    source: "IG captions Nov-Dec 2026; bio says 'Balayage Expert'"
  - name: "Hair botox treatment (frizz control, shine, smoothness)"
    source: "IG caption 2 Dec 2026 - benefits as the salon states them"
  - name: "Curly haircut"
    source: "IG caption 16 Dec 2026"
  - name: "Haircuts & hairstyling (unisex)"
    source: "Bio: 'Unisex Salon - Hair | Skin | Makeup'; curly-cut post says 'book your haircut appointment'"
  - name: "Makeup - soft glam, subtle/natural, elegant; festive & wedding-season bookings"
    source: "IG captions 30 Nov and 4 Dec 2026 ('Bookings are now OPEN for the festive & wedding season')"
  - name: "Skin services (bio lists 'Skin'; the stylist is a Raaga Professional Skin Expert zonal winner 2026)"
    source: "Bio + IG post 9 Sep 2026. Specific skin menu items UNKNOWN"
  - name: "Hairdressing Academy - 2-Month Professional Hairdressing Course"
    source: "IG caption 13 Dec 2026"
    curriculum_as_stated: >
      Professional hair cutting techniques; trending & contemporary haircuts; hair colour theory
      & science; global colour, highlights & balayage; advanced colour techniques; modern styling
      & finishing; professional product knowledge; practical hands-on salon training.
    academy_promises_as_stated: >
      Personal guidance from an experienced professional; practical in-person training;
      industry-relevant techniques; explore opportunities in the hairdressing industry; build
      skills to start your own professional journey. "18+ years of industry experience."
    unknown: "Fees, batch dates, certificate details, class size, eligibility"
signature_strengths:
  - claim: "Matrix Hair Color Transformer 2026 winner, Highlights, Bangkok (the salon says: 150 finalists from 50,000+ entries)"
    source: "IG post 29 Jul 2026 (salon's own statement). The competition itself - Matrix Pro Hair Transformers 2026 in Bangkok - is also referenced by Professional Beauty India (public posts)."
    usage_rule: "Always attribute as the salon's own statement ('the salon says' / 'as announced by the salon')."
  - claim: "Raaga Professional 'Skin Expert' - Zonal Winner 2026"
    source: "IG post 9 Sep 2026"
    usage_rule: "Attribute to the salon's post; do not elaborate on what the award measures."
  - claim: "Balayage expert; unisex salon covering hair, skin and makeup"
    source: "IG bio"
  - claim: "Runs a hairdressing academy; academy post cites 18+ years of industry experience"
    source: "IG caption 13 Dec 2026"
  - claim: "Instagram: ~2.3K followers; salon on Linktree since Feb 2022"
    source: "IG profile; Linktree 'About this account'"
    usage_rule: "Do not use follower counts as proof of quality."
price_policy: "Never state a price. Explain what drives price and send readers to the salon's rate card (Linktree link 'Check Our Rate Card')."
booking_methods: ["Call 79-84804559", "DM on Instagram", "Book Your Appointment link on Linktree"]
rate_card_or_menu_url: "https://linktr.ee/theshvetsalon (button: 'Check Our Rate Card')"

# ─────────────  3. AUDIENCE & GOALS  ─────────────
audiences:
  - persona: "Colour-curious city woman"
    situation: "Wants balayage/highlights but worries about damage, cost and ending up with the wrong tone"
    typical_searches: ["balayage in Vadodara", "balayage vs highlights", "best hair colour salon Vadodara"]
  - persona: "Frizz-fighter"
    situation: "Humid-climate frizz; has heard of hair botox / keratin and doesn't know which is safe or right"
    typical_searches: ["hair botox in Vadodara", "is hair botox safe", "hair botox vs keratin"]
  - persona: "Bride, wedding guest or festive-season client"
    situation: "Needs a trustworthy makeup booking before a date that cannot move"
    typical_searches: ["wedding makeup in Vadodara", "soft glam makeup Vadodara", "festive makeup near me"]
  - persona: "Curly-haired client"
    situation: "Has been burned by cuts that ignore curl pattern"
    typical_searches: ["curly haircut in Vadodara", "curly hair salon near me"]
  - persona: "Aspiring hairstylist (and their parent)"
    situation: "Considering a career in hairdressing; wants a short, practical course"
    typical_searches: ["hairdressing course in Vadodara", "hair academy Vadodara", "hair stylist course after 12th"]
  - persona: "Local first-timer / newcomer"
    situation: "New to Vadodara or switching salons; wants a unisex place they can trust"
    typical_searches: ["best salon in Vadodara", "unisex salon in Nizampura Vadodara"]
primary_goal: "Qualified enquiries - calls, Instagram DMs and booking-link clicks - for hair colour, treatments and makeup"
secondary_goals: ["Trust (expertise made visible)", "Local authority in Nizampura / Vadodara", "Academy admissions"]
primary_cta: "Call 79-84804559 or DM @theshvetsalon to book a consultation"
secondary_cta: "Check the rate card on the salon's Linktree"

# ─────────────  4. BRAND & COMPLIANCE  ─────────────
brand_voice: "Warm, expert, confident, aspirational-but-honest. Sample: 'A good colour appointment starts with a conversation, not a swatch.'"
words_to_use: ["transformation", "consultation", "tailored", "healthy-looking", "dimension", "shine"]
words_to_avoid: ["cheap", "miracle", "guaranteed", "permanent fix", "100% safe", "cure"]
compliance_notes:
  - "No guaranteed results; outcomes depend on hair history, texture and aftercare."
  - "Patch test / consultation language on all chemical, colour and skin content."
  - "No medical claims about hair loss, scalp or skin conditions; refer to a doctor/dermatologist."
  - "No client photos, testimonials or before/after claims in these pages (consent not on file)."
  - "Never publish a price; never invent hours, reviews or ratings."

# ─────────────  5. COMPETITIVE CONTEXT  ─────────────
competitor_types: ["Directory/aggregator pages (listing-style, thin on advice)", "Chain salons and academies", "Independent salons and home-based makeup artists active on Instagram"]
differentiators:
  - "Colour specialism backed by a competition win (as stated by the salon)"
  - "Hair + skin + makeup + academy in one brand"
  - "Teaching culture (academy) -> credible educator voice for how-to content"
known_gaps_in_serps: "To be confirmed by SERP check (see research/keyword-intent-map.md). Hypothesis: directory pages list salons but do not explain process, safety, cost drivers or how to choose."

# ─────────────  6. SEO CONSTRAINTS  ─────────────
site_state: "Website URL UNKNOWN; Google Business Profile status UNKNOWN (Linktree has a 'Review Us On Google' link, which suggests a profile exists)"
url_pattern: "/blog/<slug>/"
existing_content: UNKNOWN
target_cluster_size: "1 pillar + 5 supporting"
```

## Facts the owner must confirm before publishing
See [`docs/06-facts-to-verify.md`](../../docs/06-facts-to-verify.md).
