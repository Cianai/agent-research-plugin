# End-to-End Essay Research Workflow

> Complete walkthrough: from essay assignment to research brief export.

## Scenario

You have a 3,000-word essay due for a Community Mental Health module:
**"Evaluate the effectiveness of peer support interventions in community mental health settings."**

## Step 1: Create Essay Project

Via Notion MCP (from Claude Desktop or Cowork):

```
notion-create-pages({
  database: "<ESSAY_PROJECTS_DB>",
  pages: [{
    properties: {
      Title: { title: [{ text: { content: "Evaluate peer support interventions in community MH" } }] },
      Module: { select: { name: "Community-MH" } },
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

Or create manually in Notion using the "New Essay Project" template.

## Step 2: Search for Papers

### Using Cowork Plugin

```
/research "peer support in community mental health"
```

The `clinical-community` domain profile routes searches:
1. **PubMed** — MeSH terms: peer support AND community mental health services
2. **Scholar Gateway** — semantic: "How does peer support improve recovery?"
3. **Clinical Trials** — completed trials on peer support interventions
4. **Consensus** — evidence synthesis validation

### Using Notion Web Clipper

While browsing Google Scholar or PubMed:
1. Click the Web Clipper extension
2. Save to Research Papers DB
3. Add Domain Tags: `clinical`, `community-mh`
4. Set Evidence Level based on study design

### Using Notero (from Zotero)

If you already have papers in Zotero:
1. Tag papers in Zotero with relevant tags
2. Notero auto-syncs them to Research Papers DB
3. Citation Key and metadata populate automatically

## Step 3: Ingest Papers to Notion

For papers discovered via Cowork or Claude Desktop:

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

## Step 4: Read and Annotate

As you read papers (in Zotero, Readwise, or directly), update Reading List entries with:
- **Key Quotes** — direct quotes for citation
- **Methodology Notes** — study design observations
- **Limitations** — what the paper doesn't cover
- **Page Numbers** — for precise citation

Update Read Status as you progress: `unread` -> `skimmed` -> `read` -> `annotated`.

## Step 5: Track Progress

Using Cowork:
```
/progress "peer support in community mental health"
```

Or ask Claude Desktop:
```
"How am I progressing on my peer support essay?"
```

Output:
```
| Essay | Module | Stage | Papers (Read/Total) | Deadline | Days Left |
|-------|--------|-------|---------------------|----------|-----------|
| Peer support in CMH | Community-MH | synthesizing | 12/18 | 2026-04-15 | 37 |
```

## Step 6: Synthesize and Write

In Claude Desktop, with your research brief loaded:

```
"Help me draft the literature review section using my annotated papers"
"What are the main themes across my core papers?"
"Generate an evidence table for my essay"
```

Claude uses your Key Quotes, Methodology Notes, and Citation Keys to help draft with proper citations.

## Step 7: Submit

When done, update the Essay Project stage to `submitted`:

```
notion-update-page({
  page_id: essay_page_id,
  properties: { Stage: { select: { name: "submitted" } } }
})
```

The Paper Intake Router agent (if deployed) continues routing new papers to your other active essays.
