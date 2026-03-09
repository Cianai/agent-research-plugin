---
name: progress
description: |
  Essay progress dashboard from Notion databases. Queries Essay Projects and
  Reading Lists to generate a snapshot of research progress, papers read,
  and deadline tracking with alerts for at-risk essays.
  Triggers: "progress", "essay progress", "research progress", "how am I doing",
  "deadline check", "essay status".
---

# Progress

Query Notion for progress stats on one or all essay projects.

## Usage

```
/progress
/progress "peer support in community mental health"
```

## Protocol

### Step 1: Fetch Projects

If an essay title is specified: search Notion Essay Projects DB by title.
Otherwise: fetch all essays where Stage != `submitted`.

### Step 2: Count Papers

For each active essay:
1. Count Reading List entries by Read Status (unread / skimmed / read / annotated)
2. Calculate progress percentage: `read + annotated / total * 100`
3. Calculate days until deadline

### Step 3: Present Dashboard

```markdown
## Essay Progress

| Essay | Module | Stage | Papers (Read/Total) | Progress | Deadline | Days Left |
|-------|--------|-------|---------------------|----------|----------|-----------|
| [Title] | [Module] | [Stage] | 8/15 | 53% | 2026-04-15 | 37 |

### Alerts
- [Essay X]: <7 days to deadline with <50% papers read
- [Essay Y]: stuck in same stage for >2 weeks
```

### Step 4: Alerts

Flag as urgent if:
- Days Until Deadline < 7 AND Progress < 50%
- Essay has been in the same Stage for > 14 days

## Graceful Degradation

- Notion unavailable -> inform user, cannot generate progress report without Notion access
