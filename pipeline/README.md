# Build-Pipeline

Vorverarbeitung von OSM-Daten fuer "Foerde-Krieg".

## Was macht die Pipeline

- Zieht OSM-Daten via Overpass fuer Flensburg und Rendsburg
- Erkennt bekannte Landmarks (Nordertor, Johanniskirche, Rathaus, Hochbruecke, Schwebefaehre, ...) an ihrem OSM-Namen und markiert sie
- Schaetzt Gebaeudehoehen aus `building:levels` oder Fallback je nach Nutzungstyp
- Rundet Koordinaten auf 6 Nachkommastellen (ca. 11 cm) und packt die Dateien so klein wie moeglich
- Schreibt pro Stadt eine JSON-Datei nach `../data/<stadt>.json`

## Ausfuehren

```powershell
cd C:\Users\KarlJoschkaDoerwald\Projekte\flensburg-vs-rendsburg\build
pip install -r requirements.txt
python build.py
```

Die Dateien in `data/` werden committet: der Browser laedt sie direkt, ohne
Overpass-Aufruf zur Laufzeit. Das senkt Ladezeit dramatisch und erlaubt
komplexere Rendering-Pipelines (Shader, mehr Objekte, Partikel).

## Wann neu bauen

- Wenn Landmarks dazukommen (Liste in `build.py` ergaenzen, dann `python build.py`)
- Wenn OSM neue Gebaeude bekommen hat (alle paar Monate reicht)
- Wenn das Rendering neue Datenfelder braucht (z.B. `addr:housenumber`)

## Weitere Generatoren

Neben `build.py` liegen eigenstaendige Skripte fuer Textur-Pakete:

- `textures.py` - 256x256-Flaechen-Texturen (Asphalt, Pflaster, Gras, Beton, Wasser)
- `facades.py` - 128x128-Fassaden-Varianten pro Basis-Palette (16 Stueck)
- `facades_per_building.py` - 128x128-Fassaden-Varianten **pro Haus**: klont jede
  Basis-Palette in `--sub N` Haus-Spiel-Varianten mit eigenem Perlin-Seed,
  Hue-Jitter, Moos-/Verwitterungs-Intensitaet, Ziegel-Raster-Jitter. Ausgabe:
  `data/facades/facades_per_building_{fl,rd,shop,fachwerk}_atlas.png` +
  `.json` + `facades_per_building_meta.json`. Mit `--write-pngs` zusaetzlich
  die 64 Einzel-PNGs in `data/facades/per_building/`.
- `roofs.py` - 64x64-Dachziegel-Varianten pro Palette
- `sprites.py` - Pixel-Sprite-Varianten (Jacken, Fahrzeuge)

Pennergame-Konvention: 5 Pflicht-Nuancen (Highlight / Mid / Shadow / AO /
Variation) plus Fugen-/Mortar-Farbe pro Flaeche; Perlin-Noise, Fugen-Raster,
Risse, Moos-Saum und Ecken-AO werden vektorisiert mit numpy gerendert und
schreiben nahtlos kachelbare PNGs.
