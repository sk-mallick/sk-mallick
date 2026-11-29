"""Compact Developer Terminal SVG Generator for CODE MASTER SK.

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


def build_terminal_svg(theme: str, brand: dict, profile: dict, updated_iso: str) -> str:
    t = brand["tokens"][theme]
    is_dark = theme == "dark"

    bg = t["surface"] if is_dark else t["surface"]
    bar_bg = t["surfaceElevated"] if is_dark else t["surfaceSoft"]
    border = t["border"] if is_dark else t["line"]
    accent_border = t["accentBorder"]
    ink = t["ink"]
    mut = t["mut"]
    key_col = t["accentText"] if is_dark else t["dork"]
    prompt_col = t["orange"]
    ok_col = "#6EE7B7" if is_dark else "#047857"

    rows = [
        ("Name", profile["fullName"]),
        ("Role", f"{profile['role']} · {profile['focus']}"),
        ("Education", profile["education"]),
        ("Location", profile["location"]),
        ("Stack", "JavaScript · Python · C++ · Kotlin · React · Next.js · Express"),
        ("Interests", " · ".join(profile["interests"])),
        ("Languages", " · ".join(profile["languagesSpoken"])),
    ]

    row_svg = []
    y = 104
    for label, val in rows:
        row_svg.append(
            f'    <text x="34" y="{y}" class="k">{html.escape(label)}</text>'
            f'<text x="164" y="{y}" class="v">{html.escape(val)}</text>'
        )
        y += 24

    rows_joined = "\n".join(row_svg)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 320" width="1000" height="320" role="img" aria-label="Compact Developer Console — Subham Kumar Mallick">
  <defs>
    <clipPath id="termClip">
      <rect width="1000" height="320" rx="14"/>
    </clipPath>
  </defs>
  <style>
    .hdr {{ font-family: 'JetBrains Mono', Consolas, monospace; font-size: 11.5px; fill: {mut}; }}
    .cmd {{ font-family: 'JetBrains Mono', Consolas, monospace; font-size: 13.5px; font-weight: 600; fill: {ink}; }}
    .prompt {{ font-family: 'JetBrains Mono', Consolas, monospace; font-size: 13.5px; font-weight: 700; fill: {prompt_col}; }}
    .k {{ font-family: 'JetBrains Mono', Consolas, monospace; font-size: 13px; font-weight: 600; fill: {key_col}; }}
    .v {{ font-family: 'Inter', 'Segoe UI', -apple-system, sans-serif; font-size: 13.5px; font-weight: 500; fill: {ink}; }}
    .ok {{ font-family: 'JetBrains Mono', Consolas, monospace; font-size: 12.5px; fill: {ok_col}; }}
    .cursor {{ animation: blink 1.1s step-end infinite; }}
    @keyframes blink {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0; }} }}
    @media (prefers-reduced-motion: reduce) {{ .cursor {{ animation: none; opacity: 1; }} }}
  </style>

  <g clip-path="url(#termClip)">
    <rect width="1000" height="320" fill="{bg}"/>

    <!-- Top Terminal Chrome -->
    <rect width="1000" height="38" fill="{bar_bg}"/>
    <line x1="0" y1="38" x2="1000" y2="38" stroke="{border}" stroke-width="1"/>
    <circle cx="24" cy="19" r="5" fill="#EF4444" fill-opacity="0.85"/>
    <circle cx="42" cy="19" r="5" fill="#F59E0B" fill-opacity="0.85"/>
    <circle cx="60" cy="19" r="5" fill="#10B981" fill-opacity="0.85"/>
    <text x="500" y="23" text-anchor="middle" class="hdr">sk-mallick@workspace — bash — 100×32</text>

    <!-- Command 1 -->
    <text x="26" y="72" class="prompt">sk-mallick@workspace:~$</text>
    <text x="228" y="72" class="cmd">whoami</text>

    <!-- Aligned Identity Output -->
{rows_joined}

    <!-- Subtle Divider -->
    <line x1="26" y1="266" x2="974" y2="266" stroke="{border}" stroke-width="1" stroke-dasharray="3 4"/>

    <!-- Command 2: Sync Status -->
    <text x="26" y="294" class="prompt">sk-mallick@workspace:~$</text>
    <text x="228" y="294" class="cmd">status</text>
    <text x="294" y="294" class="ok">✓ Profile data synchronized ({html.escape(updated_iso)})</text>
    <rect x="960" y="281" width="8" height="15" rx="1.5" fill="{prompt_col}" class="cursor"/>

    <rect x="1" y="1" width="998" height="318" rx="13" fill="none" stroke="{accent_border}" stroke-width="1.2"/>
  </g>
</svg>
'''


def main() -> None:
    brand = load_json(CONFIG_DIR / "brand.json")
    profile = load_json(CONFIG_DIR / "profile.json")
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    updated_iso = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d UTC")

    for theme in ("dark", "light"):
        svg = build_terminal_svg(theme, brand, profile, updated_iso)
        out = OUT_DIR / f"terminal-{theme}.svg"
        out.write_text(svg, encoding="utf-8")
        print(f"Generated {out.relative_to(ROOT)} ({len(svg.encode('utf-8'))} bytes)")


if __name__ == "__main__":
    main()
