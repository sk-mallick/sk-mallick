"""V3 Pastel-Glass Engineering Activity Signal & Source Code Identity Generator.

Fetches verified public GitHub metrics (with safe cache fallback) and renders
a neutral graphite-glass (dark) / editorial cream (light) analytics card using
soft pastel chart accents and an accurate synchronization timestamp.
"""

from __future__ import annotations

import datetime
import html
import json
import os
from pathlib import Path
import requests

ROOT = Path(__file__).resolve().parent.parent
CONFIG_DIR = ROOT / "config"
CACHE_FILE = ROOT / "cache" / "github_analytics.json"
OUT_DIR = ROOT / "assets" / "generated"

# Official technology brand colors
LANG_COLORS = {
    "HTML": "#E34F26",
    "JavaScript": "#F7DF1E",
    "CSS": "#1572B6",
    "Python": "#3776AB",
    "Kotlin": "#7F52FF",
    "PHP": "#777BB4",
    "TypeScript": "#3178C6",
    "SCSS": "#CC6699",
    "C++": "#00599C",
}


def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def fetch_verified_github_data(username: str, fallback_profile: dict) -> dict:
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "sk-mallick-profile-builder"}
    token = os.environ.get("ACCESS_TOKEN", "").strip()
    if token:
        try:
            chk = requests.get("https://api.github.com/user", headers={"Authorization": f"token {token}"}, timeout=8)
            if chk.status_code == 200:
                headers["Authorization"] = f"token {token}"
        except requests.RequestException:
            pass

    try:
        u_resp = requests.get(f"https://api.github.com/users/{username}", headers=headers, timeout=12)
        r_resp = requests.get(
            f"https://api.github.com/users/{username}/repos?per_page=100&sort=updated",
            headers=headers,
            timeout=12,
        )
        if u_resp.status_code == 200 and r_resp.status_code == 200:
            u = u_resp.json()
            repos = r_resp.json()
            stars = sum(int(r.get("stargazers_count", 0)) for r in repos)
            non_forks = [r for r in repos if not r.get("fork")]
            lang_counts: dict[str, int] = {}
            for repo in non_forks:
                lang = repo.get("language")
                if lang:
                    lang_counts[lang] = lang_counts.get(lang, 0) + 1

            now = datetime.datetime.now(datetime.timezone.utc)
            buckets = []
            for m_offset in range(11, -1, -1):
                year = now.year
                month = now.month - m_offset
                while month <= 0:
                    month += 12
                    year -= 1
                key = f"{year:04d}-{month:02d}"
                cnt = sum(1 for r in repos if (r.get("pushed_at") or "").startswith(key))
                buckets.append({"month": key, "activeRepos": cnt})

            sorted_langs = sorted(lang_counts.items(), key=lambda x: -x[1])[:6]
            total_l = sum(c for _, c in sorted_langs) or 1
            lang_dist = [
                {
                    "name": name,
                    "count": count,
                    "pct": round(count * 100.0 / total_l, 1),
                    "color": LANG_COLORS.get(name, "#A9C9FF"),
                }
                for name, count in sorted_langs
            ]

            payload = {
                "updatedAt": now.strftime("%d %b %Y · %H:%M UTC"),
                "source": "GitHub Public REST API",
                "publicRepos": int(u.get("public_repos", len(repos))),
                "nonForkRepos": len(non_forks),
                "totalStars": stars,
                "followers": int(u.get("followers", 0)),
                "monthlyActivity": buckets,
                "languages": lang_dist,
            }
            CACHE_FILE.parent.mkdir(parents=True, exist_ok=True)
            CACHE_FILE.write_text(json.dumps(payload, indent=2), encoding="utf-8")
            return payload
    except requests.RequestException:
        pass

    if CACHE_FILE.exists():
        return load_json(CACHE_FILE)

    snap = fallback_profile["verifiedSnapshot"]
    total_l = sum(x["count"] for x in snap["languageRepoCounts"][:6]) or 1
    return {
        "updatedAt": datetime.datetime.now(datetime.timezone.utc).strftime("%d %b %Y · %H:%M UTC"),
        "source": "Verified Snapshot",
        "publicRepos": snap["publicRepos"],
        "nonForkRepos": snap["nonForkRepos"],
        "totalStars": snap["totalStars"],
        "followers": snap["followers"],
        "monthlyActivity": [{"month": f"M-{i}", "activeRepos": 0} for i in range(12, 0, -1)],
        "languages": [
            {"name": x["name"], "count": x["count"], "pct": round(x["count"] * 100.0 / total_l, 1), "color": x["color"]}
            for x in snap["languageRepoCounts"][:6]
        ],
    }


def build_activity_svg(theme: str, brand: dict, data: dict) -> str:
    t = brand["tokens"][theme]
    p = t["pastels"]
    is_dark = theme == "dark"

    bg = t["bg"]
    card = t["surface"]
    border = t["border"]
    ink = t["ink"]
    mut = t["mut"]

    periwinkle = p["periwinkle"]
    blue = p["blue"]
    mint = p["mint"]
    lavender = p["lavender"]
    amber = p["amber"]

    kpis = [
        ("PUBLIC REPOS", str(data["publicRepos"]), blue),
        ("ORIGINAL REPOS", str(data["nonForkRepos"]), lavender),
        ("TOTAL STARS", str(data["totalStars"]), amber),
        ("FOLLOWERS", str(data["followers"]), mint),
    ]
    kpi_svg = []
    for i, (label, val, acc) in enumerate(kpis):
        x = 24 + i * 242
        kpi_svg.append(
            f'    <rect x="{x}" y="44" width="226" height="60" rx="11" fill="{card}" stroke="{border}" stroke-width="0.9"/>'
            f'\n    <rect x="{x + 14}" y="44" width="32" height="2" rx="1" fill="{acc}"/>'
            f'\n    <text x="{x + 16}" y="66" class="k-lbl">{label}</text>'
            f'\n    <text x="{x + 16}" y="92" class="k-val">{html.escape(val)}</text>'
        )

    buckets = data.get("monthlyActivity", [])
    max_v = max([b["activeRepos"] for b in buckets] + [1])
    bar_svg = []
    poly_pts = []
    chart_x = 42
    chart_y = 198
    chart_h = 52
    step_x = 38

    for i, b in enumerate(buckets):
        bx = chart_x + i * step_x
        bh = max(5, int((b["activeRepos"] / max_v) * chart_h)) if b["activeRepos"] > 0 else 3
        by = chart_y - bh
        fill = periwinkle if b["activeRepos"] > 0 else border
        op = "0.9" if b["activeRepos"] > 0 else "0.5"
        bar_svg.append(f'    <rect x="{bx}" y="{by}" width="18" height="{bh}" rx="3.5" fill="{fill}" fill-opacity="{op}"/>')
        bar_svg.append(f'    <text x="{bx + 9}" y="{chart_y + 15}" text-anchor="middle" class="axis">{html.escape(b["month"][-2:])}</text>')
        poly_pts.append(f"{bx + 9},{by}")

    wave_path = " ".join(poly_pts)

    langs = data.get("languages", [])
    bar_w = 418
    lx = 540
    ly = 160
    seg_svg = []
    legend_svg = []
    cur_x = lx
    for idx, lang in enumerate(langs):
        sw = max(6, round(bar_w * (lang["pct"] / 100.0), 1))
        if idx == len(langs) - 1:
            sw = max(6, round(lx + bar_w - cur_x, 1))
        seg_svg.append(f'    <rect x="{cur_x:.1f}" y="{ly}" width="{sw:.1f}" height="10" fill="{lang["color"]}"/>')
        cur_x += sw

        col = idx % 3
        row = idx // 3
        leg_x = lx + col * 142
        leg_y = 195 + row * 21
        legend_svg.append(
            f'    <circle cx="{leg_x + 4}" cy="{leg_y - 4}" r="3.8" fill="{lang["color"]}"/>'
            f'\n    <text x="{leg_x + 14}" y="{leg_y}" class="leg">{html.escape(lang["name"])} {lang["pct"]:.0f}%</text>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 256" width="1000" height="256" role="img" aria-label="Engineering Activity Signal and Source Code Identity">
  <defs>
    <clipPath id="actClip"><rect width="1000" height="256" rx="14"/></clipPath>
    <clipPath id="langBarClip"><rect x="{lx}" y="{ly}" width="{bar_w}" height="10" rx="5"/></clipPath>
    <linearGradient id="scanSig" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{periwinkle}" stop-opacity="0"/>
      <stop offset="50%" stop-color="{blue}" stop-opacity="0.75"/>
      <stop offset="100%" stop-color="{periwinkle}" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <style>
    .hdr {{ font-family: 'JetBrains Mono', Consolas, monospace; font-size: 10.5px; font-weight: 600; fill: {mut}; letter-spacing: 1.2px; }}
    .ts {{ font-family: 'JetBrains Mono', Consolas, monospace; font-size: 10px; fill: {mut}; }}
    .k-lbl {{ font-family: 'JetBrains Mono', Consolas, monospace; font-size: 9.5px; font-weight: 700; fill: {mut}; letter-spacing: 0.9px; }}
    .k-val {{ font-family: 'Poppins', 'Inter', 'Segoe UI', sans-serif; font-size: 23px; font-weight: 800; fill: {ink}; }}
    .sub-hdr {{ font-family: 'Poppins', 'Inter', 'Segoe UI', sans-serif; font-size: 12.5px; font-weight: 700; fill: {ink}; }}
    .note {{ font-family: 'Inter', 'Segoe UI', sans-serif; font-size: 9.5px; fill: {mut}; }}
    .axis {{ font-family: 'JetBrains Mono', Consolas, monospace; font-size: 9px; fill: {mut}; }}
    .leg {{ font-family: 'JetBrains Mono', Consolas, monospace; font-size: 10.5px; fill: {ink}; }}
    .scanner {{ animation: scanX 9s ease-in-out infinite; }}
    @keyframes scanX {{ 0%, 100% {{ transform: translateX(0px); }} 50% {{ transform: translateX(410px); }} }}
    @media (prefers-reduced-motion: reduce) {{ .scanner {{ animation: none; opacity: 0; }} }}
  </style>

  <g clip-path="url(#actClip)">
    <rect width="1000" height="256" fill="{bg}"/>
    <text x="24" y="27" class="hdr">ENGINEERING ACTIVITY SIGNAL  ·  VERIFIED PUBLIC GITHUB METRICS</text>
    <text x="976" y="27" text-anchor="end" class="ts">Last synchronized: {html.escape(data["updatedAt"])}</text>

{chr(10).join(kpi_svg)}

    <rect x="24" y="118" width="490" height="118" rx="12" fill="{card}" stroke="{border}" stroke-width="0.9"/>
    <text x="42" y="139" class="sub-hdr">Repository Push Signal (Last 12 Months)</text>
{chr(10).join(bar_svg)}
    <polyline points="{wave_path}" fill="none" stroke="{mint}" stroke-width="1.4" stroke-opacity="0.75"/>
    <rect x="42" y="142" width="34" height="58" fill="url(#scanSig)" fill-opacity="0.18" class="scanner"/>

    <rect x="524" y="118" width="452" height="118" rx="12" fill="{card}" stroke="{border}" stroke-width="0.9"/>
    <text x="540" y="139" class="sub-hdr">Source Code Identity (Public Repo Distribution)</text>
    <g clip-path="url(#langBarClip)">
{chr(10).join(seg_svg)}
    </g>
{chr(10).join(legend_svg)}
    <text x="540" y="228" class="note">Share of public non-fork repositories by primary language (not a proficiency score).</text>

    <rect x="0.5" y="0.5" width="999" height="255" rx="13.5" fill="none" stroke="{border}" stroke-width="0.9"/>
  </g>
</svg>
'''


def main() -> None:
    brand = load_json(CONFIG_DIR / "brand.json")
    profile = load_json(CONFIG_DIR / "profile.json")
    data = fetch_verified_github_data(brand["github"], profile)
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for theme in ("dark", "light"):
        svg = build_activity_svg(theme, brand, data)
        out = OUT_DIR / f"activity-{theme}.svg"
        out.write_text(svg, encoding="utf-8")
        print(f"Generated {out.relative_to(ROOT)} ({len(svg.encode('utf-8'))} bytes)")


if __name__ == "__main__":
    main()
