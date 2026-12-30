# Backlog – Grafik, Details, Python

## ZIELBILD (bindend für jeden Build)

**Referenz**: https://retroonline.net/Windows/Grand%20Theft%20Auto%202
GTA-2-Retro-Online-Look mit Flensburg und Rendsburg als Map.

- **Perspektive**: Top-Down leicht geneigt wie GTA 2, Kamera folgt Spieler
- **Farben**: gesättigt, hart, GTA-2-Palette (Türkis, Orange, Lila, Giftgrün, Neon-Pink). Nicht naturalistisch.
- **Schatten**: hart, keine Soft-Shadows oder Shadow-Maps
- **Gebäude**: flat shaded Pixel-Art mit markanten Einzelfarben, Pseudo-3D-Side-Walls, aber in satten Farben, nicht realistisch
- **Straßen**: schwarz-grau mit weißen Mittelstreifen und Zebrastreifen
- **Fahrzeuge**: klein, rund, klare Grundfarbe pro Auto wie in GTA 2
- **Beleuchtung**: nachts Neon-Schilder, Laternen-Kegel, Autoscheinwerfer – allesamt mit Bloom
- **KEIN** Photorealismus, KEIN Shadow-Mapping, KEIN Normal-Mapping, KEIN Film-Grain, KEIN DOF
- **JA** zu WebGL-Shadern, wenn sie den GTA-2-Vibe verstärken (Bloom, Chromatic Aberration an Neon, Vignette), nicht wenn sie realistischer machen

Jeder Build vergleicht sich gedanklich mit GTA-2-Screenshots. Wenn's wie GTA 5 aussieht, falsch. Wenn's wie Google Maps aussieht, falsch. Wenn's wie GTA 2 Flensburg aussieht, richtig.

**DETAIL-REGEL (hart)**: Jede Fläche – Dach, Wand, Straße, Gras, Wasser – braucht **mindestens 5 Farbnuancen** derselben Grundfarbe. Keine platten Farbflächen mehr. Es gibt immer Highlight (hellster Pixel oben/Sonnenseite), Mid (Grundton), Shadow (Schattenseite, dunkler), Ambient Occlusion (fast schwarz an Kanten und Ritzen) und mindestens einen Zwischenton, z. B. ein verwitterter Fleck oder eine zufällige Textur-Variation. Dachziegel sichtbar, Mauerwerk mit Fuge, Fenster-Rahmen, Schatten-Stufen. Wer mit weniger auskommt, macht es zu platt – mehr Nuance rein.

---

## Arbeitsweise

Keine Tage, keine Wochen. Jeder Autobuild-Slot nimmt den obersten offenen `- [ ]` aus dem passenden Bereich (per Keyword-Filter bei Nacht-Slots, sonst beliebig von oben nach unten). Erledigt wird `- [x] (<Datum HH:MM>, slotXX, <sha>)` abgehakt. Commits **ohne** Co-Author-Zeile, **ohne** Claude-Attribution – nur der eigentliche Grafik-/Detail-/Pipeline-Beitrag im Message-Text.

Wenn ein Punkt in einem Lauf nicht komplett wird: Unterpunkte anhängen, nächster Lauf macht weiter. Die Reihenfolge innerhalb eines Bereichs ist Priorität – oben sichtbarste Verbesserung, unten Feinschliff.

**Grafik und Details haben Vorfahrt**. Python-Pipeline wird parallel ausgebaut, weil sie die Grafik direkt besser macht (Spritesheets, Noise-Texturen, Simplify, Höhendaten). Entwicklung beschleunigen: jeder Slot soll **real sichtbaren** Fortschritt pro Lauf liefern, keine halbfertigen Wireframes.

---

## Gebäude, Volumen, Details

- [x] (2026-12-29 abends, c7ff8cf) Nordertor als 3D-Backsteintor mit Bogen und Spitzdach
- [x] (2026-12-29 20:40, 3c18647) Johanniskirche mit Turm und Spitze
- [x] (2026-12-29 22:05, b9ede1e) Rathaus Flensburg mit Giebelfassade, Uhr
- [x] (2026-12-29 23:00, slot14, 19f14a2) Marienkirche Rendsburg als 3D-Backsteinbau
- [x] (2026-12-30 00:05, slot15, 2859273) Hochbrücke Rendsburg als Stahlkonstruktion über den Kanal
- [x] (2026-12-30 06:05, slot01, 860d8e9) Vier Dachtypen prozedural: Satteldach, Walmdach, Flachdach, Zeltdach
- [x] (2026-12-30 05:10, slot20, e2af2a6) Schornsteine mit animiertem Rauch
- [x] (2026-12-30 07:26, slot-am, a18ca93) Antennen, Sat-Schüsseln auf Dächern
- [x] (2026-12-30 08:45, slot03) Giebelfassaden mit Fenster-Rahmen und Fensterläden
- [x] (2026-12-30 10:00, slot04, b225e19) Balkone an Mehrfamilienhäusern
- [x] (2026-12-30 11:20, slot05, c29b424) Ladeneingänge an Erdgeschoss von Straßenhäusern (farbige Markise mit Streifen + 5 Farbtönen)
- [ ] Graffitis / Werbe-Tags auf großen Wänden (prozedurale Platzierung, 5+ Farben pro Tag)
- [ ] Hauseingänge markieren (dunkle Öffnung mit Nummer, warmes Lichtglimmen) am Spieler-Zuhause
- [ ] Mauerwerk-Fugen: einzelne Backsteinreihen sichtbar, **5 Farbvarianten pro Wand** (Highlight, Mid, Shadow, AO, verwitterter Fleck)
- [ ] Dachziegel-Textur: kleine Schindelreihen statt flaches Dachrot, 4 Rottöne + Moosfleck
- [ ] Fensterläden (offen/zu) prozedural, mit Scharnier-Schatten, 3 Holztöne
- [ ] Blumenkästen vor Fenstern in Innenstadt-Häusern (bunte Pixel-Patches)
- [ ] Regenrinnen an Hauskanten (silberner Pixel-Streifen mit Rost-Punkten)
- [ ] Hausnummern an Gebäuden im Innenstadtbereich
- [ ] Schilder über Ladeneingängen (Pixel-Logos für Bäcker, Kiosk, Döner, Apotheke)
- [ ] Werbeschilder an Hausecken (Markenlogos als abstrahierte Pixel-Blocks, Neon-Varianten)
- [ ] Specker-Steinchen in Betonflächen (Noise-Dots auf grauen Flächen, 4 Grautöne)
- [ ] Verwitterte Fassaden in Hafen-Industriegebieten (dunkle Flecken, Rost-Streifen, abgeplatzter Putz)
- [ ] Dachrinnen-Übergänge mit kleinen Rohrstücken (3D-Pixel-Detail an Hauskanten)
- [ ] Erker, Zwerchhäuser und Mansarden prozedural auf größeren Häusern
- [ ] Türgriffe als 1-Pixel-Highlight an Haustüren
- [ ] Hausnummer-Schilder in zwei Stilen (klassisch weiß + modern schwarz)

## Landmarks

- [ ] Schwebefähre Rendsburg (animiert hin und her über Kanal)
- [ ] Hafenspitze Flensburg mit Leuchtfeuer (rot-weißer Turm, Lichtstrahl nachts)
- [ ] Westindienspeicher am Hafen (Backstein, 4 Rottöne, rostiges Stahldach)
- [ ] Museumsberg mit Treppe hoch (Stufen prozedural, Geländer)
- [ ] Deutsches Haus (Theater) mit Säulenfront
- [ ] ZOB mit Bussteigen und Glasdach (transluzentes Dach)
- [ ] Bahnhof Flensburg mit Gleisanlage (Schotter-Textur, Gleise mit Schwellen)
- [ ] Bahnhof Rendsburg mit Schwebefähre-Abfahrt
- [ ] Marienkirche Flensburg (Innenstadt) mit Spitzdach
- [ ] Alter Friedhof mit Backstein-Umzäunung
- [ ] Deutsches Grenzbüro (Harrislee)
- [ ] Marktplatz Rendsburg mit Brunnen (Wasser-Partikel)
- [ ] Spielplatz Volkspark in Flensburg (bunte Pixel-Spielgeräte)

## Straßen, Verkehr, Infrastruktur

- [x] (2026-12-30 01:05, slot16, 793cd34) Zebrastreifen an Kreuzungen
- [x] (2026-12-29 22:00, Straßen-3D v1) Bordstein-Textur verfeinern (helle Oberkante, dunkler Fuß)
- [x] (2026-12-30 04:15, slot19, 0a60ef6) Multi-Frame-Walk-Animation Spieler (4 Frames pro Richtung)
- [ ] Verkehrszeichen (Stoppschilder, Vorfahrt-gewähren) an Kreuzungen, rückseitig sichtbar
- [ ] Ampeln an großen Kreuzungen, animiert (Rot-Gelb-Grün-Zyklus, Glow nachts)
- [ ] Parkende Autos entlang Straßenrand (statisch, 10 % der Autos, 5 Lackfarben)
- [ ] Autos biegen an Kreuzungen (nicht nur umkehren)
- [ ] Bushaltestellen aus OSM extrahieren, mit Wartehaus-Sprite (Glas + Dach)
- [ ] Spieler kann in Bus einsteigen (nähe + F, fährt mit)
- [ ] Fahrradwege sichtbar (helle Linie am Straßenrand, rot eingefärbt in Kreuzungen)
- [ ] Radfahrer-NPCs (schneller als Fußgänger, auf Radwegen)
- [ ] Straßennamen-Beschriftung (OSM-Name an längeren Straßen)
- [ ] Gullys und Kanalisation-Deckel auf Straßen (3 Grauton-Varianten, Rost-Flecken)
- [ ] Mittelstreifen durchbrochen auf Hauptstraßen, durchgezogen auf Kreisverkehr
- [ ] Pflasterstein-Textur für Fußgängerzonen (Noise-generiert via Python, 5 Grau-/Beigetöne)
- [ ] Kreisverkehre mit Mittelinsel (begrünt) an großen Kreuzungen
- [ ] Tankstellen (Shell-Gelb oder Aral-Blau) auf Ausfallstraßen
- [ ] Parkplätze (OSM amenity=parking) mit Markierungslinien
- [ ] Baustellen-Absperrungen (orange-rot gestreift) randomisiert auf 2 Straßen
- [ ] Taxis (gelb, mit Dachschild) als eigene Auto-Variante
- [ ] Polizeiautos (grün-silber) in seltenen Fällen (1 pro Stadt)
- [ ] Autos leicht variieren (Hatchback, Kombi, Transporter, Cabrio offen)
- [ ] Transporter mit Firmen-Logo auf Seite (DHL-Rot, UPS-Braun abstrahiert)
- [ ] Straßenschilder (grün = Autobahn, blau = Ortsschild, gelb = Bus)
- [ ] Zaun-Varianten: Jägerzaun, Maschendraht, Gussgitter (Pixel-Muster)
- [ ] Papierkörbe und Mülltonnen am Straßenrand (grau/schwarz, gelber Deckel = Gelbe Tonne)

## Beleuchtung, Tag/Nacht, Wetter

- [x] (2026-12-30 02:00, slot17, 3d89ae0) Tag/Nacht-Zyklus Grundgerüst (3 Min = 1 Tag, Ambient ändert sich)
- [ ] Fenster leuchten nachts unterschiedlich (zufallsgesteuert ein/aus pro Fenster, 2 Lichtwärme-Töne)
- [ ] Laternen leuchten nachts mit Lichtkegel um sich (weicher Gradient, AO-Ring am Fuß)
- [ ] Autoscheinwerfer werfen Lichtkegel nachts (zwei Strahlen, dreieckig)
- [ ] Mondlicht und Sternenhimmel (dunkel-blaue Nacht, 3 Blautöne)
- [ ] Sonnenauf-/untergang (orange-rot-tint 2 Min lang, warmer Himmel)
- [ ] Schattenwurf von Gebäuden dreht sich mit Sonnenstand
- [ ] Spieler hat eigenen Schattenwurf (hart, richtungsabhängig)
- [ ] Neon-Schilder an Bars und Clubs (Flackern, Chromatic Aberration)
- [ ] Reflektionen in Pfützen nach Regen (himmelblaue Spiegelung)
- [ ] Nebel am frühen Morgen und Abend (weißer Overlay, Tiefen-Fade)
- [ ] Blitze bei Gewitter (selten, lauter Flash, 1 Sekunde Taghimmel)
- [ ] Schneeflocken-Partikel (Winter-Overlay)
- [ ] Regen-Partikel mit Aufschlag auf Boden (kleine Kreise)
- [ ] Rotes Blinklicht an Funktürmen und hohen Gebäuden (nachts)
- [ ] Ampel-Reflektionen auf Straßen-Asphalt (nachts)
- [ ] Rückleuchten rot bei fahrenden Autos nachts
- [ ] Leuchtwerbung an Shopping-Centern
- [ ] Baustellen-Baken mit gelbem Flackerlicht nachts

## Vegetation, Wasser, Hafen

- [x] (2026-12-30 03:00, slot18, 546073f) Fünf Baumsorten je nach OSM-Tag
- [ ] Baumschatten dynamisch mit Sonne
- [ ] Hecken an Gärten (OSM barrier=hedge, 3 Grüntöne)
- [ ] Blumenbeete in Parks (bunte Pixel-Patches, 6 Blütenfarben randomisiert)
- [ ] Wasserwellen-Animation (animierter Shader auf Water-Layer, 5 Blautöne)
- [ ] Spiegelung von Gebäuden auf Wasser (Reflektion)
- [ ] Möwen über dem Hafen (fliegende Partikel-Sprites)
- [ ] Fische springen aus Wasser (seltene Animation)
- [ ] Kräne am Hafen von Flensburg (Pixel-Stahlgerüst, Gegengewicht, Haken)
- [ ] Container-Terminals mit stapelbaren Containern (rot, blau, gelb, grau, grün)
- [ ] Fähre Flensburg-Dänemark (groß, mit Autodeck)
- [ ] Alkoholbuden am Hafen, Fischbrötchen-Stand
- [ ] Gras-Textur mit 5 Grüntönen statt einer Farbe (Python-Noise, zusätzlich Löwenzahn-Pixel)
- [ ] Wasseroberfläche mit leichten Schaumlinien am Ufer
- [ ] Felsen und Steine am Hafen (dunkle Pixel-Cluster, 4 Grautöne)
- [ ] Segelboote im Hafen (beige Rumpf + weißes Segel)
- [ ] Motorboote im Kanal (klein, weiß, mit Spiegelbild)
- [ ] Hafenpoller (kurze schwarze Zylinder) am Kai
- [ ] Rettungsringe (rot-weiß) an Hafenkanten
- [ ] Baumstumpf-Varianten für Winter (keine Blätter, braune Äste)
- [ ] Wochenmarkt-Stände an Marktplätzen (Freitag/Samstag, bunte Markise)

## WebGL, Shader, Partikel, Post-FX

- [ ] Phaser auf WebGL-Renderer zwingen, FX-Pipeline aktivieren
- [ ] Custom-Pipeline-Shader für Gebäude (Fake-Normal-Map aus Pseudo-Höhe)
- [ ] Bloom-Post-FX aktiv (Dachkanten, Fenster, Laternen)
- [ ] Partikelsystem für Auspuffgase am Auto-Heck
- [ ] Partikelsystem für Wasserspritzer bei Schiffen
- [ ] Wind-Shader für Baumkronen (horizontales Wiggle)
- [ ] Chromatic-Aberration-Post-FX bei Lichtkegeln nachts
- [ ] Vignette-Post-FX (dezent)
- [ ] Camera-Shake bei Explosionen oder Ampel zerstören
- [ ] Shader für Wasserwellen (sin-Welle auf Vertex-Position)
- [ ] Noise-Shader für Asphalt (körnige Textur statt flach)
- [ ] Ambient-Occlusion-ish-Shader an Gebäudekanten (dunkler Rand)
- [ ] Spielername-Floating-Text über Spieler
- [ ] HUD-Overlays: Tacho bei Autofahren, Minimap-Kompass
- [ ] Partikel-Sprite-Pool für Rauch, Funken, Blätter (10 000+ Partikel mit Instancing)
- [ ] Palette-Shader der Grundtöne live verschiebt (Tag/Nacht/Winter) ohne Sprite-Swap

## Python-Pipeline (parallel zur Grafik, beschleunigt alles)

Pipeline liegt unter `pipeline/`. `python pipeline/build.py` lokal, dann `data/*.json` committen. Ziel: weniger Last im Browser, mehr pre-computed Detail, mehr Grafik-Pracht ohne Runtime-Kosten.

- [ ] Höhendaten aus SH-Open-Data (DGM1) einbauen, pro Gebäude ein z-Wert
- [ ] Spritesheet-Generator (Pillow) für Fahrzeuge (10 Varianten, 4 Richtungen, 5 Lackfarben)
- [ ] Spritesheet-Generator für NPCs (Fußgänger, Radfahrer, Polizist)
- [ ] Noise-Generator (Pillow + numpy) für Pflasterstein- und Asphalt-Texturen (Perlin + Voronoi)
- [ ] Noise-Generator für Gras- und Erdboden-Texturen (Perlin)
- [ ] Wikidata-Query für Landmark-Erkennung (über Name-Tag hinaus)
- [ ] GeoJSON-Simplify für Gebäude-Polygone (shapely.simplify) – schneller Load
- [ ] Vector-Tile-System: Welt in Chunks, nur sichtbare aktiv
- [ ] GTFS-Realtime-Proxy für NAH.SH-Busse (Live-Positionen im Spiel)
- [ ] Textur-Atlas für alle Dachtypen (eine .png für alle Varianten + Palette-JSON)
- [ ] Automatischer Dachtyp-Erkenner aus Grundriss-Geometrie
- [ ] Automatische Erkennung von Industriegebäude vs. Wohnhaus (OSM landuse)
- [ ] Baumbestand-Dichte aus OSM mit Pillow visualisiert als Dichte-Map
- [ ] Laternen aus OSM highway=lamp als Punkt-Liste in data/*.json
- [ ] Bushaltestellen (highway=bus_stop) separiert in data/*.json
- [ ] Pre-computed-Shadow-Masks als PNG pro Gebäude-Richtung
- [ ] Palette-Generator: nimmt Satellitenbild und extrahiert dominante Farben per k-means (**liefert 5-Farben-Palette pro Flächentyp**)
- [ ] Facade-Variation-Generator: pro Gebäude eindeutige Fassaden-Textur (Backstein, Putz, Fachwerk) als 128×128-PNG
- [ ] Dach-Variation-Generator: Dachziegel-Pattern als 64×64-PNG, 6 Varianten
- [ ] Street-Furniture-Spritesheet: Bänke, Papierkörbe, Poller, Blumenkästen
- [ ] Vehicle-Damage-Variations: dieselbe Autofarbe mit 3 Verschleißstufen

## Fortgeschrittenes Shading (nur wenn Basis sitzt)

- [ ] Shadow-Maps für Gebäude mit Sonnenstand
- [ ] Normal-Maps für Straßen (Pflastersteine)
- [ ] Water-Shader mit animierten Wellen + Specular
- [ ] Fenster-Reflections (Himmelsfarbe spiegelt)
- [ ] Baum-Billboards mit Multi-Angle-Textures
- [ ] Instanced-Rendering für 1000+ Objekte
- [ ] Light-Cookie-Textures für Laternen (Form des Lichtkegels)
- [ ] Gloss-Effekt auf nassen Straßen nach Regen

## Gameplay-Tiefe (nach Grafik)

- [ ] Inventar-System (F für Interact, Items aufsammeln)
- [ ] Fahrzeuge einsteigen und fahren
- [ ] Wanted-Level 0–5 mit Polizei-NPCs
- [ ] Missionen von Händlern annehmen
- [ ] Stealing-Mechanik für E-Scooter
- [ ] Hunger und Erschöpfung
- [ ] Taxi-Rufen via Handy
- [ ] Kaufen in Läden
- [ ] Punkte-System für zerstörte Props
- [ ] Verfolgungsjagd-Logik mit Polizei-Autos
- [ ] Savegame via LocalStorage mit Versions-Fallback

## Content-Push

- [ ] 50 statt 20 Landmarks pro Stadt
- [ ] Unterschiedliche NPC-Stile (Punks, Rentner, Touristen, Studenten)
- [ ] Jahreszeiten-Zyklus (Winter = Schnee + kahle Bäume)
- [ ] Veranstaltungen (Weihnachtsmarkt in Flensburg, Hafenfest im Sommer)
- [ ] Specific-Lokal-Flair: Flensburger Rum-Fass irgendwo versteckt, Kieker Tierpark
- [ ] WebRTC-Multiplayer-Stub (2 Spieler)
- [ ] Chat-Bubble über Spieler

## Backlog-Prinzip

- Jeder Slot (13 Tag + 7 Nacht) nimmt den OBERSTEN offenen `- [ ]` des passenden Bereichs oder generell oben.
- Nach Erledigung: `- [x] (<yyyy-mm-dd HH:MM>, slotXX, <sha>)` eintragen.
- Falls nicht komplett, Unteritems anhängen.
- Code-Cleanup und Refactoring ist VERBOTEN. Nur sichtbare oder spielbare Verbesserung.
- Phaser 3 bleibt der Renderer, WebGL-Pipelines sind erlaubt.
- Python-Pipeline-Verbesserungen sind gleichwertig zu Grafik – sie ermöglichen bessere Grafik offline.
- **Jeder Commit ohne Co-Author-Zeile, ohne Claude-Attribution.**
- **Jede Fläche mindestens 5 Farbnuancen (Highlight, Mid, Shadow, AO, Variation) – sonst zurück zur Palette.**
- Zielvision: GTA-3-Niveau im Browser, Flensburg und Rendsburg so detailliert erkennbar wie möglich.
