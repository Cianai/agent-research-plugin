# End-to-End Essay Research Workflow

> Complete walkthrough: from essay assignment to research brief export.

## Scenario

You have a 3,000-word essay due for KCL Community Mental Health:
**"Evaluate the effectiveness of peer support interventions in community mental health settings."**

## Step 1: Create Essay Project

Via Notion MCP (or the ClinearHub `/essay-research` command):

```
notion-create-pages({
  database: "<ESSAY_PROJECTS_DB>",
  pages: [{
    properties: {
      Title: { title: [{ text: { content: "Evaluate peer support interventions in community MH" } }] },
      Module: { select: { name: "KCL-Community-MH" } },
      Institution: { select: { name: "KCL" } },
      Deadline: { date: { start: "2026-04-15" } },
      "Word Count": { number: 3000 },
      Stage: { select: { name: "scoping" } },
      Supervisor: { rich_text: [{ text: { content: "Dr. Smith" } }] },
      "Assessment Weight": { number: 40 }
    }
  }]
})
```

## Step 2: Search for Papers

Using the `clinical-community` domain profile, search connectors in order:

### PubMed (primary)
```
search_articles({
  query: "peer support[MeSH] AND community mental health services[MeSH]",
  min_date: "2021/01/01",
  max_date: "2026/03/09",
  max_results: 15
})
```

### Scholar Gateway
```
semanticSearch({
  query: "How does peer support improve recovery outcomes in community mental health?",
  yearStart: 2021, yearEnd: 2026, topN: 15, filterRetracted: true
})
```

### Clinical Trials
```
search_trials({
  condition: "mental health",
  intervention: "peer support",
  status: "COMPLETED",
  location: "United Kingdom"
})
```

### Consensus (validation)
```
search({ query: "Is peer support effective for mental health recovery?", year_min: 2021 })
```

## Step 3: Ingest Papers to Notion

For each discovered paper:

```
notion-create-pages({
  database: "<RESEARCH_PAPERS_DB>",
  pages: [{
    properties: {
      Title: { title: [{ text: { content: "Peer Support for Mental Health Recovery: A Systematic Review" } }] },
      Authors: { rich_text: [{ text: { content: "Johnson, A., Williams, B., Chen, C." } }] },
      DOI: { url: "https://doi.org/10.1186/s12888-024-05432-1" },
      Stage: { select: { name: "discovered" } },
      "Source API": { select: { name: "pubmed" } },
      "Domain Tags": { multi_select: [{ name: "clinical" }, { name: "community-mh" }] },
      "Evidence Level": { select: { name: "meta-analysis" } },
      "Read Progress": { select: { name: "not-started" } },
      Year: { number: 2024 },
      Journal: { rich_text: [{ text: { content: "BMC Psychiatry" } }] }
    },
    content: "Background: Peer support has emerged as..."
  }]
})
```

Then create a Reading List entry:

```
notion-create-pages({
  database: "<READING_LISTS_DB>",
  pages: [{
    properties: {
      "Paper Title": { title: [{ text: { content: "Peer Support for Mental Health Recovery..." } }] },
      Paper: { relation: [{ id: paper_page_id }] },
      "Essay Project": { relation: [{ id: essay_page_id }] },
      Role: { select: { name: "core" } },
      "Read Status": { select: { name: "unread" } },
      Priority: { select: { name: "must-read" } }
    }
  }]
})
```

## Step 4: Queue Priority Papers for Zotero

For must-read papers, update Zotero Status:

```
notion-update-page({
  page_id: paper_page_id,
  properties: { "Zotero Status": { select: { name: "queue" } } }
})
```

Then run `/research-ops sync` to push to Zotero library. The sync adds Citation Key, Journal, Year, and Full Citation back to Notion.

## Step 5: Read and Annotate

As you read papers in Zotero, update Reading List entries with:
- Key Quotes (direct quotes for citation)
- Methodology Notes (study design observations)
- Limitations (what the paper doesn't cover)
- Page Numbers (for precise citation)

## Step 6: Synthesize

The `/essay-research` command builds:
- Evidence table across all papers
- Theme extraction (3-5 emergent themes)
- Contradiction detection (where papers disagree)
- Gap analysis (what's missing)
- Argument outline (claim → evidence → counter-evidence)

## Step 7: Export Research Brief

Export a structured research brief for Claude Desktop:

```markdown
# Research Brief: Evaluate peer support interventions in community MH
Module: KCL-Community-MH | Deadline: 2026-04-15 | Word Count: 3000

## Topic Overview
Peer support interventions in community mental health...

## Key Papers
| # | Paper | Authors | Year | Role | Key Finding |
|---|-------|---------|------|------|-------------|
| 1 | Peer Support for MH Recovery | Johnson et al. | 2024 | core | Meta-analysis shows... |

## Evidence Table
| Author (Year) | Design | Sample | Key Finding | Evidence Level | Relevance |
...
```

## Step 8: Track Progress

The Essay Progress Reporter agent (running weekly) outputs:

```
| Essay | Module | Stage | Papers (Read/Total) | Deadline | Days Left |
|-------|--------|-------|---------------------|----------|-----------|
| Peer support in CMH | KCL-Community-MH | synthesizing | 12/18 | 2026-04-15 | 37 |
```

The Paper Intake Router agent automatically links new papers from the Research Papers DB to this essay when their Domain Tags match `clinical` or `community-mh`.
