"""Palette-Extraktion aus Satellitenbildern per k-means.

Nimmt ein Satellitenbild (JPEG/PNG), schneidet die unter einer OSM-Flaeche
(Asphalt, Pflaster, Gras) liegenden Pixel aus und extrahiert daraus die
5 Pflicht-Nuancen (Highlight, Mid, Shadow, AO, Variation).

Nutzung:
    python palette.py path/to/satellit.png --kind gras

Ohne Bild liefert ``default_nuances(kind)`` die eingebauten Fallback-
Nuancen zurueck, die auch in ``data/textures/<kind>_palette.json`` stehen.

k-means ist bewusst klein selbst implementiert, damit nur numpy noetig
ist und keine schwere scikit-learn-Abhaengigkeit dazukommt.
"""
from __future__ import annotations

import argparse
import colorsys
import json
from pathlib import Path
from typing import Dict, Iterable, Tuple

import numpy as np
from PIL import Image

TEX_DIR = Path(__file__).resolve().parent.parent / "data" / "textures"

DEFAULT_PALETTES = {
    "asphalt":  "0x232128",
    "pflaster": "0x55523e",
    "gras":     "0x4a5a24",
}


def kmeans(points: np.ndarray, k: int, iters: int = 30, seed: int = 0) -> np.ndarray:
    """Mini k-means auf RGB-Punkten. ``points`` shape (N, 3) in [0, 255]."""
    rng = np.random.default_rng(seed)
    # k++-aehnliche Initialisierung: erste Zelle zufaellig, danach die mit max min-dist
    idx = [int(rng.integers(0, len(points)))]
    for _ in range(k - 1):
        c = points[idx]
        d = np.min(np.linalg.norm(points[:, None] - c[None], axis=-1), axis=1)
        # Mit Wahrscheinlichkeit proportional zu d^2 waehlen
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


def hex_from_rgb(rgb: np.ndarray) -> str:
    r, g, b = [int(round(float(v))) for v in rgb]
    return f"0x{r:02x}{g:02x}{b:02x}"


def rgb_from_hex(h: str) -> np.ndarray:
    h = h.lower().lstrip("#").removeprefix("0x")
    return np.array([int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)], dtype=np.float32)


def nuances_from_centroids(centroids: np.ndarray) -> Dict[str, str]:
    """Ordnet 5 k-means-Zentroide den Pflicht-Rollen zu.

    Highlight = hellstes, AO = dunkelstes, Mid = Median.
    Shadow = zwischen Mid und AO. Variation = die mit staerkster
    Hue-Abweichung zum Mid (markiert Oelfleck/Erdfleck/Fugen-Dreck).
    """
    luminance = centroids.mean(axis=1)
    order = np.argsort(luminance)
    ao = centroids[order[0]]
    shadow = centroids[order[1]]
    mid = centroids[order[len(centroids) // 2]]
    highlight = centroids[order[-1]]

    # Variation: hoechster Hue-Shift zu mid
    mid_hue = colorsys.rgb_to_hsv(*(mid / 255.0))[0]
    best = 0
    best_shift = -1.0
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
    """Fallback-Nuancen, wenn kein Satellitenbild vorliegt."""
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


def extract_from_image(path: Path, kind: str, k: int = 5) -> Dict[str, str]:
    img = np.array(Image.open(path).convert("RGB"))
    px = img.reshape(-1, 3).astype(np.float32)
    # Subsampling fuer Tempo
    rng = np.random.default_rng(42)
    if len(px) > 20000:
        idx = rng.choice(len(px), size=20000, replace=False)
        px = px[idx]
    centroids = kmeans(px, k=k)
    return nuances_from_centroids(centroids)


def write_palette(kind: str, nuances: Dict[str, str]) -> Path:
    path = TEX_DIR / f"{kind}_palette.json"
    data = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {"name": kind, "size": 64}
    data["nuances"] = nuances
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    return path


def main() -> None:
    ap = argparse.ArgumentParser(description="Palette-Extraktion aus Satellitenbild")
    ap.add_argument("image", nargs="?", help="Satellitenbild (PNG/JPG). Ohne Bild: Default-Palette.")
    ap.add_argument("--kind", choices=tuple(DEFAULT_PALETTES), required=True)
    args = ap.parse_args()

    if args.image:
        print(f"[palette] extrahiere {args.kind}-Palette aus {args.image} ...")
        nuances = extract_from_image(Path(args.image), args.kind)
    else:
        print(f"[palette] default-Nuancen fuer {args.kind}")
        nuances = default_nuances(args.kind)

    out = write_palette(args.kind, nuances)
    for role, hex_val in nuances.items():
        print(f"  {role:10s} {hex_val}")
    print(f"  -> {out}")


if __name__ == "__main__":
    main()
