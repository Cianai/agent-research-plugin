# Notion Database Schema Reference

> Full property definitions for the 4-database academic research workspace.
> Schema designed from Notero property mappings, PhD/Thesis Dashboard templates,
> and real-world academic research workflows.

## DB1: Research Papers

Central paper database with metadata, evidence classification, and citation management.

| Property | Type | Notion Property Type | Notes |
|----------|------|---------------------|-------|
| Title | title | title | Paper title |
| Authors | text | rich_text | Comma-separated author names |
| DOI | url | url | Digital Object Identifier |
| arXiv ID | text | rich_text | arXiv identifier (e.g., 2401.12345) |
| Stage | select | select | discovered / screened / analyzed / promoted / rejected |
| Relevance Score | number | number | 0.0-1.0, user or AI assigned |
| Source API | select | select | pubmed / scholar_gateway / consensus / clinical_trials / biorxiv / huggingface / semantic_scholar / arxiv / openalex / zotero / web_clipper / manual |
| Topics | multi-select | multi_select | User-defined topic tags |
| Abstract | text | rich_text | Full abstract text |
| Relevance Rationale | text | rich_text | Why this paper matters for your research |
| Related Findings | relation | relation | One-to-many link to Research Findings DB |
| Publication Date | date | date | Original publication date |
| Journal | text | rich_text | Publication venue (auto-populated by Notero) |
| Year | number | number | Publication year (fast filter/sort) |
| Item Type | select | select | journal-article / preprint / report / book-section / thesis / conference-paper |
| Citation Key | text | rich_text | Better BibTeX key for LaTeX/Zotero cite integration |
| Full Citation | text | rich_text | APA 7th formatted citation string |
| PDF URL | url | url | Direct link to PDF |
| Read Progress | select | select | not-started / in-progress / completed / needs-revisit |
| Annotations Count | number | number | Count of Zotero annotations |
| Evidence Level | select | select | meta-analysis / RCT / cohort / case-study / expert-opinion / theoretical |
| Zotero Status | select | select | none / synced / annotated |
| Zotero Key | text | rich_text | Zotero item key for citation management |
| Domain Tags | multi-select | multi_select | psychology / neuroscience / clinical / cognitive / social / developmental / mindfulness / community-mh |
| Reading Lists | relation | relation | Auto-created dual relation from Reading Lists DB |

**Views:**
- Default: Table sorted by Relevance Score descending
- By Stage: Board view grouped by Stage
- High Relevance: Table filtered to Relevance Score >= 0.7
- Paper Cards: Gallery view showing Title, Authors, Year, Abstract preview
- By Publication: Calendar view using Publication Date
- Unread: Table filtered to Read Progress = not-started, sorted by Relevance Score desc

## DB2: Research Findings

Extracted insights from papers with evidence classification and thematic grouping.

| Property | Type | Notion Property Type | Notes |
|----------|------|---------------------|-------|
| Summary | title | title | 1-2 sentence finding summary |
| Finding Type | select | select | technique / empirical / theoretical / methodological / contradictory |
| Evidence Strength | select | select | proven / probable / possible / unresolved |
| Key Claims | text | rich_text | Bullet-separated claims |
| Paper | relation | relation | Many-to-one link to Research Papers DB |
| Framework Connections | multi-select | multi_select | User-defined frameworks |
| Application Notes | text | rich_text | How this finding applies to your research |
| Theme | select | select | Emergent theme label (populated during synthesis) |
| Contradiction With | relation | relation | Self-relation linking contradictory findings |
| Essay Relevance | relation | relation | Which essays this finding serves |

**Views:**
- Default: Table grouped by Finding Type
- By Evidence: Board grouped by Evidence Strength
- By Theme: Board grouped by Theme
- Contradictions: Table filtered to Contradiction With is not empty

## DB3: Essay Projects

Academic coursework essays as research containers with progress tracking.

| Property | Type | Notion Property Type | Notes |
|----------|------|---------------------|-------|
| Title | title | title | Essay question or working title |
| Module | select | select | Your course modules (customize options) |
| Institution | select | select | Your institutions (customize options) |
| Deadline | date | date | Submission date |
| Word Count | number | number | Target word count |
| Stage | select | select | scoping / searching / screening / synthesizing / drafting / revising / submitted |
| Research Summary | text | rich_text | Generated synthesis |
| Key Themes | multi-select | multi_select | Emergent themes from research |
| Argument Map | text | rich_text | Brief argument outline |
| Reading List | relation | relation | One-to-many link to Reading Lists DB |
| Papers Found | rollup | rollup | Count of Reading List entries |
| Papers Read | rollup | rollup | Count where Read Status = read or annotated |
| Progress % | formula | formula | `round(prop("Papers Read") / prop("Papers Found") * 100)` |
| Days Until Deadline | formula | formula | `dateBetween(prop("Deadline"), now(), "days")` |
| Supervisor | text | rich_text | Supervisor/tutor name |
| Assessment Weight | number | number | Percentage of module grade |

**Views:**
- Active: Table filtered to Stage != submitted, sorted by Deadline ascending
- By Status: Board grouped by Stage
- Deadlines: Timeline view using Deadline, showing Module + Progress %
- Dashboard: Table showing Title, Stage, Progress %, Days Until Deadline, Papers Found
- Archive: Table filtered to Stage = submitted

## DB4: Reading Lists

Junction table linking papers to essays with per-essay annotation context.

| Property | Type | Notion Property Type | Notes |
|----------|------|---------------------|-------|
| Paper Title | title | title | Mirror of linked paper title |
| Paper | relation | relation | Many-to-one link to Research Papers DB |
| Essay Project | relation | relation | Many-to-one link to Essay Projects DB |
| Role | select | select | core / supporting / background / counter-argument |
| Essay Section | select | select | introduction / lit-review / methodology / discussion / conclusion / throughout |
| Reading Notes | text | rich_text | Your notes for this essay |
| Read Status | select | select | unread / skimmed / read / annotated |
| Priority | select | select | must-read / should-read / nice-to-have |
| Citation Key | text | rich_text | Zotero citation key for writing |
| Added | date | date | When added to reading list |
| Key Quotes | text | rich_text | Direct quotes for essay citation |
| Methodology Notes | text | rich_text | Study design observations |
| Limitations | text | rich_text | Noted study limitations |
| Page Numbers | text | rich_text | Relevant page references for citation |

**Views:**
- By Essay: Table grouped by Essay Project relation
- Must Read: Table filtered to Priority = must-read, sorted by Read Status
- By Role: Board grouped by Role
- Unread: Table filtered to Read Status = unread
- Annotated: Table filtered to Read Status = annotated, showing Key Quotes + Methodology Notes

## Relation Map

```
Research Papers <-------- Research Findings
    (one)          relation       (many)

Research Findings <------- Research Findings (self-relation: Contradiction With)

Research Findings -------> Essay Projects (Essay Relevance)

Research Papers <-------- Reading Lists -------> Essay Projects
    (one)          relation    (many)   relation    (one)

Research Papers <--- text ref ---> Zotero Items (via Zotero Key + Citation Key)
Research Papers <--- text ref ---> Better BibTeX (via Citation Key)
```

## MCP Tool Patterns

### Create a research paper page

```
notion-create-pages({
  database: "<RESEARCH_PAPERS_DB>",
  pages: [{
    properties: {
      Title: { title: [{ text: { content: paper.title } }] },
      Authors: { rich_text: [{ text: { content: paper.authors } }] },
      DOI: { url: paper.doi },
      Stage: { select: { name: "discovered" } },
      "Source API": { select: { name: "pubmed" } },
      "Domain Tags": { multi_select: [{ name: "clinical" }] },
      "Evidence Level": { select: { name: "meta-analysis" } },
      "Read Progress": { select: { name: "not-started" } },
      Year: { number: 2024 },
      Journal: { rich_text: [{ text: { content: "BMC Psychiatry" } }] }
    },
    content: paper.abstract
  }]
})
```

### Search before create (dedup)

```
notion-search({
  query: paper.title,
  filter: { property: "object", value: "page" }
})
// If found -> notion-update-page instead of create
```
