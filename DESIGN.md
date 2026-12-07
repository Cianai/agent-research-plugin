---
name: AI-Lab Research Presentation System
description: Technical-report visual system uniting Google DeepMind & Anthropic paper figure grammar with Impeccable slide craft.
colors:
  cobalt-primary: "#1A73E8"
  cobalt-tint: "#E8F0FE"
  emerald-secondary: "#188038"
  emerald-tint: "#E6F4EA"
  coral-tertiary: "#C5221F"
  coral-tint: "#FCE8E6"
  amber-highlight: "#F9AB00"
  amber-ink: "#B06000"
  amber-tint: "#FEF7E0"
  canvas-white: "#FFFFFF"
  surface-subtle: "#F8F9FA"
  ink-primary: "#121317"
  ink-charcoal: "#3C4043"
  ink-muted: "#5F6368"
  border-hairline: "#DADCE0"
  grid-quiet: "#E5E7EB"
typography:
  display:
    fontFamily: "DM Sans, Arial, sans-serif"
    fontSize: "2.25rem"
    fontWeight: 700
    lineHeight: 1.18
    letterSpacing: "-0.02em"
  headline:
    fontFamily: "DM Sans, Arial, sans-serif"
    fontSize: "1.65rem"
    fontWeight: 700
    lineHeight: 1.24
    letterSpacing: "-0.015em"
  title:
    fontFamily: "DM Sans, Arial, sans-serif"
    fontSize: "1.15rem"
    fontWeight: 600
    lineHeight: 1.3
  body:
    fontFamily: "DM Sans, Arial, sans-serif"
    fontSize: "1rem"
    fontWeight: 400
    lineHeight: 1.45
  label:
    fontFamily: "DM Mono, Courier New, monospace"
    fontSize: "0.85rem"
    fontWeight: 400
    lineHeight: 1.35
rounded:
  module: "8px"
  frame: "10px"
  pill: "20px"
spacing:
  xs: "4px"
  sm: "8px"
  md: "16px"
  lg: "24px"
  xl: "40px"
components:
  figure-frame:
    backgroundColor: "{colors.canvas-white}"
    textColor: "{colors.ink-primary}"
    rounded: "{rounded.frame}"
    padding: "16px 20px"
  module-cobalt:
    backgroundColor: "{colors.cobalt-tint}"
    textColor: "{colors.ink-primary}"
    rounded: "{rounded.module}"
    padding: "12px 16px"
  chip-citation:
    backgroundColor: "{colors.surface-subtle}"
    textColor: "{colors.ink-charcoal}"
    rounded: "{rounded.pill}"
    padding: "4px 12px"
---

# Design System: AI-Lab Research Presentation System

## Overview

**Creative North Star: "The Technical Report Monograph"**

Presentations should read with the calm authority of an open-access Google DeepMind or Anthropic technical report projected at room scale, not a marketing pitch deck or a cramped two-column PDF screenshot. Cool architectural neutrals let quantitative curves and structural schematics carry all visual saturation, while assertion-style slide headlines state the empirical takeaway in one clear sentence.

Every visual separates **editable presentation chrome** from **chromeless scientific figure cores**: headlines, takeaways, citations, and figure captions remain native presentation text, while PaperBanana and Matplotlib render pure white-canvas schematics and vector plots grounded element-for-element in source evidence.

**Key Characteristics:**
- Cool-neutral crisp white canvas paired with measured AI-lab figure primitives (arXiv:2503.19786, arXiv:2403.05530, arXiv:2401.05566, arXiv:2212.08073)
- Full 4-sided saturated strokes over 10–12% same-hue pastel module fills
- Direct inline curve labels and 15% alpha uncertainty ribbons in place of detached legend boxes
- Metric-safe SIL-OFL `DM Sans` + `DM Mono` typography validated against `Arial` fallback (`0.9717x` width ratio)

## Colors

A restrained cool-ink neutral foundation where chromatic color appears strictly to encode model roles, supervision phases, or quantitative data series.

### Primary
- **DeepMind Cobalt** (`{colors.cobalt-primary}` stroke / `{colors.cobalt-tint}` fill): Primary policy architectures, main experimental treatment curves, and active system modules (`4.51:1` stroke contrast on white; `16.20:1` primary ink contrast on tint).

### Secondary
- **Verification Emerald** (`{colors.emerald-secondary}` stroke / `{colors.emerald-tint}` fill): Grounded data stores, supervised/curated baselines (SL-CAI, Zotero/NotebookLM grounding), and positive convergence series (`5.02:1` on white).

### Tertiary
- **Evaluation Coral** (`{colors.coral-tertiary}` stroke / `{colors.coral-tint}` fill) and **Supervision Amber** (`{colors.amber-highlight}` border / `{colors.amber-ink}` text / `{colors.amber-tint}` fill): Constitutional principles, critique/judge loops, safety thresholds, and ablation baselines (`5.80:1` coral contrast on white).

### Neutral
- **Pure Paper Canvas** (`{colors.canvas-white}`): Slide background and chromeless figure canvas (`ΔE = 0.00` seam).
- **Phase Grouping Surface** (`{colors.surface-subtle}`): Outer multi-panel (`a`, `b`) phase containers and citation chips.
- **Monograph Ink** (`{colors.ink-primary}`): Assertion headlines, module titles, and primary axis titles (`18.56:1` AAA).
- **Technical Charcoal** (`{colors.ink-charcoal}`): Body copy, axis spines (`0.8pt`), module sub-labels, and connectors (`10.47:1` AAA, sourced from `gdm_gray` in `googledeepmind.cls`).
- **Caption Slate** (`{colors.ink-muted}`): Figure captions, source locators, and baseline reference dashes (`6.05:1` AA).
- **Hairline Rule & Quiet Grid** (`{colors.border-hairline}` / `{colors.grid-quiet}`): `1px` card hairlines and `0.5pt` background plot gridlines.

### Named Rules
**The Paired Tint-and-Stroke Rule.** Every schematic module pairs a `10–12%` pastel fill with a full 4-sided `1px–1.5px` border of the exact same hue family (`#E8F0FE` + `#1A73E8`), matching Google DeepMind's vector SVG schematics.
**The Chromeless Core Rule.** Generated PaperBanana diagrams and plots never include outer slide headlines, figure numbers, or bottom captions inside the raster/vector frame.

## Typography

**Display Font:** DM Sans (with Arial, Helvetica Neue fallback)
**Body Font:** DM Sans (with Arial, Helvetica Neue fallback)
**Label/Mono Font:** DM Mono (with Courier New fallback)

**Character:** Geometric, open-counter humanist sans-serif originally commissioned by DeepMind, paired with DM Mono strictly for formulas (`r_phi`), code identifiers, and quantitative locators. Because `Arial` renders at `97.17%` of `DM Sans`'s advance width, single-line headlines never overflow onto extra lines on unconfigured grader machines.

### Hierarchy
- **Display** (700, 28pt / 2.25rem, 1.18 line-height): Opening deck title slide only.
- **Headline** (700, 22pt / 1.65rem, 1.24 line-height): Assertion slide headline stating the slide's single claim (max 2 lines, ≥3% right box margin).
- **Title** (600, 16pt / 1.15rem, 1.3 line-height): Sub-panel headers (`a  Supervised Phase`) and column titles.
- **Body** (400, 13.5pt / 1rem, 1.45 line-height): Supporting takeaways and callouts (65–75ch max measure).
- **Label** (400, 10.5pt / 0.85rem, 1.35 line-height): Source locators (`arXiv:2212.08073`), parameter tokens, and figure footnotes.

### Named Rules
**The Assertion-Without-Eyebrow Rule.** Never place an uppercase kicker or eyebrow label above a slide headline; the assertion headline carries its own hierarchy directly from the top margin.
**The Earned Monospace Rule.** Reserve `DM Mono` strictly for mathematical symbols, model/run IDs, and citation locators — never as decorative "tech" styling.

## Layout

Default deck budget is **10–12 slides** unless a brief specifies otherwise, closing with a dedicated APA 7th edition **References** slide formatted with `0.38 in` (`24px`) hanging indents.

16:9 widescreen canvas (`13.333 × 7.5 in` in PowerPoint; `1280 × 720 px` in HTML) with `0.6 in` (`48px`) outer horizontal margins and `0.45 in` (`36px`) vertical margins. Content slides allocate top `16%` to the assertion headline, middle `70%` to a single full-width chromeless visual (or a `68% / 32%` visual-plus-evidence split), and bottom `10%` to a structured `Figure N.` caption with verifiable source locator.

## Elevation & Depth

Flat tonal layering with zero drop shadows at rest. Depth comes exclusively from crisp `1px` `{colors.border-hairline}` frames and subtle `{colors.surface-subtle}` phase containers over `{colors.canvas-white}`.

### Named Rules
**The Flat Monograph Rule.** Never apply drop shadows, glass blur, or glowing halos to slides, figure frames, or diagram nodes.

## Shapes

Module cards use gently rounded corners (`8px` radius, matching `rx="7.6"` measured in DeepMind's vector SVG schematics); outer figure frames use `10px` radius; atomic token/citation chips use `20px` pill radius (`rx="19.6"`).

### Named Rules
**The Full-Perimeter Border Rule.** Never draw a one-sided accent bar along the left or top edge of a rounded card; always use a complete 4-sided border or clean tonal fill.

## Components

### Cards / Containers
- **Corner Style:** Gently rounded corners (`8px` on schematic modules, `10px` on slide figure frames).
- **Background:** `{colors.canvas-white}` for chromeless figure mounts; `{colors.surface-subtle}` for multi-panel (`a`, `b`) phase backdrops.
- **Shadow Strategy:** None (see Flat Monograph Rule).
- **Border:** `1px solid {colors.border-hairline}` on structural frames; `1.25px solid` semantic stroke on active modules.
- **Internal Padding:** `16px 20px` on figure frames; `12px 16px` on schematic nodes.

### Chips
- **Style:** `{colors.surface-subtle}` fill, `{colors.ink-charcoal}` text, `1px solid {colors.border-hairline}` border, `20px` pill radius.
- **State:** Static provenance and citation badges (`arXiv:2212.08073 · Fig. 1`).

### Technical Figure & Plot Canvas (Signature Component)
Chromeless `16:9` scientific illustration or `--vector` Matplotlib chart mounted at `ΔE = 0.00` against `{colors.canvas-white}`, paired with a native editable bottom caption (`**Figure N.** Claim summary. *Source:* locator.`).

## Do's and Don'ts

### Do:
- **Do** cite sources in **APA 7th edition** (`(Author et al., Year)` inline on slides and full hanging-indent entries with DOIs/URLs on the closing References slide, verified via `scholar-sidekick`).
- **Do** structure every PaperBanana methodology prompt with `paper-banana.org/prompts`'s 4-block grammar (`1. Goal`, `2. Components`, `3. Layout` with a semantic-ID `flowchart LR` Mermaid block, `4. Style`) under `VENUE=ai-lab-research`.
- **Do** label multi-phase schematics with bold lowercase `a`, `b`, `c` sub-panel markers and label ≤4 plot curves directly at their right endpoints with `15%` alpha uncertainty ribbons.
- **Do** verify every plotted value and causal arrow against an explicit `content_map.json` source quote and locator before building slides.

### Don't:
- **Don't** place kicker/eyebrow labels above slide headlines or one-sided colored accent bars on rounded cards.
- **Don't** bake slide titles, `"Figure 1"` headers, or bottom captions inside PaperBanana raster/plot images — keep them native editable PowerPoint/Slides text.
- **Don't** mix warm yellow-cream backgrounds (`#FAF9F5` / `#FEF5E4`) onto cool-white (`#FFFFFF` / `#F8F9FA`) slides, or draw ungrounded causal arrows not supported by the cited paper.
