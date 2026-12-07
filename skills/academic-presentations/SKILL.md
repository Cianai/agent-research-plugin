---
name: academic-presentations
description: Build AI-lab research presentations (.pptx, Claude Slides, HTML) combining Impeccable slide craft, APA 7th edition citations, 10-12 slide pacing, Mermaid v13 topology locks, PaperBanana 2K schematics & vector plots (VENUE=ai-lab-research), and optional institutional overlays (e.g. kcl-pnomh).
---

# Academic Research Presentations (`ai-lab-research`)

Follow `DESIGN.md` (Impeccable v4.11.1) and these five workflow gates whenever turning papers, notes, or datasets into presentation slides or `.pptx` submissions:

## 1. Deck Pacing (10–12 Slides Default) & APA 7th Edition Citations
- Target **10–12 slides** total unless the user or an active institutional overlay specifies otherwise.
- Format all in-text slide citations in **APA 7th edition** (`(Author & Author, Year)` or `(Author et al., Year)`), and close every deck with an **APA 7th edition References** slide using hanging indents (`0.38 in` / `342900 EMU` in OOXML) verified via `scholar-sidekick` (`verifyCitation` + `formatCitation(style="apa")`).

## 2. Evidence & Provenance Map First (`content_map.json`)
Before generating any schematic or chart, build `content_map.json` listing every node, directed edge, and quantitative series with `{id, type, label, locator, quote}`. Never draw causal arrows where the source reports correlation, and never plot numbers without an explicit table/section locator.

## 3. Visual Routing Gate
- **Simple tables or ≤4-box linear flows:** Native PowerPoint / Claude Slides shapes or `mermaid@13` `flowchart LR` SVG.
- **Multi-phase methodology / architecture schematics:** PaperBanana (`VENUE=ai-lab-research`, `aspect_ratio="16:9"`). Format `source_context` with `paper-banana.org/prompts`'s 4-block grammar (`## 1. Goal`, `## 2. Components`, `## 3. Layout` with semantic-ID `flowchart LR` Mermaid + *"Do not print Mermaid node IDs; omit outer title and caption"*, `## 4. Style` locking `#FFFFFF` canvas, bold lowercase `a`/`b` markers, and paired 10% tint + full 4-sided borders).
- **Quantitative plots:** PaperBanana `plot --vector` (`VENUE=ai-lab-research`, `aspect_ratio="16:9"`), `#FFFFFF` facecolor (`ΔE = 0.00`), hidden top/right spines, `15%` alpha CI ribbons, and direct inline curve end-labels instead of a boxed legend.

## 4. Chromeless Mounting, Grader-Safe `.pptx` Fonts & Optional Overlays
- Mount PaperBanana 2K PNGs / vector plots chromelessly on `#FFFFFF` slides; render assertion headlines (zero eyebrows/kickers!), callouts, and `Figure N.` captions as native editable PowerPoint/Slides text boxes in `DM Sans` (`DMSans.ttf`) + `DM Mono` (`DMMono-Regular.ttf`) with `≥ 3%` right box margin (`Arial` fallback ratio `0.9717x` guarantees zero line-wrap overflow on grader PCs).
- **Institutional Overlays:** Keep institutional chrome out of core decks. Only when the user requests the King's College London IoPPN PNoMH lay-summary coursework format, load `design-system/overlays/kcl-pnomh/OVERLAY.md` and `build_kcl_pnomh_deck.py`.

## 5. Rendered & OOXML Visual QA
Render HTML previews via `impeccable shot` and verify `.pptx` OOXML (`0` shape bounding-box overlaps, full 2K `ppt/media/` assets, editable `<a:t>` runs, and APA 7 hanging-indent XML) before delivery.
