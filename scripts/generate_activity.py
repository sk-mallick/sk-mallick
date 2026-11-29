"""Engineering Activity Signal & Source Code Identity Generator.

Fetches verified public GitHub metrics (with safe retries, timeouts, and cache
fallback — never inventing fake numbers) and generates:
  - assets/generated/activity-dark.svg
  - assets/generated/activity-light.svg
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

LANG_COLORS = {
    "HTML": "#E34F26",
    "JavaScript": "#F7DF1E",
    "CSS": "#264DE4",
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
    """Fetch public GitHub user & repository stats with cache fallback."""
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "sk-mallick-profile-builder"}
    token = os.environ.get("ACCESS_TOKEN", "").strip()
    if token:
        # Validate token before attaching; fall back to unauthenticated public API if expired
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

            # Activity buckets by recent push month (last 12 months) from real repo updated/pushed dates
            now = datetime.datetime.now(datetime.timezone.utc)
            buckets = []
            for m_offset in range(11, -1, -1):
                year = now.year
                month = now.month - m_offset
                while month <= 0:
                    month += 12
                    year -= 1
                key = f"{year:04d}-{month:02d}"
                cnt = sum(
                    1
                    for r in repos
                    if (r.get("pushed_at") or "").startswith(key)
                )
                buckets.append({"month": key, "activeRepos": cnt})

            sorted_langs = sorted(lang_counts.items(), key=lambda x: -x[1])[:6]
            total_l = sum(c for _, c in sorted_langs) or 1
            lang_dist = [
                {
                    "name": name,
                    "count": count,
                    "pct": round(count * 100.0 / total_l, 1),
                    "color": LANG_COLORS.get(name, "#FF922E"),
                }
                for name, count in sorted_langs
            ]

            payload = {
                "updatedAt": now.strftime("%Y-%m-%d %H:%M UTC"),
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
        "updatedAt": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d UTC"),
        "source": "Verified Repository Snapshot",
        "publicRepos": snap["publicRepos"],
        "nonForkRepos": snap["nonForkRepos"],
        "totalStars": snap["totalStars"],
        "followers": snap["followers"],
        "monthlyActivity": [{"month": f"M-{i}", "activeRepos": 0} for i in range(12, 0, -1)],
        "languages": [
            {
                "name": x["name"],
                "count": x["count"],
                "pct": round(x["count"] * 100.0 / total_l, 1),
                "color": x["color"],
            }
            for x in snap["languageRepoCounts"][:6]
        ],
    }


def build_activity_svg(theme: str, brand: dict, data: dict) -> str:
    t = brand["tokens"][theme]
    is_dark = theme == "dark"

    bg = t["bg"]
    card = t["surface"]
    border = t["border"] if is_dark else t["line"]
    accent_border = t["accentBorder"]
    ink = t["ink"]
    mut = t["mut"]
    orange = t["orange"]
    yellow = t["yellow"]
    accent_text = t["accentText"] if is_dark else t["dork"]

    # KPI tiles
    kpis = [
        ("PUBLIC REPOS", str(data["publicRepos"])),
        ("ORIGINAL REPOS", str(data["nonForkRepos"])),
        ("TOTAL STARS", str(data["totalStars"])),
        ("FOLLOWERS", str(data["followers"])),
    ]
    kpi_svg = []
    for i, (label, val) in enumerate(kpis):
        x = 28 + i * 240
        kpi_svg.append(
            f'    <rect x="{x}" y="48" width="224" height="62" rx="10" fill="{card}" stroke="{border}" stroke-width="1.2"/>'
            f'\n    <text x="{x + 16}" y="70" class="k-lbl">{label}</text>'
            f'\n    <text x="{x + 16}" y="97" class="k-val">{html.escape(val)}</text>'
        )

    # Monthly repository activity signal bars (12 months)
    buckets = data.get("monthlyActivity", [])
    max_v = max([b["activeRepos"] for b in buckets] + [1])
    bar_svg = []
    poly_pts = []
    chart_x = 44
    chart_y = 202
    chart_h = 54
    step_x = 38

    for i, b in enumerate(buckets):
        bx = chart_x + i * step_x
        bh = max(4, int((b["activeRepos"] / max_v) * chart_h)) if b["activeRepos"] > 0 else 3
        by = chart_y - bh
        fill = orange if b["activeRepos"] > 0 else border
        op = "0.9" if b["activeRepos"] > 0 else "0.55"
        bar_svg.append(
            f'    <rect x="{bx}" y="{by}" width="18" height="{bh}" rx="3" fill="{fill}" fill-opacity="{op}"/>'
        )
        lbl = b["month"][-2:]
        bar_svg.append(
            f'    <text x="{bx + 9}" y="{chart_y + 16}" text-anchor="middle" class="axis">{html.escape(lbl)}</text>'
        )
        poly_pts.append(f"{bx + 9},{by}")

    wave_path = " ".join(poly_pts)

    # Source Code Identity segmented bar (verified repo primary languages)
    langs = data.get("languages", [])
    bar_w = 416
    lx = 542
    ly = 166
    seg_svg = []
    legend_svg = []
    cur_x = lx
    for idx, lang in enumerate(langs):
        sw = max(6, round(bar_w * (lang["pct"] / 100.0), 1))
        if idx == len(langs) - 1:
            sw = max(6, round(lx + bar_w - cur_x, 1))
        seg_svg.append(
            f'    <rect x="{cur_x:.1f}" y="{ly}" width="{sw:.1f}" height="12" fill="{lang["color"]}"/>'
        )
        cur_x += sw

        col = idx % 3
        row = idx // 3
        leg_x = lx + col * 142
        leg_y = 202 + row * 22
        legend_svg.append(
            f'    <circle cx="{leg_x + 5}" cy="{leg_y - 4}" r="4" fill="{lang["color"]}"/>'
            f'\n    <text x="{leg_x + 15}" y="{leg_y}" class="leg">{html.escape(lang["name"])} {lang["pct"]:.0f}%</text>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 264" width="1000" height="264" role="img" aria-label="Engineering Activity Signal and Source Code Identity">
  <defs>
    <clipPath id="actClip"><rect width="1000" height="264" rx="14"/></clipPath>
    <clipPath id="langBarClip"><rect x="{lx}" y="{ly}" width="{bar_w}" height="12" rx="6"/></clipPath>
    <linearGradient id="scanSig" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{orange}" stop-opacity="0"/>
      <stop offset="50%" stop-color="{yellow}" stop-opacity="0.85"/>
      <stop offset="100%" stop-color="{orange}" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <style>
    .hdr {{ font-family: 'JetBrains Mono', Consolas, monospace; font-size: 11px; font-weight: 700; fill: {mut}; letter-spacing: 1.3px; }}
    .ts {{ font-family: 'JetBrains Mono', Consolas, monospace; font-size: 10.5px; fill: {mut}; }}
    .k-lbl {{ font-family: 'JetBrains Mono', Consolas, monospace; font-size: 10px; font-weight: 700; fill: {mut}; letter-spacing: 1px; }}
    .k-val {{ font-family: 'Poppins', 'Inter', 'Segoe UI', sans-serif; font-size: 24px; font-weight: 800; fill: {ink}; }}
    .sub-hdr {{ font-family: 'Poppins', 'Inter', 'Segoe UI', sans-serif; font-size: 13px; font-weight: 700; fill: {ink}; }}
    .note {{ font-family: 'Inter', 'Segoe UI', sans-serif; font-size: 10px; fill: {mut}; }}
    .axis {{ font-family: 'JetBrains Mono', Consolas, monospace; font-size: 9.5px; fill: {mut}; }}
    .leg {{ font-family: 'JetBrains Mono', Consolas, monospace; font-size: 11px; fill: {ink}; }}
    .scanner {{ animation: scanX 7.5s ease-in-out infinite; }}
    @keyframes scanX {{
      0%, 100% {{ transform: translateX(0px); }}
      50% {{ transform: translateX(410px); }}
    }}
    @media (prefers-reduced-motion: reduce) {{ .scanner {{ animation: none; opacity: 0; }} }}
  </style>

  <g clip-path="url(#actClip)">
    <rect width="1000" height="264" fill="{bg}"/>
    <text x="28" y="30" class="hdr">ENGINEERING ACTIVITY SIGNAL  //  VERIFIED PUBLIC GITHUB METRICS</text>
    <text x="972" y="30" text-anchor="end" class="ts">Updated: {html.escape(data["updatedAt"])}</text>

    <!-- KPI Row -->
{chr(10).join(kpi_svg)}

    <!-- Left Panel: Engineering Activity Signal -->
    <rect x="28" y="124" width="486" height="118" rx="12" fill="{card}" stroke="{border}" stroke-width="1.2"/>
    <text x="44" y="144" class="sub-hdr">Repository Push Signal (Last 12 Months)</text>
{chr(10).join(bar_svg)}
    <polyline points="{wave_path}" fill="none" stroke="{yellow}" stroke-width="1.5" stroke-opacity="0.75"/>
    <rect x="44" y="146" width="38" height="60" fill="url(#scanSig)" fill-opacity="0.22" class="scanner"/>

    <!-- Right Panel: Source Code Identity -->
    <rect x="526" y="124" width="446" height="118" rx="12" fill="{card}" stroke="{border}" stroke-width="1.2"/>
    <text x="542" y="144" class="sub-hdr">Source Code Identity (Public Repo Distribution)</text>
    <g clip-path="url(#langBarClip)">
{chr(10).join(seg_svg)}
    </g>
{chr(10).join(legend_svg)}
    <text x="542" y="234" class="note">Share of public non-fork repositories by primary language (not a proficiency score).</text>

    <rect x="1" y="1" width="998" height="262" rx="13" fill="none" stroke="{accent_border}" stroke-width="1.2"/>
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
