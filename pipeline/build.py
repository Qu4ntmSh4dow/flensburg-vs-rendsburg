"""Python-Build-Pipeline fuer Flensburg vs. Rendsburg.

Zieht OSM-Daten via Overpass, extrahiert Landmarks, berechnet
Gebaeudehoehen und vereinfacht Geometrien. Schreibt nach ../data/.
Der Browser laedt diese vorverarbeiteten JSON-Dateien direkt - viel
schneller als Overpass live.

Zusaetzlich erzeugt dieser Lauf die Flaechen-Texturen (Asphalt, Pflaster,
Gras) als 256x256-PNG-Varianten unter ``../data/textures/``. Palette-
Nuancen werden separat ueber ``palettes.py`` gepflegt und hier nicht
automatisch ueberschrieben.
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Iterable

import requests

import textures  # 256x256-Noise-PNGs pro Variante (Asphalt/Pflaster/Gras)

OVERPASS_URL = "https://overpass-api.de/api/interpreter"
DATA_DIR = Path(__file__).resolve().parent.parent / "data"

LANDMARKS_FLENSBURG = {
    "nordertor": {"q": "Nordertor", "type": "historic_gate", "lat": 54.7955, "lon": 9.4330},
    "johanniskirche": {"q": "St. Johannis", "type": "church_tower", "lat": 54.7828, "lon": 9.4381},
    "marienkirche_fl": {"q": "St. Marien Flensburg", "type": "church_tower", "lat": 54.7912, "lon": 9.4360},
    "nikolaikirche": {"q": "St. Nikolai", "type": "church_tower", "lat": 54.7829, "lon": 9.4378},
    "rathaus_fl": {"q": "Rathaus Flensburg", "type": "government", "lat": 54.7832, "lon": 9.4379},
    "handwerkskammer": {"q": "Handwerkskammer", "type": "landmark", "lat": 54.7839, "lon": 9.4385},
    "hafen_flensburg": {"q": "Hafenspitze", "type": "harbor", "lat": 54.7897, "lon": 9.4336},
    "deutsches_haus": {"q": "Deutsches Haus", "type": "landmark", "lat": 54.7868, "lon": 9.4406},
    "citti_park": {"q": "Citti Park", "type": "mall", "lat": 54.7700, "lon": 9.4310},
    "foerde_park": {"q": "Foerde Park", "type": "mall", "lat": 54.7620, "lon": 9.4180},
}

LANDMARKS_RENDSBURG = {
    "marienkirche_rd": {"q": "Marienkirche Rendsburg", "type": "church_tower", "lat": 54.3025, "lon": 9.6640},
    "christkirche": {"q": "Christkirche Rendsburg", "type": "church_tower", "lat": 54.3055, "lon": 9.6730},
    "hochbruecke": {"q": "Rendsburger Hochbruecke", "type": "steel_bridge", "lat": 54.3083, "lon": 9.6726},
    "schwebefaehre": {"q": "Schwebefaehre", "type": "ferry", "lat": 54.3087, "lon": 9.6722},
    "nord_ostsee_kanal": {"q": "Nord-Ostsee-Kanal", "type": "canal", "lat": 54.3080, "lon": 9.6680},
    "rathaus_rd": {"q": "Rathaus Rendsburg", "type": "government", "lat": 54.3030, "lon": 9.6650},
    "zob_rd": {"q": "ZOB Rendsburg", "type": "transit", "lat": 54.3042, "lon": 9.6628},
    "schifffahrtsmuseum": {"q": "Schifffahrtsmuseum", "type": "museum", "lat": 54.3072, "lon": 9.6697},
}


@dataclass
class CitySpec:
    key: str
    name: str
    bbox: tuple[float, float, float, float]  # south, west, north, east
    landmarks: dict
    center: tuple[float, float] = field(default=(0.0, 0.0))


CITIES = [
    CitySpec(
        key="flensburg",
        name="Flensburg",
        bbox=(54.7620, 9.4100, 54.8160, 9.4620),
        landmarks=LANDMARKS_FLENSBURG,
        center=(54.7820, 9.4370),
    ),
    CitySpec(
        key="rendsburg",
        name="Rendsburg",
        bbox=(54.2850, 9.6400, 54.3200, 9.6900),
        landmarks=LANDMARKS_RENDSBURG,
        center=(54.3035, 9.6650),
    ),
]


OVERPASS_QUERY_TEMPLATE = """
[out:json][timeout:60];
(
  way({s},{w},{n},{e})["building"];
  way({s},{w},{n},{e})["highway"];
  way({s},{w},{n},{e})["waterway"];
  way({s},{w},{n},{e})["natural"="water"];
  way({s},{w},{n},{e})["landuse"~"grass|park|forest|recreation_ground"];
  way({s},{w},{n},{e})["leisure"~"park|garden|playground"];
  way({s},{w},{n},{e})["amenity"];
  node({s},{w},{n},{e})["highway"="street_lamp"];
  node({s},{w},{n},{e})["highway"="bus_stop"];
  node({s},{w},{n},{e})["amenity"];
  node({s},{w},{n},{e})["natural"="tree"];
  node({s},{w},{n},{e})["historic"];
  relation({s},{w},{n},{e})["building"];
);
out tags geom;
"""


def fetch_overpass(city: CitySpec, retries: int = 3) -> dict:
    s, w, n, e = city.bbox
    query = OVERPASS_QUERY_TEMPLATE.format(s=s, w=w, n=n, e=e)
    for attempt in range(1, retries + 1):
        print(f"[{city.key}] Overpass-Query (Versuch {attempt})...")
        resp = requests.post(OVERPASS_URL, data={"data": query}, timeout=120)
        if resp.status_code == 200:
            return resp.json()
        print(f"  Status {resp.status_code}, warte 30s...")
        time.sleep(30)
    raise RuntimeError(f"Overpass fuer {city.key} fehlgeschlagen")


def detect_landmark(tags: dict, landmarks: dict) -> str | None:
    """Erkennt bekannte Landmarks anhand name/wikidata tag."""
    name = (tags.get("name") or "").lower()
    if not name:
        return None
    for key, spec in landmarks.items():
        q = spec["q"].lower()
        if q in name or name in q:
            return key
    return None


def height_from_tags(tags: dict) -> int:
    """Schaetzt Gebaeudehoehe in Stockwerken aus OSM-Tags."""
    for tag in ("building:levels", "levels"):
        if tag in tags:
            try:
                return max(1, min(20, int(float(tags[tag]))))
            except (TypeError, ValueError):
                pass
    # Fallback: nach Nutzung
    bt = tags.get("building", "")
    if bt in ("church", "cathedral", "tower"):
        return 8
    if bt in ("hotel", "apartments", "residential"):
        return 4
    if bt in ("industrial", "warehouse"):
        return 2
    return 3


def process_city(city: CitySpec, raw: dict) -> dict:
    """Wandelt Overpass-Rohdaten in optimiertes Dataset um."""
    buildings = []
    highways = []
    water = []
    green = []
    landmarks_found = []
    street_lamps = []
    bus_stops = []
    trees = []

    for el in raw.get("elements", []):
        tags = el.get("tags", {})
        if el["type"] == "way" and tags.get("building"):
            geom = el.get("geometry", [])
            if not geom:
                continue
            lm_key = detect_landmark(tags, city.landmarks)
            buildings.append({
                "coords": [[round(p["lat"], 6), round(p["lon"], 6)] for p in geom],
                "levels": height_from_tags(tags),
                "type": tags.get("building", "yes"),
                "landmark": lm_key,
                "name": tags.get("name"),
            })
            if lm_key:
                landmarks_found.append(lm_key)
        elif el["type"] == "way" and "highway" in tags:
            geom = el.get("geometry", [])
            if len(geom) < 2:
                continue
            highways.append({
                "coords": [[round(p["lat"], 6), round(p["lon"], 6)] for p in geom],
                "class": tags["highway"],
                "name": tags.get("name"),
                "lanes": int(tags.get("lanes", 1)) if tags.get("lanes", "").isdigit() else 1,
            })
        elif el["type"] == "way" and (tags.get("waterway") or tags.get("natural") == "water"):
            geom = el.get("geometry", [])
            if not geom:
                continue
            water.append({
                "coords": [[round(p["lat"], 6), round(p["lon"], 6)] for p in geom],
                "kind": tags.get("waterway") or "water",
            })
        elif el["type"] == "way" and (tags.get("landuse") or tags.get("leisure")):
            geom = el.get("geometry", [])
            if not geom:
                continue
            green.append({
                "coords": [[round(p["lat"], 6), round(p["lon"], 6)] for p in geom],
                "kind": tags.get("landuse") or tags.get("leisure"),
            })
        elif el["type"] == "node" and tags.get("highway") == "street_lamp":
            street_lamps.append([round(el["lat"], 6), round(el["lon"], 6)])
        elif el["type"] == "node" and tags.get("highway") == "bus_stop":
            bus_stops.append({
                "pos": [round(el["lat"], 6), round(el["lon"], 6)],
                "name": tags.get("name"),
            })
        elif el["type"] == "node" and tags.get("natural") == "tree":
            trees.append({
                "pos": [round(el["lat"], 6), round(el["lon"], 6)],
                "species": tags.get("species"),
            })

    return {
        "meta": {
            "city": city.name,
            "center": list(city.center),
            "bbox": list(city.bbox),
            "landmarks_known": list(city.landmarks.keys()),
            "landmarks_found": landmarks_found,
            "counts": {
                "buildings": len(buildings),
                "highways": len(highways),
                "water": len(water),
                "green": len(green),
                "lamps": len(street_lamps),
                "bus_stops": len(bus_stops),
                "trees": len(trees),
            },
        },
        "buildings": buildings,
        "highways": highways,
        "water": water,
        "green": green,
        "lamps": street_lamps,
        "bus_stops": bus_stops,
        "trees": trees,
        "landmark_specs": city.landmarks,
    }


def build_textures() -> None:
    """Noise-Texturen (Asphalt/Pflaster/Gras) als 256er-Varianten erzeugen."""
    print("[build] Flaechen-Texturen (Perlin + Voronoi, 256x256) bauen ...")
    textures.main()


def main() -> None:
    ap = argparse.ArgumentParser(description="OSM-Build + Textur-Varianten")
    ap.add_argument("--only-textures", action="store_true",
                    help="Nur die Flaechen-Texturen neu bauen, OSM ueberspringen.")
    ap.add_argument("--skip-textures", action="store_true",
                    help="OSM bauen, aber die Flaechen-Texturen diesmal auslassen.")
    args = ap.parse_args()

    DATA_DIR.mkdir(parents=True, exist_ok=True)

    if args.only_textures:
        build_textures()
        return

    for city in CITIES:
        raw = fetch_overpass(city)
        out = process_city(city, raw)
        target = DATA_DIR / f"{city.key}.json"
        target.write_text(json.dumps(out, separators=(",", ":"), ensure_ascii=False), encoding="utf-8")
        counts = out["meta"]["counts"]
        print(f"[{city.key}] gebaut: {counts}")
        print(f"  -> {target.relative_to(DATA_DIR.parent)} ({target.stat().st_size // 1024} KiB)")

    if not args.skip_textures:
        build_textures()


if __name__ == "__main__":
    main()
