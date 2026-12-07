# Agent Research Plugin (`ai-lab-research` v1)

Cross-harness academic research visuals and presentation design system uniting:

- **`DESIGN.md` + `.impeccable/design.json`** ([Impeccable](https://github.com/pbakaus/impeccable) `v4.11.1` spec) grounded in measured vector PDF/SVG primitives from Google DeepMind (*Gemma 3* `arXiv:2503.19786`, *Gemini 1.5* `arXiv:2403.05530`, `googledeepmind.cls`) and Anthropic (*Constitutional AI* `arXiv:2212.08073`, *Sleeper Agents* `arXiv:2401.05566`).
- **Claude Design Systems & Claude Slides** (`design-system/`): canonical `tokens.json`, SIL-OFL `DMSans.ttf` & `DMMono-*.ttf` font binaries (`0.9717x` `Arial` fallback advance-width ratio for zero grader-PC `.pptx` reflow), and drop-in `OVERVIEW.md` / `USAGE_NOTES.md`.
- **PaperBanana Venue Pack** (`design-system/venues/ai-lab-research/`): `16:9` chromeless `#FFFFFF` (`ΔE = 0.00`) methodology schematic and `--vector` statistical plot guides (`python3 design-system/scripts/compile_venues.py`).
- **Portable `academic-presentations` Skill** (`skills/academic-presentations/SKILL.md`): enforces **APA 7th edition** citations (via `scholar-sidekick`), a **10–12 slide** default ceiling, `content_map.json` claim/number provenance, Mermaid v13 `flowchart LR` topology locks, and rendered + OOXML visual QA.
- **Opt-In Institutional Overlays** (`design-system/overlays/kcl-pnomh/`): isolated coursework profile for King's College London IoPPN PNoMH lay-summary submissions (5-section rubric, full & 55%-watermarked bottom-right badge assets, and zero-overlap `.pptx` builder).

## Quickstart

### 1. Sync into Claude Design Systems
1. Open **Claude → Settings → Capabilities → Design systems → + New design system → Using Claude Code** (or **Sync from GitHub**) and point at `Cianai/agent-research-plugin` (`design-system/`).
2. Upload `design-system/fonts/DMSans.ttf` and `design-system/fonts/DMMono-Regular.ttf` in the **Typography** section.
3. Paste `design-system/claude-notes/OVERVIEW.md` into **Overview** and `design-system/claude-notes/USAGE_NOTES.md` into the token notes.

### 2. Sync PaperBanana Venue Pack Locally
```bash
python3 design-system/scripts/compile_venues.py
paperbanana venues list
```

*(Prior March 2026 prototype contents are preserved intact at git tag `archive/pre-wipe-2026-03-09`.)*
