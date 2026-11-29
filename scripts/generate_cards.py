"""V3 Pastel-Glass Card Generator for Developer Resources & Compact Projects.

Generates:
  - assets/generated/resource-otp-{dark,light}.svg  (detailed Laptop -> API -> Android Phone -> SMS diagram)
  - assets/generated/cards/resource-dpdp-{dark,light}.svg (layered paper + folded corner PDF card)
  - assets/generated/cards/project-*-{dark,light}.svg (compact 486x112 pastel-glass cards, 2-per-row desktop)
"""

from __future__ import annotations

import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONFIG_DIR = ROOT / "config"
GEN_DIR = ROOT / "assets" / "generated"
CARDS_DIR = GEN_DIR / "cards"

# Clean vector icons (24x24 viewBox)
ICONS = {
    "education": "M4 19.5A2.5 2.5 0 0 1 6.5 17H20M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2zM9 7h7M9 11h5",
    "dumbbell": "M6.5 6.5v11M17.5 6.5v11M3.5 9v6M20.5 9v6M6.5 12h11",
    "blueprint": "M3 21h18M5 21V7l7-4 7 4v14M9 10h2M13 10h2M9 14h2M13 14h2M10 21v-4h4v4",
    "studio": "M12 3l9 4.5-9 4.5-9-4.5L12 3zM3 12l9 4.5 9-4.5M3 16.5l9 4.5 9-4.5",
    "school": "M3 10l9-5 9 5M5 10v9h14v-9M10 19v-5h4v5",
    "code": "M8 7l-5 5 5 5M16 7l5 5-5 5M14 4l-4 16",
    "sparkle": "M12 3l2.2 6.8L21 12l-6.8 2.2L12 21l-2.2-6.8L3 12l6.8-2.2L12 3z",
    "globe": "M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18zM3 12h18M12 3a13 13 0 0 1 0 18M12 3a13 13 0 0 0 0 18",
}

PROJECTS = [
    {
        "slug": "project-englishjibi",
        "title": "EnglishJibi Student Portal",
        "desc": "Interactive learning, practice &amp; student assessment.",
        "tag": "EDTECH · FULL STACK",
        "icon": "education",
        "pastel": "lavender",
    },
    {
        "slug": "project-sparkfitness",
        "title": "Spark Fitness",
        "desc": "Modern fitness brand &amp; gym web experience.",
        "tag": "FITNESS · BUSINESS",
        "icon": "dumbbell",
        "pastel": "mint",
    },
    {
        "slug": "project-rnconstructions",
        "title": "RN Design &amp; Construction",
        "desc": "Architectural services &amp; project showcase.",
        "tag": "ARCHITECTURE",
        "icon": "blueprint",
        "pastel": "peach",
    },
    {
        "slug": "project-codemaster-studio",
        "title": "Code Master SK Studio",
        "desc": "Official digital development studio &amp; portfolio.",
        "tag": "STUDIO · BRAND",
        "icon": "studio",
        "pastel": "amber",
    },
    {
        "slug": "project-purvaansh",
        "title": "Purvaansh Preschool",
        "desc": "Preschool programmes, campus &amp; admissions.",
        "tag": "EDUCATION",
        "icon": "school",
        "pastel": "lavender",
    },
    {
        "slug": "project-trident-acm",
        "title": "Trident ACM Chapter",
        "desc": "Student tech community, events &amp; hackathons.",
        "tag": "COMMUNITY",
        "icon": "code",
        "pastel": "blue",
    },
    {
        "slug": "project-sunita-makeover",
        "title": "Sunita Makeover Academy",
        "desc": "Beauty academy &amp; professional services site.",
        "tag": "SERVICES",
        "icon": "sparkle",
        "pastel": "pink",
    },
    {
        "slug": "project-dev-portfolio",
        "title": "Developer Portfolio",
        "desc": "Engineering skills, work &amp; live deployments.",
        "tag": "DEV.SK-MALLICK.SITE",
        "icon": "globe",
        "pastel": "teal",
    },
]


def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def build_otp_gateway_card(theme: str, brand: dict) -> str:
    t = brand["tokens"][theme]
    p = t["pastels"]
    is_dark = theme == "dark"

    bg = t["surface"]
    elev = t["surfaceElevated"]
    border = t["border"]
    border_hi = t["borderHighlight"]
    ink = t["ink"]
    mut = t["mut"]
    blue = p["blue"]
    teal = p["teal"]
    mint = p["mint"]
    screen_bg = "#0C0E12" if is_dark else "#161922"
    chassis = "#262A33" if is_dark else "#363B47"

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 198" width="1000" height="198" role="img" aria-label="Free OTP Gateway — Developer Laptop to API to Android Gateway to SMS">
  <defs>
    <linearGradient id="otpGlass" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="{"0.045" if is_dark else "0.6"}"/>
      <stop offset="40%" stop-color="#FFFFFF" stop-opacity="0"/>
    </linearGradient>
    <radialGradient id="otpGlow" cx="14%" cy="20%" r="48%">
      <stop offset="0%" stop-color="{blue}" stop-opacity="{"0.10" if is_dark else "0.14"}"/>
      <stop offset="100%" stop-color="{blue}" stop-opacity="0"/>
    </radialGradient>
    <clipPath id="otpClip"><rect width="1000" height="198" rx="14"/></clipPath>
  </defs>
  <style>
    .tag {{ font-family: 'JetBrains Mono', Consolas, monospace; font-size: 10px; font-weight: 700; fill: {blue}; letter-spacing: 1px; }}
    .title {{ font-family: 'Poppins', 'Inter', 'Segoe UI', sans-serif; font-size: 19px; font-weight: 700; fill: {ink}; }}
    .desc {{ font-family: 'Inter', 'Segoe UI', sans-serif; font-size: 12.5px; fill: {mut}; }}
    .lbl {{ font-family: 'JetBrains Mono', Consolas, monospace; font-size: 9.5px; font-weight: 600; fill: {mut}; }}
    .api-pulse {{ transform-origin: 486px 122px; animation: apiBeat 3.6s ease-in-out infinite; }}
    @keyframes apiBeat {{
      0%, 100% {{ stroke-opacity: 0.4; }}
      45%, 55% {{ stroke-opacity: 1; }}
    }}
    .go-arr {{ animation: arrMove 2s ease-in-out infinite; }}
    @keyframes arrMove {{ 0%, 100% {{ transform: translateX(0px); }} 50% {{ transform: translateX(3.5px); }} }}
    @media (prefers-reduced-motion: reduce) {{ .api-pulse, .go-arr {{ animation: none !important; }} }}
  </style>

  <g clip-path="url(#otpClip)">
    <rect width="1000" height="198" fill="{bg}"/>
    <rect width="1000" height="198" fill="url(#otpGlow)"/>
    <rect width="1000" height="198" fill="url(#otpGlass)"/>

    <!-- Header Row -->
    <text x="28" y="28" class="tag">OPEN-SOURCE RESOURCE  ·  KOTLIN  ·  DEV &amp; TESTING (CARRIER LIMITS APPLY)</text>
    <text x="28" y="52" class="title">Free OTP Gateway</text>
    <text x="218" y="52" class="desc">Self-hosted Android SMS &amp; OTP API gateway</text>

    <!-- Open Repo Pill -->
    <rect x="854" y="24" width="118" height="30" rx="15" fill="{elev}" stroke="{border_hi}" stroke-width="0.9"/>
    <text x="904" y="43" text-anchor="middle" font-family="Consolas, monospace" font-size="10.5" font-weight="700" fill="{ink}">REPO</text>
    <g class="go-arr">
      <path d="M 942 35 L 949 39 L 942 43" fill="none" stroke="{blue}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
    </g>

    <!-- 1. Detailed Mini Laptop (Left) -->
    <rect x="34" y="74" width="214" height="96" rx="8" fill="{chassis}" stroke="{border_hi}" stroke-width="0.9"/>
    <circle cx="141" cy="79" r="1.6" fill="#6B7280"/>
    <rect x="40" y="83" width="202" height="81" rx="4" fill="{screen_bg}"/>
    <rect x="40" y="83" width="202" height="14" rx="4" fill="#181C24"/>
    <circle cx="49" cy="90" r="2.2" fill="#F87171"/>
    <circle cx="57" cy="90" r="2.2" fill="#FBBF24"/>
    <circle cx="65" cy="90" r="2.2" fill="#34D399"/>
    <text x="141" y="92.5" text-anchor="middle" font-family="Consolas, monospace" font-size="7.5" fill="#9CA3AF">dev-app — request</text>
    <text x="48" y="112" font-family="Consolas, monospace" font-size="8.5" fill="#A9C9FF">POST /api/send</text>
    <text x="48" y="126" font-family="Consolas, monospace" font-size="8" fill="#D1D5DB">Content-Type: json</text>
    <text x="48" y="142" font-family="Consolas, monospace" font-size="8.5" fill="#A7DFC2">Response: 200 OK</text>
    <path d="M 24 171 L 258 171 L 264 179 L 18 179 Z" fill="{chassis}" stroke="{border_hi}" stroke-width="0.8"/>
    <rect x="122" y="173" width="38" height="2.5" rx="1.25" fill="#4B5563"/>

    <!-- Connector 1: Laptop -> API -->
    <line x1="254" y1="122" x2="410" y2="122" stroke="{blue}" stroke-opacity="0.45" stroke-width="1.5" stroke-dasharray="4 4"/>
    <circle r="3.2" fill="{blue}">
      <animateMotion dur="3.6s" repeatCount="indefinite" path="M 254 122 L 410 122"/>
    </circle>

    <!-- 2. API Gateway Node (Center) -->
    <rect x="410" y="92" width="152" height="60" rx="12" fill="{elev}" stroke="{teal}" stroke-width="1.2" class="api-pulse"/>
    <text x="486" y="116" text-anchor="middle" font-family="Inter, sans-serif" font-size="12.5" font-weight="700" fill="{ink}">Local HTTP API</text>
    <text x="486" y="135" text-anchor="middle" class="lbl">JSON · Token Auth</text>

    <!-- Connector 2: API -> Android Phone -->
    <line x1="562" y1="122" x2="664" y2="122" stroke="{teal}" stroke-opacity="0.5" stroke-width="1.5" stroke-dasharray="4 4"/>
    <circle r="3.2" fill="{teal}">
      <animateMotion dur="3.6s" begin="1.1s" repeatCount="indefinite" path="M 562 122 L 664 122"/>
    </circle>

    <!-- 3. Detailed Android Phone -->
    <rect x="748" y="92" width="2" height="14" rx="1" fill="#6B7280"/>
    <rect x="748" y="110" width="2" height="20" rx="1" fill="#6B7280"/>
    <rect x="664" y="68" width="84" height="114" rx="14" fill="{chassis}" stroke="{mint}" stroke-opacity="0.6" stroke-width="1.1"/>
    <rect x="669" y="74" width="74" height="102" rx="10" fill="{screen_bg}"/>
    <circle cx="706" cy="79" r="2" fill="#232834"/>
    <text x="706" y="96" text-anchor="middle" font-family="Inter, sans-serif" font-size="8" font-weight="700" fill="#F3F4F6">Android</text>
    <text x="706" y="107" text-anchor="middle" font-family="Consolas, monospace" font-size="7" fill="#A9C9FF">Gateway</text>
    <rect x="676" y="116" width="60" height="22" rx="5" fill="#15221D" stroke="#A7DFC2" stroke-opacity="0.4" stroke-width="0.8"/>
    <text x="706" y="130" text-anchor="middle" font-family="Consolas, monospace" font-size="7.5" fill="#A7DFC2">✓ Sent</text>
    <rect x="692" y="168" width="28" height="2.5" rx="1.25" fill="#4B5563"/>

    <!-- Connector 3: Android -> SMS Delivery -->
    <line x1="752" y1="122" x2="824" y2="122" stroke="{mint}" stroke-opacity="0.55" stroke-width="1.5" stroke-dasharray="4 4"/>
    <circle r="3.2" fill="{mint}">
      <animateMotion dur="3.6s" begin="2.2s" repeatCount="indefinite" path="M 752 122 L 824 122"/>
    </circle>

    <!-- 4. SMS Delivery Node -->
    <rect x="824" y="92" width="146" height="60" rx="12" fill="{elev}" stroke="{border_hi}" stroke-width="1"/>
    <text x="897" y="116" text-anchor="middle" font-family="Inter, sans-serif" font-size="12.5" font-weight="700" fill="{ink}">SMS Delivery</text>
    <text x="897" y="135" text-anchor="middle" font-family="Consolas, monospace" font-size="9.5" fill="{mint}">Dev &amp; Test Ready</text>

    <rect x="0.5" y="0.5" width="999" height="197" rx="13.5" fill="none" stroke="{border_hi}" stroke-width="0.9"/>
  </g>
</svg>
'''


def build_dpdp_card(theme: str, brand: dict) -> str:
    t = brand["tokens"][theme]
    p = t["pastels"]
    is_dark = theme == "dark"

    bg = t["surface"]
    elev = t["surfaceElevated"]
    border = t["border"]
    ink = t["ink"]
    mut = t["mut"]
    pink = p["pink"]
    ico_bg = "#261E25" if is_dark else t["pastelBg"]["pink"]

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 94" width="1000" height="94" role="img" aria-label="DPDP Act and Rules Detailed Guide PDF">
  <defs>
    <linearGradient id="dpGlass" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="{"0.04" if is_dark else "0.5"}"/>
      <stop offset="50%" stop-color="#FFFFFF" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="dpClip"><rect width="1000" height="94" rx="14"/></clipPath>
  </defs>
  <style>
    .title {{ font-family: 'Poppins', 'Inter', 'Segoe UI', sans-serif; font-size: 17.5px; font-weight: 700; fill: {ink}; }}
    .desc {{ font-family: 'Inter', 'Segoe UI', sans-serif; font-size: 12.5px; fill: {mut}; }}
    .tag {{ font-family: 'JetBrains Mono', Consolas, monospace; font-size: 9.5px; font-weight: 700; fill: {pink}; letter-spacing: 0.9px; }}
    .arr {{ animation: aSlide 2.2s ease-in-out infinite; }}
    @keyframes aSlide {{ 0%, 100% {{ transform: translateX(0px); }} 50% {{ transform: translateX(3.5px); }} }}
    @media (prefers-reduced-motion: reduce) {{ .arr {{ animation: none !important; }} }}
  </style>
  <g clip-path="url(#dpClip)">
    <rect width="1000" height="94" fill="{bg}"/>
    <rect width="1000" height="94" fill="url(#dpGlass)"/>

    <!-- Layered Document Icon with Folded Corner -->
    <rect x="22" y="19" width="56" height="56" rx="13" fill="{ico_bg}"/>
    <g transform="translate(36, 29)">
      <!-- Back paper layer -->
      <rect x="4" y="2" width="22" height="28" rx="3" fill="{pink}" fill-opacity="0.22"/>
      <!-- Front paper with folded corner -->
      <path d="M2 6 C2 4.3 3.3 3 5 3 L17 3 L24 10 L24 31 C24 32.7 22.7 34 21 34 L5 34 C3.3 34 2 32.7 2 31 Z" fill="{elev}" stroke="{pink}" stroke-width="1.3"/>
      <path d="M17 3 L17 10 L24 10" fill="none" stroke="{pink}" stroke-width="1.2" stroke-linejoin="round"/>
      <line x1="6.5" y1="16" x2="19.5" y2="16" stroke="{pink}" stroke-width="1.3" stroke-linecap="round"/>
      <line x1="6.5" y1="21" x2="17" y2="21" stroke="{pink}" stroke-opacity="0.7" stroke-width="1.3" stroke-linecap="round"/>
      <line x1="6.5" y1="26" x2="14" y2="26" stroke="{pink}" stroke-opacity="0.5" stroke-width="1.3" stroke-linecap="round"/>
    </g>

    <text x="94" y="33" class="tag">PDF DOCUMENTATION  ·  CODE MASTER SK</text>
    <text x="94" y="55" class="title">DPDP Act &amp; Rules — Detailed Guide</text>
    <text x="94" y="75" class="desc">Structured reference covering India&#39;s Digital Personal Data Protection Act &amp; Rules.</text>

    <rect x="854" y="31" width="118" height="32" rx="16" fill="{elev}" stroke="{border}" stroke-width="0.9"/>
    <text x="903" y="51" text-anchor="middle" font-family="Consolas, monospace" font-size="10.5" font-weight="700" fill="{ink}">PDF</text>
    <g class="arr">
      <path d="M 941 43 L 948 47 L 941 51" fill="none" stroke="{pink}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
    </g>

    <rect x="0.5" y="0.5" width="999" height="93" rx="13.5" fill="none" stroke="{border}" stroke-width="0.9"/>
  </g>
</svg>
'''


def build_compact_project_card(proj: dict, theme: str, brand: dict) -> str:
    """Compact 486x112 pastel-glass project card (2 per row on desktop)."""
    t = brand["tokens"][theme]
    p = t["pastels"]
    is_dark = theme == "dark"

    bg = t["surface"]
    border = t["border"]
    ink = t["ink"]
    mut = t["mut"]
    acc = p[proj["pastel"]]
    ico_bg = f"{acc}" if is_dark else t["pastelBg"][proj["pastel"]]
    ico_op = "0.13" if is_dark else "1"
    icon_d = ICONS[proj["icon"]]

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 486 112" width="486" height="112" role="img" aria-label="{proj["title"]}">
  <defs>
    <linearGradient id="pGlass" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="{"0.045" if is_dark else "0.55"}"/>
      <stop offset="50%" stop-color="#FFFFFF" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="pcClip"><rect width="486" height="112" rx="13"/></clipPath>
  </defs>
  <style>
    .tag {{ font-family: 'JetBrains Mono', Consolas, monospace; font-size: 9.5px; font-weight: 700; fill: {acc}; letter-spacing: 0.8px; }}
    .title {{ font-family: 'Poppins', 'Inter', 'Segoe UI', sans-serif; font-size: 17px; font-weight: 700; fill: {ink}; }}
    .desc {{ font-family: 'Inter', 'Segoe UI', sans-serif; font-size: 12.5px; fill: {mut}; }}
    .ico-bob {{ transform-origin: 42px 56px; animation: bob 4.2s ease-in-out infinite; }}
    @keyframes bob {{ 0%, 100% {{ transform: translateY(0px); }} 50% {{ transform: translateY(-2px); }} }}
    .arr {{ animation: aNudge 2.4s ease-in-out infinite; }}
    @keyframes aNudge {{ 0%, 100% {{ transform: translate(0px, 0px); }} 50% {{ transform: translate(2.5px, -2px); }} }}
    @media (prefers-reduced-motion: reduce) {{ .ico-bob, .arr {{ animation: none !important; }} }}
  </style>

  <g clip-path="url(#pcClip)">
    <rect width="486" height="112" fill="{bg}"/>
    <rect width="486" height="112" fill="url(#pGlass)"/>

    <!-- Thin Pastel Top Accent Hairline -->
    <rect x="18" y="0" width="84" height="2.2" rx="1.1" fill="{acc}" fill-opacity="0.85"/>

    <!-- Soft Pastel Icon Container -->
    <rect x="18" y="28" width="48" height="48" rx="12" fill="{ico_bg}" fill-opacity="{ico_op}"/>
    <g class="ico-bob">
      <g transform="translate(30, 40)" fill="none" stroke="{acc}" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round">
        <path d="{icon_d}"/>
      </g>
    </g>

    <!-- Project Metadata -->
    <text x="80" y="34" class="tag">{proj["tag"]}</text>
    <text x="80" y="59" class="title">{proj["title"]}</text>
    <text x="80" y="83" class="desc">{proj["desc"]}</text>

    <!-- Minimal External Link Arrow -->
    <g class="arr" transform="translate(450, 24)" fill="none" stroke="{acc}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">
      <path d="M 4 12 L 12 4 M 6 4 L 12 4 L 12 10"/>
    </g>

    <rect x="0.5" y="0.5" width="485" height="111" rx="12.5" fill="none" stroke="{border}" stroke-width="0.9"/>
  </g>
</svg>
'''


def main() -> None:
    brand = load_json(CONFIG_DIR / "brand.json")
    GEN_DIR.mkdir(parents=True, exist_ok=True)
    CARDS_DIR.mkdir(parents=True, exist_ok=True)

    for theme in ("dark", "light"):
        (GEN_DIR / f"resource-otp-{theme}.svg").write_text(
            build_otp_gateway_card(theme, brand), encoding="utf-8"
        )
        (CARDS_DIR / f"resource-dpdp-{theme}.svg").write_text(
            build_dpdp_card(theme, brand), encoding="utf-8"
        )
        for proj in PROJECTS:
            (CARDS_DIR / f"{proj['slug']}-{theme}.svg").write_text(
                build_compact_project_card(proj, theme, brand), encoding="utf-8"
            )

    print(f"Generated V3 OTP Gateway, DPDP Guide, and {len(PROJECTS) * 2} compact pastel-glass project cards.")


if __name__ == "__main__":
    main()
