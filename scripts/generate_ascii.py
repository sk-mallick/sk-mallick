"""ASCII Portrait Engine for CODE MASTER SK.

Converts the authentic personal portrait (assets/brand/profile.webp) into a
structured, region-segmented character matrix suitable for animated SVG
rendering and the optional standalone interactive demo.
"""

from __future__ import annotations

import json
from pathlib import Path
import numpy as np
from PIL import Image, ImageEnhance, ImageOps

ROOT = Path(__file__).resolve().parent.parent
PROFILE_IMG = ROOT / "assets" / "brand" / "profile.webp"
OUTPUT_JSON = ROOT / "cache" / "ascii_portrait.json"

# Carefully tuned luminance ramp (dark -> bright for dark mode; reversed for light mode)
RAMP_DARK = " .:-=+*#%@"
RAMP_LIGHT = "@%#*+=-:. "


def sobel_edges(gray: np.ndarray) -> np.ndarray:
    """Lightweight Sobel edge magnitude without heavy OpenCV dependency."""
    p = np.pad(gray, 1, mode="edge")
    gx = (
        -p[:-2, :-2] + p[:-2, 2:]
        - 2.0 * p[1:-1, :-2] + 2.0 * p[1:-1, 2:]
        - p[2:, :-2] + p[2:, 2:]
    )
    gy = (
        -p[:-2, :-2] - 2.0 * p[:-2, 1:-1] - p[:-2, 2:]
        + p[2:, :-2] + 2.0 * p[2:, 1:-1] + p[2:, 2:]
    )
    mag = np.hypot(gx, gy)
    mx = mag.max()
    return mag / mx if mx > 1e-6 else mag


def classify_region(r: int, c: int, rows: int, cols: int, lum: float) -> str:
    """Segment the portrait into logical animation regions."""
    ny = r / max(rows - 1, 1)
    nx = c / max(cols - 1, 1)

    # Eye band (approximate center-upper face in cropped square portrait)
    if 0.34 <= ny <= 0.45 and ((0.30 <= nx <= 0.46) or (0.54 <= nx <= 0.70)):
        return "eyes"
    # Upper hair crown
    if ny < 0.28 and 0.22 <= nx <= 0.78:
        return "hair"
    # Lower clothing / shoulders
    if ny > 0.74:
        return "clothing"
    # Outer background frame
    if nx < 0.14 or nx > 0.86 or (ny < 0.12 and (nx < 0.25 or nx > 0.75)):
        return "background"
    return "face"


def generate_ascii_matrix(cols: int = 58, rows: int = 34) -> dict:
    if not PROFILE_IMG.exists():
        raise FileNotFoundError(f"Profile image not found: {PROFILE_IMG}")

    img = Image.open(PROFILE_IMG).convert("RGB")
    # Center-crop slightly to emphasize head & shoulders
    w, h = img.size
    crop_margin = int(min(w, h) * 0.04)
    img = img.crop((crop_margin, crop_margin, w - crop_margin, h - crop_margin))
    img = ImageOps.autocontrast(img, cutoff=2)
    img = ImageEnhance.Contrast(img).enhance(1.22)
    img = ImageEnhance.Sharpness(img).enhance(1.35)

    # Resize with aspect-ratio-corrected dimensions for monospace grid
    small = img.resize((cols, rows), Image.Resampling.LANCZOS)
    arr = np.asarray(small, dtype=np.float32) / 255.0
    lum = 0.299 * arr[:, :, 0] + 0.587 * arr[:, :, 1] + 0.114 * arr[:, :, 2]

    # Subtle radial vignette so outer edges blend cleanly into the hero card
    yy, xx = np.mgrid[0:rows, 0:cols]
    ny = (yy / max(rows - 1, 1) - 0.5) * 2.0
    nx = (xx / max(cols - 1, 1) - 0.5) * 2.0
    dist = np.hypot(nx * 0.92, ny * 0.88)
    vignette = np.clip(1.0 - np.maximum(0.0, dist - 0.78) * 1.35, 0.18, 1.0)

    edges = sobel_edges(lum)
    # Dark-mode luminance: brighter pixels -> denser characters; boost facial edges slightly
    dark_signal = np.clip(lum * vignette + edges * 0.14, 0.0, 1.0)
    # Light-mode luminance: darker pixels -> denser characters
    light_signal = np.clip((1.0 - lum) * vignette + edges * 0.16, 0.0, 1.0)

    dark_rows: list[str] = []
    light_rows: list[str] = []
    dark_blink_rows: list[str] = []
    light_blink_rows: list[str] = []
    regions: list[list[str]] = []

    ramp_len = len(RAMP_DARK) - 1
    eye_row_indices: list[int] = []

    for r in range(rows):
        d_chars = []
        l_chars = []
        db_chars = []
        lb_chars = []
        reg_row = []
        has_eye = False
        for c in range(cols):
            reg = classify_region(r, c, rows, cols, float(lum[r, c]))
            reg_row.append(reg)

            di = int(round(float(dark_signal[r, c]) * ramp_len))
            li = int(round(float(light_signal[r, c]) * ramp_len))
            dc = RAMP_DARK[max(0, min(ramp_len, di))]
            lc = RAMP_DARK[max(0, min(ramp_len, li))]

            d_chars.append(dc)
            l_chars.append(lc)

            # Blink state: soften eye band into closed eyelid horizontal stroke
            if reg == "eyes" and int(rows * 0.37) <= r <= int(rows * 0.42):
                has_eye = True
                if r == int(rows * 0.40):
                    db_chars.append("-")
                    lb_chars.append("-")
                else:
                    db_chars.append("." if dc not in (" ", ".") else " ")
                    lb_chars.append("." if lc not in (" ", ".") else " ")
            else:
                db_chars.append(dc)
                lb_chars.append(lc)

        if has_eye:
            eye_row_indices.append(r)

        dark_rows.append("".join(d_chars))
        light_rows.append("".join(l_chars))
        dark_blink_rows.append("".join(db_chars))
        light_blink_rows.append("".join(lb_chars))
        regions.append(reg_row)

    result = {
        "cols": cols,
        "rows": rows,
        "ramp": RAMP_DARK,
        "eyeRows": eye_row_indices,
        "darkRows": dark_rows,
        "lightRows": light_rows,
        "darkBlinkRows": dark_blink_rows,
        "lightBlinkRows": light_blink_rows,
        "regions": regions,
    }
    OUTPUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_JSON.write_text(json.dumps(result, indent=2), encoding="utf-8")
    return result


if __name__ == "__main__":
    data = generate_ascii_matrix()
    print(f"Generated ASCII portrait matrix: {data['cols']}x{data['rows']} -> {OUTPUT_JSON}")
