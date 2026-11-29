"""Brand UI Assets Generator for CODE MASTER SK.

Generates self-hosted, theme-coordinated SVGs:
  - assets/generated/divider-{dark,light}.svg
  - assets/generated/footer-{dark,light}.svg
  - assets/generated/resource-otp-{dark,light}.svg
  - assets/generated/stack-{dark,light}.svg  (fixes broken external tech stack icons)
"""

from __future__ import annotations

import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONFIG_DIR = ROOT / "config"
OUT_DIR = ROOT / "assets" / "generated"


def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def build_divider(theme: str, brand: dict) -> str:
    t = brand["tokens"][theme]
    orange = t["orange"]
    yellow = t["yellow"]
    bg = t["bg"]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 20" width="1000" height="20" role="presentation">
  <defs>
    <linearGradient id="dl" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{orange}" stop-opacity="0"/>
      <stop offset="50%" stop-color="{orange}" stop-opacity="0.55"/>
      <stop offset="100%" stop-color="{yellow}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="db" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{orange}" stop-opacity="0"/>
      <stop offset="50%" stop-color="{yellow}" stop-opacity="1"/>
      <stop offset="100%" stop-color="{orange}" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <line x1="0" y1="10" x2="1000" y2="10" stroke="url(#dl)" stroke-width="1.2"/>
  <rect x="-120" y="8.8" width="120" height="2.4" rx="1.2" fill="url(#db)">
    <animate attributeName="x" from="-120" to="1000" dur="5.2s" repeatCount="indefinite"/>
  </rect>
  <circle cx="500" cy="10" r="3.5" fill="{bg}" stroke="{orange}" stroke-width="1.4"/>
</svg>
'''


def build_footer(theme: str, brand: dict) -> str:
    t = brand["tokens"][theme]
    is_dark = theme == "dark"
    bg = t["surface"] if is_dark else t["surfaceSoft"]
    border = t["border"] if is_dark else t["line"]
    accent_border = t["accentBorder"]
    ink = t["ink"]
    mut = t["mut"]
    orange = t["orange"]
    yellow = t["yellow"]
    cream = t["cream"]
    accent_text = t["accentText"] if is_dark else t["dork"]

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 84" width="1000" height="84" role="img" aria-label="Designed and Engineered by Subham Kumar Mallick — CODE MASTER SK">
  <defs>
    <linearGradient id="fBg" x1="12" y1="8" x2="88" y2="92" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#272420"/>
      <stop offset="100%" stop-color="#141311"/>
    </linearGradient>
    <linearGradient id="fAcc" x1="56" y1="26" x2="82" y2="74" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{yellow}"/>
      <stop offset="100%" stop-color="{orange}"/>
    </linearGradient>
    <linearGradient id="fLine" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{yellow}"/>
      <stop offset="50%" stop-color="{orange}"/>
      <stop offset="100%" stop-color="{orange}" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="fClip"><rect width="1000" height="84" rx="14"/></clipPath>
  </defs>
  <style>
    .f-main {{ font-family: 'Inter', 'Segoe UI', sans-serif; font-size: 13.5px; font-weight: 600; fill: {ink}; }}
    .f-brand {{ font-family: 'Poppins', 'Inter', 'Segoe UI', sans-serif; font-size: 11.5px; font-weight: 700; fill: {accent_text}; letter-spacing: 2.2px; }}
    .f-url {{ font-family: 'JetBrains Mono', Consolas, monospace; font-size: 11.5px; fill: {mut}; }}
  </style>
  <g clip-path="url(#fClip)">
    <rect width="1000" height="84" fill="{bg}"/>
    <rect x="0" y="0" width="1000" height="2.5" fill="url(#fLine)"/>

    <!-- Small Original SK Icon -->
    <g transform="translate(26, 20) scale(0.44)">
      <rect x="3" y="3" width="94" height="94" rx="24" fill="url(#fBg)"/>
      <rect x="3.75" y="3.75" width="92.5" height="92.5" rx="23.25" fill="none" stroke="url(#fAcc)" stroke-opacity="0.45" stroke-width="1.8"/>
      <path d="M44 35.5C44 31 39.5 28 33 28C26 28 21.5 31.5 21.5 37C21.5 43 26.5 45.5 33.5 47.5C40.5 49.5 45 52.5 45 59C45 66 39.5 70 32 70C25.5 70 21 66.8 20.5 62" fill="none" stroke="{cream}" stroke-width="8.5" stroke-linecap="round" stroke-linejoin="round"/>
      <path d="M57 28V70" fill="none" stroke="{cream}" stroke-width="8.5" stroke-linecap="round"/>
      <path d="M78.5 29.5L59.5 49L79 70" fill="none" stroke="url(#fAcc)" stroke-width="8.5" stroke-linecap="round" stroke-linejoin="round"/>
    </g>

    <text x="84" y="39" class="f-main">Designed &amp; Engineered by Subham Kumar Mallick</text>
    <text x="84" y="59" class="f-brand">CODE MASTER SK</text>

    <!-- Subtle Animated Signal & Website Label -->
    <circle cx="814" cy="42" r="3.5" fill="{orange}">
      <animate attributeName="opacity" values="1;0.3;1" dur="3.4s" repeatCount="indefinite"/>
    </circle>
    <text x="828" y="46" class="f-url">sk-mallick.site</text>

    <rect x="1" y="1" width="998" height="82" rx="13" fill="none" stroke="{accent_border}" stroke-width="1.2"/>
  </g>
</svg>
'''


def build_otp_resource(theme: str, brand: dict) -> str:
    t = brand["tokens"][theme]
    is_dark = theme == "dark"
    bg = t["surfaceElevated"] if is_dark else t["surface"]
    node_bg = t["surface"] if is_dark else t["surfaceSoft"]
    border = t["border"] if is_dark else t["line"]
    accent_border = t["accentBorder"]
    ink = t["ink"]
    mut = t["mut"]
    orange = t["orange"]
    yellow = t["yellow"]
    accent_text = t["accentText"] if is_dark else t["dork"]

    nodes = [
        (36, "Dev App", "POST /send-otp"),
        (280, "HTTP API", "Local Auth Key"),
        (524, "Android Gateway", "Kotlin Service"),
        (768, "SMS Delivery", "Dev &amp; Testing"),
    ]
    n_svg = []
    for i, (x, title, sub) in enumerate(nodes):
        n_svg.append(
            f'    <rect x="{x}" y="72" width="196" height="58" rx="10" fill="{node_bg}" stroke="{border}" stroke-width="1.2"/>'
            f'\n    <text x="{x + 16}" y="97" class="nt">{title}</text>'
            f'\n    <text x="{x + 16}" y="116" class="ns">{sub}</text>'
        )
        if i < len(nodes) - 1:
            x1 = x + 196
            x2 = nodes[i + 1][0]
            n_svg.append(
                f'    <line x1="{x1}" y1="101" x2="{x2}" y2="101" stroke="{orange}" stroke-opacity="0.55" stroke-width="1.6" stroke-dasharray="4 4"/>'
                f'\n    <circle r="3.2" fill="{yellow}"><animateMotion dur="2.2s" begin="{i * 0.55:.2f}s" repeatCount="indefinite" path="M {x1} 101 L {x2} 101"/></circle>'
            )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 154" width="1000" height="154" role="img" aria-label="Free OTP Gateway — Self-hosted Android SMS and OTP API Gateway">
  <defs>
    <clipPath id="otpClip"><rect width="1000" height="154" rx="14"/></clipPath>
  </defs>
  <style>
    .badge {{ font-family: 'JetBrains Mono', Consolas, monospace; font-size: 10px; font-weight: 700; fill: {accent_text}; letter-spacing: 1px; }}
    .title {{ font-family: 'Poppins', 'Inter', 'Segoe UI', sans-serif; font-size: 18px; font-weight: 700; fill: {ink}; }}
    .desc {{ font-family: 'Inter', 'Segoe UI', sans-serif; font-size: 12.5px; fill: {mut}; }}
    .nt {{ font-family: 'Inter', 'Segoe UI', sans-serif; font-size: 13px; font-weight: 700; fill: {ink}; }}
    .ns {{ font-family: 'JetBrains Mono', Consolas, monospace; font-size: 10.5px; fill: {mut}; }}
  </style>
  <g clip-path="url(#otpClip)">
    <rect width="1000" height="154" fill="{bg}"/>
    <text x="36" y="30" class="badge">FEATURED OPEN-SOURCE RESOURCE  ·  KOTLIN  ·  DEV &amp; TESTING (CARRIER LIMITS APPLY)</text>
    <text x="36" y="54" class="title">Free OTP Gateway</text>
    <text x="216" y="54" class="desc">— Self-hosted Android SMS &amp; OTP API gateway for local development and testing.</text>

{chr(10).join(n_svg)}

    <rect x="1" y="1" width="998" height="152" rx="13" fill="none" stroke="{accent_border}" stroke-width="1.3"/>
  </g>
</svg>
'''


def build_tech_stack(theme: str, brand: dict) -> str:
    """Self-hosted categorized Engineering Toolkit SVG (never breaks like external icon APIs)."""
    t = brand["tokens"][theme]
    is_dark = theme == "dark"
    bg = t["bg"]
    card = t["surface"]
    pill = t["surfaceElevated"] if is_dark else t["surfaceSoft"]
    border = t["border"] if is_dark else t["line"]
    accent_border = t["accentBorder"]
    ink = t["ink"]
    mut = t["mut"]
    accent_text = t["accentText"] if is_dark else t["dork"]

    categories = [
        (
            "PROGRAMMING LANGUAGES",
            [
                ("JavaScript", "#F7DF1E"),
                ("Python", "#3776AB"),
                ("C++", "#00599C"),
                ("Kotlin", "#7F52FF"),
                ("TypeScript", "#3178C6"),
                ("PHP", "#777BB4"),
                ("HTML5", "#E34F26"),
                ("CSS3 / SCSS", "#CC6699"),
            ],
        ),
        (
            "FRONTEND & BACKEND ENGINEERING",
            [
                ("React", "#61DAFB"),
                ("Next.js", "#FFFFFF" if is_dark else "#111111"),
                ("Node.js", "#339933"),
                ("Express", "#A3A3A3" if is_dark else "#333333"),
                ("MySQL", "#4479A1"),
                ("REST & GraphQL", "#FF922E"),
            ],
        ),
        (
            "TOOLS, DESIGN & AUTOMATION",
            [
                ("Git", "#F05032"),
                ("GitHub Actions", "#2088FF"),
                ("VS Code", "#007ACC"),
                ("Cursor", "#FFE36A" if is_dark else "#A94700"),
                ("Figma", "#F24E1E"),
                ("Linux", "#FCC624"),
            ],
        ),
    ]

    sec_svg = []
    y = 48
    for cat_title, items in categories:
        sec_svg.append(
            f'    <rect x="24" y="{y}" width="952" height="74" rx="12" fill="{card}" stroke="{border}" stroke-width="1.2"/>'
        )
        sec_svg.append(f'    <text x="40" y="{y + 22}" class="cat">{html.escape(cat_title)}</text>')

        px = 40
        py = y + 34
        for name, color in items:
            pw = max(92, len(name) * 7.6 + 34)
            sec_svg.append(
                f'    <rect x="{px:.0f}" y="{py}" width="{pw:.0f}" height="28" rx="8" fill="{pill}" stroke="{border}" stroke-width="1"/>'
                f'\n    <circle cx="{px + 14:.0f}" cy="{py + 14}" r="4.5" fill="{color}"/>'
                f'\n    <text x="{px + 26:.0f}" y="{py + 18}" class="item">{html.escape(name)}</text>'
            )
            px += pw + 10
        y += 86

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 318" width="1000" height="318" role="img" aria-label="Verified Engineering Toolkit — Languages, Frameworks, Databases, and Tools">
  <defs>
    <clipPath id="stClip"><rect width="1000" height="318" rx="14"/></clipPath>
  </defs>
  <style>
    .hdr {{ font-family: 'JetBrains Mono', Consolas, monospace; font-size: 11px; font-weight: 700; fill: {mut}; letter-spacing: 1.4px; }}
    .cat {{ font-family: 'JetBrains Mono', Consolas, monospace; font-size: 10px; font-weight: 700; fill: {accent_text}; letter-spacing: 1.1px; }}
    .item {{ font-family: 'Inter', 'Segoe UI', -apple-system, sans-serif; font-size: 12px; font-weight: 600; fill: {ink}; }}
  </style>
  <g clip-path="url(#stClip)">
    <rect width="1000" height="318" fill="{bg}"/>
    <text x="24" y="30" class="hdr">VERIFIED ENGINEERING TOOLKIT  //  SELF-HOSTED ASSETS</text>
{chr(10).join(sec_svg)}
    <rect x="1" y="1" width="998" height="316" rx="13" fill="none" stroke="{accent_border}" stroke-width="1.2"/>
  </g>
</svg>
'''


def main() -> None:
    brand = load_json(CONFIG_DIR / "brand.json")
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    builders = [
        ("divider", build_divider),
        ("footer", build_footer),
        ("resource-otp", build_otp_resource),
        ("stack", build_tech_stack),
    ]
    for prefix, fn in builders:
        for theme in ("dark", "light"):
            svg = fn(theme, brand)
            out = OUT_DIR / f"{prefix}-{theme}.svg"
            out.write_text(svg, encoding="utf-8")
            print(f"Generated {out.relative_to(ROOT)} ({len(svg.encode('utf-8'))} bytes)")


if __name__ == "__main__":
    main()
