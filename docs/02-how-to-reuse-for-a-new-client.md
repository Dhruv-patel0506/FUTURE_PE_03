# 02 · How to reuse this system for a new client

Time needed: **≈ 15 minutes setup + 1-2 hours per page** (including human fact-check).

## Step-by-step

1. **Create the client folder**
   ```bash
   mkdir -p clients/<client-slug>/{research,content/supporting,schema}
   cp prompts/01-client-brief-template.md clients/<client-slug>/client-brief.md   # then edit
   ```
2. **Fill the brief** with *only* facts you can source (the client's public profile, website, or a call with
   the owner). Mark gaps `UNKNOWN`. Note the price policy and words to avoid.
3. **Open a fresh LLM chat** → paste [`00-master-system-prompt.md`](../prompts/00-master-system-prompt.md).
4. **Run 02 → 03** ([keyword research](../prompts/02-keyword-intent-research.md), [cluster planner](../prompts/03-cluster-planner.md)).
   Pause for human validation in Google Autosuggest / People Also Ask / Trends / AnswerThePublic.
5. **Run 04 → 05** for the pillar, **06 → 07** for each spoke.
6. **Run 08** (local adaptation), **09** (internal links), **10** (meta + schema).
7. **Save** each article as `clients/<client>/content/...md` with the YAML front matter the writer prompts produce.
8. **Verify**
   ```bash
   pip install -r requirements.txt
   python scripts/seo_lint.py clients/<client>/content
   python scripts/build_schema.py clients/<client> --site-url https://client-site.example
   ```
9. **Run 11 (QA editor) in a fresh chat**, apply the fix list, re-lint.
10. **Owner fact-check** using the generated list (adapt [`06-facts-to-verify.md`](06-facts-to-verify.md)). Publish.

## What changes per client vs what never changes

| Changes | Never changes |
|---|---|
| The brief (identity, services, proof points, voice, price policy) | The 12 prompts |
| Keyword families (e.g. "implants" instead of "balayage") | Intent labels and the cluster logic |
| City / neighbourhood / spelling locale | Honesty rules, safety rules, linking rules |
| CTA wording and booking methods | Lint rules (they read the brief for banned words, price policy and phone) |

## Proof the system generalises

[`clients/_example-dental-clinic/`](../clients/_example-dental-clinic/) contains a second brief for an
unrelated, **fictional** business (a Bangalore dental clinic - the assignment's own example). It is a
clearly-labelled demonstration of the starting point, not published content.

## Common pitfalls

| Pitfall | Fix |
|---|---|
| The model invents a price/award | Add the rule to the brief's `compliance_notes`; the linter will flag price-like text |
| Two pages target the same keyword | Re-run prompt 03's cannibalisation check |
| Every page sounds the same | Give each spoke a different *intent contract* and real, unique proof points |
| Local pages become city-swap clones | Follow prompt 08's anti-spam guardrails: local sections must be actionable |
