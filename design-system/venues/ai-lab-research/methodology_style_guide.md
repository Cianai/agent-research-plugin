# AI-Lab Technical Report Methodology Schematic Guide (Google DeepMind & Anthropic Paper Standard)

## 1. Visual World & Chromeless Slide Contract (CRITICAL)
- **Canvas**: Pure crisp white `#FFFFFF` edge-to-edge (`16:9` widescreen) with ZERO outer drop shadow, ZERO outer page border, ZERO top slide headline, and ZERO bottom figure caption inside the image. All slide titles and figure captions are rendered outside the image as editable presentation text.
- **Sub-Panel Markers**: When a schematic divides into two or more phases/panels, label each phase container at its top-left with a clean bold lowercase sans-serif panel marker (`a`, `b`) followed by the phase title in `#121317` — never uppercase "SECTION 01" or decorative kicker/eyebrow tags above titles.

## 2. Paired Fill + Full-Border Module System (Measured from DeepMind & Anthropic Vector PDFs)
- **NEVER use one-sided accent bars** down the left/top edge of a rounded box (strict craft ban). Every module uses a **full 4-sided `1.25px` solid stroke** paired with a **soft `10–12%` same-hue pastel fill** and `8px` corner radius (`20px` pill radius for atomic data/token chips):
  - **Phase / Architecture Primary (Cobalt)**: Fill `#E8F0FE`, full border `#1A73E8`.
  - **Data / Curation / Preference Reward (Emerald)**: Fill `#E6F4EA`, full border `#188038`.
  - **Critique / Transformation / Supervision (Amber)**: Fill `#FEF7E0`, full border `#F9AB00`.
  - **Safety / Evaluation / Target Policy (Coral / Terracotta)**: Fill `#FCE8E6`, full border `#C5221F`.
  - **Outer Phase Grouping Containers**: Subtle `#F8F9FA` fill with `1px` dashed or solid `#DADCE0` full border (`12px` radius).

## 3. Typography, Connectors & Provenance Discipline
- **Typography**: Clean geometric sans-serif (`DM Sans` / `Helvetica Neue`), `#121317` bold for module headers, `#3C4043` regular for concise sub-labels (max 5 words per sub-label, sized for 16:9 projection legibility). Use `DM Mono` monospace strictly for literal prompts, math symbols (`π_θ`, `r_φ`), or tensor shapes — never as decoration.
- **Arrows & Routing**: Orthogonal or clean gentle-curve `1.5px` `#3C4043` arrows with crisp filled triangular arrowheads. Edge annotations sit cleanly beside arrows in `#5F6368` with **zero quotation marks**.
- **No Unverified Claims**: Draw arrows and stages strictly present in the source methodology; never invent extra feedback loops or decorative sparklines/icons standing in for content.
