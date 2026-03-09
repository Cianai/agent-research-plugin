# Domain Configurations

Pre-built academic profiles that route searches to the right connectors in the right order.

## Profiles

### `psychology-general`

**Modules:** Psychology, identity studies, personality, lifespan development

| Priority | Connector | Search Strategy |
|----------|-----------|-----------------|
| 1 | Scholar Gateway | Semantic search with broad coverage |
| 2 | PubMed | MeSH terms: behavioral sciences, psychology |
| 3 | Consensus | Validate findings with SJR quality filter |

**Keywords:** identity, self-concept, personality, attachment, developmental, social cognition

---

### `clinical-community`

**Modules:** Community psychiatry, peer support, service delivery, recovery

| Priority | Connector | Search Strategy |
|----------|-----------|-----------------|
| 1 | PubMed | MeSH terms: community mental health, peer support, recovery |
| 2 | Scholar Gateway | Semantic search for qualitative + mixed methods |
| 3 | Clinical Trials | Completed RCTs for interventions |
| 4 | Consensus | Evidence synthesis validation |

**Keywords:** peer support, recovery, community mental health, social inclusion, service user, coproduction

---

### `neuroscience`

**Modules:** Cognitive neuroscience, neuroimaging, brain-behavior

| Priority | Connector | Search Strategy |
|----------|-----------|-----------------|
| 1 | PubMed | MeSH terms: neurosciences, brain mapping, fMRI |
| 2 | bioRxiv | Preprints for cutting-edge neuro research |
| 3 | Scholar Gateway | Semantic search for review articles |
| 4 | Consensus | Validate established findings |

**Keywords:** fMRI, EEG, neural correlates, brain regions, cognitive, neuroplasticity

---

### `mindfulness-ai`

**Modules:** Mindfulness studies, AI applications in mental health, digital therapeutics

| Priority | Connector | Search Strategy |
|----------|-----------|-----------------|
| 1 | Scholar Gateway | Broad semantic search |
| 2 | PubMed | MeSH terms: mindfulness, meditation, digital health |
| 3 | HuggingFace | AI/ML papers on mental health applications |
| 4 | Consensus | Synthesized evidence |

**Keywords:** mindfulness, meditation, AI, digital therapeutics, well-being, attention

---

### `custom`

User-specified connector order and keywords. Ask the user:
1. Which connectors to prioritize
2. Key search terms and MeSH headings
3. Date range and language filters
4. Evidence level focus (e.g., only meta-analyses and RCTs)

## Adding New Profiles

To create a new domain profile:
1. Identify the 2-4 most relevant connectors for your discipline
2. Define primary search strategy per connector (MeSH terms, semantic queries, etc.)
3. List 5-10 domain keywords for automatic paper matching
4. Add to this file following the template above
