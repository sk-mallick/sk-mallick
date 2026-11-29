"""Cinematic Hero SVG Generator — V3 Pastel-Glass Refinement for CODE MASTER SK.

Combines:
  - Neutral graphite black (#101113 / #181A1E) dark theme & editorial cream (#FFFDF7) light theme
  - Subtle SVG glassmorphism (layered translucent highlights, restrained radial light, 0.9px hairline border)
  - Original 3-path SK monogram (preserving warm #FFF1B8 + #FFE36A -> #FF922E brand identity)
  - Full 8-scene cinematic intro settling cleanly into a balanced resting composition
  - Detailed thin-bezel Laptop + Android Phone illustration with live sync signal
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


def build_hero_svg(theme: str, animated: bool, brand: dict) -> str:
    t = brand["tokens"][theme]
    p = t["pastels"]
    is_dark = theme == "dark"

    bg = t["bg"]
    surface = t["surface"]
    surface_elev = t["surfaceElevated"]
    ink = t["ink"]
    mut = t["mut"]
    muted = t["muted"]
    border = t["border"]
    border_hi = t["borderHighlight"]

    amber = p["amber"]
    blue = p["blue"]
    lavender = p["lavender"]
    mint = p["mint"]
    teal = p["teal"]

    screen_bg = "#0C0E12" if is_dark else "#151820"
    chassis_top = "#2A2E37" if is_dark else "#3B404C"
    chassis_bot = "#1B1E24" if is_dark else "#272B35"
    glass_stroke = "#FFFFFF" if is_dark else "#D6CFC2"
    glass_op = "0.09" if is_dark else "0.65"

    if animated:
        anim_css = """
    .logo-stage {
      transform-origin: 0px 0px;
      transform: translate(382px, 92px) scale(2.36);
      opacity: 0;
      animation: logoJourney 5.0s cubic-bezier(0.22, 1, 0.36, 1) forwards;
    }
    @keyframes logoJourney {
      0%    { opacity: 0; transform: translate(394px, 104px) scale(2.12); }
      4%    { opacity: 1; transform: translate(382px, 92px) scale(2.36); }
      24%   { opacity: 1; transform: translate(382px, 92px) scale(2.36); }
      35%   { opacity: 1; transform: translate(464px, 50px) scale(0.72); }
      80%   { opacity: 1; transform: translate(464px, 50px) scale(0.72); }
      100%  { opacity: 1; transform: translate(48px, 52px) scale(0.58); }
    }

    .sk-p1 { stroke-dasharray: 100; stroke-dashoffset: 100; animation: drawStroke 0.62s cubic-bezier(0.22, 1, 0.36, 1) 0.22s forwards; }
    .sk-p2 { stroke-dasharray: 100; stroke-dashoffset: 100; animation: drawStroke 0.56s cubic-bezier(0.22, 1, 0.36, 1) 0.44s forwards; }
    .sk-p3 { stroke-dasharray: 100; stroke-dashoffset: 100; animation: drawStroke 0.58s cubic-bezier(0.22, 1, 0.36, 1) 0.62s forwards; }
    @keyframes drawStroke { to { stroke-dashoffset: 0; } }

    .identity-group {
      transform: translate(224px, 0px);
      animation: identityShift 1.05s cubic-bezier(0.22, 1, 0.36, 1) 4.0s forwards;
    }
    @keyframes identityShift {
      0%   { transform: translate(224px, 0px); }
      100% { transform: translate(0px, 0px); }
    }

    .brand-clip-rect {
      width: 0px;
      animation: typeBrand 0.95s cubic-bezier(0.22, 1, 0.36, 1) 1.75s forwards;
    }
    @keyframes typeBrand { to { width: 470px; } }

    .type-cursor {
      opacity: 0;
      transform: translateX(0px);
      animation: cursorMove 1.15s cubic-bezier(0.22, 1, 0.36, 1) 1.75s forwards;
    }
    @keyframes cursorMove {
      0%   { opacity: 1; transform: translateX(0px); }
      82%  { opacity: 1; transform: translateX(412px); }
      100% { opacity: 0; transform: translateX(418px); }
    }

    .line-2 { opacity: 0; transform: translateY(10px); animation: fadeUp 0.62s cubic-bezier(0.22, 1, 0.36, 1) 2.8s forwards; }
    .line-3 { opacity: 0; transform: translateY(10px); animation: fadeUp 0.65s cubic-bezier(0.22, 1, 0.36, 1) 3.18s forwards; }
    .line-4 { opacity: 0; transform: translateY(10px); animation: fadeUp 0.65s cubic-bezier(0.22, 1, 0.36, 1) 3.55s forwards; }
    .accent-rule { transform-origin: 48px 226px; transform: scaleX(0); opacity: 0; animation: ruleGrow 0.7s cubic-bezier(0.22, 1, 0.36, 1) 3.0s forwards; }
    .meta-row { opacity: 0; transform: translateY(8px); animation: fadeUp 0.65s cubic-bezier(0.22, 1, 0.36, 1) 4.85s forwards; }
    @keyframes fadeUp { to { opacity: 1; transform: translateY(0px); } }
    @keyframes ruleGrow { to { opacity: 1; transform: scaleX(1); } }

    .devices-stage {
      opacity: 0;
      transform: translateX(18px);
      animation: devIn 0.9s cubic-bezier(0.22, 1, 0.36, 1) 4.45s forwards;
    }
    @keyframes devIn { to { opacity: 1; transform: translateX(0px); } }

    .code-l1 { opacity: 0; animation: codeReveal 0.4s ease-out 4.9s forwards; }
    .code-l2 { opacity: 0; animation: codeReveal 0.4s ease-out 5.1s forwards; }
    .code-l3 { opacity: 0; animation: codeReveal 0.4s ease-out 5.3s forwards; }
    .code-l4 { opacity: 0; animation: codeReveal 0.4s ease-out 5.5s forwards; }
    @keyframes codeReveal { to { opacity: 1; } }

    .term-blink { animation: blink 1.1s step-end 5.7s infinite; }
    @keyframes blink { 0%, 100% { opacity: 1; } 50% { opacity: 0; } }

    .float-phone { animation: phoneFloat 6s ease-in-out 5.6s infinite; }
    @keyframes phoneFloat {
      0%, 100% { transform: translateY(0px); }
      50%      { transform: translateY(-4px); }
    }

    .ambient-beam { animation: beamSlide 9s ease-in-out 5.8s infinite; }
    @keyframes beamSlide {
      0%, 100% { transform: translateX(0px); opacity: 0.3; }
      50%      { transform: translateX(210px); opacity: 0.85; }
    }

    .status-dot { animation: softPulse 3.4s ease-in-out 5.6s infinite; }
    @keyframes softPulse { 0%, 100% { opacity: 1; } 50% { opacity: 0.35; } }

    @media (prefers-reduced-motion: reduce) {
      .logo-stage { animation: none !important; opacity: 1 !important; transform: translate(48px, 52px) scale(0.58) !important; }
      .sk-p1, .sk-p2, .sk-p3 { animation: none !important; stroke-dashoffset: 0 !important; }
      .identity-group { animation: none !important; transform: translate(0px, 0px) !important; }
      .brand-clip-rect { animation: none !important; width: 470px !important; }
      .type-cursor { animation: none !important; opacity: 0 !important; }
      .line-2, .line-3, .line-4, .meta-row, .devices-stage,
      .code-l1, .code-l2, .code-l3, .code-l4 { animation: none !important; opacity: 1 !important; transform: none !important; }
      .accent-rule { animation: none !important; opacity: 1 !important; transform: scaleX(1) !important; }
      .float-phone, .ambient-beam, .status-dot, .term-blink { animation: none !important; }
    }
"""
    else:
        anim_css = """
    .logo-stage { transform: translate(48px, 52px) scale(0.58); opacity: 1; }
    .sk-p1, .sk-p2, .sk-p3 { stroke-dashoffset: 0; }
    .identity-group { transform: translate(0px, 0px); }
    .brand-clip-rect { width: 470px; }
    .type-cursor { opacity: 0; }
    .line-2, .line-3, .line-4, .meta-row, .devices-stage,
    .code-l1, .code-l2, .code-l3, .code-l4 { opacity: 1; }
    .accent-rule { opacity: 1; transform: scaleX(1); }
"""

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 396" width="1000" height="396" role="img" aria-label="Code Master SK — Subham Kumar Mallick, Software Developer | AI &amp; Automation">
  <defs>
    <!-- Neutral Graphite / Editorial Cream Surface -->
    <linearGradient id="bgGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{bg}"/>
      <stop offset="55%" stop-color="{surface}"/>
      <stop offset="100%" stop-color="{surface_elev}"/>
    </linearGradient>

    <!-- Restrained Glass Highlight Layer -->
    <linearGradient id="glassSheen" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="{"0.055" if is_dark else "0.55"}"/>
      <stop offset="35%" stop-color="#FFFFFF" stop-opacity="0"/>
    </linearGradient>

    <!-- Original SK Logo Brand Gradients (Preserved) -->
    <linearGradient id="skLogoBg" x1="12" y1="8" x2="88" y2="92" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#272420"/>
      <stop offset="100%" stop-color="#141311"/>
    </linearGradient>
    <linearGradient id="skAccent" x1="56" y1="26" x2="82" y2="74" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#FFE36A"/>
      <stop offset="100%" stop-color="#FF922E"/>
    </linearGradient>

    <!-- Subtle Ambient Pastel Lighting -->
    <radialGradient id="amberAmbient" cx="16%" cy="20%" r="48%">
      <stop offset="0%" stop-color="{amber}" stop-opacity="{"0.10" if is_dark else "0.14"}"/>
      <stop offset="100%" stop-color="{amber}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="lavenderAmbient" cx="80%" cy="54%" r="42%">
      <stop offset="0%" stop-color="{lavender}" stop-opacity="{"0.11" if is_dark else "0.10"}"/>
      <stop offset="100%" stop-color="{lavender}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="ruleGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{amber}"/>
      <stop offset="55%" stop-color="{blue}"/>
      <stop offset="100%" stop-color="{lavender}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="chassisGrad" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{chassis_top}"/>
      <stop offset="100%" stop-color="{chassis_bot}"/>
    </linearGradient>

    <clipPath id="heroClip"><rect width="1000" height="396" rx="16"/></clipPath>
    <clipPath id="brandTypeClip"><rect x="44" y="128" height="68" class="brand-clip-rect"/></clipPath>
  </defs>

  <style>
    .brand-title {{ font-family: 'Poppins', 'Inter', 'Segoe UI', -apple-system, sans-serif; font-size: 46px; font-weight: 800; fill: {ink}; letter-spacing: -0.6px; }}
    .brand-tagline {{ font-family: 'Inter', 'Segoe UI', sans-serif; font-size: 14.5px; font-weight: 600; fill: {amber}; letter-spacing: 3.1px; }}
    .person-name {{ font-family: 'Poppins', 'Inter', 'Segoe UI', sans-serif; font-size: 32px; font-weight: 700; fill: {ink}; letter-spacing: -0.3px; }}
    .person-role {{ font-family: 'Inter', 'Segoe UI', sans-serif; font-size: 17.5px; font-weight: 500; fill: {mut}; }}
    .meta-text {{ font-family: 'JetBrains Mono', Consolas, monospace; font-size: 11.5px; font-weight: 500; fill: {muted}; }}
    .code-txt {{ font-family: 'JetBrains Mono', Consolas, monospace; font-size: 10px; fill: #E5E7EB; }}
    .code-key {{ font-family: 'JetBrains Mono', Consolas, monospace; font-size: 10px; fill: #A9C9FF; font-weight: 600; }}
    .code-str {{ font-family: 'JetBrains Mono', Consolas, monospace; font-size: 10px; fill: #A7DFC2; }}
    .code-ok {{ font-family: 'JetBrains Mono', Consolas, monospace; font-size: 9.5px; fill: #A7DFC2; font-weight: 600; }}
{anim_css}
  </style>

  <g clip-path="url(#heroClip)">
    <!-- Base Glass Surface -->
    <rect width="1000" height="396" fill="url(#bgGrad)"/>
    <rect width="1000" height="396" fill="url(#amberAmbient)"/>
    <rect width="1000" height="396" fill="url(#lavenderAmbient)"/>
    <rect width="1000" height="396" fill="url(#glassSheen)"/>

    <!-- Original SK Monogram (Scenes 1 -> 2 -> 3 -> 6) -->
    <g class="logo-stage">
      <rect x="3" y="3" width="94" height="94" rx="24" fill="url(#skLogoBg)"/>
      <rect x="3.75" y="3.75" width="92.5" height="92.5" rx="23.25" fill="none" stroke="url(#skAccent)" stroke-opacity="0.55" stroke-width="1.6"/>
      <path class="sk-p1" pathLength="100" d="M44 35.5C44 31 39.5 28 33 28C26 28 21.5 31.5 21.5 37C21.5 43 26.5 45.5 33.5 47.5C40.5 49.5 45 52.5 45 59C45 66 39.5 70 32 70C25.5 70 21 66.8 20.5 62" fill="none" stroke="#FFF1B8" stroke-width="8.5" stroke-linecap="round" stroke-linejoin="round"/>
      <path class="sk-p2" pathLength="100" d="M57 28V70" fill="none" stroke="#FFF1B8" stroke-width="8.5" stroke-linecap="round"/>
      <path class="sk-p3" pathLength="100" d="M78.5 29.5L59.5 49L79 70" fill="none" stroke="url(#skAccent)" stroke-width="8.5" stroke-linecap="round" stroke-linejoin="round"/>
    </g>

    <!-- Left-Side Four-Line Identity -->
    <g class="identity-group">
      <g clip-path="url(#brandTypeClip)">
        <text x="48" y="178" class="brand-title">{html.escape(brand["brand"])}</text>
      </g>
      <rect x="50" y="139" width="3.5" height="42" rx="1.75" fill="#FF922E" class="type-cursor"/>

      <text x="50" y="210" class="brand-tagline line-2">{html.escape(brand["tagline"].upper())}</text>

      <rect x="48" y="224" width="300" height="2" rx="1" fill="url(#ruleGrad)" class="accent-rule"/>
      <rect x="48" y="224" width="66" height="2" rx="1" fill="{amber}" class="ambient-beam"/>

      <text x="48" y="272" class="person-name line-3">{html.escape(brand["name"])}</text>
      <text x="48" y="304" class="person-role line-4">{html.escape(brand["role"])}</text>

      <!-- Minimal Subtle Meta Context (No heavy outlined pill) -->
      <g class="meta-row">
        <circle cx="54" cy="340" r="3.8" fill="{mint}" class="status-dot"/>
        <text x="68" y="344" class="meta-text">{html.escape(brand["handle"])}  ·  {html.escape(brand["location"])}</text>
      </g>
    </g>

    <!-- Right-Side Detailed Laptop + Android Phone Showcase -->
    <g class="devices-stage">
      <!-- Subtle Glass Backdrop Stage -->
      <rect x="536" y="38" width="428" height="320" rx="16" fill="#FFFFFF" fill-opacity="{"0.025" if is_dark else "0.55"}" stroke="{glass_stroke}" stroke-opacity="{glass_op}" stroke-width="0.9"/>

      <!-- Detailed Thin-Bezel Laptop -->
      <rect x="556" y="72" width="298" height="194" rx="11" fill="url(#chassisGrad)" stroke="{border_hi}" stroke-width="1"/>
      <!-- Webcam Dot -->
      <circle cx="705" cy="79" r="2" fill="#4B5563"/>
      <!-- Display Panel -->
      <rect x="564" y="85" width="282" height="172" rx="6" fill="{screen_bg}"/>
      <!-- Terminal Window Header -->
      <rect x="564" y="85" width="282" height="21" rx="6" fill="#171A21"/>
      <circle cx="577" cy="95.5" r="3" fill="#F87171" fill-opacity="0.85"/>
      <circle cx="588" cy="95.5" r="3" fill="#FBBF24" fill-opacity="0.85"/>
      <circle cx="599" cy="95.5" r="3" fill="#34D399" fill-opacity="0.85"/>
      <text x="705" y="99" text-anchor="middle" font-family="Consolas, monospace" font-size="8.5" fill="#9CA3AF">sk-workspace — gateway-client.ts</text>

      <!-- Clean Code Lines -->
      <g class="code-l1">
        <text x="576" y="124" class="code-key">POST</text>
        <text x="608" y="124" class="code-txt">/api/send  HTTP/1.1</text>
      </g>
      <g class="code-l2">
        <text x="576" y="143" class="code-txt">Content-Type:</text>
        <text x="660" y="143" class="code-str">application/json</text>
      </g>
      <g class="code-l3">
        <text x="576" y="162" class="code-txt">&#123; "channel":</text>
        <text x="656" y="162" class="code-str">"android-gateway"</text>
        <text x="768" y="162" class="code-txt">&#125;</text>
      </g>
      <g class="code-l4">
        <rect x="576" y="182" width="256" height="26" rx="6" fill="#141B22" stroke="#A7DFC2" stroke-opacity="0.28" stroke-width="0.9"/>
        <text x="586" y="198.5" class="code-ok">200 OK · Dispatched to Android</text>
        <rect x="814" y="189" width="5.5" height="12" rx="1" fill="#A9C9FF" class="term-blink"/>
        <text x="576" y="226" font-family="Consolas, monospace" font-size="9" fill="#9CA3AF">React · Next.js · Node · Python · Kotlin</text>
      </g>

      <!-- Laptop Hinge & Metallic Base -->
      <rect x="676" y="264" width="58" height="4" rx="2" fill="#0F1115"/>
      <path d="M 544 268 L 866 268 L 876 280 C 876 284 872 286 866 286 L 544 286 C 538 286 534 284 534 280 Z" fill="url(#chassisGrad)" stroke="{border_hi}" stroke-width="0.9"/>
      <rect x="678" y="272" width="54" height="3.5" rx="1.75" fill="#4B5563" fill-opacity="0.7"/>

      <!-- Deliberate Pastel Data Link Laptop -> Phone -->
      <path d="M 796 242 C 822 242 824 256 842 256" fill="none" stroke="{teal}" stroke-opacity="0.65" stroke-width="1.4" stroke-dasharray="4 4"/>
      <circle r="3" fill="{blue}">
        <animateMotion dur="2.6s" repeatCount="indefinite" path="M 796 242 C 822 242 824 256 842 256"/>
      </circle>

      <!-- Detailed Android Smartphone -->
      <g class="float-phone">
        <!-- Side Power & Volume Buttons -->
        <rect x="953" y="176" width="2.5" height="18" rx="1" fill="#4B5563"/>
        <rect x="953" y="200" width="2.5" height="28" rx="1" fill="#4B5563"/>
        <!-- Phone Chassis -->
        <rect x="836" y="130" width="118" height="214" rx="20" fill="url(#chassisGrad)" stroke="{blue}" stroke-opacity="0.5" stroke-width="1.2"/>
        <!-- Inner Screen -->
        <rect x="843" y="138" width="104" height="198" rx="14" fill="{screen_bg}"/>
        <!-- Status Bar & Punch-Hole Camera -->
        <circle cx="895" cy="146" r="3" fill="#1F242D"/>
        <text x="852" y="149" font-family="Inter, sans-serif" font-size="7.5" fill="#9CA3AF">09:41</text>
        <rect x="926" y="143" width="12" height="5.5" rx="1.5" fill="none" stroke="#A7DFC2" stroke-width="0.8"/>
        <rect x="927.5" y="144.5" width="8.5" height="2.5" fill="#A7DFC2"/>

        <!-- Android App Card -->
        <rect x="851" y="158" width="88" height="30" rx="8" fill="#171B22"/>
        <circle cx="863" cy="173" r="4.5" fill="#A7DFC2"/>
        <text x="873" y="171" font-family="Inter, sans-serif" font-size="8.5" font-weight="700" fill="#F3F4F6">OTP Gateway</text>
        <text x="873" y="182" font-family="Consolas, monospace" font-size="7.5" fill="#9CA3AF">Android · Active</text>

        <!-- Delivery Card -->
        <rect x="851" y="196" width="88" height="54" rx="8" fill="#13171E" stroke="#A9C9FF" stroke-opacity="0.25" stroke-width="0.9"/>
        <text x="859" y="211" font-family="Consolas, monospace" font-size="8" fill="#A9C9FF">SMS Queue</text>
        <rect x="859" y="219" width="72" height="5" rx="2.5" fill="#232834"/>
        <rect x="859" y="219" width="52" height="5" rx="2.5" fill="#9EDBD9">
          <animate attributeName="width" values="16;72;50;72" dur="4.2s" repeatCount="indefinite"/>
        </rect>
        <text x="859" y="239" font-family="Consolas, monospace" font-size="8" fill="#A7DFC2">✓ Delivered</text>

        <!-- Compact Stack Tiles -->
        <rect x="851" y="258" width="41" height="34" rx="7" fill="#171B22"/>
        <text x="871.5" y="274" text-anchor="middle" font-family="Inter, sans-serif" font-size="10" font-weight="700" fill="#C4B5FD">KT</text>
        <text x="871.5" y="285" text-anchor="middle" font-family="Consolas, monospace" font-size="7" fill="#9CA3AF">Kotlin</text>

        <rect x="898" y="258" width="41" height="34" rx="7" fill="#171B22"/>
        <text x="918.5" y="274" text-anchor="middle" font-family="Inter, sans-serif" font-size="10" font-weight="700" fill="#F9D78C">AI</text>
        <text x="918.5" y="285" text-anchor="middle" font-family="Consolas, monospace" font-size="7" fill="#9CA3AF">Auto</text>

        <!-- Bottom Gesture Indicator -->
        <rect x="876" y="326" width="38" height="3" rx="1.5" fill="#4B5563"/>
      </g>
    </g>

    <!-- Single Ultra-Minimal Hairline Border -->
    <rect x="0.5" y="0.5" width="999" height="395" rx="15.5" fill="none" stroke="{border}" stroke-width="0.9"/>
  </g>
</svg>
'''


def main() -> None:
    brand = load_json(CONFIG_DIR / "brand.json")
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for filename, theme, animated in [
        ("hero-dark.svg", "dark", True),
        ("hero-light.svg", "light", True),
        ("hero-static-dark.svg", "dark", False),
        ("hero-static-light.svg", "light", False),
    ]:
        svg = build_hero_svg(theme, animated, brand)
        out = OUT_DIR / filename
        out.write_text(svg, encoding="utf-8")
        print(f"Generated {out.relative_to(ROOT)} ({len(svg.encode('utf-8'))} bytes)")


if __name__ == "__main__":
    main()
