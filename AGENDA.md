# Harte Agenda - 4 Wochen Grafik-Polish

## ZIELBILD (bindend fuer jeden Build)

**Referenz**: https://retroonline.net/Windows/Grand%20Theft%20Auto%202
GTA 2 Retro-Online-Look, nur mit Flensburg und Rendsburg als Map.

- **Perspektive**: Top-Down leicht geneigt wie GTA 2, Kamera folgt Spieler
- **Farben**: gesaettigt, hart, GTA-2-Palette (Tuerkis, Orange, Lila, Giftgruen, Neon-Pink). Nicht naturalistisch.
- **Schatten**: hart, keine Soft-Shadows oder Shadow-Maps
- **Gebaeude**: flat shaded Pixel-Art mit markanten Einzelfarben, Pseudo-3D Side-Walls aber in satten Farben, nicht realistisch
- **Strassen**: Schwarz-grau mit weissen Mittelstreifen und Zebrastreifen
- **Fahrzeuge**: klein, rund, klare Grundfarbe pro Auto wie in GTA 2
- **Beleuchtung**: nachts Neon-Schilder, Laternen-Kegel, Autoscheinwerfer - allesamt mit Bloom
- **KEIN** Photorealismus, KEIN Shadow-Mapping, KEIN Normal-Mapping, KEIN Film-Grain, KEIN DOF
- **JA** zu WebGL-Shadern wenn sie den GTA-2-Vibe verstaerken (Bloom, Chromatic Aberration an Neon, Vignette), nicht wenn sie realistischer machen

Jeder Build vergleicht sein Ergebnis gedanklich mit Screenshots von GTA 2 Residential/Downtown/Industrial. Wenn's wie GTA 5 aussieht, falsch. Wenn's wie Google Maps aussieht, falsch. Wenn's wie GTA 2 Flensburg aussieht, richtig.

**DETAIL-REGEL**: Jeder Punkt der Agenda, der nicht explizit minimal verlangt wird, bringt mehr Pixel-Detail als die vorige Version. Keine platten Farbflaechen. Dachziegel sichtbar, Mauerwerk mit Fuge, Fenster-Rahmen, Schatten-Stufen. Wenn ein Rendering mit weniger als drei Farbvarianten derselben Flaeche auskommt, ist es zu platt - mehr Nuance rein.

---

Jeder Tag hat EIN konkretes Grafik-Thema. Die Autobuilds (07:16 + 19:31) arbeiten strikt von oben nach unten. Wenn ein Tag-Thema fertig wird, abhaken und zum naechsten. Wenn ein Thema an einem Tag nicht ganz fertig wird, Unterpunkte im Backlog anlegen und am naechsten Tag weitermachen - die Agenda wartet.

## Woche 1 - Gebaeude-Volumen und Landmarks (29.12.2026 - 04.01.2027)

- [x] **Tag 1 (29.12 morgens)**: Pseudo-3D-Grundgeruest, Side-Walls, versetztes Dach (v0.7)
- [x] **Tag 1 (29.12 abends)**: Spezialrendering fuer Nordertor als 3D-Backsteintor mit Bogen und Spitzdach (2026-12-29 19:35, c7ff8cf)
- [x] **Tag 2 (30.12 morgens)**: Johanniskirche mit Turm und Spitze (2026-12-29 20:40, 3c18647)
- [x] **Tag 2 (30.12 abends)**: Rathaus Flensburg mit Giebelfassade, Uhr (2026-12-29 22:05, b9ede1e)
- [x] **Tag 3 (31.12 morgens)**: Marienkirche Rendsburg als 3D-Backsteinbau (2026-12-29 23:00, slot14, 19f14a2)
- [x] **Tag 3 (31.12 abends)**: Hochbruecke Rendsburg als Stahlkonstruktion ueber den Kanal (2026-12-30 00:05, slot15, 2859273)
- [x] **Tag 4 (01.01 morgens)**: Vier Dachtypen prozedural: Satteldach, Walmdach, Flachdach, Zeltdach (je nach Grundriss) (2026-12-30 06:05, slot01, 860d8e9)
- [x] **Tag 4 (01.01 abends)**: Schornsteine mit animiertem Rauch (3 Partikel pro Sekunde) (2026-12-30 05:10, slot20, e2af2a6)
- [x] **Tag 5 (02.01 morgens)**: Antennen, Sat-Schuesseln auf Daechern (2026-12-30 07:26, slot-am, a18ca93)
- [x] **Tag 5 (02.01 abends)**: Giebelfassaden mit Fenster-Rahmen und Fensterlaeden (2026-12-30 08:45, slot03)
- [x] **Tag 6 (03.01 morgens)**: Balkone an Mehrfamilienhaeusern (automatisch anhand building:levels) (2026-12-30 10:00, slot04, b225e19)
- [ ] **Tag 6 (03.01 abends)**: Ladeneingaenge an Erdgeschoss von Strassenhaeusern (farbige Markise)
- [ ] **Tag 7 (04.01 morgens)**: Graffitis / Werbe-Tags auf grossen Waenden (procedurale Platzierung)
- [ ] **Tag 7 (04.01 abends)**: Hauseingaenge markieren (dunkle Oeffnung mit Nummer) am Spieler-Zuhause

## Woche 2 - Strassen und Verkehr (05.01 - 11.01)

- [x] **Tag 8 morgens**: Zebrastreifen an Kreuzungen (automatisch an highway-intersections) (2026-12-30 01:05, slot16, 793cd34)
- [ ] **Tag 8 abends**: Verkehrszeichen (Stoppschilder, Vorfahrt-gewaehren)
- [ ] **Tag 9 morgens**: Ampeln an grossen Kreuzungen, animiert (Rot-Gelb-Gruen)
- [ ] **Tag 9 abends**: Parkende Autos entlang Strassenrand (statisch, 10% der Autos)
- [x] **Tag 10 morgens**: Multi-Frame-Walk-Animation Spieler (4 Frames pro Richtung) (2026-12-30 04:15, slot19, 0a60ef6)
- [ ] **Tag 10 abends**: Autos biegen an Kreuzungen (nicht nur umkehren)
- [ ] **Tag 11 morgens**: Bushaltestellen aus OSM extrahieren, mit Wartehaus-Sprite
- [ ] **Tag 11 abends**: Spieler kann in Bus einsteigen (naehe + F, faehrt mit)
- [ ] **Tag 12 morgens**: Fahrradwege sichtbar (helle Linie an Strassenrand)
- [ ] **Tag 12 abends**: Radfahrer-NPCs (schneller als Fussgaenger, auf Radwegen)
- [ ] **Tag 13 morgens**: Strassennamen-Beschriftung (OSM-Name an laengeren Strassen)
- [ ] **Tag 13 abends**: Hausnummern an Gebaeuden im Innenstadtbereich
- [x] **Tag 14 morgens**: Bordstein-Textur verfeinern (helle Oberkante, dunkler Fuss) (2026-12-29 22:00, Strassen-3D v1, V1 Lichtbordstein)
- [ ] **Tag 14 abends**: Gullys und Kanalisation-Deckel auf Strassen

## Woche 3 - Beleuchtung und Tag/Nacht (12.01 - 18.01)

- [x] **Tag 15 morgens**: Tag/Nacht-Zyklus Grundgeruest (3 Min = 1 Tag, Ambient aendert sich) (2026-12-30 02:00, slot17, 3d89ae0)
- [ ] **Tag 15 abends**: Fenster leuchten nachts unterschiedlich (zufallsgesteuert ein/aus)
- [ ] **Tag 16 morgens**: Laternen leuchten nachts mit Lichtkegel um sich
- [ ] **Tag 16 abends**: Autoscheinwerfer werfen Lichtkegel nachts
- [ ] **Tag 17 morgens**: Mondlicht und Sternenhimmel (dunkel-blaue Nacht)
- [ ] **Tag 17 abends**: Sonnenauf-/untergang (orange-rot-tint 2 Min lang)
- [ ] **Tag 18 morgens**: Schattenwurf von Gebaeuden dreht sich mit Sonnenstand
- [ ] **Tag 18 abends**: Spieler hat eigenen Schattenwurf
- [ ] **Tag 19 morgens**: Neon-Schilder an Bars und Clubs (Flackern)
- [ ] **Tag 19 abends**: Reflektionen in Pfuetzen nach Regen
- [ ] **Tag 20 morgens**: Nebel am frühen Morgen und Abend (weisser Overlay)
- [ ] **Tag 20 abends**: Blitze bei Gewitter (selten, lauter Flash)
- [ ] **Tag 21 morgens**: Schneeflocken-Partikel (Winter-Overlay)
- [ ] **Tag 21 abends**: Regen-Partikel mit Aufschlag auf Boden

## Woche 4 - Vegetation, Wasser, Details (19.01 - 25.01)

- [x] **Tag 22 morgens**: Fuenf Baumsorten (Eiche, Birke, Tanne, Linde, Buche) je nach OSM-Tag (2026-12-30 03:00, slot18, 546073f)
- [ ] **Tag 22 abends**: Baumschatten dynamisch mit Sonne
- [ ] **Tag 23 morgens**: Hecken an Gaerten (OSM barrier=hedge)
- [ ] **Tag 23 abends**: Blumenbeete in Parks (bunte Pixel-Patches)
- [ ] **Tag 24 morgens**: Wasserwellen-Animation (animierter Shader auf Water-Layer)
- [ ] **Tag 24 abends**: Spiegelung von Gebaeuden auf Wasser (Reflektion)
- [ ] **Tag 25 morgens**: Moewen uber dem Hafen (fliegende Partikel-Sprites)
- [ ] **Tag 25 abends**: Fische springen aus Wasser (seltene Animation)
- [ ] **Tag 26 morgens**: Kraene am Hafen von Flensburg
- [ ] **Tag 26 abends**: Container-Terminals mit stapelbaren Containern
- [ ] **Tag 27 morgens**: Schwebefaehre Rendsburg (animiert hin und her)
- [ ] **Tag 27 abends**: Faehre Flensburg-Daenemark (gross, mit Autodeck)
- [ ] **Tag 28 morgens**: Wochenmarkt-Staende an Marktplaetzen (an Wochenenden?)
- [ ] **Tag 28 abends**: Alkoholbuden am Hafen, Fischbroetchen-Stand

## Woche 5 - AAA-Grafik-Pipeline mit WebGL (26.01 - 01.02)

Referenzen: PlayCanvas (Townscaper-Browser), Quake-3-WebGL-Ports, Modern-Warfare-Browser-Tech-Demos, die.io-Games mit Shader-Nutzung, Unity-WebGL-Showcases.

- [ ] **Tag 29 slot1-04**: Phaser auf WebGL-Renderer zwingen, FX-Pipeline aktivieren
- [ ] **Tag 29 slot2-06**: Custom-Pipeline Shader fuer Gebaeude (Fake-Normal-Map aus Pseudo-Hoehe)
- [ ] **Tag 29 slot3-08**: Bloom-Post-FX aktiv (Dachkanten, Fenster, Laternen)
- [ ] **Tag 29 slot4-10**: Partikelsystem fuer Schornstein-Rauch (Phaser 3 Particles)
- [ ] **Tag 29 slot5-12**: Partikelsystem fuer Auspuffgase am Auto-Heck
- [ ] **Tag 29 slot6-14**: Partikelsystem fuer Wasserspritzer bei Schiffen
- [ ] **Tag 29 slot7-16**: Wind-Shader fuer Baumkronen (horizontales Wiggle)
- [ ] **Tag 29 slot8-18**: Chromatic-Aberration-Post-FX bei Lichtkegeln nachts
- [ ] **Tag 29 slot9-20**: Film-Grain-Post-FX (dezent, GTA-Trevor-Vibe)
- [ ] **Tag 29 slot10-22**: Vignette-Post-FX
- [ ] **Tag 29 slot11-00**: Spielername-Floating-Text ueber Spieler
- [ ] **Tag 29 slot12-02**: Camera-Shake bei Explosionen oder Ampel zerstoeren
- [ ] **Tag 29 slot13-04**: Depth-of-Field-Effekt an Raendern des Viewports

- [ ] **Tag 30-35**: Fortgeschrittenes Shading
  - Shadow-Maps fuer Gebaeude mit Sonnenstand
  - Normal-Maps fuer Strassen (Pflastersteine)
  - Water-Shader mit animierten Wellen
  - Specular-Reflections auf Wasser
  - Fenster-Reflections (Himmelsfarbe)
  - Baum-Billboards mit Multi-Angle-Textures
  - Instanced-Rendering fuer 1000+ Objekte

## Woche 6 - Python-Pipeline-Ausbau (02.02 - 08.02)

Pipeline liegt unter `pipeline/`. Erst `python pipeline/build.py` lokal ausfuehren, dann die erzeugten `data/*.json` committen, damit der Browser sie laedt.

- [ ] Hoehendaten aus SH-Open-Data (DGM) in pipeline/build.py einbauen
- [ ] Spritesheet-Generator (Pillow) fuer Fahrzeuge, NPCs, Props (pipeline/sprites.py)
- [ ] Automatischer Landmark-Erkenner via Wikidata-Query
- [ ] GeoJSON-Simplify fuer schnelleres Laden (shapely.simplify)
- [ ] Vector-Tile-System: Welt in Chunks laden, nur sichtbare rendern
- [ ] GTFS-Realtime-Proxy in Python (fuer NAH.SH-Busse Live)
- [ ] Noise-Generator (Pillow + numpy) fuer GTA-2-artige Pflasterstein-Texturen

## Woche 7 - Gameplay-Tiefe (09.02 - 15.02)

- [ ] Inventar-System (F fuer Interact, Items aufsammeln)
- [ ] Fahrzeuge einsteigen und fahren
- [ ] Wanted-Level 0-5 mit Polizei-NPCs
- [ ] Missionen von Haendlern annehmen
- [ ] Stealing-Mechanik fuer E-Scooter
- [ ] Hunger und Erschoepfung
- [ ] Mini-Karte unten links mit Zielmarker
- [ ] Taxi-Rufen via Handy
- [ ] Kaufen in Laeden

## Woche 8 - Content-Push + Multiplayer-Stub (16.02 - 22.02)

- [ ] 50 statt 20 Landmarks pro Stadt
- [ ] Unterschiedliche NPC-Stile (Punks, Rentner, Touristen)
- [ ] Jahreszeiten-Zyklus (Winter = Schnee + kahle Baeume)
- [ ] Veranstaltungen (Weihnachtsmarkt, Hafenfest)
- [ ] WebRTC-Multiplayer-Stub (2 Spieler)
- [ ] Chat-Bubble ueber Spieler
- [ ] Savegame via LocalStorage mit Versions-Fallback

## Backlog-Prinzip

- Jeder der 13 Tasks pro Tag nimmt den OBERSTEN offenen `- [ ]`-Punkt seiner Agenda-Zone.
- Zonen (slot1-13) sind Grafik-, Infrastruktur-, Pipeline-Baustellen die parallel laufen koennen.
- Nach Erledigung: `[x] (yyyy-mm-dd HH:MM, git-sha)` eintragen.
- Falls ein Item in einem Lauf nicht komplett wird, Unteritems anhaengen.
- Code-Cleanup und Refactoring ist VERBOTEN. Nur sichtbare oder spielbare Verbesserung.
- Phaser 3 bleibt der Renderer, aber WebGL-Pipelines sind erlaubt.
- Python-Pipeline-Verbesserungen (Woche 6) sind erlaubt wenn sie zu besserer Browser-Grafik fuehren.
- Zielvision: GTA-3-Niveau im Browser, Flensburg und Rendsburg so detailliert erkennbar wie moeglich.
