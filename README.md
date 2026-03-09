# AI-Powered Academic Research Hub

> Notion MCP as the knowledge backbone for a multi-surface research pipeline.

Built for the [Notion MCP Challenge](https://dev.to/challenges/notion) on DEV Community.

## What I Built

A programmatic academic research workspace that uses Notion as the AI-readable knowledge hub for a multi-surface research pipeline. The system manages the full research lifecycle — from paper discovery through evidence synthesis to essay writing — across 8 interconnected databases, 6 research connectors, Zotero citation management, and 4 Custom Agent templates.

This isn't a demo. It's the production workspace I use for coursework at Harvard Extension School and King's College London.

### The Problem

Academic research involves juggling papers across databases (PubMed, Semantic Scholar, arXiv), citation managers (Zotero), project trackers (Linear), and writing tools (Claude Desktop). Each tool sees a fragment of the picture. No single surface connects paper discovery → evidence classification → reading progress → essay argument mapping.

### The Solution

Notion becomes the knowledge hub that every other tool reads from and writes to via MCP:

```
PAPER DISCOVERY                    WRITING
========================          ========================
PubMed, Scholar Gateway,          Claude Desktop
Consensus, Clinical Trials,       (reads research brief)
bioRxiv, HuggingFace                    ▲
         │                              │
         ▼                              │
┌─────────────────────────────────────────┐
│           Notion (Knowledge Hub)         │
│                                          │
│  Research Papers DB  ◄──► Findings DB    │
│  Essay Projects DB   ◄──► Reading Lists  │
│  CRM Contacts        ◄──► Interactions   │
│  Specs & Plans            Dashboard      │
│                                          │
│  Custom Agents:                          │
│  📖 Research Q&A (answers from papers)   │
│  📊 Progress Reporter (weekly snapshot)  │
│  📥 Paper Intake Router (auto-routing)   │
│  🔧 Setup Guide (view configuration)    │
└──────────┬──────────┬───────────────────┘
           │          │
     ┌─────┘    ┌─────┘
     ▼          ▼
  Supabase    Zotero
  (pgvector)  (citations)
```

## How I Used Notion MCP

### 1. Programmatic Workspace Provisioning

The entire 8-database workspace is provisioned via MCP in a 5-pass orchestration:

1. **Databases** — `notion-create-database` with full property schemas (27 properties on Research Papers alone)
2. **Relations** — `notion-update-data-source` for bidirectional dual relations
3. **Page Templates** — `notion-create-pages` with default property values
4. **Dashboard Pages** — Rich pages with callouts, headings, linked database embeds
5. **Configuration Output** — View setup guide + Custom Agent templates

The provisioning config ([`configs/academic-research.json`](configs/academic-research.json)) is versioned and portable — anyone can provision their own research workspace.

### 2. Research Paper Ingestion

Papers from 6 academic connectors flow into Notion with full metadata:

```
notion-create-pages({
  database: "<RESEARCH_PAPERS_DB>",
  pages: [{
    properties: {
      Title: { title: [{ text: { content: paper.title } }] },
      Stage: { select: { name: "discovered" } },
      "Evidence Level": { select: { name: "meta-analysis" } },
      "Domain Tags": { multi_select: [{ name: "clinical" }, { name: "community-mh" }] },
      Year: { number: 2024 },
      Journal: { rich_text: [{ text: { content: "BMC Psychiatry" } }] },
      "Read Progress": { select: { name: "not-started" } },
      "Zotero Status": { select: { name: "none" } }
    },
    content: paper.abstract
  }]
})
```

Each paper is classified by evidence level (meta-analysis / RCT / cohort / case-study / expert-opinion / theoretical) and domain-tagged for automatic routing to relevant essay projects.

### 3. Bidirectional Zotero Tracking

Papers flow through a status pipeline managed via MCP:

```
none → queue (user curates in Notion)
     → synced (Claude Code syncs via Zotero MCP)
     → annotated (user reads in Zotero)
```

On sync, citation metadata flows back: Citation Key, Journal, Year, Full Citation, Annotations Count — all updated via `notion-update-page`.

### 4. Essay Project Management

Progress formulas, deadline tracking, and reading list curation — all via MCP mutations:

- **Papers Found** — rollup counting Reading List entries
- **Papers Read** — rollup counting entries with Read Status = read/annotated
- **Progress %** — formula: `round(Papers Read / Papers Found * 100)`
- **Days Until Deadline** — formula: `dateBetween(Deadline, now(), "days")`

### 5. Custom Agent Templates

4 pre-configured agents that deploy in Notion's UI:

| Agent | Job | Trigger |
|-------|-----|---------|
| [Research Q&A](agents/research-qa.md) | Answer questions citing workspace papers | @mention |
| [Progress Reporter](agents/progress-reporter.md) | Weekly essay progress snapshots | Schedule |
| [Paper Intake Router](agents/paper-intake.md) | Auto-route papers to essay reading lists | DB event |
| [Setup Assistant](agents/setup-assistant.md) | Guide view creation and workspace config | @mention |

### 6. Domain-Configurable Search

5 pre-built academic profiles route searches to the right connectors:

| Profile | Primary Connectors | Use Case |
|---------|-------------------|----------|
| `psychology-general` | Scholar Gateway → PubMed → Consensus | Personality, identity, lifespan |
| `clinical-community` | PubMed → Scholar Gateway → Clinical Trials → Consensus | Community psychiatry, peer support |
| `neuroscience` | PubMed → bioRxiv → Scholar Gateway → Consensus | Neuroimaging, cognitive neuro |
| `mindfulness-ai` | Scholar Gateway → PubMed → HuggingFace → Consensus | Mindfulness + AI alignment |
| `custom` | User-specified | Any discipline |

### 7. Graceful Degradation

The full pipeline works even when Notion is unavailable. Every skill that writes to Notion follows the pattern:

```
1. Attempt primary action (Supabase ingestion)
2. If Notion available → sync via MCP
3. If Notion unavailable → log, continue without error
```

## Repository Structure

```
notion-research-hub/
├── configs/
│   └── academic-research.json    — 8-DB provisioning config
├── agents/
│   ├── research-qa.md            — Agent 1: Q&A from papers
│   ├── progress-reporter.md      — Agent 2: Weekly snapshots
│   ├── paper-intake.md           — Agent 3: Auto-routing
│   └── setup-assistant.md        — Agent 4: View setup
├── guides/
│   ├── view-setup.md             — Manual view configuration
│   ├── zotero-integration.md     — Zotero sync protocol
│   └── custom-agents.md          — Agent deployment walkthrough
├── schemas/
│   └── database-schema.md        — Full 8-DB property reference
├── examples/
│   ├── provision-workspace.md    — Provisioning walkthrough
│   └── essay-workflow.md         — End-to-end essay research
└── README.md
```

## What Makes This Different

1. **Real-world use** — Not a demo. Used daily for Harvard Extension + King's College London coursework.
2. **Domain-configurable** — 5 academic profiles with connector routing, not one-size-fits-all.
3. **Multi-surface** — Notion + Supabase + Zotero + Linear + 6 research connectors.
4. **Portable configs** — JSON provisioning configs anyone can adapt.
5. **4 Custom Agents** — Ready-to-deploy instruction templates following Notion's best practices.
6. **Evidence-based schema** — 27 properties on Research Papers designed from Notero patterns + academic template analysis.
7. **Graceful degradation** — Full pipeline works even if Notion is down.

## Parent Project

This workspace is part of [ClinearHub](https://github.com/Cianai/ClinearHub), a Claude Code plugin for PM methodology. The plugin's `notion-hub` skill manages the Notion integration, `essay-research` handles the 6-phase research workflow, and `research-ops` bridges Zotero and Supabase.

## License

Apache-2.0
