# Token & Component Usage Notes (Paste into Claude Design System Notes)

- **`cobalt-primary` (`#1A73E8`) / `cobalt-tint` (`#E8F0FE`):** Primary model architecture modules and main treatment curve. Always pair `#E8F0FE` fill with a full 4-sided `1.25px` `#1A73E8` border — never a left-only accent stripe.
- **`emerald-secondary` (`#188038`) / `emerald-tint` (`#E6F4EA`):** Curated datasets, grounding stores (Zotero / NotebookLM), and supervised baselines (SL-CAI).
- **`amber-highlight` (`#F9AB00`) / `amber-tint` (`#FEF7E0`):** Supervision rules, self-critique / AI-judge loops, and compute bottlenecks. Use `#B06000` (not `#F9AB00`) when coloring inline text on white so contrast stays ≥4.5:1.
- **`coral-tertiary` (`#C5221F`) / `coral-tint` (`#FCE8E6`):** Safety evaluations, red-team inputs, final RLAIF target policy, or dashed failure baselines.
- **`DM Sans` (`DMSans.ttf`):** Upload `DMSans.ttf` in Typography. Keep 1-line slide headlines ≥3% narrower than the text box width (`Arial` fallback is `0.9717x` width, guaranteeing zero reflow on unconfigured grader Windows/Mac PowerPoint).
- **`DM Mono` (`DMMono-Regular.ttf`):** Upload `DMMono-Regular.ttf`. Use strictly for math tokens (`r_phi`), arXiv/DOI locators, and code — never decorative body copy.
