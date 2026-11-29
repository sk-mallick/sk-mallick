"""Animated SVG Card Generator for Projects & Developer Resources.

Generates individual, clickable, responsive, theme-aware animated SVG cards
with animated icons, SVG category tabs, and an animated 'Go ->' action badge
(replacing brittle HTML tables and plain text lists).
"""

from __future__ import annotations

import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONFIG_DIR = ROOT / "config"
OUT_DIR = ROOT / "assets" / "generated" / "cards"

# Clean vector icon paths (24x24 viewBox)
ICONS = {
    "android": "M7 10v7a2 2 0 0 0 2 2h6a2 2 0 0 0 2-2v-7M5 10h14M9 6l-1.5-2M15 6l1.5-2M9.5 13.5h.01M14.5 13.5h.01",
    "doc": "M6 3h8l4 4v14H6zM14 3v4h4M9 12h6M9 16h6",
    "graduation": "M2 10l10-5 10 5-10 5-10-5zM6 12v5c0 1.5 2.7 3 6 3s6-1.5 6-3v-5",
    "flame": "M12 3c2 3 5 5.5 5 10a5 5 0 1 1-10 0c0-2.5 1.3-4.6 3-6.2.4 1.6 1.5 2.4 2 2.4 0-2.5 0-4.2 0-6.2z",
    "building": "M4 21V7l8-4 8 4v14M9 10h2M13 10h2M9 14h2M13 14h2M10 21v-4h4v4",
    "layers": "M12 3l9 4.5-9 4.5-9-4.5L12 3zM3 12l9 4.5 9-4.5M3 16.5l9 4.5 9-4.5",
    "school": "M3 10l9-5 9 5M5 10v9h14v-9M10 19v-5h4v5",
    "code": "M8 7l-5 5 5 5M16 7l5 5-5 5M14 4l-4 16",
    "sparkle": "M12 3l2.2 6.8L21 12l-6.8 2.2L12 21l-2.2-6.8L3 12l6.8-2.2L12 3z",
    "globe": "M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18zM3 12h18M12 3a13 13 0 0 1 0 18M12 3a13 13 0 0 0 0 18",
}

CARDS = [
    # Developer Resources
    {
        "slug": "resource-dpdp",
        "title": "DPDP Act & Rules — Detailed Guide",
        "desc": "Structured PDF reference covering India's Digital Personal Data Protection Act & Rules.",
        "tabs": ["PDF GUIDE", "CODE MASTER SK"],
        "cta": "OPEN PDF",
        "icon": "doc",
        "accent": "indigo",
    },
    # Featured Live Projects
    {
        "slug": "project-englishjibi",
        "title": "EnglishJibi Student Portal",
        "desc": "Interactive learning, practice and student assessment platform.",
        "tabs": ["EDTECH", "FULL STACK"],
        "cta": "LIVE DEMO",
        "icon": "graduation",
        "accent": "sky",
    },
    {
        "slug": "project-sparkfitness",
        "title": "Spark Fitness",
        "desc": "Professional fitness and gym website built for real-world brand presence.",
        "tabs": ["FITNESS", "WEB APP"],
        "cta": "VISIT SITE",
        "icon": "flame",
        "accent": "emerald",
    },
    {
        "slug": "project-rnconstructions",
        "title": "RN Design & Construction",
        "desc": "Construction services and architectural project showcase.",
        "tabs": ["ARCHITECTURE", "BUSINESS"],
        "cta": "VISIT SITE",
        "icon": "building",
        "accent": "indigo",
    },
    {
        "slug": "project-codemaster-studio",
        "title": "Code Master SK Studio",
        "desc": "Official digital development studio and engineering showcase.",
        "tabs": ["STUDIO", "PORTFOLIO"],
        "cta": "EXPLORE",
        "icon": "layers",
        "accent": "sky",
    },
    # Additional Projects
    {
        "slug": "project-purvaansh",
        "title": "Purvaansh Preschool",
        "desc": "Educational website showcasing preschool programmes and admissions.",
        "tabs": ["EDUCATION", "WEB"],
        "cta": "VISIT SITE",
        "icon": "school",
        "accent": "emerald",
    },
    {
        "slug": "project-trident-acm",
        "title": "Trident ACM Student Chapter",
        "desc": "Student community, technical events and hackathons portal.",
        "tabs": ["COMMUNITY", "EVENTS"],
        "cta": "VISIT SITE",
        "icon": "code",
        "accent": "sky",
    },
    {
        "slug": "project-sunita-makeover",
        "title": "Sunita Makeover Academy",
        "desc": "Beauty academy and professional services website.",
        "tabs": ["SERVICES", "BRAND"],
        "cta": "VISIT SITE",
        "icon": "sparkle",
        "accent": "indigo",
    },
    {
        "slug": "project-dev-portfolio",
        "title": "Personal Developer Portfolio",
        "desc": "Technical skills, engineering work and live deployments.",
        "tabs": ["PORTFOLIO", "DEV.SK-MALLICK.SITE"],
        "cta": "LAUNCH",
        "icon": "globe",
        "accent": "emerald",
    },
]


def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def build_card_svg(card: dict, theme: str, brand: dict) -> str:
    t = brand["tokens"][theme]
    is_dark = theme == "dark"

    bg = t["surface"] if is_dark else t["surface"]
    icon_bg = t["surfaceElevated"] if is_dark else t["surfaceSoft"]
    border = t["border"] if is_dark else t["line"]
    ink = t["ink"]
    mut = t["mut"]

    accent_map = {
        "sky": t["yellow"],
        "indigo": t["orange"],
        "emerald": t["emerald"],
    }
    acc = accent_map.get(card["accent"], t["yellow"])
    icon_d = ICONS[card["icon"]]

    # Build SVG tabs
    tabs_svg = []
    tx = 104
    for tab in card["tabs"]:
        tw = max(72, len(tab) * 7.2 + 24)
        tabs_svg.append(
            f'    <rect x="{tx:.0f}" y="22" width="{tw:.0f}" height="22" rx="11" fill="{acc}" fill-opacity="{"0.16" if is_dark else "0.12"}" stroke="{acc}" stroke-opacity="0.45" stroke-width="1"/>'
            f'\n    <text x="{tx + tw / 2:.1f}" y="36.5" text-anchor="middle" class="tab-txt" fill="{acc}">{html.escape(tab)}</text>'
        )
        tx += tw + 10

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 116" width="1000" height="116" role="img" aria-label="{html.escape(card["title"])}">
  <defs>
    <linearGradient id="accentBar" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{acc}"/>
      <stop offset="100%" stop-color="{t["orange"]}"/>
    </linearGradient>
    <clipPath id="cClip"><rect width="1000" height="116" rx="14"/></clipPath>
  </defs>
  <style>
    .title {{ font-family: 'Poppins', 'Inter', 'Segoe UI', sans-serif; font-size: 20px; font-weight: 700; fill: {ink}; }}
    .desc {{ font-family: 'Inter', 'Segoe UI', sans-serif; font-size: 13.5px; fill: {mut}; }}
    .tab-txt {{ font-family: 'JetBrains Mono', Consolas, monospace; font-size: 10px; font-weight: 700; letter-spacing: 0.8px; }}
    .cta-txt {{ font-family: 'JetBrains Mono', Consolas, monospace; font-size: 11px; font-weight: 700; fill: {ink}; letter-spacing: 0.8px; }}
    .icon-pulse {{ transform-origin: 54px 58px; animation: icoBob 3.6s ease-in-out infinite; }}
    @keyframes icoBob {{
      0%, 100% {{ transform: translateY(0px) scale(1); }}
      50%      {{ transform: translateY(-2.5px) scale(1.05); }}
    }}
    .ring-glow {{ animation: rGlow 3.6s ease-in-out infinite; }}
    @keyframes rGlow {{
      0%, 100% {{ stroke-opacity: 0.4; }}
      50%      {{ stroke-opacity: 1; }}
    }}
    .go-arrow {{ animation: arrowSlide 1.8s ease-in-out infinite; }}
    @keyframes arrowSlide {{
      0%, 100% {{ transform: translateX(0px); }}
      50%      {{ transform: translateX(4px); }}
    }}
    @media (prefers-reduced-motion: reduce) {{
      .icon-pulse, .ring-glow, .go-arrow {{ animation: none !important; }}
    }}
  </style>

  <g clip-path="url(#cClip)">
    <rect width="1000" height="116" fill="{bg}"/>
    <rect x="0" y="0" width="4.5" height="116" fill="url(#accentBar)"/>

    <!-- Animated Icon Container -->
    <rect x="24" y="28" width="60" height="60" rx="14" fill="{icon_bg}" stroke="{acc}" stroke-width="1.4" class="ring-glow"/>
    <g class="icon-pulse">
      <g transform="translate(38, 42) scale(1.33)" fill="none" stroke="{acc}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">
        <path d="{icon_d}"/>
      </g>
    </g>

    <!-- SVG Category Tabs -->
{chr(10).join(tabs_svg)}

    <!-- Title & Description -->
    <text x="104" y="72" class="title">{html.escape(card["title"])}</text>
    <text x="104" y="96" class="desc">{html.escape(card["desc"])}</text>

    <!-- Animated Go / Launch Pill -->
    <rect x="832" y="39" width="142" height="38" rx="19" fill="{icon_bg}" stroke="{acc}" stroke-width="1.3" class="ring-glow"/>
    <text x="892" y="62" text-anchor="middle" class="cta-txt">{html.escape(card["cta"])}</text>
    <g class="go-arrow">
      <path d="M 946 53 L 954 58 L 946 63" fill="none" stroke="{acc}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
    </g>

    <rect x="1" y="1" width="998" height="114" rx="13" fill="none" stroke="{border}" stroke-width="1.3"/>
  </g>
</svg>
'''


def main() -> None:
    brand = load_json(CONFIG_DIR / "brand.json")
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for card in CARDS:
        for theme in ("dark", "light"):
            svg = build_card_svg(card, theme, brand)
            out = OUT_DIR / f"{card['slug']}-{theme}.svg"
            out.write_text(svg, encoding="utf-8")
    print(f"Generated {len(CARDS) * 2} animated SVG cards in {OUT_DIR.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
