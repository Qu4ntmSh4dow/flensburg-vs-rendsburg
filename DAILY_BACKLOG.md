# Daily Build Backlog

Der Daily Autobuild arbeitet AGENDA.md ab, nicht mehr diese Datei. DAILY_BACKLOG.md bleibt nur als historische Rückschau auf die ersten Versionen – aktuelle Prioritäten stehen in **AGENDA.md**.

## v0.2 – OSM-Basis (ERLEDIGT 2026-12-29)

- [x] Overpass-API-Call für Gebäude, Straßen, Wasser, Parks
- [x] Lat/Lon-zu-Pixel-Projektion
- [x] Rendern von Gebäude-Polygonen mit Schatten
- [x] Straßen mit Bordstein + Mittellinie
- [x] Wasser und Grünflächen
- [x] Pixel-Spieler-Sprite mit Schatten
- [x] Kamera die dem Spieler folgt, Zoom
- [x] Minimap
- [x] Teleporter zwischen den Städten
- [x] Landmark-Marker mit Namen
- [x] LocalStorage-Cache für OSM-Daten
- [x] Autos auf Straßen, Bäume in Parks, Laternen

## v0.3 – ERLEDIGT (2026-12-29)

- [x] Welt 10× größer (WORLD_SCALE 100000), BBox erweitert bis Citypark/Exe
- [x] Kollisionen für Gebäude (AABB)
- [x] Wasser-Splash + Slow-Modus
- [x] Schiffe im Hafen (bewegen sich autonom)
- [x] Spieler-Sprite größer mit 4 Richtungen
- [x] Lauf-Hop-Animation
- [x] Fenster auf Gebäuden
- [x] Dachziegel-Linien

## v0.4 – GTA-Flensburg (ERLEDIGT 2026-12-29)

- [x] GTA-1/2-Palette: düster, grittier
- [x] Straßen: gestrichelte gelbe Mittellinie, weiße Seitenlinien, breiterer Asphalt
- [x] Kopfsteinpflaster-Dots für Fußgängerzonen
- [x] Fahrende Autos (bis zu 30) folgen OSM-Straßen autonom
- [x] Bus aus ZOB-Gelb mit Fenstern, fährt Hauptstraße ab
- [x] Zerstörbare Laternen (3 HP, Space für Attacke, Funken-Partikel)
- [x] Score-HUD für zerstörte Objekte
- [x] Spawn-Validierung (teleport auf freie Straße wenn im Gebäude)

## v0.6 + v0.7 – ERLEDIGT (2026-12-29 Abend)

- [x] Zoom 2.0 → 3.3 (GTA-3-Nahzoom)
- [x] Smoothe Spieler-Bewegung (Acceleration-Lerp)
- [x] Friesische Str. 73 korrekt auf 54.7811, 9.4271 (Stadtteil Exe)
- [x] Pseudo-3D-Gebäude: Side-Walls + versetztes Dach (GTA-2-Volumen)
- [x] Gebäudehöhe aus OSM building:levels oder Fläche
- [x] Fenster jetzt auf den sichtbaren Wand-Flächen, pro Stockwerk
- [x] Zweiter Autobuild 19:17 abends (Grafik-Fokus)

## Weiter geht's in AGENDA.md

Alles Weitere steht in **AGENDA.md** – dort gibt es keine Tage mehr, nur Themen-Backlogs mit Priorität Grafik + Details + Python-Pipeline. Jede Fläche mindestens 5 Farbnuancen, Commits ohne Co-Author-Zeile.
