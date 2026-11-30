"""V3 Brand UI Assets Generator — Engineering Toolkit & Restored Animated Wave Footer.

Generates:
  - assets/generated/stack-{dark,light}.svg  (subtle glass category groups, official brand colors, no cluttered borders)
  - assets/generated/footer-{dark,light}.svg (compact closing signature + 3 layered slow ambient pastel waves + sync timestamp)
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


def build_tech_stack(theme: str, brand: dict) -> str:
    """Refined Engineering Toolkit with official brand colors and subtle glass category panels."""
    t = brand["tokens"][theme]
    p = t["pastels"]
    is_dark = theme == "dark"

    bg = t["bg"]
    card = t["surface"]
    border = t["border"]
    ink = t["ink"]
    mut = t["mut"]

    # Verified technologies with official brand colors
    categories = [
        (
            "PROGRAMMING LANGUAGES",
            p["blue"],
            [
                ("JavaScript", "#F7DF1E", None),
                ("Python", "#3776AB", "#FFD343"),
                ("C++", "#00599C", None),
                ("Kotlin", "#7F52FF", None),
                ("TypeScript", "#3178C6", None),
                ("PHP", "#777BB4", None),
                ("HTML5", "#E34F26", None),
                ("CSS3", "#1572B6", None),
            ],
        ),
        (
            "FRONTEND & BACKEND ENGINEERING",
            p["lavender"],
            [
                ("React", "#61DAFB", None),
                ("Next.js", "#F3F4F6" if is_dark else "#111111", None),
                ("Node.js", "#5FA04E", None),
                ("Express", "#A5ABB5" if is_dark else "#333333", None),
                ("MySQL", "#4479A1", None),
                ("REST & GraphQL", "#E10098", None),
            ],
        ),
        (
            "TOOLS, DESIGN & AUTOMATION",
            p["mint"],
            [
                ("Git", "#F05032", None),
                ("GitHub Actions", "#2088FF", None),
                ("VS Code", "#007ACC", None),
                ("Cursor", "#F9D78C" if is_dark else "#191919", None),
                ("Figma", "#F24E1E", "#A259FF"),
                ("Linux", "#FCC624", None),
            ],
        ),
    ]

    sec_svg = []
    y = 42
    for cat_title, cat_acc, items in categories:
        sec_svg.append(
            f'    <rect x="24" y="{y}" width="952" height="68" rx="12" fill="{card}" stroke="{border}" stroke-width="0.9"/>'
            f'\n    <rect x="38" y="{y}" width="44" height="2" rx="1" fill="{cat_acc}" fill-opacity="0.85"/>'
            f'\n    <text x="40" y="{y + 22}" class="cat" fill="{cat_acc}">{html.escape(cat_title)}</text>'
        )
        px = 40
        py = y + 48
        for name, c1, c2 in items:
            # Clean dot / dual-tone official brand mark without cluttering pill outlines
            if c2:
                sec_svg.append(
                    f'    <circle cx="{px + 5}" cy="{py - 4}" r="4.5" fill="{c1}"/>'
                    f'\n    <circle cx="{px + 10}" cy="{py - 4}" r="3.2" fill="{c2}"/>'
                )
                tx = px + 20
            else:
                sec_svg.append(f'    <circle cx="{px + 5}" cy="{py - 4}" r="4.5" fill="{c1}"/>')
                tx = px + 16
            sec_svg.append(f'    <text x="{tx}" y="{py}" class="item">{html.escape(name)}</text>')
            px += max(106, len(name) * 8.2 + 34)
        y += 80

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 294" width="1000" height="294" role="img" aria-label="Engineering Toolkit — Verified Technologies with Official Brand Colors">
  <defs>
    <clipPath id="stClip"><rect width="1000" height="294" rx="14"/></clipPath>
  </defs>
  <style>
    .hdr {{ font-family: 'JetBrains Mono', Consolas, monospace; font-size: 10.5px; font-weight: 600; fill: {mut}; letter-spacing: 1.3px; }}
    .cat {{ font-family: 'JetBrains Mono', Consolas, monospace; font-size: 9.5px; font-weight: 700; letter-spacing: 1px; }}
    .item {{ font-family: 'Inter', 'Segoe UI', -apple-system, sans-serif; font-size: 13px; font-weight: 600; fill: {ink}; }}
  </style>
  <g clip-path="url(#stClip)">
    <rect width="1000" height="294" fill="{bg}"/>
    <text x="24" y="25" class="hdr">ENGINEERING TOOLKIT  ·  OFFICIAL TECHNOLOGY STACK</text>
{chr(10).join(sec_svg)}
    <rect x="0.5" y="0.5" width="999" height="293" rx="13.5" fill="none" stroke="{border}" stroke-width="0.9"/>
  </g>
</svg>
'''


def build_wave_footer(theme: str, brand: dict, synced: str) -> str:
    """Restored compact animated wave footer (3 layered 14s-18s pastel waves)."""
    t = brand["tokens"][theme]
    p = t["pastels"]
    is_dark = theme == "dark"

    bg = t["surface"]
    border = t["border"]
    ink = t["ink"]
    mut = t["mut"]
    amber = p["amber"]

    if is_dark:
        w1, w2, w3 = p["blue"], p["lavender"], p["teal"]
        o1, o2, o3 = "0.14", "0.12", "0.16"
    else:
        w1, w2, w3 = "#FFF1B8", "#E9DDFC", "#FDE0CC"
        o1, o2, o3 = "0.65", "0.45", "0.50"

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 112" width="1000" height="112" role="img" aria-label="Designed and Engineered by Subham Kumar Mallick — CODE MASTER SK">
  <defs>
    <linearGradient id="fSkBg" x1="12" y1="8" x2="88" y2="92" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#272420"/>
      <stop offset="100%" stop-color="#141311"/>
    </linearGradient>
    <linearGradient id="fSkAcc" x1="56" y1="26" x2="82" y2="74" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#FFE36A"/>
      <stop offset="100%" stop-color="#FF922E"/>
    </linearGradient>
    <clipPath id="fClip"><rect width="1000" height="112" rx="14"/></clipPath>
  </defs>
  <style>
    .f-main {{ font-family: 'Inter', 'Segoe UI', sans-serif; font-size: 13.5px; font-weight: 600; fill: {ink}; }}
    .f-brand {{ font-family: 'Poppins', 'Inter', 'Segoe UI', sans-serif; font-size: 11px; font-weight: 700; fill: {amber}; letter-spacing: 2px; }}
    .f-ts {{ font-family: 'JetBrains Mono', Consolas, monospace; font-size: 10.5px; fill: {mut}; }}
  </style>
  <g clip-path="url(#fClip)">
    <rect width="1000" height="112" fill="{bg}"/>

    <!-- 3 Subtle Layered Slow Ambient Waves (Below Typography) -->
    <path fill="{w1}" fill-opacity="{o1}">
      <animate attributeName="d" dur="18s" repeatCount="indefinite"
        values="M0,84 C240,68 480,102 740,80 C870,70 940,86 1000,82 L1000,112 L0,112 Z;
                M0,80 C260,98 500,70 760,88 C890,96 950,76 1000,84 L1000,112 L0,112 Z;
                M0,84 C240,68 480,102 740,80 C870,70 940,86 1000,82 L1000,112 L0,112 Z"/>
    </path>
    <path fill="{w2}" fill-opacity="{o2}">
      <animate attributeName="d" dur="15s" repeatCount="indefinite"
        values="M0,90 C220,104 460,76 700,92 C840,100 930,84 1000,89 L1000,112 L0,112 Z;
                M0,86 C230,74 470,102 720,84 C860,76 940,94 1000,87 L1000,112 L0,112 Z;
                M0,90 C220,104 460,76 700,92 C840,100 930,84 1000,89 L1000,112 L0,112 Z"/>
    </path>
    <path fill="{w3}" fill-opacity="{o3}">
      <animate attributeName="d" dur="12.5s" repeatCount="indefinite"
        values="M0,96 C260,86 520,106 780,94 C900,88 955,98 1000,95 L1000,112 L0,112 Z;
                M0,93 C250,104 510,86 760,98 C890,104 950,92 1000,96 L1000,112 L0,112 Z;
                M0,96 C260,86 520,106 780,94 C900,88 955,98 1000,95 L1000,112 L0,112 Z"/>
    </path>

    <!-- Original Small SK Logo -->
    <g transform="translate(26, 18) scale(0.42)">
      <rect x="3" y="3" width="94" height="94" rx="24" fill="url(#fSkBg)"/>
      <rect x="3.75" y="3.75" width="92.5" height="92.5" rx="23.25" fill="none" stroke="url(#fSkAcc)" stroke-opacity="0.55" stroke-width="1.8"/>
      <path d="M44 35.5C44 31 39.5 28 33 28C26 28 21.5 31.5 21.5 37C21.5 43 26.5 45.5 33.5 47.5C40.5 49.5 45 52.5 45 59C45 66 39.5 70 32 70C25.5 70 21 66.8 20.5 62" fill="none" stroke="#FFF1B8" stroke-width="8.5" stroke-linecap="round" stroke-linejoin="round"/>
      <path d="M57 28V70" fill="none" stroke="#FFF1B8" stroke-width="8.5" stroke-linecap="round"/>
      <path d="M78.5 29.5L59.5 49L79 70" fill="none" stroke="url(#fSkAcc)" stroke-width="8.5" stroke-linecap="round" stroke-linejoin="round"/>
    </g>

    <text x="82" y="37" class="f-main">Designed &amp; Engineered by Subham Kumar Mallick</text>
    <text x="82" y="56" class="f-brand">CODE MASTER SK</text>

    <text x="974" y="45" text-anchor="end" class="f-ts">Last synchronized: {html.escape(synced)}</text>

    <rect x="0.5" y="0.5" width="999" height="111" rx="13.5" fill="none" stroke="{border}" stroke-width="0.9"/>
  </g>
</svg>
'''


def main() -> None:
    brand = load_json(CONFIG_DIR / "brand.json")
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    synced = datetime.datetime.now(datetime.timezone.utc).strftime("%d %b %Y · %H:%M UTC")

    for theme in ("dark", "light"):
        (OUT_DIR / f"stack-{theme}.svg").write_text(build_tech_stack(theme, brand), encoding="utf-8")
        (OUT_DIR / f"footer-{theme}.svg").write_text(build_wave_footer(theme, brand, synced), encoding="utf-8")
    print("Generated V3 Engineering Toolkit and Animated Wave Footer SVGs.")


if __name__ == "__main__":
    main()
