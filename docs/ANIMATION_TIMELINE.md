# CODE MASTER SK — Cinematic Hero Animation Timeline

Canvas: `viewBox="0 0 1000 420"` · Easing: `cubic-bezier(0.22, 1, 0.36, 1)`

| Scene | Window | Motion |
| :--- | :--- | :--- |
| **1. Initial Opening** | `0 – 200ms` | Warm surface + centered 236×236 SK brand square scales in smoothly. |
| **2. SK Logo Formation** | `200 – 1200ms` | Original 3-path SK monogram draws sequentially (`stroke-dashoffset: 100 → 0`). |
| **3. Logo Zoom-Out** | `1200 – 1750ms` | Large square reduces (`2.36× → 0.72×`) and moves to upper-center. |
| **4. Brand Typing** | `1750 – 2800ms` | `Code Master SK` reveals via zero-jitter clip-path with warm-orange cursor. |
| **5. Four-Line Reveal** | `2800 – 4100ms` | Staggered fade-up: Tagline → Personal Name → Role. |
| **6. Layout Transform** | `4100 – 5200ms` | Coordinated continuous move of logo + 4-line identity from center to left zone. |
| **7. Portrait Reveal** | `4600 – 5700ms` | Authentic ASCII portrait (from `profile.webp`) reveals in staggered bands + single scan line. |
| **8. Final Stable State** | `5700ms+` | Intro plays once (`forwards`). Only subtle eye blink (6.5s), outer wave, and accent beam continue. |

## Accessibility & Fallbacks
- `@media (prefers-reduced-motion: reduce)` immediately settles on Scene 8.
- Static fallbacks: `assets/generated/hero-static-dark.svg` and `assets/generated/hero-static-light.svg`.
- Note on GitHub rendering: GitHub serves README SVGs inside `<img>` tags via Camo, which disables JavaScript and supports CSS/SMIL animations in modern browsers; real cursor-tracking is intentionally kept in the separate standalone demo (`demo/interactive-ascii/index.html`).
