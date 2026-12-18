# Prompt System - run order & variables

This folder is a **11-step prompt chain**. Each prompt has a fixed anatomy so it can be reused for
any local business:

```
ROLE  →  CONTEXT ({{CLIENT_BRIEF}} + upstream outputs)  →  TASK  →  RULES  →  OUTPUT FORMAT  →  SELF-CHECK
```

```mermaid
flowchart TD
    B[01 Client brief] --> K[02 Keyword & intent research]
    K --> C[03 Cluster planner]
    C --> PO[04 Pillar outline]
    PO --> PW[05 Pillar writer]
    C --> SO[06 Supporting outlines]
    SO --> SW[07 Supporting writer]
    PW --> L[08 Local SEO adaptation]
    SW --> L
    L --> IL[09 Internal linking]
    IL --> M[10 Meta + schema]
    M --> QA[11 QA editor]
    QA -->|fix list| PW
    QA -->|fix list| SW
    QA --> PUB[Publish + track]
```

| # | Prompt | Input | Output | Human checkpoint |
|---|--------|-------|--------|------------------|
| 00 | [Master system prompt](00-master-system-prompt.md) | - | Persona + hard rules | Paste once per session |
| 01 | [Client brief template](01-client-brief-template.md) | Interview / public profile | Filled brief | **Owner confirms facts** |
| 02 | [Keyword & intent research](02-keyword-intent-research.md) | Brief | Seed keyword map, intent labels, SERP questions to validate | **Validate in Google Autosuggest / PAA / Trends** |
| 03 | [Cluster planner](03-cluster-planner.md) | Brief + keyword map | Pillar + 3-5 supporting topics, one-keyword-one-page map, link plan | Approve the cluster |
| 04 | [Pillar outline](04-pillar-outline.md) | Cluster plan | H1-H3 outline with intent, word budgets, snippet targets | Approve outline |
| 05 | [Pillar writer](05-pillar-writer.md) | Outline + brief | Full pillar draft | - |
| 06 | [Supporting outlines](06-supporting-outline.md) | Cluster plan | One outline per supporting page | - |
| 07 | [Supporting writer](07-supporting-writer.md) | Outline + brief | Full supporting drafts | - |
| 08 | [Local SEO adaptation](08-local-seo-adaptation.md) | Any draft | Same draft with natural city / neighbourhood / service+location signals | - |
| 09 | [Internal linking](09-internal-linking.md) | All drafts | Link map + inserted links with anchor text | - |
| 10 | [Meta + schema](10-meta-schema-faq.md) | Final draft | Title tag, meta description, slug, OG text, FAQ list, JSON-LD notes | - |
| 11 | [QA editor](11-qa-editor.md) | Final draft + brief | Scored audit + exact fixes | **Owner fact-check, then publish** |

## Variable glossary

| Placeholder | Meaning |
|---|---|
| `{{CLIENT_BRIEF}}` | The filled YAML from prompt 01 |
| `{{KEYWORD_MAP}}` | Output of prompt 02 (as edited by a human after validation) |
| `{{CLUSTER_PLAN}}` | Output of prompt 03 |
| `{{OUTLINE}}` | Output of prompt 04 or 06 |
| `{{DRAFT}}` | A full article |
| `{{ALL_PAGES}}` | Titles + slugs + primary keywords of every page in the cluster |
| `{{PRIMARY_KEYWORD}}`, `{{SECONDARY_KEYWORDS}}`, `{{INTENT}}`, `{{TARGET_WORDS}}` | Per-page values from the cluster plan |

## Running it

1. **Any LLM chat works** - paste prompt 00 first, then run 01→11 in order, pasting upstream
   output where the prompt says `{{...}}`.
2. **Keep humans where judgement matters** - the three checkpoints in the table are not optional:
   facts, keyword validation, and final fact-check.
3. **Save outputs** under `clients/<client>/` (`research/` for 02-03, `content/` for 04-10).
4. **Validate** with the linter before publishing:
   ```bash
   python scripts/seo_lint.py clients/<client>/content
   ```

## Adapting to a new client in 15 minutes

1. Copy [`01-client-brief-template.md`](01-client-brief-template.md) → fill it.
2. Run prompts 02 → 03 and review the cluster with the owner.
3. Run 04-11 per page. Nothing else in the prompts changes.

Proof it generalises: [`clients/_example-dental-clinic/`](../clients/_example-dental-clinic/) is the same
chain's starting point for an unrelated industry and city (Bangalore dental clinic, from the
assignment brief).
