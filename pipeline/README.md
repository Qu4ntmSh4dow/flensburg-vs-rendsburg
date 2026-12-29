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
