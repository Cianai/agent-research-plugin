---
name: research
description: |
  Academic paper search and Notion ingestion. Searches 6 research connectors
  (PubMed, Scholar Gateway, Consensus, Clinical Trials, bioRxiv, HuggingFace),
  classifies evidence level, and ingests papers to the Research Papers database
  with reading list entries for essay projects.
  Triggers: "research", "find papers", "search papers", "literature search",
  "essay research", "find studies", "paper search".
---

# Research

Search academic literature across 6 connectors and ingest discovered papers into your Notion research workspace.

## Usage

```
/research "peer support in community mental health"
/research "neural correlates of mindfulness meditation"
```

## Protocol

### Step 1: Scope

Ask the user (or infer from context):
1. **Topic** — what are you researching?
2. **Module** — which course? (determines domain profile for connector routing)
3. **Scope** — quick (5-10 papers) / scoping (15-25 papers) / systematic (30+ papers)

### Step 2: Check Existing Coverage

Search Notion Research Papers DB for existing papers on the topic:
- `notion-search` for topic keywords
- Present what's already in the workspace
- Identify gaps that need new search

If sufficient coverage exists, skip to Step 5 (Synthesize).

### Step 3: Search

Search connectors in domain-routed order. See [references/domain-configs.md](references/domain-configs.md) for profiles.

**Available connectors:**

| Connector | Tool | Strength |
|-----------|------|----------|
| PubMed | `search_articles` (MeSH terms, date filters) | Biomedical, clinical, psychology |
| Scholar Gateway | `semanticSearch` (natural language, retraction filtering) | Any domain — broad semantic coverage |
| Consensus | `search` (SJR quality filter, human studies filter) | Evidence synthesis — validates findings |
| Clinical Trials | `search_trials` (condition, phase, status) | Clinical interventions, RCTs |
| bioRxiv | `search_preprints` | Neuroscience + biology preprints |
| HuggingFace | `paper_search` | ML/AI papers and preprints |

Use web search as a fallback for grey literature, policy documents, and reports.

**Consensus pattern:** Use Consensus as the final search step (not primary discovery). It returns synthesized evidence answers with citations — useful for validating themes and surfacing high-SJR studies missed by other connectors.

### Step 4: Ingest to Notion

For each discovered paper:
1. Create page in Notion Research Papers DB:
   - Stage: `discovered`
   - Source API: connector name (e.g., `pubmed`)
   - Read Progress: `not-started`
   - Evidence Level: classify from study design (meta-analysis / RCT / cohort / case-study / expert-opinion / theoretical)
   - Domain Tags: relevant discipline tags

2. If an essay project exists for this topic, create a Reading List entry:
   - Link paper to essay project
   - Set initial Role (core/supporting/background) and Priority (must-read/should-read/nice-to-have)

### Step 5: Synthesize

For papers gathered:
1. Build an evidence table (Author, Year, Design, Sample, Key Finding, Evidence Level, Relevance)
2. Identify themes, contradictions, and gaps
3. Generate an argument outline (claim -> evidence -> counter-evidence)
4. Present synthesis with Notion page links

Output a progress snapshot: Papers Found, Papers Read, Progress %.

## Graceful Degradation

- Notion unavailable -> log, continue without Notion sync
- PubMed unavailable -> Scholar Gateway covers most biomedical literature
- Scholar Gateway unavailable -> PubMed + web search for discovery
- Consensus unavailable -> skip validation step, proceed with primary results
- Clinical Trials unavailable -> skip trial search
- bioRxiv unavailable -> skip preprints
- HuggingFace unavailable -> skip ML/AI papers
- All connectors unavailable -> fall back to web search only, inform user of limited coverage
