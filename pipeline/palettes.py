"""Batch-Palette-Generator fuer Flaechentexturen.

Leitet per k-means fuer alle Flaechentypen (asphalt, pflaster, gras)
eine 5-Nuancen-Palette (Highlight, Mid, Shadow, AO, Variation) ab und
schreibt sie als ``data/textures/<kind>_palette.json``. Die Varianten in
``textures.py`` arbeiten dann auf dieser Basis-Palette und schichten nur
noch Noise + Pattern + Variation obendrauf.

Zwei Modi:

* **Satellitenbild-Modus** - ein Satellitenbild pro Flaechentyp (PNG/JPG)
  wird per Mini-k-means in 5 Cluster zerlegt. Die Cluster-Zentroide
  bekommen die Rollen Highlight/Mid/Shadow/AO/Variation nach Luminanz
  und Hue-Abstand zugewiesen.

* **Default-Modus** - ohne Bild wird eine HSV-Basis pro Flaechentyp
  (``DEFAULT_PALETTES``) gewaehlt und die 5 Nuancen werden daraus durch
  festgelegte Value-/Saturation-/Hue-Shifts abgeleitet. Deckt den Fall
  "kein Satellit, aber Grafik soll trotzdem sauber generiert werden".

Aufruf:
    cd pipeline
    python palettes.py                      # Default-Nuancen fuer alles
    python palettes.py --image foo.jpg      # k-means auf einem Bild (ein Kind kann
                                              # mit --kind ausgewaehlt werden)
    python palettes.py --kind gras --image satellit_park.jpg

k-means ist bewusst klein selbst implementiert (numpy-only), damit keine
scikit-learn-Abhaengigkeit noetig wird.
"""
from __future__ import annotations

import argparse
import colorsys
import json
from pathlib import Path
from typing import Dict, Iterable, Optional, Tuple

import numpy as np
from PIL import Image

TEX_DIR = Path(__file__).resolve().parent.parent / "data" / "textures"

# Basis-Mittelton pro Flaechentyp (mid). Highlight/Shadow/AO/Variation werden
# davon per HSV-Shift abgeleitet, wenn kein Satellitenbild vorliegt.
DEFAULT_PALETTES: Dict[str, str] = {
    "asphalt":  "0x232128",
    "pflaster": "0x55523e",
    "gras":     "0x4a5a24",
}

# Noise- und Pattern-Defaults, die die Palette-JSONs tragen. Varianten in
# textures.py duerfen sie ueberschreiben.
DEFAULT_NOISE: Dict[str, dict] = {
    "asphalt":  {"noise":   {"perlin_scale": 12, "voronoi_cells": 72, "crack_count": 22, "oil_spots": 8}},
    "pflaster": {"pattern": {"stone_size": 8, "fugue_width": 2, "offset_per_row": 4, "jitter_hue": 7}},
    "gras":     {"noise":   {"perlin_scale": 10, "tuft_density": 0.030, "dirt_spots": 18, "loewenzahn_density": 0.0010}},
}


# ---------------------------------------------------------------------------
# Hex <-> RGB
# ---------------------------------------------------------------------------
def hex_from_rgb(rgb: Iterable[float]) -> str:
    r, g, b = [int(round(float(v))) for v in rgb]
    return f"0x{max(0, min(255, r)):02x}{max(0, min(255, g)):02x}{max(0, min(255, b)):02x}"


def rgb_from_hex(h: str) -> np.ndarray:
    h = h.lower().lstrip("#").removeprefix("0x")
    return np.array([int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)], dtype=np.float32)


# ---------------------------------------------------------------------------
# Mini k-means (numpy-only, k++-aehnliche Init)
# ---------------------------------------------------------------------------
def kmeans(points: np.ndarray, k: int = 5, iters: int = 30, seed: int = 0) -> np.ndarray:
    """``points`` (N, 3) in [0, 255], liefert (k, 3) Zentroide."""
    rng = np.random.default_rng(seed)
    idx = [int(rng.integers(0, len(points)))]
    for _ in range(k - 1):
        c = points[idx]
        d = np.min(np.linalg.norm(points[:, None] - c[None], axis=-1), axis=1)
        p = d ** 2
        p /= p.sum() + 1e-9
        idx.append(int(rng.choice(len(points), p=p)))
    centroids = points[idx].astype(np.float32)

    for _ in range(iters):
        d = np.linalg.norm(points[:, None] - centroids[None], axis=-1)
        labels = np.argmin(d, axis=1)
        new_centroids = centroids.copy()
        for i in range(k):
            mask = labels == i
            if mask.any():
                new_centroids[i] = points[mask].mean(axis=0)
        if np.allclose(new_centroids, centroids, atol=0.5):
            break
        centroids = new_centroids
    return centroids


# ---------------------------------------------------------------------------
# Zentroide -> 5-Rollen-Palette
# ---------------------------------------------------------------------------
def nuances_from_centroids(centroids: np.ndarray) -> Dict[str, str]:
    """Ordnet 5 k-means-Zentroide den Pflicht-Rollen zu.

    Highlight = hellstes, AO = dunkelstes, Mid = Median.
    Shadow    = das zweite von unten.
    Variation = der Zentroid mit der staerksten Hue-Abweichung zum Mid.
    """
    luminance = centroids.mean(axis=1)
    order = np.argsort(luminance)
    ao = centroids[order[0]]
    shadow = centroids[order[1]]
    mid = centroids[order[len(centroids) // 2]]
    highlight = centroids[order[-1]]

    mid_hue = colorsys.rgb_to_hsv(*(mid / 255.0))[0]
    best_shift = -1.0
    best = int(order[len(centroids) // 2])
    for i, c in enumerate(centroids):
        h = colorsys.rgb_to_hsv(*(c / 255.0))[0]
        shift = min(abs(h - mid_hue), 1 - abs(h - mid_hue))
        if shift > best_shift and i not in (order[0], order[-1]):
            best_shift = shift
            best = i
    variation = centroids[best]

    return {
        "highlight": hex_from_rgb(highlight),
        "mid":       hex_from_rgb(mid),
        "shadow":    hex_from_rgb(shadow),
        "ao":        hex_from_rgb(ao),
        "variation": hex_from_rgb(variation),
    }


def default_nuances(kind: str) -> Dict[str, str]:
    """Fallback-Nuancen ohne Satellitenbild, aus DEFAULT_PALETTES abgeleitet."""
    base = rgb_from_hex(DEFAULT_PALETTES[kind])
    h, s, v = colorsys.rgb_to_hsv(*(base / 255.0))

    def shade(dv: float, ds: float = 0.0, dh_deg: float = 0.0) -> str:
        hh = (h + dh_deg / 360.0) % 1.0
        ss = max(0.0, min(1.0, s + ds))
        vv = max(0.0, min(1.0, v + dv))
        r, g, b = colorsys.hsv_to_rgb(hh, ss, vv)
        return f"0x{int(r*255):02x}{int(g*255):02x}{int(b*255):02x}"

    return {
        "highlight": shade(+0.15, +0.05),
        "mid":       DEFAULT_PALETTES[kind],
        "shadow":    shade(-0.15),
        "ao":        shade(-0.30, -0.10),
        "variation": shade(0.0, 0.0, 7.0),
    }


# ---------------------------------------------------------------------------
# I/O
# ---------------------------------------------------------------------------
def extract_from_image(path: Path, k: int = 5, seed: int = 42) -> Dict[str, str]:
    img = np.array(Image.open(path).convert("RGB"))
    px = img.reshape(-1, 3).astype(np.float32)
    rng = np.random.default_rng(seed)
    if len(px) > 20000:
        idx = rng.choice(len(px), size=20000, replace=False)
        px = px[idx]
    centroids = kmeans(px, k=k, seed=seed)
    return nuances_from_centroids(centroids)


def write_palette(kind: str, nuances: Dict[str, str], size: int = 256) -> Path:
    path = TEX_DIR / f"{kind}_palette.json"
    data = {"name": kind, "size": size}
    if path.exists():
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            pass
    data["name"] = kind
    data["size"] = size
    data["nuances"] = nuances
    # Noise-/Pattern-Defaults nachziehen, falls fehlen
    for key, val in DEFAULT_NOISE.get(kind, {}).items():
        data.setdefault(key, val)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return path


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------
def build_all(image: Optional[Path] = None, kind: Optional[str] = None,
              size: int = 256) -> None:
    kinds = (kind,) if kind else tuple(DEFAULT_PALETTES)
    for k in kinds:
        if image is not None:
            print(f"[palettes] k-means {k} aus {image.name}")
            nuances = extract_from_image(image)
        else:
            print(f"[palettes] default {k}")
            nuances = default_nuances(k)
        out = write_palette(k, nuances, size=size)
        for role, hex_val in nuances.items():
            print(f"  {role:10s} {hex_val}")
        print(f"  -> {out.relative_to(TEX_DIR.parent.parent)}")


def main() -> None:
    ap = argparse.ArgumentParser(description="Palette-Batch-Generator (k-means + default)")
    ap.add_argument("--image", type=Path, default=None,
                    help="Optional ein Satellitenbild fuer k-means-Extraktion.")
    ap.add_argument("--kind", choices=tuple(DEFAULT_PALETTES), default=None,
                    help="Nur eine Flaechensorte neu bauen (sonst alle).")
    ap.add_argument("--size", type=int, default=256,
                    help="Kachelgroesse, die in der JSON-Datei dokumentiert wird.")
    args = ap.parse_args()
    build_all(image=args.image, kind=args.kind, size=args.size)


if __name__ == "__main__":
    main()
