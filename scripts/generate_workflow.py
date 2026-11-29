"""Animated Engineering Workflow SVG Generator for CODE MASTER SK.

Renders: PLAN -> DESIGN -> DEVELOP -> INTEGRATE -> TEST -> DEPLOY
with warm orange/yellow active progression and smooth 8s ambient loop.
"""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONFIG_DIR = ROOT / "config"
OUT_DIR = ROOT / "assets" / "generated"

STAGES = [
    ("01", "PLAN", "Scope &amp; specs", "M7 4h10M7 9h10M7 14h6"),
    ("02", "DESIGN", "UI &amp; schemas", "M4 6h16v10H4zM9 6v10"),
    ("03", "DEVELOP", "Clean modules", "M8 7l-4 5 4 5M16 7l4 5-4 5M13 5l-2 14"),
    ("04", "INTEGRATE", "APIs &amp; auth", "M6 12h12M12 6v12M8 8l8 8"),
    ("05", "TEST", "Verify &amp; guard", "M5 12l4 4L19 6"),
    ("06", "DEPLOY", "CI/CD &amp; ship", "M12 4l6 8h-4v8h-4v-8H6z"),
]


def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def build_workflow_svg(theme: str, brand: dict) -> str:
    t = brand["tokens"][theme]
    is_dark = theme == "dark"

    bg = t["bg"]
    card_bg = t["surface"]
    border = t["border"] if is_dark else t["line"]
    accent_border = t["accentBorder"]
    ink = t["ink"]
    mut = t["mut"]
    orange = t["orange"]
    yellow = t["yellow"]
    accent_text = t["accentText"] if is_dark else t["dork"]

    card_w = 136
    card_h = 104
    gap = 24
    start_x = 32
    y_top = 54

    nodes_svg = []
    connectors_svg = []
    stage_styles = []

    for i, (num, title, sub, icon_path) in enumerate(STAGES):
        x = start_x + i * (card_w + gap)
        delay = round(i * 1.25, 2)
        stage_styles.append(
            f"    .node-{i} {{ animation: stageActive 8s ease-in-out {delay}s infinite; }}"
        )

        # Connector to next card
        if i < len(STAGES) - 1:
            x1 = x + card_w
            x2 = x1 + gap
            ym = y_top + card_h / 2
            connectors_svg.append(
                f'    <line x1="{x1}" y1="{ym:.0f}" x2="{x2}" y2="{ym:.0f}" stroke="{border}" stroke-width="1.6" stroke-dasharray="4 4"/>'
            )
            connectors_svg.append(
                f'    <circle r="3" fill="{orange}">'
                f'<animateMotion dur="1.25s" begin="{delay}s" repeatCount="indefinite" path="M {x1} {ym:.0f} L {x2} {ym:.0f}"/>'
                f'</circle>'
            )

        nodes_svg.append(f'''    <g class="node-{i}">
      <rect x="{x}" y="{y_top}" width="{card_w}" height="{card_h}" rx="12" fill="{card_bg}" stroke="{border}" stroke-width="1.4" class="node-box"/>
      <text x="{x + 14}" y="{y_top + 22}" class="step-num">{num}</text>
      <g transform="translate({x + 98}, {y_top + 10}) scale(0.85)" fill="none" stroke="{accent_text}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
        <path d="{icon_path}"/>
      </g>
      <text x="{x + 14}" y="{y_top + 60}" class="step-title">{title}</text>
      <text x="{x + 14}" y="{y_top + 80}" class="step-sub">{sub}</text>
    </g>''')

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 184" width="1000" height="184" role="img" aria-label="Engineering Lifecycle: Plan, Design, Develop, Integrate, Test, Deploy">
  <defs>
    <linearGradient id="wfGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{yellow}"/>
      <stop offset="100%" stop-color="{orange}"/>
    </linearGradient>
    <clipPath id="wfClip">
      <rect width="1000" height="184" rx="14"/>
    </clipPath>
  </defs>

  <style>
    .hdr {{ font-family: 'JetBrains Mono', Consolas, monospace; font-size: 11px; font-weight: 700; fill: {mut}; letter-spacing: 1.4px; }}
    .step-num {{ font-family: 'JetBrains Mono', Consolas, monospace; font-size: 10.5px; font-weight: 700; fill: {accent_text}; }}
    .step-title {{ font-family: 'Poppins', 'Inter', 'Segoe UI', sans-serif; font-size: 13.5px; font-weight: 700; fill: {ink}; letter-spacing: 0.4px; }}
    .step-sub {{ font-family: 'Inter', 'Segoe UI', sans-serif; font-size: 11px; fill: {mut}; }}
    @keyframes stageActive {{
      0%, 100% {{ opacity: 0.84; }}
      14%, 24% {{ opacity: 1; }}
    }}
    .node-box {{ transition: stroke 0.3s ease; }}
{chr(10).join(stage_styles)}
    .node-0 .node-box {{ animation: borderLit 8s ease-in-out 0.0s infinite; }}
    .node-1 .node-box {{ animation: borderLit 8s ease-in-out 1.25s infinite; }}
    .node-2 .node-box {{ animation: borderLit 8s ease-in-out 2.5s infinite; }}
    .node-3 .node-box {{ animation: borderLit 8s ease-in-out 3.75s infinite; }}
    .node-4 .node-box {{ animation: borderLit 8s ease-in-out 5.0s infinite; }}
    .node-5 .node-box {{ animation: borderLit 8s ease-in-out 6.25s infinite; }}
    @keyframes borderLit {{
      0%, 100% {{ stroke: {border}; }}
      12%, 22% {{ stroke: {orange}; }}
    }}
    @media (prefers-reduced-motion: reduce) {{
      .node-0, .node-1, .node-2, .node-3, .node-4, .node-5,
      .node-0 .node-box, .node-1 .node-box, .node-2 .node-box,
      .node-3 .node-box, .node-4 .node-box, .node-5 .node-box {{
        animation: none !important; opacity: 1 !important;
      }}
    }}
  </style>

  <g clip-path="url(#wfClip)">
    <rect width="1000" height="184" fill="{bg}"/>
    <text x="32" y="30" class="hdr">ENGINEERING LIFECYCLE  //  PLAN → DESIGN → DEVELOP → INTEGRATE → TEST → DEPLOY</text>
    <rect x="850" y="21" width="118" height="3" rx="1.5" fill="url(#wfGrad)"/>

{chr(10).join(connectors_svg)}
{chr(10).join(nodes_svg)}

    <rect x="1" y="1" width="998" height="182" rx="13" fill="none" stroke="{accent_border}" stroke-width="1.2"/>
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
