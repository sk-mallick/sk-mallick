"""Cinematic Hero SVG Generator for CODE MASTER SK.

Blue / Indigo / Emerald developer palette with:
  - Scene 1-3: Original 3-path SK monogram progressive stroke draw -> zoom out
  - Scene 4-6: Four-line brand & developer identity -> smooth center-to-left shift
  - Scene 7-8: Right-side animated Laptop (live code/terminal) + Android Phone
    (live app & API sync signal) — no photo or ASCII portrait.

Generates:
  - assets/generated/hero-dark.svg
  - assets/generated/hero-light.svg
  - assets/generated/hero-static-dark.svg
  - assets/generated/hero-static-light.svg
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
    is_dark = theme == "dark"

    bg = t["bg"]
    surface = t["surface"]
    surface_elev = t["surfaceElevated"] if is_dark else "#FFFFFF"
    sky = t["yellow"]
    indigo = t["orange"]
    emerald = t["emerald"]
    ink = t["ink"]
    mut = t["mut"]
    accent_text = t["accentText"] if is_dark else t["dork"]
    border = t["border"] if is_dark else t["line"]
    accent_border = t["accentBorder"]
    grid_color = "#1E293B" if is_dark else "#CBD5E1"
    screen_bg = "#0A0F1A" if is_dark else "#0F172A"
    bezel = "#1E293B" if is_dark else "#334155"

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
      100%  { opacity: 1; transform: translate(48px, 52px) scale(0.62); }
    }

    .sk-p1 { stroke-dasharray: 100; stroke-dashoffset: 100; animation: drawStroke 0.62s cubic-bezier(0.22, 1, 0.36, 1) 0.22s forwards; }
    .sk-p2 { stroke-dasharray: 100; stroke-dashoffset: 100; animation: drawStroke 0.56s cubic-bezier(0.22, 1, 0.36, 1) 0.44s forwards; }
    .sk-p3 { stroke-dasharray: 100; stroke-dashoffset: 100; animation: drawStroke 0.58s cubic-bezier(0.22, 1, 0.36, 1) 0.62s forwards; }
    @keyframes drawStroke { to { stroke-dashoffset: 0; } }

    .identity-group {
      transform: translate(225px, 0px);
      animation: identityShift 1.05s cubic-bezier(0.22, 1, 0.36, 1) 4.0s forwards;
    }
    @keyframes identityShift {
      0%   { transform: translate(225px, 0px); }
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
      82%  { opacity: 1; transform: translateX(416px); }
      100% { opacity: 0; transform: translateX(422px); }
    }

    .line-2 { opacity: 0; transform: translateY(12px); animation: fadeUp 0.65s cubic-bezier(0.22, 1, 0.36, 1) 2.8s forwards; }
    .line-3 { opacity: 0; transform: translateY(12px); animation: fadeUp 0.68s cubic-bezier(0.22, 1, 0.36, 1) 3.18s forwards; }
    .line-4 { opacity: 0; transform: translateY(12px); animation: fadeUp 0.68s cubic-bezier(0.22, 1, 0.36, 1) 3.55s forwards; }
    .accent-rule { transform-origin: 48px 232px; transform: scaleX(0); opacity: 0; animation: ruleGrow 0.7s cubic-bezier(0.22, 1, 0.36, 1) 3.0s forwards; }
    .meta-pill { opacity: 0; transform: translateY(8px); animation: fadeUp 0.65s cubic-bezier(0.22, 1, 0.36, 1) 4.85s forwards; }
    @keyframes fadeUp { to { opacity: 1; transform: translateY(0px); } }
    @keyframes ruleGrow { to { opacity: 1; transform: scaleX(1); } }

    .devices-stage {
      opacity: 0;
      transform: translateX(22px);
      animation: devIn 0.9s cubic-bezier(0.22, 1, 0.36, 1) 4.45s forwards;
    }
    @keyframes devIn { to { opacity: 1; transform: translateX(0px); } }

    .code-l1 { opacity: 0; animation: codeReveal 0.4s ease-out 4.9s forwards; }
    .code-l2 { opacity: 0; animation: codeReveal 0.4s ease-out 5.1s forwards; }
    .code-l3 { opacity: 0; animation: codeReveal 0.4s ease-out 5.3s forwards; }
    .code-l4 { opacity: 0; animation: codeReveal 0.4s ease-out 5.5s forwards; }
    .code-l5 { opacity: 0; animation: codeReveal 0.4s ease-out 5.7s forwards; }
    @keyframes codeReveal { to { opacity: 1; } }

    .term-blink { animation: blink 1s step-end 5.7s infinite; }
    @keyframes blink { 0%, 100% { opacity: 1; } 50% { opacity: 0; } }

    .float-phone { animation: phoneFloat 5s ease-in-out 5.6s infinite; }
    @keyframes phoneFloat {
      0%, 100% { transform: translateY(0px); }
      50%      { transform: translateY(-5px); }
    }

    .ambient-beam { animation: beamSlide 7s ease-in-out 5.6s infinite; }
    @keyframes beamSlide {
      0%, 100% { transform: translateX(0px); opacity: 0.35; }
      50%      { transform: translateX(220px); opacity: 0.95; }
    }

    .status-dot { animation: softPulse 2.8s ease-in-out 5.5s infinite; }
    @keyframes softPulse { 0%, 100% { opacity: 1; } 50% { opacity: 0.35; } }

    .dash-sync { stroke-dasharray: 5 5; animation: dashMove 1.6s linear infinite; }
    @keyframes dashMove { from { stroke-dashoffset: 20; } to { stroke-dashoffset: 0; } }

    @media (prefers-reduced-motion: reduce) {
      .logo-stage { animation: none !important; opacity: 1 !important; transform: translate(48px, 52px) scale(0.62) !important; }
      .sk-p1, .sk-p2, .sk-p3 { animation: none !important; stroke-dashoffset: 0 !important; }
      .identity-group { animation: none !important; transform: translate(0px, 0px) !important; }
      .brand-clip-rect { animation: none !important; width: 470px !important; }
      .type-cursor { animation: none !important; opacity: 0 !important; }
      .line-2, .line-3, .line-4, .meta-pill, .devices-stage,
      .code-l1, .code-l2, .code-l3, .code-l4, .code-l5 { animation: none !important; opacity: 1 !important; transform: none !important; }
      .accent-rule { animation: none !important; opacity: 1 !important; transform: scaleX(1) !important; }
      .float-phone, .ambient-beam, .status-dot, .term-blink, .dash-sync { animation: none !important; }
    }
"""
    else:
        anim_css = """
    .logo-stage { transform: translate(48px, 52px) scale(0.62); opacity: 1; }
    .sk-p1, .sk-p2, .sk-p3 { stroke-dashoffset: 0; }
    .identity-group { transform: translate(0px, 0px); }
    .brand-clip-rect { width: 470px; }
    .type-cursor { opacity: 0; }
    .line-2, .line-3, .line-4, .meta-pill, .devices-stage,
    .code-l1, .code-l2, .code-l3, .code-l4, .code-l5 { opacity: 1; }
    .accent-rule { opacity: 1; transform: scaleX(1); }
"""

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 420" width="1000" height="420" role="img" aria-label="Code Master SK — Subham Kumar Mallick, Software Developer | AI &amp; Automation">
  <defs>
    <linearGradient id="bgGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{bg}"/>
      <stop offset="55%" stop-color="{surface}"/>
      <stop offset="100%" stop-color="{surface_elev}"/>
    </linearGradient>
    <linearGradient id="skLogoBg" x1="12" y1="8" x2="88" y2="92" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#1E293B"/>
      <stop offset="100%" stop-color="#0B1018"/>
    </linearGradient>
    <linearGradient id="skAccent" x1="56" y1="26" x2="82" y2="74" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{sky}"/>
      <stop offset="55%" stop-color="{indigo}"/>
      <stop offset="100%" stop-color="{emerald}"/>
    </linearGradient>
    <radialGradient id="heroGlow1" cx="18%" cy="18%" r="52%">
      <stop offset="0%" stop-color="{sky}" stop-opacity="{"0.20" if is_dark else "0.14"}"/>
      <stop offset="100%" stop-color="{sky}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="heroGlow2" cx="80%" cy="55%" r="44%">
      <stop offset="0%" stop-color="{indigo}" stop-opacity="{"0.20" if is_dark else "0.13"}"/>
      <stop offset="100%" stop-color="{indigo}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="ruleGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{sky}"/>
      <stop offset="55%" stop-color="{indigo}"/>
      <stop offset="100%" stop-color="{emerald}" stop-opacity="0"/>
    </linearGradient>
    <pattern id="fineGrid" width="34" height="34" patternUnits="userSpaceOnUse">
      <path d="M 34 0 L 0 0 0 34" fill="none" stroke="{grid_color}" stroke-width="0.75"/>
    </pattern>
    <clipPath id="heroClip"><rect width="1000" height="420" rx="18"/></clipPath>
    <clipPath id="brandTypeClip"><rect x="44" y="130" height="72" class="brand-clip-rect"/></clipPath>
  </defs>

  <style>
    .brand-title {{ font-family: 'Poppins', 'Inter', 'Segoe UI', -apple-system, sans-serif; font-size: 48px; font-weight: 800; fill: {ink}; letter-spacing: -0.6px; }}
    .brand-tagline {{ font-family: 'Inter', 'Segoe UI', sans-serif; font-size: 16px; font-weight: 600; fill: {accent_text}; letter-spacing: 3px; }}
    .person-name {{ font-family: 'Poppins', 'Inter', 'Segoe UI', sans-serif; font-size: 32px; font-weight: 700; fill: {ink}; letter-spacing: -0.3px; }}
    .person-role {{ font-family: 'Inter', 'Segoe UI', sans-serif; font-size: 18.5px; font-weight: 500; fill: {mut}; }}
    .meta-text {{ font-family: 'JetBrains Mono', Consolas, monospace; font-size: 11.5px; font-weight: 600; fill: {mut}; }}
    .code-txt {{ font-family: 'JetBrains Mono', Consolas, monospace; font-size: 10.5px; fill: #E2E8F0; }}
    .code-key {{ font-family: 'JetBrains Mono', Consolas, monospace; font-size: 10.5px; fill: #38BDF8; font-weight: 600; }}
    .code-ok {{ font-family: 'JetBrains Mono', Consolas, monospace; font-size: 10px; fill: #34D399; font-weight: 600; }}
    .app-hdr {{ font-family: 'Inter', 'Segoe UI', sans-serif; font-size: 9.5px; font-weight: 700; fill: #F8FAFC; }}
    .app-sub {{ font-family: 'JetBrains Mono', Consolas, monospace; font-size: 8.5px; fill: #94A3B8; }}
{anim_css}
  </style>

  <g clip-path="url(#heroClip)">
    <rect width="1000" height="420" fill="url(#bgGrad)"/>
    <rect width="1000" height="420" fill="url(#fineGrid)" opacity="{"0.52" if is_dark else "0.55"}"/>
    <rect width="1000" height="420" fill="url(#heroGlow1)"/>
    <rect width="1000" height="420" fill="url(#heroGlow2)"/>

    <!-- Original SK Monogram Container (Scenes 1 -> 2 -> 3 -> 6) -->
    <g class="logo-stage">
      <rect x="3" y="3" width="94" height="94" rx="24" fill="url(#skLogoBg)"/>
      <rect x="3.75" y="3.75" width="92.5" height="92.5" rx="23.25" fill="none" stroke="url(#skAccent)" stroke-opacity="0.7" stroke-width="1.8"/>
      <path class="sk-p1" pathLength="100" d="M44 35.5C44 31 39.5 28 33 28C26 28 21.5 31.5 21.5 37C21.5 43 26.5 45.5 33.5 47.5C40.5 49.5 45 52.5 45 59C45 66 39.5 70 32 70C25.5 70 21 66.8 20.5 62" fill="none" stroke="#F8FAFC" stroke-width="8.5" stroke-linecap="round" stroke-linejoin="round"/>
      <path class="sk-p2" pathLength="100" d="M57 28V70" fill="none" stroke="#F8FAFC" stroke-width="8.5" stroke-linecap="round"/>
      <path class="sk-p3" pathLength="100" d="M78.5 29.5L59.5 49L79 70" fill="none" stroke="url(#skAccent)" stroke-width="8.5" stroke-linecap="round" stroke-linejoin="round"/>
    </g>

    <!-- Left-Side Four-Line Identity -->
    <g class="identity-group">
      <g clip-path="url(#brandTypeClip)">
        <text x="48" y="182" class="brand-title">{html.escape(brand["brand"])}</text>
      </g>
      <rect x="50" y="142" width="4" height="44" rx="2" fill="{sky}" class="type-cursor"/>

      <text x="50" y="216" class="brand-tagline line-2">{html.escape(brand["tagline"].upper())}</text>

      <rect x="48" y="230" width="320" height="2.5" rx="1.25" fill="url(#ruleGrad)" class="accent-rule"/>
      <rect x="48" y="230" width="74" height="2.5" rx="1.25" fill="{emerald}" class="ambient-beam"/>

      <text x="48" y="280" class="person-name line-3">{html.escape(brand["name"])}</text>
      <text x="48" y="314" class="person-role line-4">{html.escape(brand["role"])}</text>

      <g class="meta-pill">
        <rect x="48" y="344" width="366" height="32" rx="16" fill="{surface}" stroke="{border}" stroke-width="1.2"/>
        <circle cx="66" cy="360" r="4.2" fill="{emerald}" class="status-dot"/>
        <text x="80" y="364" class="meta-text">{html.escape(brand["handle"])}  ·  {html.escape(brand["location"])}</text>
      </g>
    </g>

    <!-- Right-Side Animated Laptop + Android Phone Screen Mockup -->
    <g class="devices-stage">
      <!-- Laptop Body -->
      <rect x="556" y="76" width="302" height="196" rx="12" fill="{bezel}" stroke="{accent_border}" stroke-width="1.5"/>
      <rect x="566" y="86" width="282" height="176" rx="7" fill="{screen_bg}"/>
      <!-- Laptop Top Bar -->
      <rect x="566" y="86" width="282" height="22" rx="7" fill="#161F30"/>
      <circle cx="580" cy="97" r="3.2" fill="#EF4444"/>
      <circle cx="591" cy="97" r="3.2" fill="#F59E0B"/>
      <circle cx="602" cy="97" r="3.2" fill="#34D399"/>
      <text x="708" y="100.5" text-anchor="middle" font-family="Consolas, monospace" font-size="9" fill="#94A3B8">workspace — api-engine.ts</text>

      <!-- Live Animated Code Lines on Laptop -->
      <g class="code-l1">
        <text x="578" y="128" class="code-key">const</text>
        <text x="615" y="128" class="code-txt">developer = &#123;</text>
      </g>
      <g class="code-l2">
        <text x="592" y="148" class="code-txt">stack: ['React', 'Next', 'Node', 'Python'],</text>
      </g>
      <g class="code-l3">
        <text x="592" y="168" class="code-txt">mobile: ['Android', 'Kotlin', 'HTTP API'],</text>
      </g>
      <g class="code-l4">
        <text x="592" y="188" class="code-txt">focus: 'AI &amp; Automation Systems'</text>
      </g>
      <g class="code-l5">
        <text x="578" y="208" class="code-txt">&#125;;</text>
        <rect x="578" y="222" width="256" height="26" rx="6" fill="#0F1D2E" stroke="#1E3A5F" stroke-width="1"/>
        <text x="588" y="238.5" class="code-ok">❯ BUILD PASSING · SYNCING ANDROID</text>
        <rect x="814" y="229" width="6" height="12" rx="1" fill="#38BDF8" class="term-blink"/>
      </g>

      <!-- Laptop Base -->
      <path d="M 534 274 L 880 274 L 892 288 C 892 292 888 294 882 294 L 532 294 C 526 294 522 292 522 288 Z" fill="{bezel}" stroke="{accent_border}" stroke-width="1.2"/>
      <rect x="676" y="278" width="62" height="4" rx="2" fill="#475569"/>

      <!-- Animated API Sync Line from Laptop to Android Phone -->
      <path d="M 812 246 C 836 246 842 262 854 262" fill="none" stroke="{sky}" stroke-width="1.6" class="dash-sync"/>
      <circle r="3.2" fill="{emerald}">
        <animateMotion dur="2s" repeatCount="indefinite" path="M 812 246 C 836 246 842 262 854 262"/>
      </circle>

      <!-- Android Smartphone Mockup (Foreground Right) -->
      <g class="float-phone">
        <rect x="836" y="138" width="124" height="224" rx="20" fill="{bezel}" stroke="url(#skAccent)" stroke-width="1.8"/>
        <rect x="844" y="148" width="108" height="204" rx="14" fill="{screen_bg}"/>
        <!-- Camera Notch -->
        <rect x="880" y="153" width="36" height="5" rx="2.5" fill="#1E293B"/>

        <!-- Android App Header -->
        <rect x="852" y="166" width="92" height="28" rx="7" fill="#162033"/>
        <circle cx="864" cy="180" r="5" fill="{emerald}"/>
        <text x="875" y="178" class="app-hdr">Android App</text>
        <text x="875" y="189" class="app-sub">OTP Gateway</text>

        <!-- App Live Signal Card -->
        <rect x="852" y="202" width="92" height="48" rx="8" fill="#111C2E" stroke="#1E3A5F" stroke-width="1"/>
        <text x="860" y="217" font-family="Consolas, monospace" font-size="8.5" fill="#38BDF8">POST /api/sms</text>
        <rect x="860" y="225" width="76" height="6" rx="3" fill="#1E293B"/>
        <rect x="860" y="225" width="56" height="6" rx="3" fill="url(#skAccent)">
          <animate attributeName="width" values="18;76;54;76" dur="3.6s" repeatCount="indefinite"/>
        </rect>
        <text x="860" y="243" font-family="Consolas, monospace" font-size="8" fill="#34D399">200 OK · 42ms</text>

        <!-- App Metric Pills -->
        <rect x="852" y="258" width="43" height="36" rx="7" fill="#161F30"/>
        <text x="873" y="275" text-anchor="middle" font-family="Inter, sans-serif" font-size="11" font-weight="700" fill="#38BDF8">KT</text>
        <text x="873" y="287" text-anchor="middle" font-family="Consolas, monospace" font-size="7.5" fill="#94A3B8">Kotlin</text>

        <rect x="901" y="258" width="43" height="36" rx="7" fill="#161F30"/>
        <text x="922" y="275" text-anchor="middle" font-family="Inter, sans-serif" font-size="11" font-weight="700" fill="#818CF8">AI</text>
        <text x="922" y="287" text-anchor="middle" font-family="Consolas, monospace" font-size="7.5" fill="#94A3B8">Auto</text>

        <!-- Bottom Action Bar -->
        <rect x="852" y="304" width="92" height="24" rx="12" fill="url(#skAccent)" fill-opacity="0.22" stroke="{sky}" stroke-width="1"/>
        <text x="898" y="319.5" text-anchor="middle" font-family="Consolas, monospace" font-size="8.5" font-weight="700" fill="#E2E8F0">ACTIVE · SYNC</text>
        <!-- Home Indicator -->
        <rect x="880" y="342" width="36" height="3.5" rx="1.75" fill="#475569"/>
      </g>
    </g>

    <rect x="1" y="1" width="998" height="418" rx="17" fill="none" stroke="{border}" stroke-width="1.5"/>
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
