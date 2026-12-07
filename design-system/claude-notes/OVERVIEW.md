# AI-Lab Research Slides (DeepMind / Anthropic Paper Standard)

Build 10–12 slide presentations (unless a shorter or longer count is explicitly requested) with the calm authority of a Google DeepMind or Anthropic technical report on a crisp `#FFFFFF` white canvas with `#121317` primary ink, `#3C4043` body charcoal, and `DM Sans` + `DM Mono` typography (upload `DMSans.ttf` and `DMMono-Regular.ttf` in Typography).

## Core Invariants
1. **Assertion Headlines, Zero Eyebrows:** Every content slide leads with a 1–2 line bold `DM Sans` assertion headline stating the empirical takeaway. Never put an uppercase kicker/eyebrow above a headline, and never put one-sided colored stripes on rounded cards.
2. **APA 7th Edition Citations:** Use parenthetical APA 7 in-text citations `(Author, Year)` in slide captions/claims and close every deck with a single **References** slide formatted in APA 7th edition with hanging indents (`0.38 in` / `24px`), verified via `scholar-sidekick`.
3. **Chromeless Figure Cores:** Never ask PaperBanana to draw slide titles, `"Figure 1"`, or bottom captions inside an image. Claude Slides renders all headlines, callouts, and `Figure N.` captions as native editable text so `.pptx` exports stay editable.
4. **Visual Routing:**
   - ≤5 simple boxes or comparison tables -> native Claude Slides shapes/tables or Mermaid v13 `flowchart LR` SVG.
   - Multi-phase architectures/mechanisms -> `paperbanana:generate_diagram` (`aspect_ratio="16:9"`, `iterations=1` on web / `2` locally) using the 4-block prompt (`Goal`, `Components`, `Layout` with `flowchart LR`, `Style` locking `#FFFFFF` canvas + paired tint/full-border hexes).
   - Quantitative benchmarks -> `paperbanana:generate_plot` (`aspect_ratio="16:9"`), direct inline curve end-labels, `15%` alpha CI ribbons, `#FFFFFF` background.
5. **Institutional Overlays (Opt-In Only):** Only load an overlay under `design-system/overlays/` (such as `kcl-pnomh`) when the user explicitly names that course or institution.
