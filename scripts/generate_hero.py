"""Cinematic Hero SVG Generator for CODE MASTER SK.

Generates four deterministic, self-contained SVG assets:
  - assets/generated/hero-dark.svg
  - assets/generated/hero-light.svg
  - assets/generated/hero-static-dark.svg
  - assets/generated/hero-static-light.svg

Implements the 8-scene brand introduction timeline (0ms -> 5700ms+ settled state)
using the exact original 3-path SK monogram, warm graphite / cream design tokens,
four-line brand typography, smooth center-to-left transformation, and the
authentic animated ASCII portrait.
"""

from __future__ import annotations

import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONFIG_DIR = ROOT / "config"
OUT_DIR = ROOT / "assets" / "generated"
ASCII_JSON = ROOT / "cache" / "ascii_portrait.json"


def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def build_hero_svg(theme: str, animated: bool, brand: dict, ascii_data: dict) -> str:
    tokens = brand["tokens"][theme]
    is_dark = theme == "dark"

    bg = tokens["bg"]
    surface = tokens["surface"]
    surface_soft = tokens["surfaceSoft"]
    cream = tokens["cream"]
    yellow = tokens["yellow"]
    orange = tokens["orange"]
    ink = tokens["ink"]
    mut = tokens["mut"]
    accent_text = tokens["accentText"] if is_dark else tokens["dork"]
    border = tokens["border"] if is_dark else tokens["line"]
    accent_border = tokens["accentBorder"]
    grid_color = "#2A2620" if is_dark else "#EAE2D2"
    portrait_bg = "#1A1815" if is_dark else "#FFF8E4"
    portrait_fg = "#EFE7D6" if is_dark else "#2B241C"
    portrait_accent = "#FFB566" if is_dark else "#B85300"

    rows_open = ascii_data["darkRows"] if is_dark else ascii_data["lightRows"]
    rows_blink = ascii_data["darkBlinkRows"] if is_dark else ascii_data["lightBlinkRows"]
    eye_rows = set(ascii_data["eyeRows"])

    # Build ASCII portrait rows inside portrait panel (x=646, y=38, w=322, h=344)
    # 58 cols * 5.2px ≈ 301.6px width; 34 rows * 9.3px ≈ 316.2px height
    px_start = 657
    py_start = 56
    line_h = 9.2

    ascii_open_lines = []
    ascii_blink_lines = []
    for idx, line in enumerate(rows_open):
        y = py_start + idx * line_h
        esc = html.escape(line)
        # Subtle wave class only on outer top/bottom rows; facial landmarks stay stable
        is_outer = idx < 4 or idx >= len(rows_open) - 4
        band = min(5, idx // 6)
        cls_parts = ["ascii-row"]
        if animated:
            cls_parts.append(f"band-{band}")
        if animated and is_outer:
            cls_parts.append("outer-wave")
        if idx in eye_rows:
            cls_parts.append("eye-open")
        fill = portrait_accent if (idx in eye_rows) else portrait_fg
        ascii_open_lines.append(
            f'      <text x="{px_start}" y="{y:.1f}" class="{" ".join(cls_parts)}" fill="{fill}">{esc}</text>'
        )

    if animated:
        for idx in sorted(eye_rows):
            y = py_start + idx * line_h
            esc = html.escape(rows_blink[idx])
            ascii_blink_lines.append(
                f'      <text x="{px_start}" y="{y:.1f}" class="ascii-row eye-closed" fill="{portrait_accent}">{esc}</text>'
            )

    ascii_svg = "\n".join(ascii_open_lines + ascii_blink_lines)

    # CSS animations (when animated=True) vs settled static state (when animated=False)
    if animated:
        anim_css = """
    /* Scene 1 (0-200ms) + Scene 3 (1200-1750ms) + Scene 6 (4100-5200ms):
       Coordinated logo transform: large centered square -> upper-center -> compact left icon */
    .logo-stage {
      transform-origin: 0px 0px;
      transform: translate(382px, 92px) scale(2.36);
      opacity: 0;
      animation: logoJourney 5.2s cubic-bezier(0.22, 1, 0.36, 1) forwards;
    }
    @keyframes logoJourney {
      0%    { opacity: 0; transform: translate(394px, 104px) scale(2.12); }
      4%    { opacity: 1; transform: translate(382px, 92px) scale(2.36); }
      23%   { opacity: 1; transform: translate(382px, 92px) scale(2.36); }
      34%   { opacity: 1; transform: translate(464px, 50px) scale(0.72); }
      79%   { opacity: 1; transform: translate(464px, 50px) scale(0.72); }
      100%  { opacity: 1; transform: translate(52px, 54px) scale(0.62); }
    }

    /* Scene 2 (200-1200ms): Original 3-path SK monogram progressive stroke drawing */
    .sk-p1 {
      stroke-dasharray: 100;
      stroke-dashoffset: 100;
      animation: drawStroke 0.62s cubic-bezier(0.22, 1, 0.36, 1) 0.22s forwards;
    }
    .sk-p2 {
      stroke-dasharray: 100;
      stroke-dashoffset: 100;
      animation: drawStroke 0.56s cubic-bezier(0.22, 1, 0.36, 1) 0.44s forwards;
    }
    .sk-p3 {
      stroke-dasharray: 100;
      stroke-dashoffset: 100;
      animation: drawStroke 0.58s cubic-bezier(0.22, 1, 0.36, 1) 0.62s forwards;
    }
    @keyframes drawStroke {
      to { stroke-dashoffset: 0; }
    }

    /* Scene 4 (1750-2800ms) + Scene 6 (4100-5200ms):
       Identity text group moves continuously from centered composition to final left zone */
    .identity-group {
      transform: translate(230px, 0px) scale(1);
      transform-origin: 52px 210px;
      animation: identityShift 1.1s cubic-bezier(0.22, 1, 0.36, 1) 4.1s forwards;
    }
    @keyframes identityShift {
      0%   { transform: translate(230px, 0px) scale(1); }
      100% { transform: translate(0px, 0px) scale(1); }
    }

    /* Brand typing clip-path reveal (1750-2750ms) — smooth, zero jitter */
    .brand-clip-rect {
      width: 0px;
      animation: typeBrand 0.95s cubic-bezier(0.22, 1, 0.36, 1) 1.75s forwards;
    }
    @keyframes typeBrand {
      0%   { width: 0px; }
      100% { width: 470px; }
    }

    .type-cursor {
      opacity: 0;
      transform: translateX(0px);
      animation: cursorMove 1.15s cubic-bezier(0.22, 1, 0.36, 1) 1.75s forwards;
    }
    @keyframes cursorMove {
      0%   { opacity: 1; transform: translateX(0px); }
      82%  { opacity: 1; transform: translateX(416px); }
      100% { opacity: 0; transform: translateX(422px); }
    }

    /* Scene 5 (2800-4100ms): Staggered fade-up for lines 2, 3, 4 */
    .line-2 {
      opacity: 0;
      transform: translateY(12px);
      animation: fadeUp 0.65s cubic-bezier(0.22, 1, 0.36, 1) 2.82s forwards;
    }
    .line-3 {
      opacity: 0;
      transform: translateY(12px);
      animation: fadeUp 0.68s cubic-bezier(0.22, 1, 0.36, 1) 3.22s forwards;
    }
    .line-4 {
      opacity: 0;
      transform: translateY(12px);
      animation: fadeUp 0.68s cubic-bezier(0.22, 1, 0.36, 1) 3.60s forwards;
    }
    .accent-rule {
      transform-origin: 52px 232px;
      transform: scaleX(0);
      opacity: 0;
      animation: ruleGrow 0.7s cubic-bezier(0.22, 1, 0.36, 1) 3.05s forwards;
    }
    .meta-pill {
      opacity: 0;
      transform: translateY(8px);
      animation: fadeUp 0.65s cubic-bezier(0.22, 1, 0.36, 1) 4.95s forwards;
    }
    @keyframes fadeUp {
      to { opacity: 1; transform: translateY(0px); }
    }
    @keyframes ruleGrow {
      to { opacity: 1; transform: scaleX(1); }
    }

    /* Scene 7 (4600-5700ms): Portrait panel + staggered ASCII band reveal + single scan sweep */
    .portrait-panel {
      opacity: 0;
      transform: translateX(18px);
      animation: portraitIn 0.85s cubic-bezier(0.22, 1, 0.36, 1) 4.6s forwards;
    }
    @keyframes portraitIn {
      to { opacity: 1; transform: translateX(0px); }
    }
    .band-0 { opacity: 0; animation: bandIn 0.4s ease-out 4.80s forwards; }
    .band-1 { opacity: 0; animation: bandIn 0.4s ease-out 4.92s forwards; }
    .band-2 { opacity: 0; animation: bandIn 0.4s ease-out 5.04s forwards; }
    .band-3 { opacity: 0; animation: bandIn 0.4s ease-out 5.16s forwards; }
    .band-4 { opacity: 0; animation: bandIn 0.4s ease-out 5.28s forwards; }
    .band-5 { opacity: 0; animation: bandIn 0.4s ease-out 5.40s forwards; }
    @keyframes bandIn {
      to { opacity: 1; }
    }

    .scan-line {
      opacity: 0;
      transform: translateY(0px);
      animation: scanSweep 1.05s cubic-bezier(0.22, 1, 0.36, 1) 4.75s forwards;
    }
    @keyframes scanSweep {
      0%   { opacity: 0; transform: translateY(0px); }
      12%  { opacity: 0.9; }
      88%  { opacity: 0.7; }
      100% { opacity: 0; transform: translateY(336px); }
    }

    /* Scene 8 (5700ms+): Restrained ambient motion — natural eye blink and subtle outer wave */
    .eye-open {
      animation: eyeOpenBlink 6.5s step-end 6.2s infinite;
    }
    .eye-closed {
      opacity: 0;
      animation: eyeClosedBlink 6.5s step-end 6.2s infinite;
    }
    @keyframes eyeOpenBlink {
      0%, 96.5%, 100% { opacity: 1; }
      97%, 99.4%      { opacity: 0; }
    }
    @keyframes eyeClosedBlink {
      0%, 96.5%, 100% { opacity: 0; }
      97%, 99.4%      { opacity: 1; }
    }

    .outer-wave {
      animation: bandIn 0.4s ease-out 5.3s forwards, subtleWave 7s ease-in-out 6s infinite;
    }
    @keyframes subtleWave {
      0%, 100% { transform: translateY(0px); }
      50%      { transform: translateY(1.2px); }
    }

    .ambient-beam {
      animation: beamSlide 8s ease-in-out 5.8s infinite;
    }
    @keyframes beamSlide {
      0%, 100% { transform: translateX(0px); opacity: 0.35; }
      50%      { transform: translateX(220px); opacity: 0.95; }
    }

    .status-dot {
      animation: softPulse 3.2s ease-in-out 5.7s infinite;
    }
    @keyframes softPulse {
      0%, 100% { opacity: 1; }
      50%      { opacity: 0.38; }
    }

    /* Reduced motion: immediately settle on final frame */
    @media (prefers-reduced-motion: reduce) {
      .logo-stage { animation: none !important; opacity: 1 !important; transform: translate(52px, 54px) scale(0.62) !important; }
      .sk-p1, .sk-p2, .sk-p3 { animation: none !important; stroke-dashoffset: 0 !important; }
      .identity-group { animation: none !important; transform: translate(0px, 0px) !important; }
      .brand-clip-rect { animation: none !important; width: 470px !important; }
      .type-cursor, .scan-line, .eye-closed { animation: none !important; opacity: 0 !important; }
      .line-2, .line-3, .line-4, .meta-pill, .portrait-panel,
      .band-0, .band-1, .band-2, .band-3, .band-4, .band-5, .outer-wave, .eye-open {
        animation: none !important; opacity: 1 !important; transform: none !important;
      }
      .accent-rule { animation: none !important; opacity: 1 !important; transform: scaleX(1) !important; }
      .ambient-beam, .status-dot { animation: none !important; }
    }
"""
    else:
        anim_css = """
    .logo-stage { transform: translate(52px, 54px) scale(0.62); opacity: 1; }
    .sk-p1, .sk-p2, .sk-p3 { stroke-dashoffset: 0; }
    .identity-group { transform: translate(0px, 0px); }
    .brand-clip-rect { width: 470px; }
    .type-cursor, .scan-line { opacity: 0; }
    .line-2, .line-3, .line-4, .meta-pill, .portrait-panel, .ascii-row { opacity: 1; }
    .accent-rule { opacity: 1; transform: scaleX(1); }
"""

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 420" width="1000" height="420" role="img" aria-label="Code Master SK — Subham Kumar Mallick, Software Developer | AI &amp; Automation">
  <defs>
    <!-- Original Website SK Logo Gradients -->
    <linearGradient id="skLogoBg" x1="12" y1="8" x2="88" y2="92" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#272420"/>
      <stop offset="100%" stop-color="#141311"/>
    </linearGradient>
    <linearGradient id="skAccent" x1="56" y1="26" x2="82" y2="74" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{yellow}"/>
      <stop offset="100%" stop-color="{orange}"/>
    </linearGradient>
    <radialGradient id="skLogoGlow" cx="84" cy="16" r="56" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{orange}" stop-opacity="0.34"/>
      <stop offset="100%" stop-color="{orange}" stop-opacity="0"/>
    </radialGradient>

    <!-- Warm Ambient Background Lighting -->
    <radialGradient id="heroWarmGlow" cx="18%" cy="18%" r="55%">
      <stop offset="0%" stop-color="{orange}" stop-opacity="{"0.13" if is_dark else "0.14"}"/>
      <stop offset="100%" stop-color="{orange}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="portraitGlow" cx="82%" cy="52%" r="40%">
      <stop offset="0%" stop-color="{yellow}" stop-opacity="{"0.07" if is_dark else "0.12"}"/>
      <stop offset="100%" stop-color="{yellow}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="ruleGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{yellow}"/>
      <stop offset="55%" stop-color="{orange}"/>
      <stop offset="100%" stop-color="{orange}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="scanGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{orange}" stop-opacity="0"/>
      <stop offset="50%" stop-color="{orange}" stop-opacity="0.95"/>
      <stop offset="100%" stop-color="{orange}" stop-opacity="0"/>
    </linearGradient>

    <pattern id="fineGrid" width="36" height="36" patternUnits="userSpaceOnUse">
      <path d="M 36 0 L 0 0 0 36" fill="none" stroke="{grid_color}" stroke-width="0.7"/>
    </pattern>

    <clipPath id="heroClip">
      <rect x="0" y="0" width="1000" height="420" rx="18"/>
    </clipPath>
    <clipPath id="brandTypeClip">
      <rect x="48" y="132" height="72" class="brand-clip-rect"/>
    </clipPath>
    <clipPath id="portraitClip">
      <rect x="646" y="36" width="322" height="348" rx="14"/>
    </clipPath>
  </defs>

  <style>
    .brand-title {{
      font-family: 'Poppins', 'Inter', 'Segoe UI', -apple-system, BlinkMacSystemFont, sans-serif;
      font-size: 50px;
      font-weight: 800;
      fill: {ink};
      letter-spacing: -0.6px;
    }}
    .brand-tagline {{
      font-family: 'Inter', 'Segoe UI', -apple-system, BlinkMacSystemFont, sans-serif;
      font-size: 16.5px;
      font-weight: 600;
      fill: {accent_text};
      letter-spacing: 3.2px;
    }}
    .person-name {{
      font-family: 'Poppins', 'Inter', 'Segoe UI', -apple-system, BlinkMacSystemFont, sans-serif;
      font-size: 33px;
      font-weight: 700;
      fill: {ink};
      letter-spacing: -0.3px;
    }}
    .person-role {{
      font-family: 'Inter', 'Segoe UI', -apple-system, BlinkMacSystemFont, sans-serif;
      font-size: 19px;
      font-weight: 500;
      fill: {mut};
      letter-spacing: 0.2px;
    }}
    .meta-text {{
      font-family: 'JetBrains Mono', 'Fira Code', Consolas, monospace;
      font-size: 11.5px;
      font-weight: 500;
      fill: {mut};
      letter-spacing: 0.4px;
    }}
    .ascii-row {{
      font-family: 'JetBrains Mono', 'Fira Code', Consolas, 'Courier New', monospace;
      font-size: 8.5px;
      white-space: pre;
    }}
{anim_css}
  </style>

  <g clip-path="url(#heroClip)">
    <!-- Base Warm Surface -->
    <rect width="1000" height="420" fill="{bg}"/>
    <rect width="1000" height="420" fill="url(#fineGrid)" opacity="{"0.45" if is_dark else "0.55"}"/>
    <rect width="1000" height="420" fill="url(#heroWarmGlow)"/>
    <rect width="1000" height="420" fill="url(#portraitGlow)"/>

    <!-- Subtle Geometric Corner Accents -->
    <path d="M 18 34 L 18 18 L 34 18" fill="none" stroke="{accent_border}" stroke-width="1.5" stroke-linecap="round"/>
    <path d="M 982 34 L 982 18 L 966 18" fill="none" stroke="{accent_border}" stroke-width="1.5" stroke-linecap="round"/>
    <path d="M 18 386 L 18 402 L 34 402" fill="none" stroke="{accent_border}" stroke-width="1.5" stroke-linecap="round"/>
    <path d="M 982 386 L 982 402 L 966 402" fill="none" stroke="{accent_border}" stroke-width="1.5" stroke-linecap="round"/>

    <!-- Original SK Monogram Container (Scenes 1 -> 2 -> 3 -> 6) -->
    <g class="logo-stage">
      <rect x="3" y="3" width="94" height="94" rx="24" fill="url(#skLogoBg)"/>
      <rect x="3" y="3" width="94" height="94" rx="24" fill="url(#skLogoGlow)"/>
      <rect x="3.75" y="3.75" width="92.5" height="92.5" rx="23.25" fill="none" stroke="url(#skAccent)" stroke-opacity="0.45" stroke-width="1.5"/>
      <path class="sk-p1" pathLength="100" d="M44 35.5C44 31 39.5 28 33 28C26 28 21.5 31.5 21.5 37C21.5 43 26.5 45.5 33.5 47.5C40.5 49.5 45 52.5 45 59C45 66 39.5 70 32 70C25.5 70 21 66.8 20.5 62" fill="none" stroke="{cream}" stroke-width="8.5" stroke-linecap="round" stroke-linejoin="round"/>
      <path class="sk-p2" pathLength="100" d="M57 28V70" fill="none" stroke="{cream}" stroke-width="8.5" stroke-linecap="round"/>
      <path class="sk-p3" pathLength="100" d="M78.5 29.5L59.5 49L79 70" fill="none" stroke="url(#skAccent)" stroke-width="8.5" stroke-linecap="round" stroke-linejoin="round"/>
    </g>

    <!-- Four-Line Brand & Personal Identity Group (Scenes 4 -> 5 -> 6) -->
    <g class="identity-group">
      <!-- Line 1: Brand Name (Clip-path typing reveal) -->
      <g clip-path="url(#brandTypeClip)">
        <text x="52" y="184" class="brand-title">{html.escape(brand["brand"])}</text>
      </g>
      <rect x="54" y="143" width="4" height="46" rx="2" fill="{orange}" class="type-cursor"/>

      <!-- Line 2: Tagline -->
      <text x="54" y="218" class="brand-tagline line-2">{html.escape(brand["tagline"].upper())}</text>

      <!-- Warm Accent Rule -->
      <rect x="52" y="232" width="320" height="2.5" rx="1.25" fill="url(#ruleGrad)" class="accent-rule"/>
      <rect x="52" y="232" width="76" height="2.5" rx="1.25" fill="{yellow}" class="ambient-beam"/>

      <!-- Line 3: Personal Name -->
      <text x="52" y="282" class="person-name line-3">{html.escape(brand["name"])}</text>

      <!-- Line 4: Professional Role -->
      <text x="52" y="316" class="person-role line-4">{html.escape(brand["role"])}</text>

      <!-- Compact Verified Context Pill -->
      <g class="meta-pill">
        <rect x="52" y="344" width="372" height="32" rx="16" fill="{surface}" stroke="{border}" stroke-width="1"/>
        <circle cx="70" cy="360" r="4" fill="{orange}" class="status-dot"/>
        <text x="84" y="364" class="meta-text">{html.escape(brand["handle"])}  ·  {html.escape(brand["location"])}</text>
      </g>
    </g>

    <!-- Right-Side Animated ASCII Portrait Panel (Scene 7 -> Scene 8) -->
    <g class="portrait-panel">
      <rect x="646" y="36" width="322" height="348" rx="14" fill="{portrait_bg}" stroke="{accent_border}" stroke-width="1.2"/>
      <g clip-path="url(#portraitClip)">
{ascii_svg}
        <!-- Single Reveal Scan Line -->
        <rect x="646" y="38" width="322" height="2.5" fill="url(#scanGrad)" class="scan-line"/>
      </g>
      <!-- Minimal Portrait Caption Tag -->
      <rect x="734" y="371" width="146" height="20" rx="10" fill="{surface_soft}" stroke="{accent_border}" stroke-width="1"/>
      <text x="807" y="384.5" text-anchor="middle" font-family="Consolas, monospace" font-size="9.5" font-weight="600" fill="{accent_text}" letter-spacing="1">ASCII · IDENTITY</text>
    </g>

    <!-- Outer Card Border -->
    <rect x="1" y="1" width="998" height="418" rx="17" fill="none" stroke="{border}" stroke-width="1.5"/>
  </g>
</svg>
'''


def main() -> None:
    brand = load_json(CONFIG_DIR / "brand.json")
    ascii_data = load_json(ASCII_JSON)
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    targets = [
        ("hero-dark.svg", "dark", True),
        ("hero-light.svg", "light", True),
        ("hero-static-dark.svg", "dark", False),
        ("hero-static-light.svg", "light", False),
    ]
    for filename, theme, animated in targets:
        svg = build_hero_svg(theme, animated, brand, ascii_data)
        out_path = OUT_DIR / filename
        out_path.write_text(svg, encoding="utf-8")
        print(f"Generated {out_path.relative_to(ROOT)} ({len(svg.encode('utf-8'))} bytes)")


if __name__ == "__main__":
    main()
