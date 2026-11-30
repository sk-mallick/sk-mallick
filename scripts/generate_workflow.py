"""V3 Pastel-Accented Engineering Lifecycle SVG Generator.

Six individually pastel-accented stages:
  01 PLAN (pale blue) -> 02 DESIGN (lavender) -> 03 DEVELOP (soft amber) ->
  04 INTEGRATE (soft teal) -> 05 TEST (pale peach) -> 06 DEPLOY (mint)
"""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONFIG_DIR = ROOT / "config"
OUT_DIR = ROOT / "assets" / "generated"

STAGES = [
    ("01", "PLAN", "Scope &amp; specs", "blue", "M7 4h10M7 9h10M7 14h6"),
    ("02", "DESIGN", "UI &amp; schemas", "lavender", "M4 6h16v10H4zM9 6v10"),
    ("03", "DEVELOP", "Clean modules", "amber", "M8 7l-4 5 4 5M16 7l4 5-4 5M13 5l-2 14"),
    ("04", "INTEGRATE", "APIs &amp; auth", "teal", "M6 12h12M12 6v12M8 8l8 8"),
    ("05", "TEST", "Verify &amp; guard", "peach", "M5 12l4 4L19 6"),
    ("06", "DEPLOY", "CI/CD &amp; ship", "mint", "M12 4l6 8h-4v8h-4v-8H6z"),
]


def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def build_workflow_svg(theme: str, brand: dict) -> str:
    t = brand["tokens"][theme]
    p = t["pastels"]
    is_dark = theme == "dark"

    bg = t["bg"]
    card_bg = t["surface"]
    border = t["border"]
    ink = t["ink"]
    mut = t["mut"]

    card_w = 142
    card_h = 98
    gap = 20
    start_x = 24
    y_top = 42

    nodes_svg = []
    connectors_svg = []
    anim_rules = []

    for i, (num, title, sub, pastel_key, icon_path) in enumerate(STAGES):
        x = start_x + i * (card_w + gap)
        acc = p[pastel_key]
        ico_bg = acc if is_dark else t["pastelBg"][pastel_key]
        ico_op = "0.14" if is_dark else "1"
        delay = round(i * 1.3, 2)

        anim_rules.append(
            f"    .node-{i} .node-box {{ animation: lit-{i} 8.4s ease-in-out {delay}s infinite; }}"
            f"\n    @keyframes lit-{i} {{ 0%, 100% {{ stroke: {border}; }} 10%, 20% {{ stroke: {acc}; }} }}"
        )

        if i < len(STAGES) - 1:
            x1 = x + card_w
            x2 = x1 + gap
            ym = y_top + card_h / 2
            connectors_svg.append(
                f'    <line x1="{x1}" y1="{ym:.0f}" x2="{x2}" y2="{ym:.0f}" stroke="{border}" stroke-width="1.3" stroke-dasharray="3 3"/>'
            )
            connectors_svg.append(
                f'    <circle r="2.8" fill="{acc}">'
                f'<animateMotion dur="1.3s" begin="{delay}s" repeatCount="indefinite" path="M {x1} {ym:.0f} L {x2} {ym:.0f}"/>'
                f'</circle>'
            )

        nodes_svg.append(f'''    <g class="node-{i}">
      <rect x="{x}" y="{y_top}" width="{card_w}" height="{card_h}" rx="12" fill="{card_bg}" stroke="{border}" stroke-width="0.9" class="node-box"/>
      <rect x="{x + 12}" y="{y_top}" width="36" height="2" rx="1" fill="{acc}" fill-opacity="0.85"/>
      <rect x="{x + 12}" y="{y_top + 14}" width="28" height="28" rx="8" fill="{ico_bg}" fill-opacity="{ico_op}"/>
      <g transform="translate({x + 16}, {y_top + 18}) scale(0.82)" fill="none" stroke="{acc}" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">
        <path d="{icon_path}"/>
      </g>
      <text x="{x + 112}" y="{y_top + 31}" class="step-num" fill="{acc}">{num}</text>
      <text x="{x + 12}" y="{y_top + 64}" class="step-title">{title}</text>
      <text x="{x + 12}" y="{y_top + 82}" class="step-sub">{sub}</text>
    </g>''')

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 162" width="1000" height="162" role="img" aria-label="Engineering Lifecycle: Plan, Design, Develop, Integrate, Test, Deploy">
  <defs>
    <clipPath id="wfClip"><rect width="1000" height="162" rx="14"/></clipPath>
  </defs>
  <style>
    .hdr {{ font-family: 'JetBrains Mono', Consolas, monospace; font-size: 10.5px; font-weight: 600; fill: {mut}; letter-spacing: 1.3px; }}
    .step-num {{ font-family: 'JetBrains Mono', Consolas, monospace; font-size: 10px; font-weight: 700; }}
    .step-title {{ font-family: 'Poppins', 'Inter', 'Segoe UI', sans-serif; font-size: 13px; font-weight: 700; fill: {ink}; letter-spacing: 0.3px; }}
    .step-sub {{ font-family: 'Inter', 'Segoe UI', sans-serif; font-size: 10.5px; fill: {mut}; }}
{chr(10).join(anim_rules)}
    @media (prefers-reduced-motion: reduce) {{
      .node-box {{ animation: none !important; }}
    }}
  </style>

  <g clip-path="url(#wfClip)">
    <rect width="1000" height="162" fill="{bg}"/>
    <text x="24" y="25" class="hdr">ENGINEERING LIFECYCLE  ·  PLAN → DESIGN → DEVELOP → INTEGRATE → TEST → DEPLOY</text>
{chr(10).join(connectors_svg)}
{chr(10).join(nodes_svg)}
    <rect x="0.5" y="0.5" width="999" height="161" rx="13.5" fill="none" stroke="{border}" stroke-width="0.9"/>
  </g>
</svg>
'''


def main() -> None:
    brand = load_json(CONFIG_DIR / "brand.json")
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for theme in ("dark", "light"):
        svg = build_workflow_svg(theme, brand)
        out = OUT_DIR / f"workflow-{theme}.svg"
        out.write_text(svg, encoding="utf-8")
        print(f"Generated {out.relative_to(ROOT)} ({len(svg.encode('utf-8'))} bytes)")


if __name__ == "__main__":
    main()
