"""V3 Compact Graphite-Glass Developer Console SVG Generator.

Generates:
  - assets/generated/terminal-dark.svg
  - assets/generated/terminal-light.svg
"""

from __future__ import annotations

import datetime
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONFIG_DIR = ROOT / "config"
OUT_DIR = ROOT / "assets" / "generated"


def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def build_terminal_svg(theme: str, brand: dict, profile: dict, synced: str) -> str:
    t = brand["tokens"][theme]
    p = t["pastels"]
    is_dark = theme == "dark"

    bg = t["surface"]
    bar_bg = t["surfaceElevated"] if is_dark else t["surfaceSoft"]
    border = t["border"]
    ink = t["ink"]
    mut = t["mut"]
    key_col = p["blue"]
    prompt_col = p["amber"]
    ok_col = p["mint"]

    rows = [
        ("Environment", "Windows 11 &amp; Linux  ·  VS Code · Cursor · Figma"),
        ("Education", html.escape(profile["education"])),
        ("Core Stack", "JavaScript · Python · C++ · Kotlin · React · Next.js · Node.js · Express"),
        ("Focus Areas", "Backend Architecture · AI &amp; Automation · Open-Source Tooling"),
        ("Spoken", " · ".join(profile["languagesSpoken"])),
    ]

    row_svg = []
    y = 96
    for label, val in rows:
        row_svg.append(
            f'    <text x="28" y="{y}" class="k">{label}</text>'
            f'<text x="164" y="{y}" class="v">{val}</text>'
        )
        y += 23

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 248" width="1000" height="248" role="img" aria-label="Developer Console — Environment and Engineering Focus">
  <defs>
    <linearGradient id="tGlass" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="{"0.04" if is_dark else "0.5"}"/>
      <stop offset="40%" stop-color="#FFFFFF" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="termClip"><rect width="1000" height="248" rx="14"/></clipPath>
  </defs>
  <style>
    .hdr {{ font-family: 'JetBrains Mono', Consolas, monospace; font-size: 11px; fill: {mut}; }}
    .cmd {{ font-family: 'JetBrains Mono', Consolas, monospace; font-size: 12.5px; font-weight: 600; fill: {ink}; }}
    .prompt {{ font-family: 'JetBrains Mono', Consolas, monospace; font-size: 12.5px; font-weight: 700; fill: {prompt_col}; }}
    .k {{ font-family: 'JetBrains Mono', Consolas, monospace; font-size: 12px; font-weight: 600; fill: {key_col}; }}
    .v {{ font-family: 'Inter', 'Segoe UI', -apple-system, sans-serif; font-size: 13px; font-weight: 500; fill: {ink}; }}
    .ok {{ font-family: 'JetBrains Mono', Consolas, monospace; font-size: 11.5px; fill: {ok_col}; }}
    .cursor {{ animation: blink 1.1s step-end infinite; }}
    @keyframes blink {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0; }} }}
    @media (prefers-reduced-motion: reduce) {{ .cursor {{ animation: none; opacity: 1; }} }}
  </style>

  <g clip-path="url(#termClip)">
    <rect width="1000" height="248" fill="{bg}"/>
    <rect width="1000" height="248" fill="url(#tGlass)"/>

    <!-- Minimal Terminal Header -->
    <rect width="1000" height="34" fill="{bar_bg}"/>
    <line x1="0" y1="34" x2="1000" y2="34" stroke="{border}" stroke-width="0.8"/>
    <circle cx="22" cy="17" r="4.2" fill="#F87171" fill-opacity="0.8"/>
    <circle cx="38" cy="17" r="4.2" fill="#FBBF24" fill-opacity="0.8"/>
    <circle cx="54" cy="17" r="4.2" fill="#34D399" fill-opacity="0.8"/>
    <text x="500" y="21" text-anchor="middle" class="hdr">sk-mallick@workspace — env</text>

    <text x="28" y="66" class="prompt">❯</text>
    <text x="46" y="66" class="cmd">cat workspace.profile</text>

{chr(10).join(row_svg)}

    <line x1="28" y1="204" x2="972" y2="204" stroke="{border}" stroke-width="0.8"/>
    <text x="28" y="229" class="prompt">❯</text>
    <text x="46" y="229" class="ok">Last synchronized: {html.escape(synced)}</text>
    <rect x="964" y="217" width="7" height="14" rx="1.5" fill="{prompt_col}" class="cursor"/>

    <rect x="0.5" y="0.5" width="999" height="247" rx="13.5" fill="none" stroke="{border}" stroke-width="0.9"/>
  </g>
</svg>
'''


def main() -> None:
    brand = load_json(CONFIG_DIR / "brand.json")
    profile = load_json(CONFIG_DIR / "profile.json")
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    synced = datetime.datetime.now(datetime.timezone.utc).strftime("%d %b %Y · %H:%M UTC")

    for theme in ("dark", "light"):
        svg = build_terminal_svg(theme, brand, profile, synced)
        out = OUT_DIR / f"terminal-{theme}.svg"
        out.write_text(svg, encoding="utf-8")
        print(f"Generated {out.relative_to(ROOT)} ({len(svg.encode('utf-8'))} bytes)")


if __name__ == "__main__":
    main()
