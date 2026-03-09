# Zotero Sync Protocol

> Defines the sync flow between Notion Research Papers DB, Supabase, and Zotero.
> Designed for cross-surface operation: papers are queued in Cowork (Notion),
> synced in Claude Code (Zotero MCP), and used in Claude Desktop (citations).

## Overview

```
Discovery (any surface)
    │
    ▼
Supabase research_papers (source of truth)
    │
    ▼
Notion Research Papers DB (Zotero Status: none)
    │
    ▼ (user curates, sets Zotero Status = "queue")
    │
Notion Research Papers DB (Zotero Status: queue)
    │
    ▼ (/research-ops sync → handover to Claude Code)
    │
Claude Code session:
    ├─ Query Supabase for queued papers
    ├─ Zotero MCP: search → create/update
    ├─ Tag with domain + essay + alteri tags
    ├─ Update Supabase: zotero_status, zotero_key
    └─ Update Notion: Zotero Status, Zotero Key
    │
    ▼
Zotero (ready for citation in essay writing)
```

## Sync Steps (Claude Code Session)

### Step 1: Query Queued Papers

```sql
SELECT id, title, doi, arxiv_id, authors, domain_tags, alteri_relevant,
       topics, abstract
FROM research_papers
WHERE zotero_status = 'queue'
ORDER BY created_at DESC;
```

### Step 2: Dedup Check

For each paper, search Zotero to avoid duplicates:

```
zotero_search_items({
  query: paper.title,
  limit: 5
})
```

If DOI matches an existing Zotero item, skip creation and just update the sync status.

### Step 3: Create Zotero Item

For papers not already in Zotero, create via the appropriate method:

**If DOI is available:**
```
zotero_search_items({ query: paper.doi })
```
Zotero can auto-populate metadata from DOI.

**If no DOI (preprint, grey literature):**
Create manually with available metadata:
- Title, Authors, Abstract, Publication Date
- Item type: journal article / preprint / report / book section

### Step 4: Tag Management

Apply tags to the Zotero item:

| Tag Pattern | When | Example |
|-------------|------|---------|
| `domain:<tag>` | Always | `domain:clinical`, `domain:neuroscience` |
| `essay:<slug>` | When linked to essay project | `essay:peer-support-cmh` |
| `alteri` | When `alteri_relevant = true` | `alteri` |
| `source:<api>` | Always | `source:semantic_scholar` |

### Step 4b: Extract Citation Metadata

After creating or finding the Zotero item, extract additional metadata for backfill:

```
zotero_get_item_metadata({ item_key: zotero_key })
```

Extract:
- `citation_key` — Better BibTeX citation key (e.g., `smith2024peer`)
- `journal` — publication venue (e.g., "British Journal of Psychiatry")
- `year` — publication year (integer)
- `full_citation` — APA 7th formatted string from Zotero's cite function

```
zotero_get_annotations({ item_key: zotero_key })
```

Count annotations for `annotations_count`.

### Step 5: Update Supabase

```sql
UPDATE research_papers
SET zotero_status = 'synced',
    zotero_key = '[ZOTERO_KEY]',
    citation_key = '[CITATION_KEY]',
    journal = '[JOURNAL]',
    year = [YEAR],
    full_citation = '[APA_CITATION]',
    annotations_count = [COUNT],
    updated_at = NOW()
WHERE id = '[PAPER_UUID]';
```

### Step 6: Update Notion

```
notion-update-page({
  page_id: paper_notion_page_id,
  properties: {
    "Zotero Status": { select: { name: "synced" } },
    "Zotero Key": { rich_text: [{ text: { content: zotero_key } }] },
    "Citation Key": { rich_text: [{ text: { content: citation_key } }] },
    "Journal": { rich_text: [{ text: { content: journal } }] },
    "Year": { number: year },
    "Full Citation": { rich_text: [{ text: { content: full_citation } }] },
    "Annotations Count": { number: annotations_count },
    "Last Synced": { date: { start: new Date().toISOString() } }
  }
})
```

### Step 7: Report

```markdown
## Zotero Sync Complete

| Paper | Zotero Key | Tags | Status |
|-------|------------|------|--------|
| [Title 1] | [KEY1] | domain:clinical, essay:peer-support | synced |
| [Title 2] | [KEY2] | domain:neuro, alteri | synced |
| [Title 3] | — | — | skipped (already in Zotero) |

- Synced: N papers
- Skipped (duplicate): M papers
- Failed: K papers (reasons: ...)
```

## Annotation Tracking

After papers are synced, users read and annotate in Zotero. To track annotation status:

1. Periodically query Zotero for annotations on synced papers:
   ```
   zotero_get_annotations({ item_key: zotero_key })
   ```

2. If annotations found, update status:
   ```sql
   UPDATE research_papers SET zotero_status = 'annotated' WHERE zotero_key = '[KEY]';
   ```

3. Update Notion: `Zotero Status = annotated`

This step is optional and can be triggered manually or via the `weekly-research-digest` scheduled task.

## Error Handling

- **Zotero MCP unavailable**: Log error, inform user. Papers remain in `queue` status.
- **DOI lookup fails**: Fall back to manual metadata creation from Supabase record.
- **Supabase unavailable**: Sync to Zotero but skip status update. Log for manual reconciliation.
- **Notion unavailable**: Sync to Zotero, update Supabase, skip Notion update.
