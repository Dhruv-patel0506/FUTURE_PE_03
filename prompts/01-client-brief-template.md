# 01 · Client Brief Template (the only thing you change per client)

> **Use:** Copy this file to `clients/<client-slug>/client-brief.md`, fill every field,
> and paste the filled block into each prompt wherever you see `{{CLIENT_BRIEF}}`.
> **Rule:** if you don't know a field, write `UNKNOWN` - never guess. Unknowns become
> `NEEDS-FACT:` items instead of invented claims.
>
> A filled example lives at
> [`clients/the-shvet-salon/client-brief.md`](../clients/the-shvet-salon/client-brief.md);
> a second, fictional one at
> [`clients/_example-dental-clinic/client-brief.md`](../clients/_example-dental-clinic/client-brief.md)
> shows the same system running for a different industry and city.

```yaml
# ─────────────  1. IDENTITY  ─────────────
business_name:            # exact public name
business_type:            # e.g. unisex salon & academy / dental clinic / coaching institute
handle_or_website:        # Instagram, website, link-in-bio
phone_public:             # only the number the business already publishes
address_public:           # what the business already publishes (area/city is enough if no street)
city:                     # primary city
neighbourhood:            # micro-location, e.g. Nizampura
nearby_areas:             # areas customers realistically come from (verify)
state_country:
languages_customers_use:  # e.g. English, Hindi, Gujarati
spelling_locale:          # en-IN / en-GB / en-US

# ─────────────  2. OFFER  ─────────────
services:                 # one line each; mark source = (verified on <where>) or (UNVERIFIED)
  - name:
    description:
    source:
signature_strengths:      # proof points the business can really back up (awards, training, years)
  - claim:
    source:
price_policy:             # e.g. "Never quote numbers; point to rate card" / "may quote ranges"
booking_methods:          # call / DM / WhatsApp / link / walk-in
rate_card_or_menu_url:

# ─────────────  3. AUDIENCE & GOALS  ─────────────
audiences:                # 2-4 real personas with the question each is asking Google
  - persona:
    situation:
    typical_searches:
primary_goal:             # e.g. "calls and DMs for hair colour appointments"
secondary_goals:          # e.g. "trust", "local authority", "academy admissions"
primary_cta:              # the one action every page pushes
secondary_cta:

# ─────────────  4. BRAND & COMPLIANCE  ─────────────
brand_voice:              # 3-5 adjectives + example sentence
words_to_use:
words_to_avoid:           # e.g. "cheap", "miracle", "guaranteed"
compliance_notes:         # patch tests, no medical claims, photo consent, etc.

# ─────────────  5. COMPETITIVE CONTEXT  ─────────────
competitor_types:         # describe, don't attack (e.g. "national chains", "home-based makeup artists")
differentiators:          # what is genuinely different
known_gaps_in_serps:      # what competitors' pages fail to answer (fill after research)

# ─────────────  6. SEO CONSTRAINTS  ─────────────
site_state:               # has website? blog? Google Business Profile?
url_pattern:              # e.g. /blog/<slug>/
existing_content:         # list URLs so nothing cannibalises
target_cluster_size:      # default: 1 pillar + 5 supporting
```

---

### Field-by-field guidance (for the strategist filling it in)

- **`services` + `source`** - mark each with where you saw it (Instagram caption, website,
  conversation with owner). Anything `UNVERIFIED` may be mentioned only generically.
- **`signature_strengths`** - the E-E-A-T raw material. "Winner of X" is only usable with a
  source link or the owner's confirmation; otherwise phrase it as "the salon says".
- **`price_policy`** - decide *before* writing. Many local businesses don't publish prices; the
  content should then teach readers *what drives price* and send them to the rate card.
- **`audiences`** - write the *query*, not the demographic. "Girl in Vadodara who wants
  balayage but is scared of damage" produces better H2s than "women 18-35".
- **`known_gaps_in_serps`** - fill after [prompt 02](02-keyword-intent-research.md); the gap is
  your angle.
