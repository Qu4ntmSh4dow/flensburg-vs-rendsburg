"""Dachziegel-Textur-Generator fuer Flensburg vs. Rendsburg.

Baut pro Variante aus ``data/roofs/roofs_palette.json`` eine nahtlos
kachelbare 64x64-Pixel-PNG und einen Atlas ``roofs_atlas.png``.

Ziegel-Pattern pro Variante:

- Reihen ``shingle_row_h`` Pixel hoch, versetzt um ``shingle_row_offset``.
- Pro Ziegel ``shingle_tile_w`` breit, halbrund angedeutet:
  Highlight-Pixel oben, Shadow-Pixel unten, Mid-Pixel in der Mitte,
  AO-Pixel links/rechts als Fuge.
- Perlin-Noise ueber die ganze Flaeche fuer Alterung / Regenrinne.
- Moos-Cluster entlang Fugen (fuer verwitterte Varianten).
- First-Reihe oben (crest_px) wird einen Tick heller gezeichnet, als
  wuerde das Licht entlang des Dachfirst-Ziegels brechen.

Nutzung::

    cd pipeline
    pip install -r requirements.txt
    python roofs.py
"""
from __future__ import annotations

import colorsys
import json
import math
import random
from pathlib import Path
from typing import Dict, List, Tuple

import numpy as np
from PIL import Image

ROOFS_DIR = Path(__file__).resolve().parent.parent / "data" / "roofs"
PALETTE_PATH = ROOFS_DIR / "roofs_palette.json"


def hex_to_rgb(h: str) -> Tuple[int, int, int]:
    h = h.lower().lstrip("#").removeprefix("0x")
    return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)


def shift_hv(rgb: Tuple[int, int, int], d_hue: float, d_light: float) -> Tuple[int, int, int]:
    r, g, b = [c / 255.0 for c in rgb]
    h, s, v = colorsys.rgb_to_hsv(r, g, b)
    h = (h + d_hue / 360.0) % 1.0
    v = max(0.0, min(1.0, v + d_light / 100.0))
    r, g, b = colorsys.hsv_to_rgb(h, s, v)
    return int(r * 255), int(g * 255), int(b * 255)


def tileable_perlin(size: int, cells: int, seed: int) -> np.ndarray:
    """Periodisches Perlin-Noise auf (size x size), gekachelt auf (cells x cells)."""
    rng = np.random.default_rng(seed)
    angles = rng.uniform(0, 2 * math.pi, size=(cells, cells))
    gx = np.cos(angles)
    gy = np.sin(angles)
    step = size / cells
    out = np.zeros((size, size), dtype=np.float32)
    for y in range(size):
        for x in range(size):
            lx = (x / step) - int(x / step)
            ly = (y / step) - int(y / step)
            cx = int(x / step)
            cy = int(y / step)

            def dot(ex, ey, dx, dy):
                return gx[(cy + ey) % cells, (cx + ex) % cells] * dx + \
                       gy[(cy + ey) % cells, (cx + ex) % cells] * dy

            d00 = dot(0, 0, lx,     ly)
            d10 = dot(1, 0, lx - 1, ly)
            d01 = dot(0, 1, lx,     ly - 1)
            d11 = dot(1, 1, lx - 1, ly - 1)
            u = lx * lx * lx * (lx * (lx * 6 - 15) + 10)
            v = ly * ly * ly * (ly * (ly * 6 - 15) + 10)
            x0 = d00 * (1 - u) + d10 * u
            x1 = d01 * (1 - u) + d11 * u
            out[y, x] = x0 * (1 - v) + x1 * v
    m = np.max(np.abs(out)) or 1
    return out / m


def put_wrap(arr: np.ndarray, x: int, y: int, rgb: Tuple[int, int, int]) -> None:
    size = arr.shape[0]
    arr[y % size, x % size] = rgb


def render_variant(v: Dict, layout: Dict, size: int) -> np.ndarray:
    pal = {k: hex_to_rgb(val) for k, val in v["palette"].items()}
    rng = random.Random(int(v["noise_seed"]))
    arr = np.zeros((size, size, 3), dtype=np.uint8)
    arr[:, :] = pal["mid"]

    # Perlin-Noise: 8 Zellen, +/- 12 % Lightness
    noise = tileable_perlin(size, cells=8, seed=int(v["noise_seed"]) + 11)
    for y in range(size):
        for x in range(size):
            r, g, b = pal["mid"]
            rr, gg, bb = shift_hv((r, g, b), 0.0, noise[y, x] * 12.0)
            arr[y, x] = (rr, gg, bb)

    # Ziegel-Pattern: Reihen mit Versatz
    row_h = int(v.get("shingle_row_h", layout["shingle_row_h"]))
    tile_w = int(layout["shingle_tile_w"])
    row_off = int(v.get("shingle_row_offset", layout["shingle_row_offset"]))
    edge_px = int(layout["row_edge_px"])
    rows = (size // row_h) + 2
    for row in range(rows):
        y = row * row_h
        offset = (row * row_off) % tile_w
        cols = (size // tile_w) + 2
        for col in range(cols):
            x = col * tile_w - offset
            # Mid-Fuell-Rechteck (mit Pro-Ziegel-Variation)
            h_shift = (rng.random() - 0.5) * 10.0
            l_shift = (rng.random() - 0.5) * 14.0
            mid = shift_hv(pal["mid"], h_shift, l_shift)
            for dy in range(row_h):
                for dx in range(tile_w):
                    put_wrap(arr, x + dx, y + dy, mid)
            # Highlight oben
            for dx in range(tile_w):
                put_wrap(arr, x + dx, y, pal["highlight"])
            # Shadow unten
            for dx in range(tile_w):
                put_wrap(arr, x + dx, y + row_h - 1, pal["shadow"])
            # Fuge rechts (AO)
            for dy in range(row_h):
                put_wrap(arr, x + tile_w - 1, y + dy, pal["ao"])
            # Edge-Pixel links (dunkler Streifen)
            if edge_px:
                for dy in range(row_h):
                    put_wrap(arr, x, y + dy, pal["shadow"])

    # Moos-Cluster entlang Fugen
    density = float(v.get("moss_density", 0.1))
    clusters = int(layout["moss_cluster_count"] * (0.5 + density * 2.0))
    rad = int(layout["moss_cluster_radius"])
    for _ in range(clusters):
        cx = rng.randint(0, size - 1)
        cy = rng.randint(0, size - 1)
        pixels = rng.randint(3, max(4, rad * 2))
        for _ in range(pixels):
            dx = rng.randint(-rad, rad)
            dy = rng.randint(-rad, rad)
            if dx * dx + dy * dy <= rad * rad:
                mr, mg, mb = shift_hv(pal["variation"], rng.uniform(-10, 10), 0)
                put_wrap(arr, cx + dx, cy + dy, (mr, mg, mb))

    # First-Reihe (oberste crest_px) heller malen - Dachkante faengt Licht
    crest = int(layout["crest_px"])
    if crest > 0:
        for yy in range(crest):
            for xx in range(size):
                r, g, b = pal["highlight"]
                arr[yy, xx] = (r, g, b)

    return arr


def write_textures() -> List[Path]:
    data = json.loads(PALETTE_PATH.read_text(encoding="utf-8"))
    size = int(data["size"])
    layout = data["layout"]
    variants: List[Dict] = data["variants"]

    out: List[Path] = []
    atlas_w = size * len(variants)
    atlas = np.zeros((size, atlas_w, 3), dtype=np.uint8)
    frame_map = {}

    for i, v in enumerate(variants):
        print(f"[roofs] rendere {v['id']}")
        arr = render_variant(v, layout, size)
        p = ROOFS_DIR / f"{v['id']}.png"
        Image.fromarray(arr).save(p)
        out.append(p)
        atlas[:, i * size:(i + 1) * size] = arr
        frame_map[v["id"]] = {
            "frame": {"x": i * size, "y": 0, "w": size, "h": size},
            "rotated": False,
            "trimmed": False,
            "spriteSourceSize": {"x": 0, "y": 0, "w": size, "h": size},
            "sourceSize": {"w": size, "h": size},
        }

    atlas_png = ROOFS_DIR / "roofs_atlas.png"
    Image.fromarray(atlas).save(atlas_png)
    out.append(atlas_png)

    atlas_json = ROOFS_DIR / "roofs_atlas.json"
    atlas_json.write_text(
        json.dumps(
            {
                "frames": frame_map,
                "meta": {
                    "image": "roofs_atlas.png",
                    "size": {"w": atlas_w, "h": size},
                    "format": "RGB888",
                    "scale": 1,
                    "app": "pipeline/roofs.py",
                },
            },
            indent=2,
        ),
        encoding="utf-8",
    )
    out.append(atlas_json)
    return out


if __name__ == "__main__":
    paths = write_textures()
    for p in paths:
        print(" ->", p.relative_to(ROOFS_DIR.parent.parent))
