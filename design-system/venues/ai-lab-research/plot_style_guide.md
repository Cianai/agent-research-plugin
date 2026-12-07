# AI-Lab Technical Report Statistical Plot Guide (Google DeepMind & Anthropic Paper Standard)

## 1. Canvas, Spines & Chromeless Rule
- Set `figure.facecolor = '#FFFFFF'` and `axes.facecolor = '#FFFFFF'` (`savefig(..., facecolor='#FFFFFF', edgecolor='none', bbox_inches='tight', pad_inches=0.18)`).
- **Strictly Chromeless**: DO NOT call `plt.suptitle` or `ax.set_title` with a long slide headline, and DO NOT render a bottom caption inside the figure. Slide titles and captions live in native presentation text.
- Hide top and right spines (`ax.spines['top'].set_visible(False)`, `ax.spines['right'].set_visible(False)`). Style left and bottom spines at `linewidth=0.8`, color `'#3C4043'`.
- Add subtle horizontal/major gridlines behind data (`ax.grid(True, linestyle='--', linewidth=0.5, color='#E5E7EB', zorder=0)`).

## 2. Direct Inline Curve Labeling & Confidence Ribbons (AI-Lab Signature)
- **Direct On-Curve Labels**: Place the series name in bold sans-serif directly at the right endpoint of each curve (matched to the curve's exact hex color, with small vertical collision-avoidance offset) instead of a detached boxed legend whenever ≤4 curves are plotted.
- **Confidence Intervals**: Render uncertainty as a smooth shaded ribbon (`ax.fill_between(x, low, high, color=series_color, alpha=0.15, linewidth=0, zorder=2)`) with crisp `linewidth=2.0` mean curves and circular markers (`markersize=5`, white markeredgecolor, `markeredgewidth=0.8`, `zorder=3`).
- **Colorblind-Safe Series Order**:
  1. DeepMind Cobalt `'#1A73E8'`
  2. DeepMind Emerald `'#188038'`
  3. Anthropic Terracotta/Coral `'#C5221F'`
  4. DeepMind Amber `'#B06000'`
  5. Baseline / Reference dashed line `'#5F6368'` (`linestyle=':'` or `'--'`, `linewidth=1.1`).
- **Typography**: `font.family = 'sans-serif'`, axis labels `12pt` bold `'#121317'`, tick labels `10.5pt` `'#3C4043'`.
