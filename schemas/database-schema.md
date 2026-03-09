# Notion Database Schema Reference

> Full property definitions for the 8 ClinearHub Notion databases.
> Design inspired by B2B CRM templates, Notero property mappings, PhD/Thesis
> Dashboard templates, and the Supabase research pipeline schema.

## DB1: Research Papers

Mirrors `research_papers` table in Supabase. Source of truth remains Supabase (pgvector, RAG).

| Property | Type | Notion Property Type | Notes |
|----------|------|---------------------|-------|
| Title | title | title | Paper title |
| Authors | text | rich_text | Comma-separated author names |
| DOI | url | url | Digital Object Identifier |
| arXiv ID | text | rich_text | arXiv identifier (e.g., 2401.12345) |
| Stage | select | select | discovered / screened / analyzed / promoted / rejected |
| Relevance Score | number | number | 0.0-1.0, from Supabase |
| Source API | select | select | semantic_scholar / arxiv / openalex / huggingface / zotero / pubmed / scholar_gateway / consensus / clinical_trials / biorxiv / cowork_search |
| Topics | multi-select | multi_select | ai-alignment, interpretability, governance, etc. |
| Abstract | text | rich_text | Full abstract text |
| Relevance Rationale | text | rich_text | Why this paper matters for Alteri |
| Supabase ID | text | rich_text | UUID from `research_papers.id` — used for sync dedup |
| Linear Issue | url | url | Link to ALT issue if one was created |
| Related Findings | relation | relation → Research Findings DB | One-to-many |
| Publication Date | date | date | Original publication date |
| Last Synced | date | date | Timestamp of last Notion sync |
| Journal | text | rich_text | Publication venue (Notero pattern) |
| Year | number | number | Publication year (fast filter/sort) |
| Item Type | select | select | journal-article / preprint / report / book-section / thesis / conference-paper |
| Citation Key | text | rich_text | Better BibTeX key for LaTeX/Zotero cite integration |
| Full Citation | text | rich_text | APA 7th formatted citation string |
| PDF URL | url | url | Direct link to PDF (Zotero URI or DOI resolver) |
| Read Progress | select | select | not-started / in-progress / completed / needs-revisit |
| Annotations Count | number | number | Count of Zotero annotations (from `zotero_get_annotations`) |
| Evidence Level | select | select | meta-analysis / RCT / cohort / case-study / expert-opinion / theoretical |

**Views:**
- Default: Table sorted by Relevance Score descending
- By Stage: Board view grouped by Stage
- Recent: Table filtered to last 30 days, sorted by created date
- High Relevance: Table filtered to Relevance Score >= 0.7
- Paper Cards: Gallery view showing Title, Authors, Year, Abstract preview
- By Publication: Calendar view using Publication Date
- Unread: Table filtered to Read Progress = not-started, sorted by Relevance Score desc

### Supabase → Notion Property Mapping

| Supabase Column | Type | Notion Property | Conversion |
|----------------|------|-----------------|------------|
| `title` | text | Title (title) | Direct |
| `authors` | jsonb[] | Authors (rich_text) | `authors.map(a => a.name).join(', ')` |
| `doi` | text | DOI (url) | Prefix with `https://doi.org/` if not URL |
| `arxiv_id` | text | arXiv ID (rich_text) | Direct |
| `stage` | text | Stage (select) | Direct match |
| `relevance_score` | float | Relevance Score (number) | Direct |
| `source_api` | text | Source API (select) | Direct match |
| `topics` | text[] | Topics (multi_select) | Array → multi-select options |
| `abstract` | text | Abstract (rich_text) | Direct (truncate at 2000 chars for property, full in page body) |
| `relevance_rationale` | text | Relevance Rationale (rich_text) | Direct |
| `id` | uuid | Supabase ID (rich_text) | Direct |
| `publication_date` | date | Publication Date (date) | ISO 8601 |
| `journal` | text | Journal (rich_text) | Direct |
| `year` | int | Year (number) | Direct |
| `item_type` | text | Item Type (select) | Direct match |
| `citation_key` | text | Citation Key (rich_text) | Direct (from Better BibTeX) |
| `full_citation` | text | Full Citation (rich_text) | Direct (APA 7th) |
| `pdf_url` | text | PDF URL (url) | Direct |
| `read_progress` | text | Read Progress (select) | Direct match |
| `annotations_count` | int | Annotations Count (number) | Direct |
| `evidence_level` | text | Evidence Level (select) | Direct match |

## DB2: Research Findings

Mirrors `research_findings` table in Supabase.

| Property | Type | Notion Property Type | Notes |
|----------|------|---------------------|-------|
| Summary | title | title | 1-2 sentence finding summary |
| Finding Type | select | select | technique / empirical / theoretical / methodological / contradictory |
| Evidence Strength | select | select | proven / probable / possible / unresolved |
| Key Claims | text | rich_text | Bullet-separated claims |
| Paper | relation | relation → Research Papers DB | Many-to-one |
| Framework Connections | multi-select | multi_select | HSI / Constitutional AI / Hybrid |
| Scenario Categories | multi-select | multi_select | crisis / identity / boundaries / grief / relationships / existential |
| Application Notes | text | rich_text | How this finding informs Alteri |
| Supabase ID | text | rich_text | UUID from `research_findings.id` |
| Last Synced | date | date | Timestamp of last sync |
| Theme | select | select | Emergent theme label (populated during synthesis) |
| Contradiction With | relation | relation → Research Findings DB (self) | Links contradictory findings for comparison |
| Essay Relevance | relation | relation → Essay Projects DB | Which essays this finding serves |

**Views:**
- Default: Table grouped by Finding Type
- By Evidence: Table sorted by Evidence Strength
- By Framework: Board grouped by Framework Connections
- By Theme: Board grouped by Theme
- Contradictions: Table filtered to Contradiction With is not empty

## DB3: CRM Contacts (Read-Only Summary)

**Source of truth: monday.com Contacts board.** This Notion database is a read-only summary view populated by `/crm-report`. Do NOT write directly — use the `crm-management` skill's monday.com integration instead. Bridges to Linear via Customer ID.

| Property | Type | Notion Property Type | Notes |
|----------|------|---------------------|-------|
| Name | title | title | Contact full name |
| Company | text | rich_text | Organization name |
| Role | select | select | user / stakeholder / advisor / researcher / investor / partner |
| Pipeline Stage | select | select | Contact Made / Needs Follow-Up / Pre-proposal / Proposal Sent / Won / Lost / Churned |
| Email | email | email | Primary email |
| LinkedIn | url | url | LinkedIn profile URL |
| Linear Customer ID | text | rich_text | Links to Linear Customer Requests |
| Last Contact | date | date | Date of most recent interaction |
| Deal Value | number | number | Estimated deal value (currency) |
| Notes | text | rich_text | Freeform notes |
| Interactions | relation | relation → CRM Interactions DB | One-to-many |

**Views:**
- Pipeline (Kanban): Board grouped by Pipeline Stage
- By Role: Table filtered by Role
- Stale Leads: Table sorted by Last Contact ascending, filtered to >30 days ago
- All Contacts: Default table view

**Page Templates:**
- New Customer: Pipeline Stage = Contact Made, Role = user
- New Advisor: Pipeline Stage = Contact Made, Role = advisor
- New Research Collaborator: Pipeline Stage = Contact Made, Role = researcher

## DB4: CRM Interactions (Read-Only Summary)

**Source of truth: monday.com Interactions board.** This Notion database is a read-only summary view populated by `/crm-report`. Do NOT write directly — use the `crm-management` skill's monday.com integration instead. Activity log linked to CRM Contacts.

| Property | Type | Notion Property Type | Notes |
|----------|------|---------------------|-------|
| Description | title | title | Brief interaction description |
| Contact | relation | relation → CRM Contacts DB | Many-to-one |
| Type | select | select | meeting / email / feedback / support / demo / call |
| Date | date | date | When the interaction occurred |
| Source | select | select | granola / gmail / linear / manual / notion-ai |
| Linear Issue | url | url | Related Linear issue URL |
| Next Action | text | rich_text | Follow-up action item |
| Outcome | text | rich_text | What happened, key takeaways |

**Views:**
- Timeline: Table sorted by Date descending
- By Type: Table filtered by Type
- By Contact: Table grouped by Contact relation

## DB5: Specs & Plans

Human-readable mirror of Linear Documents. Source of truth remains Linear.

| Property | Type | Notion Property Type | Notes |
|----------|------|---------------------|-------|
| Title | title | title | Plan/spec title |
| Status | select | select | draft / active / finalized / archived |
| Linear Document URL | url | url | Link to Linear Document |
| Linear Issue ID | text | rich_text | CIA-XXX, ALT-XXX, or SWX-XXX |
| Author | text | rich_text | Who created the plan |
| Tags | multi-select | multi_select | Freeform tags |
| Last Synced | date | date | When last synced from Linear |

Page body contains the full plan markdown rendered as Notion blocks.

**Views:**
- Active: Table filtered to Status = active or draft
- Archive: Table filtered to Status = finalized or archived
- By Issue: Table sorted by Linear Issue ID

## DB6: Stakeholder Dashboard

Persists outputs from `/stakeholder-update`, `/weekly-brief`, `/roadmap-update`.

| Property | Type | Notion Property Type | Notes |
|----------|------|---------------------|-------|
| Period | title | title | e.g., "Week 10 2026", "Sprint 2026-Q1-3" |
| Type | select | select | weekly-brief / sprint-review / stakeholder-update / incident-report / analytics-snapshot |
| Audience | select | select | executive / team / customer / board |
| Linear Cycle | text | rich_text | Linear cycle reference |
| Metrics Snapshot | text | rich_text | Velocity, completion %, error rate, etc. |
| Created | date | date | When the dashboard entry was created |

Page body contains the full report/brief content.

**Views:**
- Recent: Table sorted by Created descending
- By Type: Board grouped by Type
- By Audience: Table filtered by Audience

## DB1 Additional Properties (Essay Research)

Added to Research Papers for academic coursework and Zotero integration:

| Property | Type | Notion Property Type | Notes |
|----------|------|---------------------|-------|
| Zotero Status | select | select | none / queue / synced / annotated |
| Zotero Key | text | rich_text | Zotero item key for citation management |
| Domain Tags | multi-select | multi_select | psychology / neuroscience / clinical / cognitive / social / developmental / mindfulness / community-mh |
| Alteri Relevant | checkbox | checkbox | Flag for cross-pollination to Alteri AI alignment pipeline |
| Reading Lists | relation | relation → Reading Lists DB | Auto-created dual relation from DB8 |

### Supabase → Notion Property Mapping (New Columns)

| Supabase Column | Type | Notion Property | Conversion |
|----------------|------|-----------------|------------|
| `zotero_status` | text | Zotero Status (select) | Direct match |
| `zotero_key` | text | Zotero Key (rich_text) | Direct |
| `domain_tags` | text[] | Domain Tags (multi_select) | Array → multi-select options |
| `alteri_relevant` | boolean | Alteri Relevant (checkbox) | Direct |

## DB7: Essay Projects

Tracks academic coursework essays as research containers. Each essay links to a reading list of papers.

| Property | Type | Notion Property Type | Notes |
|----------|------|---------------------|-------|
| Title | title | title | Essay question or working title |
| Module | select | select | HES-Case-Studies / HES-Self-Identity / HES-Mindfulness-AI / KCL-Community-MH / KCL-TiN |
| Institution | select | select | Harvard / KCL |
| Deadline | date | date | Submission date |
| Word Count | number | number | Target word count |
| Stage | select | select | scoping / searching / screening / synthesizing / drafting / revising / submitted |
| Research Summary | text | rich_text | Generated synthesis for Desktop export |
| Linear Issue | url | url | Tracking issue URL |
| Key Themes | multi-select | multi_select | Emergent themes from research |
| Argument Map | text | rich_text | Brief argument outline |
| Reading List | relation | relation → Reading Lists DB | One-to-many (dual relation) |
| Papers Found | rollup | rollup | Count of Reading List entries (rollup on Reading List relation) |
| Papers Read | rollup | rollup | Count of Reading List entries where Read Status = read or annotated |
| Progress % | formula | formula | `round(prop("Papers Read") / prop("Papers Found") * 100)` — reading progress |
| Days Until Deadline | formula | formula | `dateBetween(prop("Deadline"), now(), "days")` — countdown |
| Supervisor | text | rich_text | Supervisor/tutor name |
| Assessment Weight | number | number | Percentage of module grade |

**Views:**
- Active: Table filtered to Stage != submitted, sorted by Deadline ascending
- By Module: Board grouped by Module
- Upcoming: Table filtered to Deadline within 30 days
- Archive: Table filtered to Stage = submitted
- Deadlines: Timeline view using Deadline, showing Module + Progress %
- Dashboard: Table showing Title, Stage, Progress %, Days Until Deadline, Papers Found

## DB8: Reading Lists

Junction table linking papers to essays with per-essay context. A paper can appear in multiple reading lists (one per essay).

| Property | Type | Notion Property Type | Notes |
|----------|------|---------------------|-------|
| Paper Title | title | title | Mirror of linked paper title |
| Paper | relation | relation → Research Papers DB | Many-to-one (dual relation) |
| Essay Project | relation | relation → Essay Projects DB | Many-to-one (dual relation) |
| Role | select | select | core / supporting / background / counter-argument |
| Essay Section | select | select | introduction / lit-review / methodology / discussion / conclusion / throughout |
| Reading Notes | text | rich_text | User's notes for this essay |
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
Research Papers ◄──────── Research Findings
    (one)          relation       (many)

Research Findings ◄─────── Research Findings (self-relation: Contradiction With)

Research Findings ──────► Essay Projects (Essay Relevance)

Research Papers ◄──────── Reading Lists ──────► Essay Projects
    (one)          relation    (many)   relation    (one)

CRM Contacts (read-only) ◄──── CRM Interactions (read-only)
    (one)              relation       (many)
    │ source: monday.com /crm-report

CRM Contacts ──── text ref ──── Linear Customer Requests
monday.com Contacts ──── source of truth ──── Notion CRM Contacts (summary)
Specs & Plans ──── url ref ──── Linear Documents
Research Papers ── url ref ──── Linear Issues (ALT-XXX)
Stakeholder Dashboard ── text ref ──── Linear Cycles
Essay Projects ── url ref ──── Linear Issues (CIA-XXX)
Research Papers ── text ref ──── Zotero Items (via zotero_key + citation_key)
Research Papers ── text ref ──── Better BibTeX (via citation_key)
```

## MCP Tool Patterns

### Create a research paper page

```
notion-create-pages({
  database: "<NOTION_DB_RESEARCH_PAPERS>",
  pages: [{
    properties: {
      Title: { title: [{ text: { content: paper.title } }] },
      Stage: { select: { name: paper.stage } },
      "Relevance Score": { number: paper.relevance_score },
      "Source API": { select: { name: paper.source_api } },
      Topics: { multi_select: paper.topics.map(t => ({ name: t })) },
      "Supabase ID": { rich_text: [{ text: { content: paper.id } }] },
      "Last Synced": { date: { start: new Date().toISOString() } },
      Journal: { rich_text: [{ text: { content: paper.journal || "" } }] },
      Year: { number: paper.year },
      "Item Type": { select: { name: paper.item_type || "journal-article" } },
      "Citation Key": { rich_text: [{ text: { content: paper.citation_key || "" } }] },
      "Full Citation": { rich_text: [{ text: { content: paper.full_citation || "" } }] },
      "PDF URL": { url: paper.pdf_url || null },
      "Read Progress": { select: { name: "not-started" } },
      "Evidence Level": { select: { name: paper.evidence_level || "theoretical" } }
    },
    content: paper.abstract  // rendered as page body
  }]
})
```

### Search before create (dedup)

```
notion-search({
  query: paper.supabase_id,
  filter: { property: "object", value: "page" }
})
// If found → notion-update-page instead of create
```

### Query papers by stage (Business plan)

```
notion-query-database-view({
  database: "<NOTION_DB_RESEARCH_PAPERS>",
  view: "By Stage",
  filter: { Stage: { equals: "analyzed" } }
})
```
