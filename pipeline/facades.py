"""Fassaden-Textur-Generator fuer Flensburg vs. Rendsburg.

Baut pro Variante aus ``data/facades/facades_palette.json`` eine
nahtlos kachelbare 128x128-Pixel-PNG und schreibt sie in denselben
Ordner. Zusaetzlich wird ein kompakter Atlas ``facades_atlas.png``
geschrieben, der alle Varianten nebeneinander legt - Phaser kann dann
mit ``this.textures.addSpriteSheet(..., { frameWidth: 128, frameHeight: 128 })``
die Frames einzeln adressieren und per ``building_id %% variants.length``
jeder Gebaeudewand eine eindeutige Textur geben.

Pipeline pro Variante (Pennergame-Look):

- Grundfarbe (``mid``) flaechig aufgetragen.
- **Perlin-Noise** gibt grossflaechige Helligkeits-Modulation (Sonne,
  Smog, Regen-Schlieren) auf +/-``perlin_amp`` Luminanz-Prozent.
- **Backstein-Raster**: Ziegelreihen ``brick_h`` hoch, ``brick_w`` breit,
  jede zweite Reihe versetzt um ``row_offset_px``. Fuge ``fugue_px`` in
  der Mortar-Farbe. Jeder Stein bekommt einen zufaelligen Hue-Shift
  und einen Highlight/Shadow-Pixel oben/unten (5-Nuancen-Pflicht).
- **Verwitterungs-Flecken**: ``variation_spots_per_tile`` kleine
  Variation-Pixel-Cluster, verteilt per Blue-Noise, Groesse
  ``variation_spot_min_px``..``variation_spot_max_px``.
- **Risse**: ``crack_count`` duenne, zittrige Linien in AO-Farbe,
  mit Amplitude ``crack_amp_px`` - laufen diagonal ueber die Fuge.
- **Moos unten**: Streifen aus ``variation`` entlang Unterkante,
  Dichte aus ``moss_bottom``. Nahtlos horizontal, verblasst nach oben.
- **Ecken-AO**: dunkleres Keil-Shading in den Ecken fuer Pseudo-3D-
  Fugen, Radius ``corner_ao_px``. Nahtlos horizontal + vertikal.

Alle Noise-Funktionen kacheln (periodisches Perlin-Gitter, Wrap-Around
bei den Flecken), damit die PNGs als Phaser-TileSprite nahtlos
wiederholt werden koennen.

Aufruf::

    cd pipeline
    pip install -r requirements.txt
    python facades.py

Ohne Python: Die Paletten stehen weiterhin im JSON, die Phaser-Side
kann im Fallback die prozedurale Wandfarbe ohne Overlay zeichnen.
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

FACADES_DIR = Path(__file__).resolve().parent.parent / "data" / "facades"
PALETTE_PATH = FACADES_DIR / "facades_palette.json"


# ---------------------------------------------------------------------------
# Farbhelfer
# ---------------------------------------------------------------------------
def hex_to_rgb(h: str) -> Tuple[int, int, int]:
    h = h.lower().lstrip("#").removeprefix("0x")
    return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)


def rgb_to_hsv(rgb: Tuple[int, int, int]) -> Tuple[float, float, float]:
    r, g, b = [c / 255.0 for c in rgb]
    return colorsys.rgb_to_hsv(r, g, b)


def hsv_to_rgb(hsv: Tuple[float, float, float]) -> Tuple[int, int, int]:
    r, g, b = colorsys.hsv_to_rgb(*hsv)
    return int(round(r * 255)), int(round(g * 255)), int(round(b * 255))


def shift_lightness(rgb: Tuple[int, int, int], delta_pct: float) -> Tuple[int, int, int]:
    h, s, v = rgb_to_hsv(rgb)
    v = max(0.0, min(1.0, v + delta_pct / 100.0))
    return hsv_to_rgb((h, s, v))


def shift_hue(rgb: Tuple[int, int, int], delta_deg: float) -> Tuple[int, int, int]:
    h, s, v = rgb_to_hsv(rgb)
    h = (h + delta_deg / 360.0) % 1.0
    return hsv_to_rgb((h, s, v))


# ---------------------------------------------------------------------------
# Tileable Perlin (einfaches Gitter mit Wrap-Around)
# ---------------------------------------------------------------------------
def tileable_perlin(size: int, scale: float, seed: int) -> np.ndarray:
    """Erzeugt ein periodisches 2D-Noise-Feld mit Werten in [-1, 1].

    Benutzt ein Gradient-Gitter, dessen Groesse durch ``size`` teilbar
    ist, damit der Noise nahtlos kachelt.
    """
    # Gitter-Zellen so, dass size ein Vielfaches davon ist.
    cells = max(2, int(round(size * scale)))
    # Finde naechstes Teiler-Paar
    while size % cells != 0:
        cells -= 1
        if cells <= 1:
            cells = 1
            break
    rng = np.random.default_rng(seed)
    # Gradienten auf einem (cells x cells)-Gitter, periodisch
    angles = rng.uniform(0, 2 * math.pi, size=(cells, cells))
    gx = np.cos(angles)
    gy = np.sin(angles)
    step = size // cells
    # Koordinaten innerhalb jeder Zelle
    local = (np.arange(size) % step) / step
    # Zellenindex fuer jeden Pixel
    cell_idx = np.arange(size) // step
    lx, ly = np.meshgrid(local, local, indexing="xy")
    cx, cy = np.meshgrid(cell_idx, cell_idx, indexing="xy")
    # 4 Eckgradienten pro Pixel, wrap-around
    def dot(ex, ey, dx, dy):
        gxe = gx[(cy + ey) % cells, (cx + ex) % cells]
        gye = gy[(cy + ey) % cells, (cx + ex) % cells]
        return gxe * dx + gye * dy

    d00 = dot(0, 0, lx,     ly)
    d10 = dot(1, 0, lx - 1, ly)
    d01 = dot(0, 1, lx,     ly - 1)
    d11 = dot(1, 1, lx - 1, ly - 1)
    # Smootherstep-Interpolation
    u = lx * lx * lx * (lx * (lx * 6 - 15) + 10)
    v = ly * ly * ly * (ly * (ly * 6 - 15) + 10)
    x0 = d00 * (1 - u) + d10 * u
    x1 = d01 * (1 - u) + d11 * u
    n = x0 * (1 - v) + x1 * v
    # Normalisieren
    m = np.max(np.abs(n))
    if m > 0:
        n = n / m
    return n.astype(np.float32)


# ---------------------------------------------------------------------------
# Wrap-safe Pixel-Fuellung (schreibt mit Modulo in das Array)
# ---------------------------------------------------------------------------
def put_pixel_wrap(arr: np.ndarray, x: int, y: int, rgb: Tuple[int, int, int]) -> None:
    size = arr.shape[0]
    arr[y % size, x % size] = rgb


def put_rect_wrap(arr: np.ndarray, x: int, y: int, w: int, h: int, rgb: Tuple[int, int, int]) -> None:
    for dy in range(h):
        for dx in range(w):
            put_pixel_wrap(arr, x + dx, y + dy, rgb)


# ---------------------------------------------------------------------------
# Textur-Rendering pro Variante
# ---------------------------------------------------------------------------
def render_variant(variant: Dict, layout: Dict, size: int) -> np.ndarray:
    pal = {k: hex_to_rgb(v) for k, v in variant["palette"].items()}
    seed = int(variant["noise_seed"])
    rng = random.Random(seed)
    arr = np.zeros((size, size, 3), dtype=np.uint8)

    # 1) Flaeche mit Mid fuellen
    arr[:, :] = pal["mid"]

    # 2) Perlin-Noise auf die Helligkeit legen
    perlin_scale = float(layout["perlin_scale"])
    perlin_amp = float(layout["perlin_amp"])
    noise = tileable_perlin(size, perlin_scale, seed=seed * 7 + 3)
    # Pro Pixel: Lightness-Shift zwischen -perlin_amp% und +perlin_amp%
    hsv_arr = np.zeros((size, size, 3), dtype=np.float32)
    rgb_norm = arr.astype(np.float32) / 255.0
    # Konvertierung in HSV vektorisiert (pil / colorsys) ist langsam - pro Pixel schnell genug
    for y in range(size):
        for x in range(size):
            h, s, v = colorsys.rgb_to_hsv(*rgb_norm[y, x])
            v = max(0.0, min(1.0, v + noise[y, x] * perlin_amp / 100.0))
            r, g, b = colorsys.hsv_to_rgb(h, s, v)
            arr[y, x] = (int(r * 255), int(g * 255), int(b * 255))

    # 3) Backstein-Raster. Jede Reihe versetzt. Jeder Stein mit Hue-Shift.
    bw = int(layout["brick_w"])
    bh = int(layout["brick_h"])
    fugue = int(layout["fugue_px"])
    row_off = int(layout["row_offset_px"])
    rows = (size // (bh + fugue)) + 2
    for row in range(rows):
        y = row * (bh + fugue)
        offset = (row * row_off) % bw
        cols = (size // (bw + fugue)) + 2
        for col in range(cols):
            x = col * (bw + fugue) - offset
            # Stein mit pro-Stein-Farbvariation
            hue_shift = (rng.random() - 0.5) * 14.0  # +/- 7 Grad
            light_shift = (rng.random() - 0.5) * 18.0  # +/- 9 %
            base = pal["mid"]
            r, g, b = shift_hue(base, hue_shift)
            r, g, b = shift_lightness((r, g, b), light_shift)
            # Fuell-Rechteck
            for dy in range(bh):
                for dx in range(bw):
                    put_pixel_wrap(arr, x + dx, y + dy, (r, g, b))
            # Highlight-Pixel oben (1 Pixel breit)
            for dx in range(bw):
                put_pixel_wrap(arr, x + dx, y, pal["highlight"])
            # Shadow-Pixel unten
            for dx in range(bw):
                put_pixel_wrap(arr, x + dx, y + bh - 1, pal["shadow"])
            # Fuge rechts + unten (mortar)
            for dy in range(bh):
                put_pixel_wrap(arr, x + bw, y + dy, pal["mortar"])
            for dx in range(bw + fugue):
                put_pixel_wrap(arr, x + dx, y + bh, pal["mortar"])

    # 4) Verwitterungs-Flecken (Variation-Cluster)
    spot_count = int(layout["variation_spots_per_tile"]) + int(variant.get("weathering", 0) * 24)
    min_px = int(layout["variation_spot_min_px"])
    max_px = int(layout["variation_spot_max_px"])
    for _ in range(spot_count):
        cx = rng.randint(0, size - 1)
        cy = rng.randint(0, size - 1)
        sw = rng.randint(min_px, max_px)
        sh = rng.randint(min_px, max_px)
        # Variation leicht per Hue-Shift verzerren
        vr, vg, vb = shift_hue(pal["variation"], (rng.random() - 0.5) * 20.0)
        put_rect_wrap(arr, cx, cy, sw, sh, (vr, vg, vb))

    # 5) Risse: zittrige AO-Linien
    crack_count = int(layout["crack_count"])
    amp = int(layout["crack_amp_px"])
    for _ in range(crack_count):
        x = rng.randint(0, size - 1)
        y = rng.randint(0, size - 1)
        length = size // 2 + rng.randint(0, size // 2)
        dir_x = rng.choice([-1, 1])
        for step in range(length):
            put_pixel_wrap(arr, x, y, pal["ao"])
            x += dir_x
            if rng.random() < 0.3:
                y += rng.choice([-1, 1])
            if rng.random() < 0.05:
                amp_jitter = rng.choice([-1, 1]) * rng.randint(0, amp)
                x += amp_jitter

    # 6) Moos entlang Unterkante (nahtlos horizontal, verblasst nach oben)
    moss = float(variant.get("moss_bottom", 0))
    if moss > 0:
        strip_h = int(size * min(0.18, 0.05 + moss * 0.6))
        for yy in range(strip_h):
            # Vertikale Dichte: oben weniger, unten mehr
            density = moss * (yy / strip_h) ** 2
            row_y = size - 1 - yy
            cells = int(size * density)
            for _ in range(cells):
                xx = rng.randint(0, size - 1)
                # Moos-Pixel (Variation + leichter Hue nach Gruen)
                mr, mg, mb = shift_hue(pal["variation"], 40.0 + rng.randint(-15, 15))
                put_pixel_wrap(arr, xx, row_y, (mr, mg, mb))

    # 7) Ecken-AO: dunkleres Keil-Shading. Auf allen 4 Ecken (nahtlos)
    corner_ao_px = int(layout["corner_ao_px"])
    for yy in range(size):
        for xx in range(size):
            # Distanz zur naechsten Fuge (3x3 Gitter: links/rechts/oben/unten)
            # Fuer Pseudo-3D nur sanft - wir dunkeln entlang der rechten und
            # unteren Wrap-Kante ab, damit Phaser-TileSprite diskret bleibt.
            edge_w = min(xx % (bw + fugue), (bw + fugue - 1) - (xx % (bw + fugue)))
            edge_h = min(yy % (bh + fugue), (bh + fugue - 1) - (yy % (bh + fugue)))
            if edge_w < 1 and edge_h < 1:
                # Direkt an einer Fugen-Kreuzung: AO-Pixel setzen
                arr[yy, xx] = pal["ao"]
    # Zusaetzlich: Corner-AO entlang Rand als Pseudo-Fassaden-Kanten
    for yy in range(size):
        for xx in range(size):
            # Falloff an den aeusseren 4 Pixel-Reihen (0..3) der Wrap-Kante
            d = min(xx, size - 1 - xx, yy, size - 1 - yy)
            if d < corner_ao_px:
                shade = 1.0 - (d / corner_ao_px) * 0.5
                r, g, b = arr[yy, xx]
                arr[yy, xx] = (int(r * shade), int(g * shade), int(b * shade))

    return arr


# ---------------------------------------------------------------------------
# Atlas + Einzelbilder schreiben
# ---------------------------------------------------------------------------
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
        print(f"[facades] rendere {v['id']}")
        arr = render_variant(v, layout, size)
        p = FACADES_DIR / f"{v['id']}.png"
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

    atlas_png = FACADES_DIR / "facades_atlas.png"
    Image.fromarray(atlas).save(atlas_png)
    out.append(atlas_png)

    atlas_json = FACADES_DIR / "facades_atlas.json"
    atlas_json.write_text(
        json.dumps(
            {
                "frames": frame_map,
                "meta": {
                    "image": "facades_atlas.png",
                    "size": {"w": atlas_w, "h": size},
                    "format": "RGB888",
                    "scale": 1,
                    "app": "pipeline/facades.py",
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
        print(" ->", p.relative_to(FACADES_DIR.parent.parent))
