"""Builds assets/stats.svg. Replace the sample values, set SAMPLE = False, rerun."""
from pathlib import Path

SAMPLE = True
PRIMARY, SECONDARY, ACCENT = "#00C2A8", "#3B8EEA", "#F0525A"  # teal, blue, red
MONTHS = ["Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

# (title, unit, color, monthly values, footnote)
PANELS = [
    ("Data analyzed", "GB", PRIMARY, [12, 18, 25, 31, 44, 52], "across pipelines and dashboards"),
    ("Token usage", "M tokens", SECONDARY, [1.2, 1.9, 2.4, 3.8, 4.1, 5.6], "LLM input and output"),
    ("Shipped on GitHub", "commits", ACCENT, [38, 52, 61, 47, 70, 84], "14 PRs merged · 3 releases"),
]

def text(x, y, s, size=13, fill="#8B949E", weight=400, anchor="start"):
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" '
            f'font-weight="{weight}" text-anchor="{anchor}">{s}</text>')

out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 300" width="900" height="300" '
       'font-family="Segoe UI, Helvetica, Arial, sans-serif" role="img" '
       f'aria-label="{"Sample data: " if SAMPLE else ""}data analyzed, token usage and GitHub shipping">',
       '<rect width="900" height="300" rx="12" fill="#0D1117"/>']
for i, (title, unit, color, vals, note) in enumerate(PANELS):
    x = 14 + i * 294
    total = round(sum(vals), 1)
    out.append(f'<rect x="{x}" y="14" width="284" height="246" rx="8" fill="#161B22" stroke="#30363D"/>')
    out.append(f'<rect x="{x+18}" y="30" width="28" height="4" rx="2" fill="{color}"/>')
    out.append(text(x+18, 56, title, 15, "#E6EDF3", 600))
    out.append(text(x+18, 94, f'<tspan font-size="32" font-weight="700" fill="{color}">{total:g}</tspan> {unit}'))
    for j, (m, v) in enumerate(zip(MONTHS, vals)):
        h = 90 * v / max(vals)
        bx = x + 20 + j * 42
        out.append(f'<rect x="{bx}" y="{205-h:.1f}" width="30" height="{h:.1f}" rx="3" fill="{color}"/>')
        out.append(text(bx+15, 222, m, 11, anchor="middle"))
    out.append(text(x+18, 246, note, 12))
caption = "SAMPLE DATA · placeholders until real metrics are connected" if SAMPLE else "Last 6 months"
out.append(text(450, 284, caption, 12, ACCENT if SAMPLE else "#8B949E", 600, "middle"))
out.append("</svg>")
Path("assets").mkdir(exist_ok=True)
Path("assets/stats.svg").write_text("\n".join(out), encoding="utf-8")
