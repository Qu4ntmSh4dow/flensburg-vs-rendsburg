"""Textur-Generator fuer Flensburg vs. Rendsburg.

Baut nahtlose 64x64 Pixel-Kacheln fuer Asphalt, Pflaster und Gras aus den
Paletten unter ``data/textures/*_palette.json`` (Pflicht: 5 Nuancen je
Flaeche - Highlight, Mid, Shadow, AO, Variation) und schreibt sie als
PNGs in denselben Ordner.

Noise-Pipeline:
- **Perlin** fuer grossflaechige Helligkeits-Modulation (Asphalt, Gras)
- **Voronoi** fuer Flicken (Asphalt) und Pflasterstein-Zellen (Pflaster)
- **Grashalm-/Erdfleck-/Riss-Prozeduren** fuer die sichtbaren Pixel-Details

Alle Noise-Funktionen tilen horizontal und vertikal, damit die PNGs
nahtlos als Phaser-TileSprite wiederholt werden koennen.

Aufruf:
    cd pipeline
    pip install -r requirements.txt
    python textures.py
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

TEX_DIR = Path(__file__).resolve().parent.parent / "data" / "textures"
TEXTURES = ("asphalt", "pflaster", "gras")


# ---------------------------------------------------------------------------
# Farben: Hex-Strings <-> RGB-Arrays
# ---------------------------------------------------------------------------
def hex_to_rgb(h: str) -> Tuple[int, int, int]:
    h = h.lower().lstrip("#").removeprefix("0x")
    return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)


def rgb_to_hsv(rgb: Tuple[int, int, int]) -> Tuple[float, float, float]:
    r, g, b = [c / 255 for c in rgb]
    return colorsys.rgb_to_hsv(r, g, b)


def hsv_to_rgb(hsv: Tuple[float, float, float]) -> Tuple[int, int, int]:
    r, g, b = colorsys.hsv_to_rgb(*hsv)
    return int(r * 255), int(g * 255), int(b * 255)


def shift_hue(rgb: Tuple[int, int, int], degrees: float) -> Tuple[int, int, int]:
    h, s, v = rgb_to_hsv(rgb)
    h = (h + degrees / 360.0) % 1.0
    return hsv_to_rgb((h, s, v))


# ---------------------------------------------------------------------------
# Tilebarer Perlin-Noise
# ---------------------------------------------------------------------------
def _fade(t: np.ndarray) -> np.ndarray:
    return t * t * t * (t * (t * 6 - 15) + 10)


def tileable_perlin(size: int, scale: int, seed: int = 0) -> np.ndarray:
    """Erzeugt ein ``size x size`` Perlin-Feld, nahtlos auf scale-Raster.

    Die Gradienten werden auf einem ``scale x scale`` Gitter abgelegt und
    am Rand gewrappt, sodass links/rechts und oben/unten dasselbe Muster
    anschliesst.
    """
    rng = np.random.default_rng(seed)
    # Gradienten auf scale+1 Gitter, letzte Zeile/Spalte == erste (Wrap).
    grid = rng.random((scale, scale, 2)) * 2 - 1
    grid /= np.linalg.norm(grid, axis=-1, keepdims=True)

    xs = np.linspace(0, scale, size, endpoint=False)
    ys = np.linspace(0, scale, size, endpoint=False)
    gx, gy = np.meshgrid(xs, ys)

    x0 = np.floor(gx).astype(int) % scale
    y0 = np.floor(gy).astype(int) % scale
    x1 = (x0 + 1) % scale
    y1 = (y0 + 1) % scale
    sx = gx - np.floor(gx)
    sy = gy - np.floor(gy)

    def dot(i: np.ndarray, j: np.ndarray, dx: np.ndarray, dy: np.ndarray) -> np.ndarray:
        g = grid[j, i]
        return g[..., 0] * dx + g[..., 1] * dy

    n00 = dot(x0, y0, sx,     sy)
    n10 = dot(x1, y0, sx - 1, sy)
    n01 = dot(x0, y1, sx,     sy - 1)
    n11 = dot(x1, y1, sx - 1, sy - 1)

    u = _fade(sx)
    v = _fade(sy)
    nx0 = n00 * (1 - u) + n10 * u
    nx1 = n01 * (1 - u) + n11 * u
    out = nx0 * (1 - v) + nx1 * v
    # Normalize auf [0, 1]
    out = (out - out.min()) / (out.max() - out.min() + 1e-9)
    return out


def tileable_voronoi(size: int, cells: int, seed: int = 0) -> Tuple[np.ndarray, np.ndarray]:
    """Nahtloses Voronoi-Feld. Gibt (distanz, zellen-id) zurueck.

    Punkte werden 9-fach gekachelt (3x3) und jeder Pixel nimmt die
    Minimum-Distanz. Das garantiert nahtlose Wraps.
    """
    rng = np.random.default_rng(seed)
    pts = rng.random((cells, 2)) * size
    tiled = []
    for dx in (-size, 0, size):
        for dy in (-size, 0, size):
            tiled.append(pts + (dx, dy))
    tiled_pts = np.vstack(tiled)
    # Zellen-IDs so, dass alle 9 Kopien die gleichen IDs tragen
    ids = np.tile(np.arange(cells), 9)

    ys, xs = np.mgrid[0:size, 0:size]
    coords = np.stack([xs, ys], axis=-1).reshape(-1, 2)
    # Distanz jeder Pixel-Position zu jedem Voronoi-Punkt -> (N_px, N_pts)
    diff = coords[:, None, :] - tiled_pts[None, :, :]
    dist = np.linalg.norm(diff, axis=-1)
    nearest = np.argmin(dist, axis=1)
    cell_id = ids[nearest].reshape(size, size)
    cell_dist = dist[np.arange(len(coords)), nearest].reshape(size, size)
    return cell_dist, cell_id


# ---------------------------------------------------------------------------
# Einzelne Texturen
# ---------------------------------------------------------------------------
def load_palette(name: str) -> dict:
    with open(TEX_DIR / f"{name}_palette.json", encoding="utf-8") as f:
        return json.load(f)


def make_asphalt(seed: int = 1) -> Image.Image:
    pal = load_palette("asphalt")
    size = int(pal["size"])
    n = pal["noise"]
    nuances = {k: np.array(hex_to_rgb(v), dtype=np.float32) for k, v in pal["nuances"].items()}

    # Perlin-Koernung
    perlin = tileable_perlin(size, int(n["perlin_scale"]), seed)
    # Voronoi: Zellen als leicht unterschiedliche Grautoene (Asphalt-Flicken)
    vdist, vid = tileable_voronoi(size, int(n["voronoi_cells"]), seed + 1)
    rng = np.random.default_rng(seed + 2)
    cell_shift = rng.uniform(-0.12, 0.12, size=int(n["voronoi_cells"]))

    img = np.zeros((size, size, 3), dtype=np.float32)
    for y in range(size):
        for x in range(size):
            t = perlin[y, x]           # 0..1
            s = cell_shift[vid[y, x]]  # +/- 0.12
            mix = max(0.0, min(1.0, t + s * 0.5))
            if mix < 0.2:
                img[y, x] = nuances["ao"]
            elif mix < 0.45:
                img[y, x] = nuances["shadow"]
            elif mix < 0.75:
                img[y, x] = nuances["mid"]
            else:
                img[y, x] = nuances["highlight"]

    # Risse: zufaellige kurze Linien in AO-Farbton
    for _ in range(int(n["crack_count"])):
        cx = rng.integers(0, size)
        cy = rng.integers(0, size)
        length = rng.integers(6, 14)
        angle = rng.uniform(0, 2 * math.pi)
        for step in range(length):
            px = int((cx + math.cos(angle) * step) % size)
            py = int((cy + math.sin(angle) * step) % size)
            img[py, px] = nuances["ao"]

    # Oelflecken: Variation-Nuance als weiche Blobs
    for _ in range(int(n["oil_spots"])):
        cx = rng.integers(0, size)
        cy = rng.integers(0, size)
        r = rng.integers(3, 6)
        for dy in range(-r, r + 1):
            for dx in range(-r, r + 1):
                if dx * dx + dy * dy <= r * r:
                    px = (cx + dx) % size
                    py = (cy + dy) % size
                    img[py, px] = nuances["variation"]

    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8), mode="RGB")


def make_pflaster(seed: int = 2) -> Image.Image:
    pal = load_palette("pflaster")
    size = int(pal["size"])
    p = pal["pattern"]
    nuances = {k: np.array(hex_to_rgb(v), dtype=np.float32) for k, v in pal["nuances"].items()}

    stone = int(p["stone_size"])
    fugue = int(p["fugue_width"])
    offset_per_row = int(p["offset_per_row"])
    jitter_hue = float(p["jitter_hue"])

    rng = np.random.default_rng(seed)
    stride = stone + fugue
    img = np.zeros((size, size, 3), dtype=np.float32)
    # Fugen-Grund (AO)
    img[:, :] = nuances["ao"]

    rows = size // stride + 2
    cols = size // stride + 2
    for ry in range(rows):
        for rx in range(cols):
            offset = (ry * offset_per_row) % stride
            sx = (rx * stride + offset) % size
            sy = (ry * stride) % size
            # Hue-Jitter
            base_hex = pal["nuances"]["mid"]
            base_rgb = hex_to_rgb(base_hex)
            shifted = np.array(
                shift_hue(base_rgb, float(rng.uniform(-jitter_hue, jitter_hue))),
                dtype=np.float32,
            )
            # Stein-Grund
            for dy in range(stone):
                for dx in range(stone):
                    px = (sx + dx) % size
                    py = (sy + dy) % size
                    img[py, px] = shifted
            # Highlight oberer Pixel
            for dx in range(stone):
                img[sy % size, (sx + dx) % size] = nuances["highlight"]
            # Shadow unterer Pixel
            img[(sy + stone - 1) % size, (sx + stone - 1) % size] = nuances["shadow"]

            # Variation: zufaelliger Dreck-/Moos-Pixel
            if rng.random() < 0.18:
                dx = rng.integers(0, stone)
                dy = rng.integers(0, stone)
                img[(sy + dy) % size, (sx + dx) % size] = nuances["variation"]

    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8), mode="RGB")


def make_gras(seed: int = 3) -> Image.Image:
    pal = load_palette("gras")
    size = int(pal["size"])
    n = pal["noise"]
    nuances = {k: np.array(hex_to_rgb(v), dtype=np.float32) for k, v in pal["nuances"].items()}

    perlin = tileable_perlin(size, int(n["perlin_scale"]), seed)
    img = np.zeros((size, size, 3), dtype=np.float32)
    for y in range(size):
        for x in range(size):
            t = perlin[y, x]
            if t < 0.2:
                img[y, x] = nuances["ao"]
            elif t < 0.5:
                img[y, x] = nuances["shadow"]
            elif t < 0.82:
                img[y, x] = nuances["mid"]
            else:
                img[y, x] = nuances["highlight"]

    rng = np.random.default_rng(seed + 10)
    # Grashalme: einzelne Pixel in Highlight-Farbe
    n_tufts = int(size * size * float(n["tuft_density"]))
    for _ in range(n_tufts):
        x = int(rng.integers(0, size))
        y = int(rng.integers(0, size))
        img[y, x] = nuances["highlight"]

    # Erdflecken: Variation-Nuance
    for _ in range(int(n["dirt_spots"])):
        cx = rng.integers(0, size)
        cy = rng.integers(0, size)
        r = rng.integers(1, 3)
        for dy in range(-r, r + 1):
            for dx in range(-r, r + 1):
                if dx * dx + dy * dy <= r * r:
                    px = (cx + dx) % size
                    py = (cy + dy) % size
                    img[py, px] = nuances["variation"]

    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8), mode="RGB")


# ---------------------------------------------------------------------------
# Entry
# ---------------------------------------------------------------------------
BUILDERS = {
    "asphalt":  make_asphalt,
    "pflaster": make_pflaster,
    "gras":     make_gras,
}


def main() -> None:
    TEX_DIR.mkdir(parents=True, exist_ok=True)
    for name, fn in BUILDERS.items():
        print(f"[textures] baue {name} ...")
        img = fn()
        out = TEX_DIR / f"{name}.png"
        img.save(out, "PNG")
        print(f"  -> {out.relative_to(TEX_DIR.parent.parent)} ({out.stat().st_size // 1024} KiB)")


if __name__ == "__main__":
    main()
