# Client Brief - EXAMPLE ONLY (fictional dental clinic, Bangalore)

> ⚠️ **This is a fictional demonstration** of the [brief template](../../prompts/01-client-brief-template.md)
> for a different industry and city - taken from the assignment's own example
> ("Best Dental Clinic in Bangalore"). The business does not exist, no content was generated for it, and
> nothing here should be published. Its purpose is to show that **only this file changes** when the
> prompt system is reused. Dental content is health-related, so the compliance section is stricter.

```yaml
business_name: "Example Smile Dental Clinic (FICTIONAL)"
business_type: "Multi-dentist dental clinic"
handle_or_website: "UNKNOWN (fictional)"
phone_public: "UNKNOWN (fictional)"
address_public: "Indiranagar, Bangalore"
city: "Bangalore"            # also Bengaluru - target both spellings
neighbourhood: "Indiranagar"
nearby_areas: UNKNOWN
state_country: "Karnataka, India"
languages_customers_use: ["English", "Kannada", "Hindi"]
spelling_locale: "en-IN"

services:
  - name: "General check-ups and cleaning"          # all UNVERIFIED - illustrative
    source: "(UNVERIFIED - example)"
  - name: "Dental implants"
    source: "(UNVERIFIED - example)"
  - name: "Teeth whitening"
    source: "(UNVERIFIED - example)"
  - name: "Root canal treatment"
    source: "(UNVERIFIED - example)"
signature_strengths: []     # none invented; a real brief lists sourced credentials (registration numbers, training)
price_policy: "Never state a price; explain cost drivers; invite a consultation for an estimate."
booking_methods: ["Call", "WhatsApp", "Online form"]

audiences:
  - persona: "Adult with tooth pain who needs an appointment soon"
    typical_searches: ["dentist in Indiranagar", "emergency dentist Bangalore"]
  - persona: "Someone comparing implant options"
    typical_searches: ["dental implant cost in Bangalore", "implant vs bridge"]
  - persona: "Someone worried about whitening safety"
    typical_searches: ["teeth whitening is it safe", "teeth whitening Bangalore"]
  - persona: "New to the city, choosing a family dentist"
    typical_searches: ["how to choose the right dentist", "best dental clinic in Bangalore"]
primary_goal: "Appointment requests (call / WhatsApp)"
secondary_goals: ["Trust", "Local authority in Indiranagar / Bangalore"]
primary_cta: "Call or WhatsApp to book a consultation"

brand_voice: "Calm, reassuring, precise. Sample: 'We explain every step before we begin.'"
words_to_avoid: ["painless guaranteed", "100% safe", "cure", "miracle", "best dentist in India"]
compliance_notes:
  - "Medical/dental content: no diagnosis, no guarantees, no before/after claims without consent."
  - "Include 'consult a qualified dentist' guidance on every treatment page."
  - "Mention that outcomes depend on individual oral health."
  - "Only name credentials that can be verified (e.g. council registration)."

competitor_types: ["Hospital dental departments", "Chain clinics", "Directory listings"]
differentiators: UNKNOWN
known_gaps_in_serps: "Hypothesis: cost pages hide behind 'call for price'; safety questions are answered thinly."
site_state: UNKNOWN
url_pattern: "/blog/<slug>/"
target_cluster_size: "1 pillar + 5 supporting"
```

## What the planner (prompt 03) would output - preview

| Role | Working title | Primary keyword | Intent |
|---|---|---|---|
| **Pillar** | Best Dental Clinic in Bangalore - Services, Cost Factors & What to Expect | best dental clinic in Bangalore | Commercial + local |
| S1 | Dental Implant Cost in Bangalore: What Decides the Price | dental implant cost in Bangalore | Commercial |
| S2 | Teeth Whitening: Is It Safe? What to Ask Your Dentist | teeth whitening safe | Informational |
| S3 | How to Choose the Right Dentist in Bangalore | how to choose a dentist | Commercial |
| S4 | Root Canal Treatment: What to Expect, Step by Step | root canal treatment Bangalore | Informational → commercial |
| S5 | Dentist in Indiranagar: Booking, Emergencies & First Visit | dentist in Indiranagar | Local / transactional |

Same pipeline, same lint rules - only the brief changes.
