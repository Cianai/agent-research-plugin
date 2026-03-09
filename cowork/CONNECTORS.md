# Connectors

OAuth connectors required and recommended for the Notion Research Hub plugin.
Configure these in **Settings > Connectors** (not in `.mcp.json` — connectors are global).

## Required

| Connector | Purpose |
|-----------|---------|
| **Notion** | Read/write to Research Papers, Findings, Essay Projects, and Reading Lists databases |

## Recommended (Research)

| Connector | Purpose | Best For |
|-----------|---------|----------|
| **PubMed** | Biomedical and psychology literature (MeSH terms, date filters) | Clinical, psychology, neuroscience |
| **Scholar Gateway** | Broad semantic paper search with retraction filtering | Any discipline |
| **Consensus** | Evidence synthesis with SJR quality filtering | Validating findings, detecting gaps |
| **Clinical Trials** | Search completed and ongoing trials by condition/intervention | Clinical research, RCTs |
| **bioRxiv** | Biology and neuroscience preprints | Neuroscience, biology |
| **HuggingFace** | ML/AI papers and model cards | AI, machine learning, NLP |

## Notes

- The plugin works with Notion alone (required connector). Research connectors add AI-powered paper discovery.
- Without research connectors, you can still add papers manually, via Notion Web Clipper, or via Notero (Zotero sync).
- All connectors are configured globally via Settings > Connectors, not per-plugin. This prevents duplicate tool registrations.
