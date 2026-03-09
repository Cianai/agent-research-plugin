# View Setup Guide

> Database views cannot be created via API (confirmed in Notion API docs, 2025-09-03).
> This guide is auto-generated after workspace provisioning to walk users through
> manual view creation in the Notion UI. Estimated time: 10-15 minutes.

## DB1: Research Papers

### 1. Board view: "By Stage"
- Click `+` next to existing view → Board
- Group by: **Stage**
- Sort: **Relevance Score** descending
- Properties shown: Title, Authors, Year, Source API, Relevance Score

### 2. Table view: "High Relevance"
- Click `+` → Table
- Filter: **Relevance Score** >= 0.7
- Sort: **Relevance Score** descending
- Properties shown: Title, Authors, Year, Journal, Stage, Evidence Level

### 3. Gallery view: "Paper Cards"
- Click `+` → Gallery
- Card preview: **Abstract**
- Properties shown: Title, Authors, Year, Stage
- Card size: Medium

### 4. Calendar view: "By Publication"
- Click `+` → Calendar
- Date property: **Publication Date**
- Properties shown: Title, Stage

### 5. Table view: "Unread"
- Click `+` → Table
- Filter: **Read Progress** = not-started
- Sort: **Relevance Score** descending
- Properties shown: Title, Authors, Year, Evidence Level, Read Progress

---

## DB2: Research Findings

### 1. Table view: "By Type" (default)
- Group by: **Finding Type**
- Sort: **Evidence Strength** descending

### 2. Board view: "By Evidence"
- Group by: **Evidence Strength**
- Properties shown: Summary, Paper, Finding Type

### 3. Board view: "By Framework"
- Group by: **Framework Connections**
- Properties shown: Summary, Evidence Strength, Paper

### 4. Board view: "By Theme"
- Group by: **Theme**
- Properties shown: Summary, Evidence Strength, Paper, Essay Relevance

### 5. Table view: "Contradictions"
- Filter: **Contradiction With** is not empty
- Properties shown: Summary, Contradiction With, Evidence Strength, Paper

---

## DB3: CRM Contacts

### 1. Board view: "Pipeline"
- Group by: **Pipeline Stage**
- Properties shown: Name, Company, Role, Last Contact, Deal Value

### 2. Table view: "By Role"
- Filter by: **Role** (user-selected)
- Sort: **Last Contact** descending

### 3. Table view: "Stale Leads"
- Filter: **Last Contact** before 30 days ago
- Sort: **Last Contact** ascending

---

## DB4: CRM Interactions

### 1. Table view: "Timeline"
- Sort: **Date** descending

### 2. Table view: "By Type"
- Group by: **Type**

### 3. Table view: "By Contact"
- Group by: **Contact** relation

---

## DB5: Specs & Plans

### 1. Table view: "Active"
- Filter: **Status** = active OR draft
- Sort: **Last Synced** descending

### 2. Table view: "Archive"
- Filter: **Status** = finalized OR archived

---

## DB6: Stakeholder Dashboard

### 1. Table view: "Recent"
- Sort: **Created** descending

### 2. Board view: "By Type"
- Group by: **Type**

### 3. Table view: "By Audience"
- Filter by: **Audience** (user-selected)

---

## DB7: Essay Projects

### 1. Board view: "By Status"
- Group by: **Stage**
- Sort: **Deadline** ascending
- Properties shown: Title, Module, Progress %, Days Until Deadline

### 2. Timeline view: "Deadlines"
- Date property: **Deadline**
- Properties shown: Title, Module, Progress %

### 3. Table view: "Active"
- Filter: **Stage** != submitted
- Sort: **Deadline** ascending
- Properties shown: Title, Module, Stage, Progress %, Days Until Deadline, Papers Found

### 4. Table view: "Dashboard"
- Properties shown: Title, Stage, Progress %, Days Until Deadline, Papers Found, Papers Read
- Sort: **Days Until Deadline** ascending

### 5. Table view: "Archive"
- Filter: **Stage** = submitted
- Sort: **Deadline** descending

---

## DB8: Reading Lists

### 1. Table view: "By Essay"
- Group by: **Essay Project** relation
- Sort: **Priority** ascending (must-read first)
- Properties shown: Paper Title, Role, Read Status, Priority, Citation Key

### 2. Board view: "By Priority"
- Group by: **Priority**
- Properties shown: Paper Title, Essay Project, Read Status

### 3. Table view: "Must Read"
- Filter: **Priority** = must-read
- Sort: **Read Status** ascending (unread first)
- Properties shown: Paper Title, Essay Project, Role, Read Status

### 4. Table view: "Unread"
- Filter: **Read Status** = unread
- Sort: **Priority** ascending
- Properties shown: Paper Title, Essay Project, Priority, Role

### 5. Table view: "Annotated"
- Filter: **Read Status** = annotated
- Properties shown: Paper Title, Key Quotes, Methodology Notes, Limitations, Page Numbers

---

## Tips

- **Favorite views** you use daily by clicking the star icon next to the view name
- **Lock views** to prevent accidental changes: three-dot menu → Lock view
- Views are per-database and visible to all workspace members
- The provisioned dashboard pages (Research Dashboard, Essay Dashboard) use linked database embeds that provide similar functionality to named views
