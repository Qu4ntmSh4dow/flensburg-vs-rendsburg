# Design-Agenda – Flensburg vs. Rendsburg

Dieses Dokument beschreibt **nur was in Zukunft passiert** – keine Tages-Protokolle, keine Wochen-Pläne. Alle Builds arbeiten diese Liste von oben nach unten ab, nehmen den obersten offenen Punkt und bauen ihn ins Spiel.

## Leitlinie

Alles was von hier an gebaut wird, ist **Design-Verbesserung**: tiefere Farbnuancen, mehr Pixel-Detail, smoothere Bewegung, klarere Raumhierarchie, GTA-2-Nähe. Keine neuen Features ohne gestalterischen Nutzen. Jeder sichtbare Punkt im Bild bekommt mindestens 5 Farbtöne (Highlight, Mid, Shadow, Ambient Occlusion, Variation). Platte Farbflächen sind verboten.

**Referenz-Look**: GTA 2 Residential/Downtown/Industrial. Wenn's wie Google Maps aussieht, falsch. Wenn's wie GTA 5 aussieht, falsch. Wenn's wie GTA 2 Flensburg aussieht, richtig.

**Bild-Smoothness**: Fenster-Vollbild, 60 Hz stabil, Input-Reaktion unter 1 Frame (ACCEL ≥ 0.4, DECEL ≥ 0.5), Kamera folgt eng (Lerp ≥ 0.2) aber ohne Jitter, Zoom-Wechsel sauber interpoliert.

**Feines Pixel-Raster (bindend für alle Flächen-Texturen)**:
- Dachziegel-Schindel-Reihen **alle 2 Pixel** (nicht alle 4 – so grob wie zuletzt war zu blass)
- Mauerwerk-Fugen **alle 3 Pixel** horizontal, versetzt alle 6 Pixel vertikal
- Fensterrahmen mindestens **1-Pixel-Rahmen + 1-Pixel-Sprosse** innen
- Bordstein-Highlight **1-Pixel-Oberkante hell, 2-Pixel-Fuß dunkel**
- Pflasterstein-Pattern **4×4-Pixel-Steine** mit 1-Pixel-Fuge dazwischen
- Grastuffs **einzelne Pixel**, nicht Flächen – mindestens 1 Variation-Pixel alle 8×8 Pixel
- Wasser-Schaumlinie **1-Pixel-Streifen** am Ufer

**Commits**: nur sachlich-deutsch mit Umlauten, keine Attribution, keine Co-Author-Zeile, keine Slot-/Tagesmarker im Message-Text.

---

## Nahe Zukunft (das nächste Design-Upgrade)

Alles hier verändert das Spielbild binnen weniger Builds und ist handwerklich klein geschnitten.

### Palette-Vertiefung
- [x] Palette Flensburg: Highlight-Rot-Dach + Shadow-Rot-Dach + AO-Rot-Dach als eigene Hex-Konstanten (nicht on-the-fly berechnet) (2026-12-30 12:08, foerde-krieg-stdl-1200, 39f4ca7)
- [ ] Palette Rendsburg: Fachwerkbalken-Braun vs. Putz-Ocker als Paar-Hex ausarbeiten (Giebel-Lesbarkeit)
- [ ] Rasen-Grün in **5 Nuancen** auslagern (nicht nur `ground` und `park`), für zufällige Grastuffs
- [ ] Wasser-Blau in **5 Nuancen** inkl. Schaumweiß und Ufer-AO
- [ ] Asphalt-Schwarzton + 3 Grau-Flecken für Perlin-Noise-Unterlage
- [ ] Nachtpalette als eigene Objekte: Fensterlicht warmweiß 0xffd080, Laterne kalt 0x8ac0ff, Neon-Akzente Magenta/Türkis

### Gebäude-Volumen und Fassade
- [x] Mauerwerk-Fugen prozedural: 2-Pixel-dunkle Linien in Backstein-Raster auf allen Wohnhaus-Wänden (2026-12-30 12:08, foerde-krieg-stdl-1200, 39f4ca7)
- [x] Dachziegel als horizontale Schindel-Reihen (statt flacher Farbe) mit 4 Rottönen (2026-12-30 12:08, foerde-krieg-stdl-1200, 39f4ca7)
- [x] Moos-Pixel auf Nordseiten-Dächern (seltene grüne Punkte) (2026-12-30 12:08, foerde-krieg-stdl-1200, 39f4ca7)
- [ ] Fensterrahmen mit Sprossen-Kreuz (dunkler Rahmen + hellem Innenlicht)
- [ ] Fensterläden geschlossen/offen prozedural (3 Holztöne, Scharnier-AO)
- [ ] Verwitterte Flecken auf Hafen-Industriegebäuden (Rost-Streifen, abgeplatzter Putz)
- [ ] Ladeneingänge mit farbigen Streifen-Markisen (Ocker, Rot, Grün, Blau)
- [ ] Blumenkästen vor Innenstadt-Fenstern (bunte Pixel-Patches)
- [ ] Regenrinnen mit Silber-Highlight und Rost-Punkten
- [ ] Hausnummern-Schilder (klassisch Weiß, modern Schwarz)
- [ ] Werbeschilder an Hausecken (abstrahierte Marken-Blöcke, Neon-Varianten)

### Landmarks mit erkennbarer Silhouette
- [ ] Schwebefähre Rendsburg (animiert hin und her über den Kanal)
- [ ] Hafenspitze Flensburg mit rot-weißem Leuchtfeuer und Lichtstrahl nachts
- [ ] Westindienspeicher am Hafen (4 Backstein-Rottöne, rostiges Stahldach)
- [ ] Museumsberg mit Treppenstufen und Geländer
- [ ] Deutsches Haus mit Säulenfront
- [ ] ZOB mit Bussteigen und transluzentem Glasdach
- [ ] Bahnhof Flensburg mit Gleis-Schotter und Schwellen
- [ ] Bahnhof Rendsburg mit Schwebefähren-Abfahrt
- [ ] Marienkirche Flensburg (Innenstadt) mit Spitzdach
- [ ] Alter Friedhof mit Backstein-Umzäunung
- [ ] Marktplatz Rendsburg mit Brunnen (Wasser-Partikel)
- [ ] Spielplatz Volkspark Flensburg mit bunten Pixel-Geräten

### Straßen, Bordsteine, Belag
- [ ] Verkehrszeichen (Stoppschild, Vorfahrt-gewähren) mit Rückseite
- [ ] Ampeln an großen Kreuzungen, Rot-Gelb-Grün-Zyklus mit Glow nachts
- [ ] Parkende Autos entlang Straßenrand (10 % Anteil, 5 Lackfarben)
- [ ] Autos biegen an Kreuzungen (statt U-Turn)
- [ ] Bushaltestellen mit Glasdach-Sprite
- [ ] Spieler kann in Bus einsteigen (Nähe + F, fährt mit)
- [ ] Fahrradwege rot in Kreuzungen
- [ ] Radfahrer-NPCs (schneller als Fußgänger)
- [ ] Straßennamen-Beschriftung an längeren Straßen
- [ ] Gullys und Kanaldeckel (3 Grauton-Varianten, Rost-Flecken)
- [ ] Mittelstreifen durchbrochen auf Hauptstraßen, durchgezogen im Kreisverkehr
- [ ] Pflasterstein-Textur für Fußgängerzonen (Noise-generiert, 5 Grau-/Beigetöne)
- [ ] Kreisverkehr mit begrünter Mittelinsel
- [ ] Tankstellen (Shell-Gelb, Aral-Blau) an Ausfallstraßen
- [ ] Parkplätze (OSM amenity=parking) mit Markierungslinien
- [ ] Baustellen-Absperrungen (orange-rot gestreift) auf 2 Straßen
- [ ] Taxis (gelb, Dachschild) und Polizeiautos (grün-silber)
- [ ] Auto-Formen variieren (Hatchback, Kombi, Transporter, Cabrio)
- [ ] Transporter mit Firmen-Logo (DHL-Rot, UPS-Braun abstrahiert)
- [ ] Zaun-Varianten (Jägerzaun, Maschendraht, Gussgitter)
- [ ] Papierkörbe und Mülltonnen am Straßenrand

### Vegetation, Wasser, Hafen
- [ ] Baumschatten dynamisch mit Sonnenstand
- [ ] Hecken an Gärten (OSM barrier=hedge, 3 Grüntöne)
- [ ] Blumenbeete in Parks (6 Blütenfarben, zufällig)
- [ ] Wasserwellen-Animation (animierter Shader, 5 Blautöne)
- [ ] Spiegelung von Gebäuden auf Wasser (Reflexion)
- [ ] Möwen über dem Hafen (fliegende Partikel-Sprites)
- [ ] Fische springen aus dem Wasser (seltene Animation)
- [ ] Kräne am Flensburger Hafen (Stahlgerüst, Gegengewicht, Haken)
- [ ] Container-Terminals mit stapelbaren Containern (5 Grundfarben)
- [ ] Fähre Flensburg-Dänemark (mit Autodeck)
- [ ] Alkoholbuden am Hafen, Fischbrötchen-Stand
- [ ] Gras-Textur mit 5 Grüntönen plus Löwenzahn-Pixel
- [ ] Wasseroberfläche mit Schaumlinie am Ufer
- [ ] Felsen und Steine am Hafen (dunkle Pixel-Cluster, 4 Grautöne)
- [ ] Segelboote (beige Rumpf + weißes Segel), Motorboote im Kanal
- [ ] Hafenpoller, Rettungsringe (rot-weiß) an Kaikanten
- [ ] Wochenmarkt-Stände an Marktplätzen (Freitag/Samstag)

### Beleuchtung, Tag/Nacht, Wetter
- [ ] Fenster leuchten nachts zufällig ein/aus (2 Lichtwärme-Töne)
- [ ] Laternen-Lichtkegel mit radialem Gradient, AO-Ring am Fuß
- [ ] Autoscheinwerfer-Dreiecke nachts
- [ ] Mondlicht und Sternenhimmel (3 Blautöne)
- [ ] Sonnenauf-/untergang (2 Min orange-rot-warm)
- [ ] Gebäude-Schattenwurf dreht sich mit Sonne
- [ ] Spieler-Schatten hart und richtungsabhängig
- [ ] Neon-Schilder an Bars (Flackern + Chromatic Aberration)
- [ ] Pfützen-Reflexionen nach Regen
- [ ] Nebel am frühen Morgen und Abend (weißer Overlay mit Tiefen-Fade)
- [ ] Blitze bei Gewitter (selten, 1 Sekunde Taghimmel-Flash)
- [ ] Schneeflocken-Partikel (Winter)
- [ ] Regen-Partikel mit Aufschlag-Kreisen
- [ ] Rotes Blinklicht an Funktürmen nachts
- [ ] Ampel-Reflexionen auf Asphalt nachts
- [ ] Rücklichter rot bei fahrenden Autos nachts

### WebGL, Shader, Partikel, Post-FX
- [ ] FX-Pipeline aktivieren (Phaser.WEBGL, setPostPipeline)
- [ ] Custom-Pipeline-Shader für Gebäude (Fake-Normal-Map)
- [ ] Bloom-Post-FX auf Dachkanten, Fenster, Laternen
- [ ] Partikelsystem für Auto-Auspuff
- [ ] Partikelsystem für Wasserspritzer bei Schiffen
- [ ] Wind-Shader für Baumkronen (horizontales Wiggle)
- [ ] Chromatic-Aberration auf Neon
- [ ] Vignette dezent global
- [ ] Camera-Shake bei Attacke / Zerstörung
- [ ] Noise-Shader für Asphalt (körnig statt flach)
- [ ] Ambient-Occlusion-Shader an Gebäudekanten
- [ ] Palette-Shader der Grundtöne Tag/Nacht live verschiebt (ohne Sprite-Swap)

### Python-Pipeline (`pipeline/`) — damit die Grafik offline mehr Detail bekommt
- [ ] Höhendaten aus SH-Open-Data (DGM1), z-Wert pro Gebäude
- [ ] Spritesheet-Generator Fahrzeuge (10 Varianten, 4 Richtungen, 5 Lackfarben)
- [ ] Spritesheet-Generator NPCs (Fußgänger, Radfahrer, Polizist, Tourist)
- [ ] Noise-Generator Pflasterstein + Asphalt (Perlin + Voronoi)
- [ ] Noise-Generator Gras + Erdboden (Perlin)
- [ ] Wikidata-Query für Landmark-Erkennung
- [ ] GeoJSON-Simplify für Gebäude-Polygone (shapely.simplify)
- [ ] Vector-Tile-System in Chunks
- [ ] Textur-Atlas aller Dachtypen (eine PNG + Palette-JSON)
- [ ] Dachtyp-Erkenner aus Grundriss-Geometrie
- [ ] Industrie-vs-Wohnhaus-Erkenner (OSM landuse)
- [ ] Palette-Generator aus Satellitenbild (k-means, 5 Nuancen pro Flächentyp)
- [ ] Fassaden-Variations-Generator (128×128 PNG pro Gebäude)
- [ ] Dach-Variations-Generator (64×64 Schindel-Pattern, 6 Varianten)
- [ ] Street-Furniture-Spritesheet (Bänke, Papierkörbe, Poller, Blumenkästen)

### Smoothness und Interface
- [ ] Kamera-Lerp verfeinern (Spring-Physics statt linearer Lerp)
- [ ] Deadzone der Kamera adaptiv (bei Sprint größer, beim Stehen kleiner)
- [ ] Minimap-Edges mit sanftem Fade statt hartem Rand
- [ ] HUD-Elemente mit `transition: opacity` einblenden
- [ ] Zoom-Übergänge interpoliert (bei Teleport, Innenstadt-Nähe)
- [ ] Speed-Lines beim Sprint als Post-FX
- [ ] Pause-Overlay (P-Taste), halb-transparent, Spiel eingefroren
- [ ] Minimap folgt Vollbild-Resize (unten rechts bleibt unten rechts)

---

## Ferne Zukunft (wenn das Design steht)

### Gameplay-Tiefe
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

### Content
- [ ] 50 Landmarks pro Stadt statt 20
- [ ] NPC-Stile: Punks, Rentner, Touristen, Studenten
- [ ] Jahreszeiten-Zyklus (Winter = Schnee + kahle Bäume)
- [ ] Veranstaltungen (Weihnachtsmarkt Flensburg, Hafenfest Sommer)
- [ ] Lokal-Flair: Flensburger Rum-Fass irgendwo versteckt, Tierpark Kieker
- [ ] 50 Autos gleichzeitig statt 30

### Multiplayer und Release
- [ ] WebRTC-Multiplayer-Stub (2 Spieler)
- [ ] Chat-Bubble über Spieler
- [ ] Deployment auf itch.io
- [ ] Deployment auf GitHub Pages
- [ ] Trailer-GIFs
- [ ] Release-Trailer

---

## Regeln für jeden Build

1. **Oberster offener `- [ ]`-Punkt zuerst**, Keyword-Filter bei Nacht-Slots.
2. **5 Farbnuancen pro Fläche** sind Pflicht (Highlight, Mid, Shadow, AO, Variation).
3. **Vollbild-Smoothness**: nichts darf bei Resize brechen, keine 30-fps-Drops.
4. **Umlaute (ä, ö, ü, ß)** in jedem Commit-Text und jeder Notiz.
5. **Keine Co-Author-Zeile, keine Claude-Attribution, kein Slot-/Tagesmarker** im Commit-Text.
6. **Commits deutsch und sachlich**: beschreibe die Farbe oder das Detail, nicht den Ablauf.
7. Erledigt wird hier in dieser Agenda als `- [x]` markiert, zusammen mit kurzem Hex-Hinweis falls Palette betroffen (z. B. `- [x] Rasen tiefer (0x4a6b1e statt 0x7ca040)`).
