"""Spritesheet-Generator fuer Flensburg vs. Rendsburg.

Baut zwei Atlas-PNGs plus passende Phaser-Atlas-JSONs:

* ``data/sprites/vehicles.png`` + ``vehicles.json``
    5 Lackfarben (rot, blau, gelb, weiss, schwarz) x 4 Richtungen
    (east, south, west, north). Jedes Sprite tragt die 5
    Pflicht-Nuancen *Highlight / Mid / Shadow / AO / Reflex*
    als eigene Pixelbereiche (Dach-Highlight, Karosserie-Mid,
    Seiten-Shadow, Unterboden-AO, Glanzpunkt-Reflex).

* ``data/sprites/jackets.png`` + ``jackets.json``
    6 Jacken-Varianten (Flensburg-Blau, Rendsburg-Rot,
    Polizei-Gruen, Warnweste-Gelb, Tourist-Braun, Punker-Lila)
    x 4 Richtungen (down, right, up, left) fuer Fussgaenger-NPCs.

Die Paletten mit den 5 Pflicht-Nuancen pro Lackfarbe/Jacke
stehen in ``data/sprites/vehicles_palette.json`` und
``jackets_palette.json`` und werden hier eingelesen.

Nutzung::

    cd pipeline
    pip install -r requirements.txt
    python sprites.py

Ohne installiertes Python bleibt der Browser auf der
Spiegel-Kopie der Paletten in ``index.html`` (VEHICLE_PALETTES,
JACKET_PALETTES) und zeichnet die Frames prozedural.
"""
from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Sequence, Tuple

from PIL import Image, ImageDraw

SPRITES_DIR = Path(__file__).resolve().parent.parent / "data" / "sprites"


# ---------------------------------------------------------------------------
# Farben: Hex-Strings <-> RGB-Tupel
# ---------------------------------------------------------------------------
def hex_to_rgb(h: str) -> Tuple[int, int, int]:
    h = h.lower().lstrip("#").removeprefix("0x")
    return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)


def rgba(h: str, a: int = 255) -> Tuple[int, int, int, int]:
    r, g, b = hex_to_rgb(h)
    return r, g, b, a


@dataclass
class VehiclePalette:
    key: str
    highlight: str
    mid: str
    shadow: str
    ao: str
    reflex: str


@dataclass
class JacketPalette:
    key: str
    highlight: str
    mid: str
    shadow: str
    ao: str
    reflex: str


# ---------------------------------------------------------------------------
# Vehicle-Sprite-Zeichner. Jede Richtung bekommt ein eigenes 28x18-Frame,
# alle 5 Pflicht-Nuancen kommen als sichtbare Pixel vor:
#   Highlight-Dach:    helle Mittel-Linie oben auf dem Dach (Sonnen-Reflex)
#   Mid-Karosserie:    Grundton der Karosserie
#   Shadow-Seite:      dunkle Flanke auf Nord/Suedwaerts (Sonne von NW)
#   AO-Unterboden:     fast-schwarze Linie unter den Reifen
#   Reflex-Glanzpunkt: 1-Pixel Chrom auf Stossstange + Scheinwerfer-Hof
# ---------------------------------------------------------------------------
def draw_vehicle_east(img: ImageDraw.ImageDraw, p: VehiclePalette, glass: Dict[str, str], off_x: int, off_y: int) -> None:
    """Fahrzeug schaut nach rechts (Osten). 28x18 Grid, Nase bei x=26."""
    W, H = 28, 18
    HI, MID, SH, AO, RE = p.highlight, p.mid, p.shadow, p.ao, p.reflex
    gl_hi, gl_mid, gl_sh = glass["highlight"], glass["mid"], glass["shadow"]

    def rect(x0, y0, x1, y1, c):
        img.rectangle((off_x + x0, off_y + y0, off_x + x1 - 1, off_y + y1 - 1), fill=rgba(c))

    # AO-Schatten direkt unter dem Wagen (fast schwarz)
    rect(2, 16, 26, 18, AO)
    # Reifen (sichtbar als dunkle Pixel-Paare)
    rect(4, 2, 7, 4, "0x1a1a1a")
    rect(4, 14, 7, 16, "0x1a1a1a")
    rect(20, 2, 23, 4, "0x1a1a1a")
    rect(20, 14, 23, 16, "0x1a1a1a")
    # Karosserie-Mid als volle Flaeche
    rect(2, 4, 26, 14, MID)
    # Shadow-Flanke: untere Haelfte (von Sonne abgewandt, SO)
    rect(2, 11, 26, 14, SH)
    # Nase/Heck-Abschraegung
    rect(26, 5, 28, 13, MID)
    rect(0, 5, 2, 13, SH)  # Heck dunkler
    # Dach + Dachrand
    rect(7, 5, 21, 13, SH)      # Dach als Shadow-Sockel
    rect(7, 5, 21, 10, MID)     # obere Dachhaelfte Mid
    # Highlight-Linie quer ueber dem Dach-First (Sonnen-Reflex)
    rect(8, 5, 20, 6, HI)
    # Dach-Mittelnaht als zusaetzlicher Shadow
    rect(7, 8, 21, 9, SH)
    # Windschutzscheibe (vorn) + Heckscheibe (hinten)
    rect(20, 6, 22, 12, gl_mid)
    rect(21, 6, 22, 8, gl_hi)
    rect(6, 6, 8, 12, gl_mid)
    rect(6, 10, 7, 12, gl_sh)
    # Seitenfenster-Streifen
    rect(9, 5, 20, 6, gl_hi)     # ueberdeckt Highlight-Linie teilweise - absichtlich Chrom-Fugen
    # eigentliche Highlight-Firstlinie bleibt dicker
    rect(10, 5, 19, 6, HI)
    # Scheinwerfer vorn (Reflex)
    rect(26, 6, 28, 8, RE)
    rect(26, 10, 28, 12, RE)
    # Rueckleuchten rot
    rect(0, 6, 2, 8, "0xff3030")
    rect(0, 10, 2, 12, "0xff3030")
    # Stossstange-Chrom (Reflex-Pixel)
    rect(26, 8, 28, 10, RE)
    rect(0, 8, 1, 10, RE)
    # Dach-Mittel-Reflex-Pixel (Sonnenglanz)
    rect(13, 5, 15, 6, RE)


def draw_vehicle_south(img: ImageDraw.ImageDraw, p: VehiclePalette, glass: Dict[str, str], off_x: int, off_y: int) -> None:
    """Fahrzeug schaut nach unten (Sued). 28x18 Frame, Front unten."""
    HI, MID, SH, AO, RE = p.highlight, p.mid, p.shadow, p.ao, p.reflex
    gl_hi, gl_mid = glass["highlight"], glass["mid"]

    def rect(x0, y0, x1, y1, c):
        img.rectangle((off_x + x0, off_y + y0, off_x + x1 - 1, off_y + y1 - 1), fill=rgba(c))

    # AO unter dem Wagen (hinter der Nase)
    rect(4, 17, 24, 18, AO)
    # Karosserie (6..22 breit) als Mid
    rect(6, 1, 22, 17, MID)
    # Shadow-Flanke rechts (Sonne von NW)
    rect(18, 1, 22, 17, SH)
    # Reifen
    rect(4, 3, 6, 6, "0x1a1a1a")
    rect(4, 11, 6, 14, "0x1a1a1a")
    rect(22, 3, 24, 6, "0x1a1a1a")
    rect(22, 11, 24, 14, "0x1a1a1a")
    # Front abgerundet (Nase unten)
    rect(7, 15, 21, 17, MID)
    # Heck (oben) dunkler
    rect(7, 1, 21, 3, SH)
    # Dach
    rect(8, 4, 20, 14, SH)
    rect(8, 4, 20, 10, MID)
    # Highlight-Firstlinie laengs
    rect(9, 5, 19, 6, HI)
    rect(13, 4, 15, 15, RE)   # Mittel-Reflex-Streifen (Sonnenglanz)
    # Windschutzscheibe (vorn) + Heckscheibe
    rect(9, 13, 19, 15, gl_mid)
    rect(10, 13, 18, 14, gl_hi)
    rect(9, 4, 19, 5, gl_mid)
    # Scheinwerfer vorn (Reflex)
    rect(7, 15, 9, 17, RE)
    rect(19, 15, 21, 17, RE)
    # Rueckleuchten hinten
    rect(7, 1, 9, 3, "0xff3030")
    rect(19, 1, 21, 3, "0xff3030")


def draw_vehicle_west(img: ImageDraw.ImageDraw, p: VehiclePalette, glass: Dict[str, str], off_x: int, off_y: int) -> None:
    """Fahrzeug schaut nach links (West). Spiegelung des East-Frames + Shadow bleibt unten."""
    HI, MID, SH, AO, RE = p.highlight, p.mid, p.shadow, p.ao, p.reflex
    gl_hi, gl_mid, gl_sh = glass["highlight"], glass["mid"], glass["shadow"]

    def rect(x0, y0, x1, y1, c):
        img.rectangle((off_x + x0, off_y + y0, off_x + x1 - 1, off_y + y1 - 1), fill=rgba(c))

    rect(2, 16, 26, 18, AO)
    rect(4, 2, 7, 4, "0x1a1a1a")
    rect(4, 14, 7, 16, "0x1a1a1a")
    rect(20, 2, 23, 4, "0x1a1a1a")
    rect(20, 14, 23, 16, "0x1a1a1a")
    rect(2, 4, 26, 14, MID)
    rect(2, 11, 26, 14, SH)
    rect(0, 5, 2, 13, MID)      # Nase links
    rect(26, 5, 28, 13, SH)     # Heck rechts dunkel
    rect(7, 5, 21, 13, SH)
    rect(7, 5, 21, 10, MID)
    rect(8, 5, 20, 6, HI)
    rect(7, 8, 21, 9, SH)
    rect(6, 6, 8, 12, gl_mid)   # Windschutzscheibe links
    rect(6, 6, 7, 8, gl_hi)
    rect(20, 6, 22, 12, gl_mid) # Heckscheibe rechts
    rect(21, 10, 22, 12, gl_sh)
    rect(9, 5, 20, 6, gl_hi)
    rect(10, 5, 19, 6, HI)
    # Scheinwerfer links (Reflex)
    rect(0, 6, 2, 8, RE)
    rect(0, 10, 2, 12, RE)
    # Rueckleuchten rechts
    rect(26, 6, 28, 8, "0xff3030")
    rect(26, 10, 28, 12, "0xff3030")
    rect(0, 8, 2, 10, RE)
    rect(27, 8, 28, 10, RE)
    rect(13, 5, 15, 6, RE)


def draw_vehicle_north(img: ImageDraw.ImageDraw, p: VehiclePalette, glass: Dict[str, str], off_x: int, off_y: int) -> None:
    """Fahrzeug schaut nach oben (Nord). Nase bei y=1."""
    HI, MID, SH, AO, RE = p.highlight, p.mid, p.shadow, p.ao, p.reflex
    gl_hi, gl_mid = glass["highlight"], glass["mid"]

    def rect(x0, y0, x1, y1, c):
        img.rectangle((off_x + x0, off_y + y0, off_x + x1 - 1, off_y + y1 - 1), fill=rgba(c))

    rect(4, 17, 24, 18, AO)
    rect(6, 1, 22, 17, MID)
    rect(18, 1, 22, 17, SH)     # rechte Flanke Shadow
    rect(4, 3, 6, 6, "0x1a1a1a")
    rect(4, 11, 6, 14, "0x1a1a1a")
    rect(22, 3, 24, 6, "0x1a1a1a")
    rect(22, 11, 24, 14, "0x1a1a1a")
    rect(7, 1, 21, 3, MID)     # Front oben
    rect(7, 15, 21, 17, SH)    # Heck unten dunkel
    rect(8, 4, 20, 14, SH)
    rect(8, 7, 20, 14, MID)
    rect(9, 12, 19, 13, HI)   # Highlight-Firstlinie
    rect(13, 3, 15, 14, RE)
    rect(9, 3, 19, 5, gl_mid)  # Windschutzscheibe oben
    rect(10, 4, 18, 5, gl_hi)
    rect(9, 13, 19, 14, gl_mid)
    rect(7, 1, 9, 3, RE)        # Scheinwerfer
    rect(19, 1, 21, 3, RE)
    rect(7, 15, 9, 17, "0xff3030")  # Rueckleuchten
    rect(19, 15, 21, 17, "0xff3030")


# ---------------------------------------------------------------------------
# NPC-Sprites: 20x28 Pixel, 5 Pflicht-Nuancen pro Jacke sichtbar als:
#   Highlight-Schulter:   helle Pixel-Paare oben auf Schulter
#   Mid-Koerper:          Grundfarbe Rumpf
#   Shadow-Flanke:        dunkle Vertikale links/rechts (Fallrichtung)
#   AO-Saum:              fast-schwarze Linie am Jacken-Saum
#   Reflex-Reissverschluss: 1-Pixel Chrom senkrecht in der Mitte
# ---------------------------------------------------------------------------
def draw_npc(img: ImageDraw.ImageDraw, p: JacketPalette, off_x: int, off_y: int, facing: str, skin_mid: str = "0xf5c89b", skin_sh: str = "0xc89668", pants_mid: str = "0x1a2048", pants_sh: str = "0x0c1028") -> None:
    HI, MID, SH, AO, RE = p.highlight, p.mid, p.shadow, p.ao, p.reflex

    def rect(x0, y0, x1, y1, c):
        img.rectangle((off_x + x0, off_y + y0, off_x + x1 - 1, off_y + y1 - 1), fill=rgba(c))

    body_dx = 0
    if facing == "right":
        body_dx = 1
    elif facing == "left":
        body_dx = -1

    # Boden-Schatten (elliptisch angenaehert)
    for dy, w in ((0, 10), (1, 8)):
        rect(5 - dy, 26 + dy, 15 + dy, 27 + dy, "0x000000")
    # Beine (Hose)
    rect(6, 22, 9, 26, pants_mid)
    rect(11, 22, 14, 26, pants_mid)
    rect(6, 25, 9, 26, pants_sh)
    rect(11, 25, 14, 26, pants_sh)
    # Schuhe
    rect(6, 26, 9, 28, "0x1a1a1a")
    rect(11, 26, 14, 28, "0x1a1a1a")

    # Rumpf-Mid
    rect(4 + body_dx, 10, 16 + body_dx, 23, MID)
    # Shadow-Flanke rechts (Sonne von NW)
    rect(14 + body_dx, 10, 16 + body_dx, 23, SH)
    # Highlight-Schultern
    rect(4 + body_dx, 10, 7 + body_dx, 11, HI)
    rect(13 + body_dx, 10, 16 + body_dx, 11, HI)
    # Reflex-Reissverschluss (Mitte)
    rect(9 + body_dx, 11, 11 + body_dx, 22, SH)
    rect(10 + body_dx, 11, 11 + body_dx, 22, RE)
    # AO-Saum am Jacken-Unterrand
    rect(4 + body_dx, 22, 16 + body_dx, 23, AO)
    # Guertel-Linie als weitere Shadow-Nuance
    rect(4 + body_dx, 20, 16 + body_dx, 21, SH)

    # Arme (Mid + Shadow-Kante)
    rect(2 + body_dx, 12, 4 + body_dx, 20, MID)
    rect(16 + body_dx, 12, 18 + body_dx, 20, MID)
    rect(3 + body_dx, 12, 4 + body_dx, 20, SH)
    rect(17 + body_dx, 12, 18 + body_dx, 20, SH)
    # Haende
    rect(2 + body_dx, 19, 4 + body_dx, 21, skin_mid)
    rect(16 + body_dx, 19, 18 + body_dx, 21, skin_mid)

    # Kopf (Haut-Mid + Shadow-Flanke)
    rect(6 + body_dx, 3, 14 + body_dx, 11, skin_mid)
    rect(12 + body_dx, 3, 14 + body_dx, 11, skin_sh)
    # Haare
    if facing == "up":
        rect(6 + body_dx, 3, 14 + body_dx, 10, "0x1a1a1a")
        rect(5 + body_dx, 4, 6 + body_dx, 8, "0x1a1a1a")
        rect(14 + body_dx, 4, 15 + body_dx, 8, "0x1a1a1a")
    else:
        rect(6 + body_dx, 3, 14 + body_dx, 6, "0x1a1a1a")
        rect(5 + body_dx, 4, 6 + body_dx, 7, "0x1a1a1a")
        rect(14 + body_dx, 4, 15 + body_dx, 7, "0x1a1a1a")
    # Gesicht (down/right/left)
    if facing in ("down", "right", "left"):
        if facing == "down":
            rect(7 + body_dx, 7, 9 + body_dx, 8, "0x1a1a1a")
            rect(11 + body_dx, 7, 13 + body_dx, 8, "0x1a1a1a")
        elif facing == "right":
            rect(11 + body_dx, 7, 13 + body_dx, 8, "0x1a1a1a")
        else:
            rect(7 + body_dx, 7, 9 + body_dx, 8, "0x1a1a1a")
        rect(8 + body_dx, 9, 12 + body_dx, 10, "0xc06040")


# ---------------------------------------------------------------------------
# Atlas-Komposition
# ---------------------------------------------------------------------------
VEHICLE_ORDER: Sequence[str] = ("rot", "blau", "gelb", "weiss", "schwarz")
VEHICLE_DIRS: Sequence[Tuple[str, callable]] = (
    ("east",  draw_vehicle_east),
    ("south", draw_vehicle_south),
    ("west",  draw_vehicle_west),
    ("north", draw_vehicle_north),
)

JACKET_ORDER: Sequence[str] = (
    "flensburg_blau", "rendsburg_rot", "polizei_gruen",
    "warnweste_gelb", "tourist_braun", "punker_lila",
)
JACKET_DIRS: Sequence[str] = ("down", "right", "up", "left")


def build_vehicles(palette_doc: dict) -> Tuple[Image.Image, dict]:
    frame_w = palette_doc["frame_size"]["w"]
    frame_h = palette_doc["frame_size"]["h"]
    cols = len(VEHICLE_DIRS)
    rows = len(VEHICLE_ORDER)
    atlas = Image.new("RGBA", (frame_w * cols, frame_h * rows), (0, 0, 0, 0))
    draw = ImageDraw.Draw(atlas)
    glass = palette_doc["glass"]
    frames = {}
    for row, paint_key in enumerate(VEHICLE_ORDER):
        nuances = palette_doc["paints"][paint_key]["nuances"]
        pal = VehiclePalette(key=paint_key, **nuances)
        for col, (dir_name, drawer) in enumerate(VEHICLE_DIRS):
            x = col * frame_w
            y = row * frame_h
            drawer(draw, pal, glass, x, y)
            frames[f"veh_{paint_key}_{dir_name}"] = {
                "frame": {"x": x, "y": y, "w": frame_w, "h": frame_h},
                "sourceSize": {"w": frame_w, "h": frame_h},
                "spriteSourceSize": {"x": 0, "y": 0, "w": frame_w, "h": frame_h},
                "rotated": False, "trimmed": False,
            }
    meta = {
        "image": palette_doc["atlas"]["image"],
        "size": {"w": atlas.width, "h": atlas.height},
        "scale": 1,
        "format": "RGBA8888",
    }
    return atlas, {"frames": frames, "meta": meta}


def build_jackets(palette_doc: dict) -> Tuple[Image.Image, dict]:
    frame_w = palette_doc["frame_size"]["w"]
    frame_h = palette_doc["frame_size"]["h"]
    cols = len(JACKET_DIRS)
    rows = len(JACKET_ORDER)
    atlas = Image.new("RGBA", (frame_w * cols, frame_h * rows), (0, 0, 0, 0))
    draw = ImageDraw.Draw(atlas)
    frames = {}
    for row, jacket_key in enumerate(JACKET_ORDER):
        nuances = palette_doc["jackets"][jacket_key]["nuances"]
        pal = JacketPalette(key=jacket_key, **nuances)
        for col, facing in enumerate(JACKET_DIRS):
            x = col * frame_w
            y = row * frame_h
            draw_npc(draw, pal, x, y, facing)
            frames[f"npc_{jacket_key}_{facing}"] = {
                "frame": {"x": x, "y": y, "w": frame_w, "h": frame_h},
                "sourceSize": {"w": frame_w, "h": frame_h},
                "spriteSourceSize": {"x": 0, "y": 0, "w": frame_w, "h": frame_h},
                "rotated": False, "trimmed": False,
            }
    meta = {
        "image": palette_doc["atlas"]["image"],
        "size": {"w": atlas.width, "h": atlas.height},
        "scale": 1,
        "format": "RGBA8888",
    }
    return atlas, {"frames": frames, "meta": meta}


def main() -> None:
    SPRITES_DIR.mkdir(parents=True, exist_ok=True)
    veh_palette = json.loads((SPRITES_DIR / "vehicles_palette.json").read_text(encoding="utf-8"))
    jac_palette = json.loads((SPRITES_DIR / "jackets_palette.json").read_text(encoding="utf-8"))

    veh_img, veh_atlas = build_vehicles(veh_palette)
    jac_img, jac_atlas = build_jackets(jac_palette)

    veh_img.save(SPRITES_DIR / "vehicles.png")
    (SPRITES_DIR / "vehicles.json").write_text(
        json.dumps(veh_atlas, indent=2), encoding="utf-8"
    )
    jac_img.save(SPRITES_DIR / "jackets.png")
    (SPRITES_DIR / "jackets.json").write_text(
        json.dumps(jac_atlas, indent=2), encoding="utf-8"
    )
    print(f"vehicles: {veh_img.size}, {len(veh_atlas['frames'])} frames")
    print(f"jackets:  {jac_img.size}, {len(jac_atlas['frames'])} frames")


if __name__ == "__main__":
    main()
