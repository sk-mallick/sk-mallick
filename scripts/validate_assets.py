"""Asset Validation Suite for CODE MASTER SK GitHub Profile.

Checks:
  1. Every generated SVG is well-formed XML.
  2. Zero <script> tags exist in any SVG (GitHub Camo/sanitizer safety).
  3. Total generated SVG payload stays well below 1MB.
  4. All local relative asset paths referenced in README.md exist.
"""

from __future__ import annotations

import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GEN_DIR = ROOT / "assets" / "generated"
README = ROOT / "README.md"


def main() -> int:
    errors: list[str] = []
    svgs = sorted(GEN_DIR.rglob("*.svg"))
    if not svgs:
        print("FAIL: No generated SVGs found in assets/generated/")
        return 1

    total_bytes = 0
    for svg in svgs:
        raw = svg.read_text(encoding="utf-8")
        size = len(raw.encode("utf-8"))
        total_bytes += size
        if "<script" in raw.lower():
            errors.append(f"{svg.name}: contains forbidden <script> tag")
        try:
            ET.fromstring(raw)
        except ET.ParseError as exc:
            errors.append(f"{svg.name}: invalid XML ({exc})")
        print(f"  OK  {svg.name:<28} {size:>7,} bytes")

    readme_text = README.read_text(encoding="utf-8")
    for match in re.finditer(r'(?:srcset|src)="(\./[^"]+)"', readme_text):
        rel = match.group(1)
        target = ROOT / rel.lstrip("./")
        if not target.exists():
            errors.append(f"README.md references missing asset: {rel}")

    print(f"\nTotal generated SVG payload: {total_bytes:,} bytes ({total_bytes / 1024:.1f} KB)")
    if total_bytes > 1_000_000:
        errors.append(f"Payload exceeds 1MB target: {total_bytes:,} bytes")

    if errors:
        print("\nVALIDATION FAILED:")
        for e in errors:
            print("  -", e)
        return 1

    print("VALIDATION PASSED: All SVGs are valid XML, script-free, linked, and lightweight.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
