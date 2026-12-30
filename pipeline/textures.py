"""Textur-Generator fuer Flensburg vs. Rendsburg.

Baut nahtlose 256x256 Pixel-Kacheln als mehrere Varianten pro Flaechentyp
(Asphalt, Pflaster, Gras, Wasser, Beton) aus den Paletten unter
``data/textures/<name>_palette.json`` (Pflicht: 5 Nuancen je Flaeche -
Highlight, Mid, Shadow, AO, Variation) und schreibt sie als PNGs nach
``data/textures/<name>_<variant>.png``.

Noise-Pipeline:
- **Perlin** fuer grossflaechige Helligkeits-Modulation (Asphalt, Gras)
- **Voronoi** fuer Flicken (Asphalt) und Pflasterstein-Zellen (Pflaster)
- **Grashalm-/Loewenzahn-/Erdfleck-/Riss-Prozeduren** fuer Pixel-Details

Alle Noise-Funktionen tilen horizontal und vertikal, damit die PNGs
nahtlos als Phaser-TileSprite wiederholt werden koennen.

Varianten pro Flaechentyp machen die Welt sichtbar reicher, ohne dass
jeder Strassenabschnitt gleich aussieht. ``VARIANTS`` steuert fuer jede
Variante einen Seed, kleine Noise-Parameter-Shifts und optional einen
Hue-/Value-Shift auf die Basis-Palette.

Aufruf:
    cd pipeline
    pip install -r requirements.txt
    python textures.py
"""
from __future__ import annotations

import colorsys
import json
import math
from pathlib import Path
from typing import Dict, List, Tuple

import numpy as np
from PIL import Image

TEX_DIR = Path(__file__).resolve().parent.parent / "data" / "textures"

TILE_SIZE = 256

# ---------------------------------------------------------------------------
# Variants-Konfiguration: pro Flaechentyp mehrere Seeds + Noise-Shifts.
# Palette-Shift verschiebt Highlight/Mid/Shadow/AO/Variation leicht in HSV,
# ohne die Basis-Palette-JSON anzufassen - damit bleiben die 5-Nuancen-Rollen
# konsistent und die Varianten wirken kueratiert, nicht chaotisch.
# ---------------------------------------------------------------------------
VARIANTS: Dict[str, List[dict]] = {
    "asphalt": [
        {
            "variant": "main",
            "seed": 1,
            "noise": {"perlin_scale": 12, "voronoi_cells": 72, "crack_count": 22, "oil_spots": 8},
        },
        {
            "variant": "patched",
            "seed": 11,
            "noise": {"perlin_scale": 10, "voronoi_cells": 96, "crack_count": 44, "oil_spots": 22},
            "palette_shift": {"mid": {"dv": -0.03}, "variation": {"dv": -0.05}},
        },
        {
            "variant": "worn",
            "seed": 21,
            "noise": {"perlin_scale": 16, "voronoi_cells": 48, "crack_count": 28, "oil_spots": 12},
            "palette_shift": {"highlight": {"dv": +0.06}, "mid": {"dv": +0.04}, "shadow": {"dv": +0.03}},
        },
    ],
    "pflaster": [
        {"variant": "altstadt", "seed": 2, "pattern_override": {"stone_size": 8, "fugue_width": 2, "offset_per_row": 4}},
        {
            "variant": "grau",
            "seed": 12,
            "pattern_override": {"stone_size": 7, "fugue_width": 2, "offset_per_row": 3},
            "palette_shift": {
                "highlight": {"ds": -0.15, "dv": -0.02},
                "mid":       {"ds": -0.15, "dv": -0.04},
                "shadow":    {"ds": -0.15, "dv": -0.04},
                "ao":        {"ds": -0.15, "dv": -0.04},
                "variation": {"ds": -0.12, "dv": -0.02},
            },
        },
        {
            "variant": "rot",
            "seed": 22,
            "pattern_override": {"stone_size": 8, "fugue_width": 2, "offset_per_row": 4},
            "palette_shift": {
                "highlight": {"dh_deg": -12, "ds": +0.10},
                "mid":       {"dh_deg": -12, "ds": +0.12},
                "shadow":    {"dh_deg": -12, "ds": +0.12},
                "ao":        {"dh_deg": -12, "ds": +0.10},
                "variation": {"dh_deg": -8,  "ds": +0.10},
            },
        },
    ],
    "gras": [
        {
            "variant": "park",
            "seed": 3,
            "noise": {"perlin_scale": 10, "tuft_density": 0.030, "dirt_spots": 18, "loewenzahn_density": 0.0010},
        },
        {
            "variant": "trocken",
            "seed": 13,
            "noise": {"perlin_scale": 10, "tuft_density": 0.014, "dirt_spots": 48, "loewenzahn_density": 0.0004},
            "palette_shift": {
                "highlight": {"dh_deg": +12, "ds": -0.15, "dv": +0.05},
                "mid":       {"dh_deg": +15, "ds": -0.18, "dv": +0.05},
                "shadow":    {"dh_deg": +15, "ds": -0.18, "dv": +0.02},
                "ao":        {"dh_deg": +10, "ds": -0.15},
                "variation": {"dh_deg": +12, "ds": -0.05, "dv": +0.10},
            },
        },
        {
            "variant": "wild",
            "seed": 23,
            "noise": {"perlin_scale": 14, "tuft_density": 0.045, "dirt_spots": 10, "loewenzahn_density": 0.0030},
        },
    ],
    "water": [
        {
            # Foerde (Flensburg): tiefes Marine-Blau, breite Wellenkaemme,
            # dezente Glint-Pixel. Kein Palette-Shift (JSON ist Flensburg-Default).
            "variant": "foerde",
            "seed": 4,
            "noise": {"perlin_scale": 10, "wave_rows": 24, "wave_amplitude": 3,
                      "foam_density": 0.0009, "glint_density": 0.0022, "algae_spots": 14},
        },
        {
            # Kanal (Rendsburg): etwas dunkler, mehr Gruenstich (trueber Kanal).
            # Mid-Hue um -6 Grad Richtung Cyan/Gruen, Variation staerker Richtung Alge.
            "variant": "kanal",
            "seed": 14,
            "noise": {"perlin_scale": 12, "wave_rows": 20, "wave_amplitude": 2,
                      "foam_density": 0.0006, "glint_density": 0.0014, "algae_spots": 28},
            "palette_shift": {
                "highlight": {"dh_deg": -4,  "ds": +0.05, "dv": -0.03},
                "mid":       {"dh_deg": -6,  "ds": +0.08, "dv": -0.04},
                "shadow":    {"dh_deg": -6,  "ds": +0.08, "dv": -0.04},
                "ao":        {"dh_deg": -4,  "ds": +0.06, "dv": -0.03},
                "variation": {"dh_deg": -12, "ds": +0.12, "dv": -0.04},
            },
        },
        {
            # Hafenbecken (Flensburg Hafen): leichte Oelfilm-Variation,
            # weniger Glanz (abgeschirmt vom Hafenbecken).
            "variant": "hafen",
            "seed": 24,
            "noise": {"perlin_scale": 8, "wave_rows": 32, "wave_amplitude": 2,
                      "foam_density": 0.0004, "glint_density": 0.0010, "algae_spots": 22},
            "palette_shift": {
                "highlight": {"dv": -0.04},
                "mid":       {"dv": -0.03},
                "shadow":    {"dv": -0.02},
                "variation": {"dh_deg": +20, "ds": -0.10, "dv": +0.05},
            },
        },
    ],
    "beton": [
        {
            # Buergersteig-Beton: hellgrau, vereinzelte Spalls+Risse.
            "variant": "buerger",
            "seed": 5,
            "noise": {"perlin_scale": 14, "spall_count": 18, "crack_count": 12,
                      "rust_spots": 6, "stain_spots": 10},
        },
        {
            # Platz / ZOB-Beton: gedunkelter, mehr Flecken (Oelspuren vom Bus).
            "variant": "platz",
            "seed": 15,
            "noise": {"perlin_scale": 12, "spall_count": 12, "crack_count": 20,
                      "rust_spots": 10, "stain_spots": 24},
            "palette_shift": {
                "highlight": {"dv": -0.04},
                "mid":       {"dv": -0.04},
                "shadow":    {"dv": -0.03},
            },
        },
    ],
}

# Fester gelber Ton fuer den "1 gelber Loewenzahn-Pixel" (Agenda-Pflicht).
LOEWENZAHN_RGB = (232, 184, 32)  # 0xe8b820


# ---------------------------------------------------------------------------
# Farben: Hex-Strings <-> RGB-Arrays + HSV-Shift
# ---------------------------------------------------------------------------
def hex_to_rgb(h: str) -> Tuple[int, int, int]:
    h = h.lower().lstrip("#").removeprefix("0x")
    return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)


def shift_rgb(rgb: Tuple[int, int, int], dh_deg: float = 0.0,
              ds: float = 0.0, dv: float = 0.0) -> Tuple[int, int, int]:
    r, g, b = [c / 255 for c in rgb]
    h, s, v = colorsys.rgb_to_hsv(r, g, b)
    h = (h + dh_deg / 360.0) % 1.0
    s = max(0.0, min(1.0, s + ds))
    v = max(0.0, min(1.0, v + dv))
    r2, g2, b2 = colorsys.hsv_to_rgb(h, s, v)
    return int(r2 * 255), int(g2 * 255), int(b2 * 255)


def shift_hue(rgb: Tuple[int, int, int], degrees: float) -> Tuple[int, int, int]:
    return shift_rgb(rgb, dh_deg=degrees)


# ---------------------------------------------------------------------------
# Tilebarer Perlin-Noise
# ---------------------------------------------------------------------------
def _fade(t: np.ndarray) -> np.ndarray:
    return t * t * t * (t * (t * 6 - 15) + 10)


def tileable_perlin(size: int, scale: int, seed: int = 0) -> np.ndarray:
    """Erzeugt ein ``size x size`` Perlin-Feld, nahtlos auf scale-Raster."""
    rng = np.random.default_rng(seed)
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
    out = (out - out.min()) / (out.max() - out.min() + 1e-9)
    return out


def tileable_voronoi(size: int, cells: int, seed: int = 0) -> Tuple[np.ndarray, np.ndarray]:
    """Nahtloses Voronoi-Feld. Gibt (distanz, zellen-id) zurueck.

    In Chunks berechnet, damit das Zwischen-Array selbst bei 256x256 Pixeln
    und 72 Zellen (648 gekachelte Punkte) nicht ins GiB-RAM wandert.
    """
    rng = np.random.default_rng(seed)
    pts = rng.random((cells, 2)) * size
    tiled = []
    for dx in (-size, 0, size):
        for dy in (-size, 0, size):
            tiled.append(pts + (dx, dy))
    tiled_pts = np.vstack(tiled).astype(np.float32)
    ids = np.tile(np.arange(cells, dtype=np.int32), 9)

    cell_id = np.empty((size, size), dtype=np.int32)
    cell_dist = np.empty((size, size), dtype=np.float32)
    # Zeilen-Chunk so waehlen, dass das Zwischenarray unter ~64 MiB bleibt.
    # (chunk * size * cells_total * 2 Koordinaten * 4 Byte float32)
    max_bytes = 64 * 1024 * 1024
    bytes_per_row = size * tiled_pts.shape[0] * 2 * 4
    chunk = max(1, min(size, max_bytes // max(1, bytes_per_row)))
    for y0 in range(0, size, chunk):
        y1 = min(size, y0 + chunk)
        ys, xs = np.mgrid[y0:y1, 0:size]
        coords = np.stack([xs, ys], axis=-1).reshape(-1, 2).astype(np.float32)
        diff = coords[:, None, :] - tiled_pts[None, :, :]
        d2 = (diff * diff).sum(axis=-1)
        nearest = np.argmin(d2, axis=1)
        cell_id[y0:y1, :] = ids[nearest].reshape(y1 - y0, size)
        cell_dist[y0:y1, :] = np.sqrt(d2[np.arange(len(coords)), nearest]).reshape(y1 - y0, size)
    return cell_dist, cell_id


# ---------------------------------------------------------------------------
# Palette laden + optional Palette-Shift fuer eine Variante anwenden
# ---------------------------------------------------------------------------
def load_palette(name: str) -> dict:
    path = TEX_DIR / f"{name}_palette.json"
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def nuances_for_variant(base_pal: dict, variant_spec: dict) -> Dict[str, np.ndarray]:
    nuances_hex = dict(base_pal["nuances"])
    shift = variant_spec.get("palette_shift", {})
    out: Dict[str, np.ndarray] = {}
    for role, hex_val in nuances_hex.items():
        rgb = hex_to_rgb(hex_val)
        if role in shift:
            s = shift[role]
            rgb = shift_rgb(rgb, s.get("dh_deg", 0.0), s.get("ds", 0.0), s.get("dv", 0.0))
        out[role] = np.array(rgb, dtype=np.float32)
    return out


# ---------------------------------------------------------------------------
# Einzelne Texturen
# ---------------------------------------------------------------------------
def make_asphalt(variant_spec: dict, size: int = TILE_SIZE) -> Image.Image:
    base_pal = load_palette("asphalt")
    n = {**base_pal.get("noise", {}), **variant_spec.get("noise", {})}
    nuances = nuances_for_variant(base_pal, variant_spec)
    seed = int(variant_spec["seed"])

    perlin = tileable_perlin(size, int(n.get("perlin_scale", 12)), seed)
    vdist, vid = tileable_voronoi(size, int(n.get("voronoi_cells", 72)), seed + 1)
    rng = np.random.default_rng(seed + 2)
    cell_shift = rng.uniform(-0.12, 0.12, size=int(n.get("voronoi_cells", 72)))

    # Vektorisierte Grundflaeche: Perlin + Cell-Shift bestimmen die Zone
    t = perlin + cell_shift[vid] * 0.5
    t = np.clip(t, 0.0, 1.0)
    img = np.empty((size, size, 3), dtype=np.float32)
    zones = np.digitize(t, [0.2, 0.45, 0.75])
    img[zones == 0] = nuances["ao"]
    img[zones == 1] = nuances["shadow"]
    img[zones == 2] = nuances["mid"]
    img[zones == 3] = nuances["highlight"]

    # Risse (AO-Linien)
    for _ in range(int(n.get("crack_count", 22))):
        cx = int(rng.integers(0, size))
        cy = int(rng.integers(0, size))
        length = int(rng.integers(8, 24))
        angle = float(rng.uniform(0, 2 * math.pi))
        for step in range(length):
            px = int((cx + math.cos(angle) * step) % size)
            py = int((cy + math.sin(angle) * step) % size)
            img[py, px] = nuances["ao"]

    # Oelflecken (Variation-Farbton, kreisfoermig)
    for _ in range(int(n.get("oil_spots", 8))):
        cx = int(rng.integers(0, size))
        cy = int(rng.integers(0, size))
        r = int(rng.integers(4, 9))
        for dy in range(-r, r + 1):
            for dx in range(-r, r + 1):
                if dx * dx + dy * dy <= r * r:
                    px = (cx + dx) % size
                    py = (cy + dy) % size
                    img[py, px] = nuances["variation"]

    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8), mode="RGB")


def make_pflaster(variant_spec: dict, size: int = TILE_SIZE) -> Image.Image:
    base_pal = load_palette("pflaster")
    pattern = {**base_pal.get("pattern", {}), **variant_spec.get("pattern_override", {})}
    nuances = nuances_for_variant(base_pal, variant_spec)
    seed = int(variant_spec["seed"])

    stone = int(pattern.get("stone_size", 8))
    fugue = int(pattern.get("fugue_width", 2))
    offset_per_row = int(pattern.get("offset_per_row", 4))
    jitter_hue = float(pattern.get("jitter_hue", 7))

    rng = np.random.default_rng(seed)
    stride = stone + fugue
    img = np.zeros((size, size, 3), dtype=np.float32)
    img[:, :] = nuances["ao"]  # Fugen-Grund

    # Basis-Mid als RGB-Tupel fuer Hue-Jitter (nach optionalem palette_shift)
    base_rgb = tuple(int(c) for c in nuances["mid"].tolist())

    rows = size // stride + 2
    cols = size // stride + 2
    for ry in range(rows):
        for rx in range(cols):
            offset = (ry * offset_per_row) % stride
            sx = (rx * stride + offset) % size
            sy = (ry * stride) % size
            shifted = np.array(
                shift_hue(base_rgb, float(rng.uniform(-jitter_hue, jitter_hue))),
                dtype=np.float32,
            )
            for dy in range(stone):
                for dx in range(stone):
                    img[(sy + dy) % size, (sx + dx) % size] = shifted
            # Oberkante highlight
            for dx in range(stone):
                img[sy % size, (sx + dx) % size] = nuances["highlight"]
            # Ecke unten rechts shadow
            img[(sy + stone - 1) % size, (sx + stone - 1) % size] = nuances["shadow"]
            if rng.random() < 0.18:
                dx = int(rng.integers(0, stone))
                dy = int(rng.integers(0, stone))
                img[(sy + dy) % size, (sx + dx) % size] = nuances["variation"]

    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8), mode="RGB")


def make_gras(variant_spec: dict, size: int = TILE_SIZE) -> Image.Image:
    base_pal = load_palette("gras")
    n = {**base_pal.get("noise", {}), **variant_spec.get("noise", {})}
    nuances = nuances_for_variant(base_pal, variant_spec)
    seed = int(variant_spec["seed"])

    perlin = tileable_perlin(size, int(n.get("perlin_scale", 10)), seed)
    img = np.empty((size, size, 3), dtype=np.float32)
    zones = np.digitize(perlin, [0.2, 0.5, 0.82])
    img[zones == 0] = nuances["ao"]
    img[zones == 1] = nuances["shadow"]
    img[zones == 2] = nuances["mid"]
    img[zones == 3] = nuances["highlight"]

    rng = np.random.default_rng(seed + 10)
    n_tufts = int(size * size * float(n.get("tuft_density", 0.03)))
    for _ in range(n_tufts):
        x = int(rng.integers(0, size))
        y = int(rng.integers(0, size))
        img[y, x] = nuances["highlight"]

    # Erdflecken (Variation-Farbton)
    for _ in range(int(n.get("dirt_spots", 18))):
        cx = int(rng.integers(0, size))
        cy = int(rng.integers(0, size))
        r = int(rng.integers(1, 4))
        for dy in range(-r, r + 1):
            for dx in range(-r, r + 1):
                if dx * dx + dy * dy <= r * r:
                    px = (cx + dx) % size
                    py = (cy + dy) % size
                    img[py, px] = nuances["variation"]

    # Loewenzahn: kraeftig gelbe Einzelpixel, deterministisch dicht
    loewenzahn = np.array(LOEWENZAHN_RGB, dtype=np.float32)
    n_loewenzahn = max(1, int(size * size * float(n.get("loewenzahn_density", 0.001))))
    for _ in range(n_loewenzahn):
        x = int(rng.integers(0, size))
        y = int(rng.integers(0, size))
        img[y, x] = loewenzahn

    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8), mode="RGB")


def make_water(variant_spec: dict, size: int = TILE_SIZE) -> Image.Image:
    """Nahtloses Wasser mit 5-Nuancen-Pflicht + Foam (6. Ton).

    Pipeline:
      1. Grundflaeche: Perlin-Noise bestimmt pro Pixel die Nuance (AO/Sh/Mid/Hi).
      2. Horizontale Wellenlinien (wave_rows): jede Reihe wird um
         wave_amplitude px vertikal versetzt und mit Hi uebermalt - ergibt
         den typischen Wellenkamm-Look.
      3. Schaumkamm-Pixel (foam_density): Einzel-Pixel in waterFoam-Weiss
         direkt auf den Wellenkaemmen.
      4. Glint-Pixel (glint_density): einzelne Hi-Pixel ueber der Flaeche
         als Sonnenreflexe.
      5. Algen-/Oelfilm-Flecken (algae_spots): kleine Variation-Patches
         als Ton-Variation.
    """
    base_pal = load_palette("water")
    n = {**base_pal.get("noise", {}), **variant_spec.get("noise", {})}
    nuances = nuances_for_variant(base_pal, variant_spec)
    seed = int(variant_spec["seed"])
    foam_hex = base_pal.get("foam", "0xa8c8d8")
    foam_rgb = np.array(hex_to_rgb(foam_hex), dtype=np.float32)

    # 1) Grundflaeche aus Perlin-Zonen
    perlin = tileable_perlin(size, int(n.get("perlin_scale", 10)), seed)
    img = np.empty((size, size, 3), dtype=np.float32)
    zones = np.digitize(perlin, [0.22, 0.5, 0.78])
    img[zones == 0] = nuances["ao"]
    img[zones == 1] = nuances["shadow"]
    img[zones == 2] = nuances["mid"]
    img[zones == 3] = nuances["highlight"]

    rng = np.random.default_rng(seed + 100)

    # 2) Horizontale Wellenkaemme: wellenartige Linien, tilebar
    wave_rows = max(1, int(n.get("wave_rows", 24)))
    amp = max(0, int(n.get("wave_amplitude", 3)))
    row_stride = size // wave_rows
    hi = nuances["highlight"]
    for r in range(wave_rows):
        base_y = r * row_stride
        # Sinusphase pro Reihe variiert leicht, damit die Kaemme nicht parallel laufen
        phase = float(rng.uniform(0, 2 * math.pi))
        freq = float(rng.uniform(1.0, 2.0))  # 1-2 Wellen pro Breite
        for x in range(size):
            y = base_y + int(round(amp * math.sin(2 * math.pi * freq * x / size + phase)))
            y = y % size
            img[y, x] = hi

    # 3) Schaumkamm-Pixel direkt auf Wellenkaemmen (deterministisch gestreut)
    n_foam = max(0, int(size * size * float(n.get("foam_density", 0.0009))))
    for _ in range(n_foam):
        x = int(rng.integers(0, size))
        y = int(rng.integers(0, size))
        img[y, x] = foam_rgb
        # 1-Pixel-Nachbarschaft fuer sichtbare Schaumkoepfe
        if rng.random() < 0.4:
            img[y, (x + 1) % size] = foam_rgb

    # 4) Glint-Pixel (einzelne Sonnenreflexe)
    n_glint = max(0, int(size * size * float(n.get("glint_density", 0.0022))))
    for _ in range(n_glint):
        x = int(rng.integers(0, size))
        y = int(rng.integers(0, size))
        img[y, x] = hi

    # 5) Algen-/Oelfilm-Flecken als Variation (kleine kreisfoermige Patches)
    for _ in range(int(n.get("algae_spots", 14))):
        cx = int(rng.integers(0, size))
        cy = int(rng.integers(0, size))
        r = int(rng.integers(2, 5))
        for dy in range(-r, r + 1):
            for dx in range(-r, r + 1):
                if dx * dx + dy * dy <= r * r:
                    px = (cx + dx) % size
                    py = (cy + dy) % size
                    img[py, px] = nuances["variation"]

    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8), mode="RGB")


def make_beton(variant_spec: dict, size: int = TILE_SIZE) -> Image.Image:
    """Nahtloser Beton/Platten-Ton mit Spalls + Rissen + Flecken.

    Pipeline:
      1. Grundflaeche aus Perlin (Mid/Sh/Hi-Zonen, kein AO als Flaeche -
         AO nur an Spalls und Rissen).
      2. Spalls (Abplatzungen): kleine kreisfoermige AO-Flecken mit Shadow-Rand.
      3. Risse: duenne AO-Linien mit kurzer Laenge.
      4. Rost-Flecken (Variation-Farbton, Hue +20 Grad Richtung Ocker).
      5. Oelflecken (Shadow-Ton, ovale Flecken).
    """
    base_pal = load_palette("beton")
    n = {**base_pal.get("noise", {}), **variant_spec.get("noise", {})}
    nuances = nuances_for_variant(base_pal, variant_spec)
    seed = int(variant_spec["seed"])

    # 1) Grundflaeche
    perlin = tileable_perlin(size, int(n.get("perlin_scale", 14)), seed)
    img = np.empty((size, size, 3), dtype=np.float32)
    zones = np.digitize(perlin, [0.25, 0.55, 0.82])
    img[zones == 0] = nuances["shadow"]
    img[zones == 1] = nuances["mid"]
    img[zones == 2] = nuances["highlight"]
    img[zones == 3] = nuances["highlight"]  # Spitzlichter ebenfalls Hi

    rng = np.random.default_rng(seed + 50)

    # 2) Spalls (Abplatzungen): kleine AO-Flecken mit Shadow-Rand
    for _ in range(int(n.get("spall_count", 18))):
        cx = int(rng.integers(0, size))
        cy = int(rng.integers(0, size))
        r = int(rng.integers(2, 5))
        for dy in range(-r, r + 1):
            for dx in range(-r, r + 1):
                d2 = dx * dx + dy * dy
                if d2 <= r * r:
                    px = (cx + dx) % size
                    py = (cy + dy) % size
                    if d2 <= (r - 1) * (r - 1):
                        img[py, px] = nuances["ao"]
                    else:
                        img[py, px] = nuances["shadow"]

    # 3) Risse (duenne AO-Linien)
    for _ in range(int(n.get("crack_count", 12))):
        cx = int(rng.integers(0, size))
        cy = int(rng.integers(0, size))
        length = int(rng.integers(6, 18))
        angle = float(rng.uniform(0, 2 * math.pi))
        for step in range(length):
            px = int((cx + math.cos(angle) * step) % size)
            py = int((cy + math.sin(angle) * step) % size)
            img[py, px] = nuances["ao"]

    # 4) Rost-Flecken als Variation (Hue um +20 Grad Richtung Ocker)
    rust = np.array(
        shift_rgb(tuple(int(c) for c in nuances["variation"].tolist()), dh_deg=20.0, ds=+0.15),
        dtype=np.float32,
    )
    for _ in range(int(n.get("rust_spots", 6))):
        cx = int(rng.integers(0, size))
        cy = int(rng.integers(0, size))
        r = int(rng.integers(2, 4))
        for dy in range(-r, r + 1):
            for dx in range(-r, r + 1):
                if dx * dx + dy * dy <= r * r:
                    img[(cy + dy) % size, (cx + dx) % size] = rust

    # 5) Oelflecken (Shadow-Ton, flache Ovale)
    for _ in range(int(n.get("stain_spots", 10))):
        cx = int(rng.integers(0, size))
        cy = int(rng.integers(0, size))
        rx = int(rng.integers(3, 7))
        ry = max(2, rx // 2)
        for dy in range(-ry, ry + 1):
            for dx in range(-rx, rx + 1):
                if (dx * dx) / (rx * rx) + (dy * dy) / (ry * ry) <= 1.0:
                    img[(cy + dy) % size, (cx + dx) % size] = nuances["shadow"]

    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8), mode="RGB")


# ---------------------------------------------------------------------------
# Entry
# ---------------------------------------------------------------------------
BUILDERS = {
    "asphalt":  make_asphalt,
    "pflaster": make_pflaster,
    "gras":     make_gras,
    "water":    make_water,
    "beton":    make_beton,
}


def build_manifest() -> dict:
    """Schreibt data/textures/manifest.json mit allen Varianten.

    Die JS-Seite liest diese Datei im BootScene, um alle Texturen per
    ``this.load.image`` dynamisch zu preloaden. Kommen neue Varianten
    hinzu, reicht ein weiterer Lauf von ``textures.py``.
    """
    manifest: Dict[str, List[dict]] = {"textures": []}
    for name, specs in VARIANTS.items():
        for spec in specs:
            manifest["textures"].append({
                "kind":    name,
                "variant": spec["variant"],
                "file":    f"{name}_{spec['variant']}.png",
                "size":    TILE_SIZE,
                "seed":    int(spec["seed"]),
            })
    out = TEX_DIR / "manifest.json"
    out.write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
    return manifest


def main() -> None:
    TEX_DIR.mkdir(parents=True, exist_ok=True)
    for name, specs in VARIANTS.items():
        fn = BUILDERS[name]
        for spec in specs:
            variant = spec["variant"]
            print(f"[textures] baue {name}_{variant} ({TILE_SIZE}x{TILE_SIZE}) ...")
            img = fn(spec)
            out = TEX_DIR / f"{name}_{variant}.png"
            img.save(out, "PNG")
            print(f"  -> {out.relative_to(TEX_DIR.parent.parent)} ({out.stat().st_size // 1024} KiB)")
    manifest = build_manifest()
    print(f"[textures] manifest: {len(manifest['textures'])} Eintraege -> {TEX_DIR / 'manifest.json'}")


if __name__ == "__main__":
    main()
