# 山水画 · Sumi-e Mountain Scene

> A Japanese ink wash landscape rendered entirely in Python's `turtle` graphics library — no external dependencies, no image files.

---

## Overview

*Shanshui* (山水画, "mountain-water painting") is a classical East Asian art form built on the philosophy that landscapes are not copied from life but distilled from feeling. This project recreates that tradition in code — every ridge, ripple, and blossom is drawn with polygons, arcs, and horizontal strips, composited in painter's order just as ink is layered on washi paper.

There are no images, no assets, no third-party packages. The entire scene — sky gradient, glowing sun, snowy peaks, reflective lake, pine forests, and sakura blossoms — is generated from coordinate geometry and a handful of seeded random calls, reproducibly, every time.

---

## What It Draws

Eleven layers are composited back to front, each one a discrete function:

| # | Layer | Technique |
|---|-------|-----------|
| 1 | **Washi-paper sky** | 25-band warm gradient simulating aged Japanese paper, from pale cream at the top to amber at the horizon |
| 2 | **Distant haze mountains** | Two wide, low ridgelines in muted grey-beige, receding through atmospheric perspective |
| 3 | **Red sun with glow corona** | Seven concentric discs fading from deep red to soft peach, plus an irregular painted-splash polygon for an ink-burst effect |
| 4 | **Mid-ground mountain range** | Five overlapping peaks with darkening tones, hand-placed snow caps on the central and flanking summits |
| 5 | **Atmospheric mist bands** | Six semi-opaque horizontal strips between the mountains and the foreground, replicating the ink-wash technique of leaving areas unpainted |
| 6 | **Near terrain / lake banks** | Dark, jagged polygonal shorelines on both sides, framing the water and anchoring the foreground |
| 7 | **Calm lake** | Deep ink-blue water with a tapering sun reflection column, inverted mountain silhouettes, 52 rows of broken ripple lines, and scattered shimmer glints |
| 8 | **Sakura trees (behind pines)** | Six cherry trees in the centre gap, drawn before the pines so dark trunks naturally occlude them |
| 9 | **Pine tree clusters** | Ten procedural pines per side, each built from six tiered triangles with a narrow trunk block |
| 10 | **Sakura trees (in front of pines)** | Six more cherry trees placed at the inner edge of each pine cluster, drawn after, so pink blossoms overlap and pop forward |
| 11 | **Ink-wash splatters** | 90 tiny dark micro-dots and 30 warm mid-tone spots scattered across the scene, mimicking dried brush texture |

---

## Technical Details

- **Canvas:** 700 × 940 px
- **Dependencies:** Python standard library only — `turtle`, `math`, `random`
- **Rendering:** fully batched with `tracer(0, 0)` and a single `screen.update()` call; no visible drawing animation
- **Reproducible randomness:** every stochastic element (ripples, splatters, blossom positions, branch angles) uses an explicit `random.seed()`, so output is pixel-identical on every run
- **Layering:** all elements are plain filled polygons or circles — depth is achieved entirely through painter's algorithm (draw order), not transparency or blending
- **Sakura depth trick:** the cherry trees are split across two draw calls — one before the pines and one after — so foreground blossoms naturally occlude the dark pine silhouettes without any z-sorting logic

---

## Usage

```bash
python mountain_scene.py
```

Requires **Python 3.x** with Tk support, which is included in standard Python distributions on Windows and macOS. On Linux, install it with:

```bash
# Debian / Ubuntu
sudo apt install python3-tk

# Fedora
sudo dnf install python3-tkinter
```

Close the window to exit once rendering is complete.

---

## Structure

```
mountain_scene.py
│
├── Primitives
│   ├── jump()          – penup move helper
│   ├── poly()          – filled polygon
│   ├── disc()          – filled circle
│   ├── hline()         – horizontal line segment
│   ├── hstrip()        – full-width horizontal band
│   └── draw_stroke()   – arbitrary line
│
├── Layers
│   ├── layer_sky()
│   ├── layer_haze_mountains()
│   ├── layer_sun()
│   ├── layer_mid_mountains()
│   ├── layer_mist()
│   ├── layer_banks()
│   ├── layer_lake()
│   ├── layer_sakura_behind()
│   ├── layer_trees()
│   ├── layer_sakura_front()
│   └── layer_ink_texture()
│
└── render()            – composes all layers and calls screen.update()
```

---

## Inspiration

The piece draws on the visual language of Song Dynasty landscape painting — empty space as presence, mist as mystery, near-dark against far-pale. The rendering constraints of `turtle` (no alpha, no gradients, no anti-aliasing) turn out to be surprisingly sympathetic to sumi-e's hard-edged simplicity.
