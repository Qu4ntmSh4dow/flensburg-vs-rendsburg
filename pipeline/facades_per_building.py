"""Pro-Haus-Fassaden-Varianten-Generator ueber Perlin-Seeds.

Zweck
-----
Die Datei ``facades.py`` erzeugt pro Palette-Variante (``fl_backstein_warm_01``,
``rd_backstein_grau_01`` usw.) eine einzige kachelbare Fassaden-Textur. Fuer
Pennergame-Look reicht das nicht: eine Stadtzeile mit 10 Backsteinhaeusern
wirkt flach, weil alle Haeuser dieselbe Noise-Variation tragen. Dieses Skript
klont jede Basis-Palette in ``sub_per_base`` Haus-Varianten mit jeweils

* eigenem Perlin-Seed ``base_seed * 1000 + sub_idx * 7919``,
* leicht variiertem ``perlin_scale`` (feinere/groebere Noise),
* leicht variiertem ``perlin_amp`` (schwaechere/staerkere Verschmutzung),
* eigener ``moss_bottom``- und ``weathering``-Intensitaet,
* eigenem ``brick_h``/``row_offset_px`` (Ziegel-Raster leicht gedreht),
* Hue-Shift auf die Variation-Farbe (Mauer-Pigment-Unterschiede).

Die Fuenf-Pflicht-Nuancen (Highlight, Mid, Shadow, AO, Variation) plus Mortar
bleiben aus der Basis-Palette erhalten. Perlin veraendert nur Luminanz/Hue
pro Haus, nicht die Grundfarbpalette. Dadurch bleibt die Pennergame-Stadt-
silhouette geschlossen, aber jedes Haus traegt einen anderen Schmutz-Film,
Riss, Moos-Saum.

Ausgabe
-------
``data/facades/per_building/<base_id>_hXX.png`` fuer jedes Haus-PNG und

* ``facades_per_building_atlas.png``  (ein Atlas pro Stadt-Palette bzw. global
  je nach ``--mode``),
* ``facades_per_building_atlas.json`` (Frame-Mapping Phaser-kompatibel),
* ``facades_per_building_meta.json``  (Spiegel fuer index.html-Code:
  Liste aller erzeugten Haus-Varianten mit Base-Palette, Hex-Mid-Farbe und
  Flag, in welchem Pool (FL/RD/SHOP/FACHWERK) sie landen).

Aufruf
------
::

    cd pipeline
    pip install -r requirements.txt
    python facades_per_building.py --sub 4

Mit ``--sub N`` erzeugt der Lauf ``N`` Haus-Varianten pro Basis-Palette.
Default ist 4 (= 64 PNG-Dateien bei 16 Basis-Paletten).

Die Pipeline ist **optional**. Der Browser laedt im Fallback weiter die
prozedurale Phaser-Wand-Farbe aus ``FACADE_VARIANTS_FL/RD`` in ``index.html``.
"""
from __future__ import annotations

import argparse
import colorsys
import json
import math
import time
from pathlib import Path
from typing import Dict, List, Tuple

import numpy as np
from PIL import Image

FACADES_DIR = Path(__file__).resolve().parent.parent / "data" / "facades"
PALETTE_PATH = FACADES_DIR / "facades_palette.json"
OUT_DIR = FACADES_DIR / "per_building"


# ---------------------------------------------------------------------------
# Farb-Helfer (vektorisiert wo moeglich)
# ---------------------------------------------------------------------------
def hex_to_rgb(h: str) -> Tuple[int, int, int]:
    h = h.lower().lstrip("#").removeprefix("0x")
    return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)


def rgb_to_hsv_np(rgb: np.ndarray) -> np.ndarray:
    """RGB-Array (H x W x 3, uint8) -> HSV-Array (H x W x 3, float32 in [0,1])."""
    r = rgb[..., 0].astype(np.float32) / 255.0
    g = rgb[..., 1].astype(np.float32) / 255.0
    b = rgb[..., 2].astype(np.float32) / 255.0
    maxc = np.maximum(np.maximum(r, g), b)
    minc = np.minimum(np.minimum(r, g), b)
    v = maxc
    delta = maxc - minc
    s = np.where(maxc > 0, delta / np.maximum(maxc, 1e-8), 0.0)
    rc = np.where(delta > 0, (maxc - r) / np.maximum(delta, 1e-8), 0.0)
    gc = np.where(delta > 0, (maxc - g) / np.maximum(delta, 1e-8), 0.0)
    bc = np.where(delta > 0, (maxc - b) / np.maximum(delta, 1e-8), 0.0)
    h = np.where(r == maxc, bc - gc,
         np.where(g == maxc, 2.0 + rc - bc,
                  4.0 + gc - rc))
    h = (h / 6.0) % 1.0
    return np.stack([h, s, v], axis=-1).astype(np.float32)


def hsv_to_rgb_np(hsv: np.ndarray) -> np.ndarray:
    """HSV-Array (H x W x 3, float32 in [0,1]) -> RGB-Array (H x W x 3, uint8)."""
    h = hsv[..., 0] * 6.0
    s = hsv[..., 1]
    v = hsv[..., 2]
    i = np.floor(h).astype(np.int32)
    f = h - i
    p = v * (1.0 - s)
    q = v * (1.0 - f * s)
    t = v * (1.0 - (1.0 - f) * s)
    i = i % 6
    r = np.choose(i, [v, q, p, p, t, v])
    g = np.choose(i, [t, v, v, q, p, p])
    b = np.choose(i, [p, p, t, v, v, q])
    rgb = np.stack([r, g, b], axis=-1)
    return np.clip(rgb * 255.0, 0, 255).astype(np.uint8)


def shift_lightness_rgb(rgb_tuple: Tuple[int, int, int], delta_pct: float) -> Tuple[int, int, int]:
    r, g, b = [c / 255.0 for c in rgb_tuple]
    h, s, v = colorsys.rgb_to_hsv(r, g, b)
    v = max(0.0, min(1.0, v + delta_pct / 100.0))
    r2, g2, b2 = colorsys.hsv_to_rgb(h, s, v)
    return int(round(r2 * 255)), int(round(g2 * 255)), int(round(b2 * 255))


def shift_hue_rgb(rgb_tuple: Tuple[int, int, int], delta_deg: float) -> Tuple[int, int, int]:
    r, g, b = [c / 255.0 for c in rgb_tuple]
    h, s, v = colorsys.rgb_to_hsv(r, g, b)
    h = (h + delta_deg / 360.0) % 1.0
    r2, g2, b2 = colorsys.hsv_to_rgb(h, s, v)
    return int(round(r2 * 255)), int(round(g2 * 255)), int(round(b2 * 255))


# ---------------------------------------------------------------------------
# Tileable Perlin (vektorisiert, Wrap-Around)
# ---------------------------------------------------------------------------
def tileable_perlin(size: int, cells: int, seed: int) -> np.ndarray:
    """Erzeugt ein periodisches 2D-Perlin-Noise-Feld in [-1, 1]."""
    cells = max(2, int(cells))
    while size % cells != 0:
        cells -= 1
        if cells <= 1:
            cells = 1
            break
    rng = np.random.default_rng(seed)
    angles = rng.uniform(0, 2 * math.pi, size=(cells, cells))
    gx = np.cos(angles)
    gy = np.sin(angles)
    step = size // cells
    local = (np.arange(size) % step) / step
    cell_idx = np.arange(size) // step
    lx, ly = np.meshgrid(local, local, indexing="xy")
    cx, cy = np.meshgrid(cell_idx, cell_idx, indexing="xy")

    def dot(ex, ey, dx, dy):
        gxe = gx[(cy + ey) % cells, (cx + ex) % cells]
        gye = gy[(cy + ey) % cells, (cx + ex) % cells]
        return gxe * dx + gye * dy

    d00 = dot(0, 0, lx,     ly)
    d10 = dot(1, 0, lx - 1, ly)
    d01 = dot(0, 1, lx,     ly - 1)
    d11 = dot(1, 1, lx - 1, ly - 1)
    u = lx * lx * lx * (lx * (lx * 6 - 15) + 10)
    v = ly * ly * ly * (ly * (ly * 6 - 15) + 10)
    x0 = d00 * (1 - u) + d10 * u
    x1 = d01 * (1 - u) + d11 * u
    n = x0 * (1 - v) + x1 * v
    m = np.max(np.abs(n))
    if m > 0:
        n = n / m
    return n.astype(np.float32)


# ---------------------------------------------------------------------------
# Haus-Variante: aus Basis-Palette plus sub_idx eine Haus-Textur bauen
# ---------------------------------------------------------------------------
def build_sub_params(base_variant: Dict, layout: Dict, sub_idx: int) -> Dict:
    """Leite aus Basis-Palette und sub_idx die Pro-Haus-Parameter ab.

    Alle Werte sind deterministisch aus (base_seed, sub_idx). Dadurch
    reproduziert jeder Lauf dieselben PNGs.
    """
    base_seed = int(base_variant["noise_seed"])
    local_rng = np.random.default_rng(base_seed * 1000 + sub_idx * 7919)
    perlin_scale_jitter = float(local_rng.uniform(0.75, 1.35))
    perlin_amp_jitter = float(local_rng.uniform(0.70, 1.45))
    moss_jitter = float(local_rng.uniform(0.60, 1.55))
    weath_jitter = float(local_rng.uniform(0.70, 1.40))
    hue_jitter_deg = float(local_rng.uniform(-9.0, 9.0))
    light_jitter_pct = float(local_rng.uniform(-6.0, 6.0))
    row_offset_choice = int(local_rng.choice([3, 4, 5]))
    brick_h_choice = int(local_rng.choice([3, 4, 5]))
    brick_w_choice = int(local_rng.choice([8, 9, 10]))
    return dict(
        base_variant=base_variant,
        seed=base_seed * 1000 + sub_idx * 7919,
        perlin_scale=float(layout["perlin_scale"]) * perlin_scale_jitter,
        perlin_amp=float(layout["perlin_amp"]) * perlin_amp_jitter,
        moss_bottom=float(base_variant.get("moss_bottom", 0.0)) * moss_jitter,
        weathering=float(base_variant.get("weathering", 0.3)) * weath_jitter,
        hue_jitter_deg=hue_jitter_deg,
        light_jitter_pct=light_jitter_pct,
        row_offset_px=row_offset_choice,
        brick_h=brick_h_choice,
        brick_w=brick_w_choice,
        fugue_px=int(layout["fugue_px"]),
        crack_count=int(layout["crack_count"]),
        crack_amp_px=int(layout["crack_amp_px"]),
        variation_spots_per_tile=int(layout["variation_spots_per_tile"]),
        variation_spot_min_px=int(layout["variation_spot_min_px"]),
        variation_spot_max_px=int(layout["variation_spot_max_px"]),
        corner_ao_px=int(layout["corner_ao_px"]),
        sub_idx=sub_idx,
    )


def render_house_texture(params: Dict, size: int) -> np.ndarray:
    """Erzeugt eine nahtlos kachelbare 128x128-Fassaden-Textur.

    Pipeline (Pflicht-5-Nuancen-Hi/Mid/Sh/AO/Var pro Flaeche, feines
    Pixel-Raster laut Baustein-Spec):

    1. Mid-Flaeche
    2. Perlin-Luminanz-Modulation per HSV (Pro-Haus-Seed)
    3. Pro-Haus-Hue-Shift auf die Variation-Farbe
    4. Backstein-Raster mit Hue/Lightness-Jitter pro Stein
       (Hi-Pixel Oberkante, Sh-Pixel Unterkante, Mortar rechts/unten)
    5. Verwitterungs-Flecken (Blue-Noise aus Variation-Farbe)
    6. Risse (zittrige Linien aus AO-Farbe)
    7. Moos-Saum unten
    8. Fugen-Kreuzungs-AO (dunklerer Pixel auf jedem Backstein-Eck)
    9. Ecken-Wrap-AO (sanfter Rand damit TileSprite diskret bleibt)
    """
    rng = np.random.default_rng(params["seed"])
    base_pal = {k: hex_to_rgb(v) for k, v in params["base_variant"]["palette"].items()}
    # 3) Pro-Haus-Hue-Shift der Variation-Farbe und leichter Light-Shift der Mid-Farbe
    varcol = shift_hue_rgb(base_pal["variation"], params["hue_jitter_deg"])
    midcol = shift_lightness_rgb(base_pal["mid"], params["light_jitter_pct"])
    hi = base_pal["highlight"]
    sh = base_pal["shadow"]
    ao = base_pal["ao"]
    mort = base_pal["mortar"]

    arr = np.zeros((size, size, 3), dtype=np.uint8)
    arr[:, :] = midcol

    # 2) Perlin: scale -> Zellen pro Seite (groessere Zahl = feinere Noise)
    cells = max(2, int(round(size * params["perlin_scale"])))
    noise = tileable_perlin(size, cells, seed=params["seed"] * 7 + 3)
    hsv = rgb_to_hsv_np(arr)
    delta_v = noise * (params["perlin_amp"] / 100.0)
    hsv[..., 2] = np.clip(hsv[..., 2] + delta_v, 0.0, 1.0)
    arr = hsv_to_rgb_np(hsv)

    bw = int(params["brick_w"])
    bh = int(params["brick_h"])
    fug = int(params["fugue_px"])
    roff = int(params["row_offset_px"])

    # 4) Backstein-Raster. Einzelne Ziegel werden mit numpy-Slices
    # geschrieben. Wrap-Around per Modulo.
    rows = (size // (bh + fug)) + 2
    cols = (size // (bw + fug)) + 2
    for r_i in range(rows):
        y0 = r_i * (bh + fug)
        offset = (r_i * roff) % (bw + fug)
        for c_i in range(cols):
            x0 = c_i * (bw + fug) - offset
            hue_jit = (rng.random() - 0.5) * 14.0
            light_jit = (rng.random() - 0.5) * 18.0
            r_col, g_col, b_col = midcol
            r_col, g_col, b_col = shift_hue_rgb((r_col, g_col, b_col), hue_jit)
            r_col, g_col, b_col = shift_lightness_rgb((r_col, g_col, b_col), light_jit)
            # Stein-Rechteck
            for dy in range(bh):
                yy = (y0 + dy) % size
                for dx in range(bw):
                    xx = (x0 + dx) % size
                    arr[yy, xx] = (r_col, g_col, b_col)
            # Hi-Oberkante
            for dx in range(bw):
                arr[y0 % size, (x0 + dx) % size] = hi
            # Sh-Unterkante
            for dx in range(bw):
                arr[(y0 + bh - 1) % size, (x0 + dx) % size] = sh
            # Mortar rechts + unten
            for dy in range(bh):
                arr[(y0 + dy) % size, (x0 + bw) % size] = mort
            for dx in range(bw + fug):
                arr[(y0 + bh) % size, (x0 + dx) % size] = mort

    # 5) Verwitterungs-Flecken (Variation + leichter Hue-Shift pro Fleck)
    spot_count = int(params["variation_spots_per_tile"] + int(params["weathering"] * 24))
    min_px = int(params["variation_spot_min_px"])
    max_px = int(params["variation_spot_max_px"])
    for _ in range(spot_count):
        cx = int(rng.integers(0, size))
        cy = int(rng.integers(0, size))
        sw = int(rng.integers(min_px, max_px + 1))
        shp = int(rng.integers(min_px, max_px + 1))
        vr, vg, vb = shift_hue_rgb(varcol, (rng.random() - 0.5) * 20.0)
        for dy in range(shp):
            for dx in range(sw):
                arr[(cy + dy) % size, (cx + dx) % size] = (vr, vg, vb)

    # 6) Risse: zittrige AO-Linien
    crack_count = int(params["crack_count"])
    amp = int(params["crack_amp_px"])
    for _ in range(crack_count):
        x = int(rng.integers(0, size))
        y = int(rng.integers(0, size))
        length = int(size // 2 + rng.integers(0, size // 2))
        dir_x = int(rng.choice([-1, 1]))
        for _step in range(length):
            arr[y % size, x % size] = ao
            x += dir_x
            if rng.random() < 0.3:
                y += int(rng.choice([-1, 1]))
            if rng.random() < 0.05 and amp > 0:
                x += int(rng.choice([-1, 1])) * int(rng.integers(0, amp + 1))

    # 7) Moos entlang Unterkante (nahtlos horizontal, verblasst nach oben)
    moss = float(params["moss_bottom"])
    if moss > 0:
        strip_h = int(size * min(0.18, 0.05 + moss * 0.6))
        for yy in range(strip_h):
            density = moss * (yy / max(strip_h, 1)) ** 2
            row_y = (size - 1 - yy) % size
            cells_moss = int(size * density)
            for _ in range(cells_moss):
                xx = int(rng.integers(0, size))
                mr, mg, mb = shift_hue_rgb(varcol, 40.0 + float(rng.integers(-15, 16)))
                arr[row_y, xx] = (mr, mg, mb)

    # 8) Fugen-Kreuzungs-AO: Jeder Backstein-Eckpixel (x % (bw+fug) == 0 UND
    # y % (bh+fug) == 0) bekommt AO-Farbe. Das hebt das Backstein-Raster
    # schaerfer vom Noise ab.
    xs = np.arange(size)
    ys = np.arange(size)
    mod_x = xs % (bw + fug)
    mod_y = ys % (bh + fug)
    mx_mask = (mod_x == 0)
    my_mask = (mod_y == 0)
    # Nur echte Kreuzungen: (mx_mask AND my_mask)
    yy_idx, xx_idx = np.meshgrid(ys, xs, indexing="ij")
    cross_mask = (my_mask[:, None] & mx_mask[None, :])
    arr[cross_mask] = ao

    # 9) Ecken-Wrap-AO: sanfter dunkler Rand an den 4 Wrap-Kanten
    corner_ao_px = int(params["corner_ao_px"])
    if corner_ao_px > 0:
        d = np.minimum(np.minimum(xs[None, :], (size - 1 - xs)[None, :]),
                       np.minimum(ys[:, None], (size - 1 - ys)[:, None]))
        shade = np.where(d < corner_ao_px, 1.0 - (d / corner_ao_px) * 0.5, 1.0)
        shade = shade.astype(np.float32)[..., None]
        arr = np.clip(arr.astype(np.float32) * shade, 0, 255).astype(np.uint8)

    return arr


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------
def pool_for(base_id: str) -> str:
    """Ordne Basis-Palette einem der 4 Haeuser-Pools zu (FL / RD / SHOP / FACHWERK)."""
    if base_id.startswith("fl_") and "putz" not in base_id:
        return "FL"
    if base_id.startswith("fl_putz"):
        return "FL"
    if base_id.startswith("rd_") and "putz" not in base_id:
        return "RD"
    if base_id.startswith("rd_putz"):
        return "RD"
    if base_id.startswith("fachwerk"):
        return "FACHWERK"
    return "SHOP"


def write_atlas(variants: List[Dict], arr_list: List[np.ndarray], size: int, name: str) -> Tuple[Path, Path]:
    cols = len(variants)
    atlas = np.zeros((size, cols * size, 3), dtype=np.uint8)
    frame_map: Dict[str, Dict] = {}
    for i, (v, arr) in enumerate(zip(variants, arr_list)):
        atlas[:, i * size:(i + 1) * size] = arr
        frame_map[v["id"]] = {
            "frame": {"x": i * size, "y": 0, "w": size, "h": size},
            "rotated": False,
            "trimmed": False,
            "spriteSourceSize": {"x": 0, "y": 0, "w": size, "h": size},
            "sourceSize": {"w": size, "h": size},
        }
    atlas_png = FACADES_DIR / f"{name}.png"
    atlas_json = FACADES_DIR / f"{name}.json"
    Image.fromarray(atlas).save(atlas_png)
    atlas_json.write_text(
        json.dumps(
            {
                "frames": frame_map,
                "meta": {
                    "image": f"{name}.png",
                    "size": {"w": cols * size, "h": size},
                    "format": "RGB888",
                    "scale": 1,
                    "app": "pipeline/facades_per_building.py",
                },
            },
            indent=2,
        ),
        encoding="utf-8",
    )
    return atlas_png, atlas_json


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sub", type=int, default=4, help="Haus-Varianten pro Basis-Palette (Default 4)")
    parser.add_argument("--write-pngs", action="store_true",
                        help="Auch Einzel-PNGs pro Haus schreiben (Default nur Atlas)")
    args = parser.parse_args()

    data = json.loads(PALETTE_PATH.read_text(encoding="utf-8"))
    size = int(data["size"])
    layout = data["layout"]
    base_variants: List[Dict] = data["variants"]

    OUT_DIR.mkdir(parents=True, exist_ok=True)

    pools: Dict[str, List[Dict]] = {"FL": [], "RD": [], "SHOP": [], "FACHWERK": []}
    pools_arr: Dict[str, List[np.ndarray]] = {"FL": [], "RD": [], "SHOP": [], "FACHWERK": []}

    t0 = time.perf_counter()
    for base in base_variants:
        base_id = base["id"]
        pool = pool_for(base_id)
        for sub in range(args.sub):
            params = build_sub_params(base, layout, sub)
            arr = render_house_texture(params, size)
            house_id = f"{base_id}_h{sub:02d}"
            variant_meta = {
                "id": house_id,
                "base_id": base_id,
                "pool": pool,
                "noise_seed": params["seed"],
                "perlin_scale": params["perlin_scale"],
                "perlin_amp": params["perlin_amp"],
                "moss_bottom": params["moss_bottom"],
                "weathering": params["weathering"],
                "hue_jitter_deg": params["hue_jitter_deg"],
                "light_jitter_pct": params["light_jitter_pct"],
                "brick_w": params["brick_w"],
                "brick_h": params["brick_h"],
                "row_offset_px": params["row_offset_px"],
                "mid_hex": "0x" + "".join(f"{c:02x}" for c in hex_to_rgb(base["palette"]["mid"])),
            }
            pools[pool].append(variant_meta)
            pools_arr[pool].append(arr)
            if args.write_pngs:
                p = OUT_DIR / f"{house_id}.png"
                Image.fromarray(arr).save(p)
            print(f"[facades_per_building] {house_id:40s} seed={params['seed']:>10d} "
                  f"scale={params['perlin_scale']:.3f} amp={params['perlin_amp']:.1f}")

    # Atlas pro Pool
    meta_atlases: Dict[str, Dict] = {}
    for pool, variants in pools.items():
        if not variants:
            continue
        arrs = pools_arr[pool]
        atlas_png, atlas_json = write_atlas(variants, arrs, size, f"facades_per_building_{pool.lower()}_atlas")
        meta_atlases[pool] = {
            "atlas_png": atlas_png.name,
            "atlas_json": atlas_json.name,
            "count": len(variants),
            "variants": variants,
        }
        print(f"[facades_per_building] pool {pool} -> {atlas_png.name} ({len(variants)} Haeuser)")

    meta_path = FACADES_DIR / "facades_per_building_meta.json"
    meta_path.write_text(
        json.dumps(
            {
                "generated_at": time.strftime("%Y-%m-%dT%H:%M:%S"),
                "size": size,
                "sub_per_base": args.sub,
                "base_palette_count": len(base_variants),
                "total_houses": sum(len(v["variants"]) for v in meta_atlases.values()),
                "pools": meta_atlases,
            },
            indent=2,
        ),
        encoding="utf-8",
    )
    dt = time.perf_counter() - t0
    print(f"[facades_per_building] fertig in {dt:.1f}s -> {meta_path.name}")


if __name__ == "__main__":
    main()
