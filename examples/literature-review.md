# Standalone Literature Review Workflow

> How to use the research workspace for a standalone literature review (no essay project needed).

## Scenario

You're conducting a literature review on "mindfulness-based interventions for anxiety" — not for a specific essay, but for general research or a thesis chapter.

## Step 1: Search for Papers

### Using Cowork

```
/research "mindfulness-based interventions for anxiety"
```

### Using Claude Desktop

```
"Search for papers on mindfulness-based interventions for anxiety.
Focus on meta-analyses and RCTs from the last 5 years."
```

### Using Web Clipper

Browse Google Scholar, PubMed, or journal sites and clip relevant papers directly to Research Papers DB.

### Using Notero

If you've been collecting papers in Zotero, Notero auto-syncs them with full metadata.

## Step 2: Classify Papers

For each paper, set:
- **Evidence Level**: meta-analysis / RCT / cohort / case-study / expert-opinion / theoretical
- **Domain Tags**: relevant discipline tags (e.g., `mindfulness`, `clinical`, `psychology`)
- **Topics**: specific topic tags (e.g., `anxiety`, `MBSR`, `MBCT`)

## Step 3: Extract Findings

Create Research Findings entries for key insights:

```
notion-create-pages({
  database: "<RESEARCH_FINDINGS_DB>",
  pages: [{
    properties: {
      Summary: { title: [{ text: { content: "MBSR reduces anxiety symptoms with moderate effect size (d=0.58)" } }] },
      "Finding Type": { select: { name: "empirical" } },
      "Evidence Strength": { select: { name: "proven" } },
      "Key Claims": { rich_text: [{ text: { content: "- 8-week MBSR programs show consistent anxiety reduction\n- Effect maintained at 6-month follow-up\n- Stronger effects for clinical populations" } }] },
      Paper: { relation: [{ id: paper_page_id }] },
      Theme: { select: { name: "treatment-efficacy" } }
    }
  }]
})
```

## Step 4: Track Contradictions

When papers disagree, use the Contradiction With self-relation:

```
notion-update-page({
  page_id: finding_a_id,
  properties: {
    "Contradiction With": { relation: [{ id: finding_b_id }] }
  }
})
```

Then use the "Contradictions" view in Research Findings DB to see all disagreements at a glance.

## Step 5: Synthesize

Ask Claude Desktop:

```
"Synthesize my findings on mindfulness-based interventions for anxiety.
Group by theme, highlight contradictions, and identify gaps."
```

Claude reads your Research Papers and Research Findings databases to generate:
- Evidence table
- Theme analysis
- Contradiction map
- Gap identification

## Step 6: Export

Generate a structured literature review summary:

```
"Generate a literature review summary in APA format from my papers on mindfulness and anxiety."
```

Or export as a standalone research brief for later use.

## Tips for Standalone Reviews

- **No essay project needed** — you can use Research Papers and Research Findings without creating an Essay Project
- **Use Topics liberally** — since there's no essay-based routing, topic tags are your main organizational tool
- **Create views** — the "By Theme" board view in Research Findings is especially useful for literature reviews
- **Contradiction tracking** — the self-relation on Research Findings is designed for exactly this use case
