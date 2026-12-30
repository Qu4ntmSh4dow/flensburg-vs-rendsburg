# Design-Agenda – Flensburg vs. Rendsburg

Dieses Dokument beschreibt **nur was in Zukunft passiert** – keine Tages-Protokolle, keine Wochen-Pläne. Alle Builds arbeiten diese Liste von oben nach unten ab, nehmen den obersten offenen Punkt und bauen ihn ins Spiel.

## Leitlinie

Alles was von hier an gebaut wird, ist **Design-Verbesserung in Richtung Pennergame-Ästhetik, verortet in Flensburg und Rendsburg**: warme, verranzte Pixel-Welt, isometrisch-schräge Vogelperspektive, comic-überzeichnete Details, Groß­stadt-Milieu von unten. Keine neuen Features ohne gestalterischen Nutzen. Jeder sichtbare Punkt im Bild bekommt mindestens 5 Farbtöne (Highlight, Mid, Shadow, Ambient Occlusion, Variation). Platte Farbflächen sind verboten.

**Referenz-Look – PENNERGAME (bindend, verdrängt den alten GTA-2-Fokus)**:
- **Perspektive**: isometrische 2.5D-Pseudo-Vogelperspektive mit ca. 30° Neigung (Side-Walls sichtbar, Dach versetzt). Nicht reines Top-Down.
- **Palette**: warme, erdige Grundtöne – Backstein-Rotbraun, Fachwerk-Ocker, Dreckgrau, Senfgelb, Weinrot, Dreckgrün, Ziegelstaub-Orange. Keine knallige GTA-2-Neon-Palette. Kalte Töne (Kanalwasser, Nacht, Laternen) erlaubt als Kontrast.
- **Gebäude**: schmale 2–3-stöckige Mietshäuser in Reihe, teils mit **Graffiti** an Wänden, teils mit **vernagelten Fenstern**, farbige Markisen (Ocker, Weinrot, Dreckgrün), Wäscheleinen zwischen Häusern, schmale Haustüren mit Klingelschild, **Satellitenschüsseln** und **Antennen** auf jedem Dach.
- **Straßen**: Kopfsteinpflaster mit **Zigarettenkippen**, Kaugummi-Flecken, nassen Pfützen, Risse. Gullys und Kanaldeckel klar sichtbar. Fahrbahnbemalung angegriffen.
- **Props (charakteristisch)**: Pfandflaschen-Stapel, graue/grüne Mülltonnen (öffenbar), schmiedeeiserne Bänke, klassische Berlin-Laternen, Kneipen-Schilder, Dönerbuden, Kiosk-Schaufenster, Spielhallen-Neon, Zeitungsautomaten, Baustellenabsperrung, Autowracks am Straßenrand.
- **Figuren**: Chibi-artige Pixel-Charaktere mit grossen Koepfen und kurzen Beinen, Trenchcoat/Jacke, Mütze/Schiebermütze, Flasche in Hand, Einkaufswagen voller Pfandflaschen.
- **Lokaler Bezug Flensburg**: **Flensburger Pilsener** (Bügelverschluss-Flasche als Deko-Item), **Rote Straße** als Kneipenmeile, **Hafen** mit Fischbuden, **Südermarkt** mit Marktständen, **Exerzierplatz** als Flaschensammler-Spot, **ZOB** mit Pennerecke, **Nordertor** als Wahrzeichen.
- **Lokaler Bezug Rendsburg**: **Kanalpromenade** am Nord-Ostsee-Kanal, **Hochbrücke** dominant im Hintergrund, **Altstädter Markt**, **Schleuse**, **Schwebefähre** unter der Brücke.
- **HUD/Font**: nostalgisch-grunge Pixelfont-Optik, dunkelbraun-ocker Rahmen statt der aktuellen schwarzen Boxen.
- **Stimmung**: oft Dämmerung, Regen, Nacht. Wenn's ungemütlich aussieht, ist es richtig. Wenn's clean wie ein Google-Street-View-Rendering wirkt, falsch.

Wenn's wie **Pennergame in Flensburg** aussieht, richtig. Wenn's wie Google Maps aussieht, falsch. Wenn's wie Sim City 4 aussieht, falsch.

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

### Pennergame-Umbau (oberste Priorität – muss morgen früh sichtbar sein)
- [x] **Palette-Umbau**: Flensburg-/Rendsburg-Grundtöne auf Pennergame-Warmbraun, Ocker, Dreckgrau, Senfgelb umstellen. Keine knalligen Farben als Grundton mehr – nur Akzente (Weinrot für Kneipen, Senfgelb für Markisen, Türkis-Kalt nur für Kanal und Nacht) (2026-12-30, Grundtöne bereits in ef02b57; jetzt Pennergame-Akzente kneipe/markise/graffiti/pilsener je 5 Nuancen Hi/Mid/Sh/AO/Var: kneipe 0xe25028/0xc03018/0x8a2010/0x4a0e08/0xa82418, markise 0xd09c40/0x9c7020/0x6a4810/0x382408/0xb07820, graffiti 0x90e078/0x58c050/0x3a8028/0x184a20/0xc06040, pilsener 0x4a3024/0x2a1814/0x180c08/0x080402/0xe8b840)
- [x] **Isometrische Verstärkung**: Side-Walls der Gebäude 1,4× höher, Dach-Offset nach oben-links verstärken (dramatischerer 2.5D-Look) (2026-12-30, vh von min(16, levels*2.5) auf min(22, levels*3.5) = 1,4× — SUN_OFFSET_X von -0.35 auf -0.5 und SUN_OFFSET_Y von -1.0 auf -1.3 für dramatischere Nord-West-Verschiebung des Dachs)
- [ ] **Flensburger-Pilsener-Bügelverschluss-Flaschen** als Boden-Props an Mülltonnen, Bänken, Hauseingängen (Pfandflaschen-Stapel, ca. 10 pro Standort)
- [x] **Mülltonnen** grau/grün mit Deckel (12×14 Pixel, 5 Grauton-Nuancen, dreckige Stellen, Rost), an jeder dritten Hausecke (2026-12-30, grau Hi 0x4c5250/Mid 0x343a38/Sh 0x24282a/AO 0x12161a/Rost 0x6a2a18, gruen Hi 0x56783a/Mid 0x3a5230/Sh 0x253418/AO 0x101a08; 3822 Tonnen, jede 21. gruen, Pfandstapel alle 15)
- [ ] **Schmiedeeiserne Berlin-Laternen** statt der aktuellen Lampen (hoher Pfosten, bogenförmig, Globe-Schirm) – bestehendes `makeLampSprite` upgraden
- [ ] **Kneipen-Eingänge**: dunkle Tür mit **Neon-Schild** (Flensburger-Pilsener-Logo, "Dittmer's Eck", "Zur roten Laterne") an 8 Orten in Flensburg Rote Straße, 4 in Rendsburg Altstädter Markt
- [ ] **Dönerbuden und Kioske** mit beleuchtetem Schaufenster (gelb-warm), Werbe-Aufsteller davor
- [ ] **Spielhallen-Neon** in Pink/Orange (seltene Spots, 2 in jeder Stadt)
- [ ] **Graffiti-Tags** auf 20 % der Gebäudewände (Spray-Buchstaben, 3 Farbvarianten pro Tag, 8×6 bis 16×10 Pixel)
- [ ] **Vernagelte Fenster** an 10 % der Erdgeschoss-Fenster (3 waagerechte Holz-Bretter, Nägel als 1-Pixel-Highlights)
- [ ] **Wäscheleinen** zwischen Mehrfamilienhäusern über schmalen Innenhöfen (T-Shirts, Hosen, Laken als Pixel-Patches)
- [ ] **Satellitenschüsseln** auf 30 % der Dächer (12×12 Pixel grauer Teller mit schwarzem Arm)
- [ ] **Zigarettenkippen und Kaugummi-Flecken** auf Bürgersteigen (1–2 Pixel große braune/schwarze Punkte, prozedural verteilt, 5 % Dichte)
- [ ] **Pfützen** auf Straßen, die nach Regen Himmel spiegeln (dunkelgraue Blobs mit 1-Pixel-Highlight-Linie)
- [ ] **Autowracks** als seltene Straßenprops (2 pro Stadt, grau-verrostet mit kaputter Scheibe)
- [ ] **Schmiedeeiserne Bänke** an Marktplätzen und Promenaden (Holzlatten + schwarzer Gusseisen-Rahmen)
- [ ] **Zeitungsautomaten und Briefkästen** gelbe/rote 1-Pixel-Akzente an Hausecken
- [ ] **Pennergame-Spieler-Sprite**: Chibi-Figur mit grossem Kopf, Mantel, Mütze, Flaschenhand (18×20 Pixel, 4 Frames pro Richtung, warme Erd-Palette)
- [ ] **Penner-NPCs**: Mantel + Mütze, Flasche in Hand, teils mit Einkaufswagen, teils auf Bänken sitzend (5 Charakter-Varianten: Rentner, Rocker, alte Dame, Jugendlicher, Veteran)
- [ ] **Einkaufswagen voller Pfandflaschen**: Pixel-Prop (14×12), Räder mit Schatten, Flaschen-Stapel oben
- [ ] **Flensburger-Pilsener-Fass** irgendwo als Easter Egg (12×14 Pixel, Holzmaserung, Metallbänder)
- [ ] **Kanalpromenade Rendsburg** mit Geländer, Bänken, Pollern (echte Prom entlang Nord-Ostsee-Kanal)
- [ ] **HUD im Pennergame-Stil**: dunkelbraun-ocker Rahmen statt schwarzer Boxen, Pixelfont, Ikonen-Bar (Pfand-Münze, Flasche, Herz) am unteren Bildrand
- [ ] **Anklickbare Pfandflaschen** auf Boden (Spieler läuft drauf → Flasche verschwindet, Pfand-Counter +0,25 €)

### Wahrzeichen als echte Pixel-Sprites (Pennergame-Stil, kein generischer Gebäude-Blob)
- [ ] **Nordertor Flensburg**: historisches Stadttor aus rotem Backstein mit zwei runden Treppengiebeln und mittigem Spitzbogen-Durchgang. Sprite ca. 48×56 Pixel, Backstein-Rotbraun in 5 Nuancen, verwitterte Kupferzier, kleines Wappen in der Mitte. Als Landmark-Objekt an lat 54.7918 / lon 9.4318.
- [ ] **Exerzierplatz (Exe) / Friesischer Berg**: große Freifläche mit Dreckgrün-Rasen, ringsum alte Kastanien-Bäume (dickerer Stamm, breite Krone), 4–6 schmiedeeiserne Bänke verteilt, 2 Flaschensammler-Spots (Haufen von Pilsener-Flaschen + Einkaufswagen). Markt-Zelte am Südrand bei Volksfest-Variante.
- [ ] **Hafen-Casino beim ZOB**: breites flaches Gebäude mit großem Neon-Schriftzug "CASINO" in Pink/Türkis auf dem Dach, verspiegelte dunkle Scheiben, Palmen-Deko links und rechts der Eingangstür, rot-weißer Teppich davor. Bei Nacht leuchtet das Neon doppelt stark. Platzierung beim ZOB (lat 54.7818 / lon 9.4395).
- [ ] **ZOB Flensburg mit fahrenden Bussen**: gepflasterter Platz mit 6 nummerierten Haltebuchten (gelbe Linien), 3 Bushaltestellen-Häuschen aus Glas mit Fahrplan-Aushang, **2 fahrende Autobus-Sprites** (28×12 Pixel, Autokraft-Rot-Weiß oder NAH.SH-Gelb-Blau), die am ZOB entlangfahren und an den Haltebuchten kurz stehen bleiben.

### Palette-Vertiefung
- [x] Palette Flensburg: Highlight-Rot-Dach + Shadow-Rot-Dach + AO-Rot-Dach als eigene Hex-Konstanten (nicht on-the-fly berechnet) (2026-12-30 12:08, foerde-krieg-stdl-1200, 39f4ca7)
- [ ] Palette Rendsburg: Fachwerkbalken-Braun vs. Putz-Ocker als Paar-Hex ausarbeiten (Giebel-Lesbarkeit)
- [ ] Rasen-Grün in **5 Nuancen** auslagern (nicht nur `ground` und `park`), für zufällige Grastuffs
- [x] Wasser-Blau in **5 Nuancen** inkl. Schaumweiß und Ufer-AO (2026-12-30, Flensburg Förde waterHi 0x3a7098 / Mid 0x204868 / Sh 0x12304a / AO 0x061828 / Foam 0xa8c8d8; Rendsburg Kanal waterHi 0x2a68a4 / Mid 0x14407a / Sh 0x0a2a56 / AO 0x04142c / Foam 0xa0bcd4; 4 px breiter AO-Rand, Sh-Grundfläche, 1 px Foam-Schaumlinie an jeder Uferkante, Hi als dünner Glanzstreifen auf großen Flächen; waterway mit AO-Spur + Sh-Mitte + Hi-Glanz + Foam-Rand)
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
- [x] Hafenspitze Flensburg mit rot-weißem Leuchtfeuer und Lichtstrahl nachts (2026-12-30 14:00, foerde-krieg-stdl-1400, a6c7fd6)
- [ ] Westindienspeicher am Hafen (4 Backstein-Rottöne, rostiges Stahldach)
- [ ] Museumsberg mit Treppenstufen und Geländer
- [x] Deutsches Haus mit Säulenfront (2026-12-30 14:00, foerde-krieg-stdl-1400, a6c7fd6)
- [ ] ZOB mit Bussteigen und transluzentem Glasdach
- [ ] Bahnhof Flensburg mit Gleis-Schotter und Schwellen
- [ ] Bahnhof Rendsburg mit Schwebefähren-Abfahrt
- [ ] Marienkirche Flensburg (Innenstadt) mit Spitzdach
- [ ] Alter Friedhof mit Backstein-Umzäunung
- [ ] Marktplatz Rendsburg mit Brunnen (Wasser-Partikel)
- [ ] Spielplatz Volkspark Flensburg mit bunten Pixel-Geräten

### Straßen, Bordsteine, Belag
- [ ] Verkehrszeichen (Stoppschild, Vorfahrt-gewähren) mit Rückseite
- [x] Ampeln an großen Kreuzungen, Rot-Gelb-Grün-Zyklus mit Glow nachts (2026-12-30 15:00, foerde-krieg-stdl-1500, <sha>, 109 Ampeln an rwidth>=10-Kreuzungen, 12x28 Pixel-Sprite mit 3 Lampen, ampelRed 0xd42828 + ampelYellow 0xe8b028 + ampelGreen 0x30c050 + ampelHousing 0x2a2a2d je 5 Nuancen, 9.5-s-Phasenzyklus, additive 10x10 Glow-Texturen am Tag 0.15 Alpha, nachts 0.28 Alpha)
- [ ] Parkende Autos entlang Straßenrand (10 % Anteil, 5 Lackfarben)
- [ ] Autos biegen an Kreuzungen (statt U-Turn)
- [ ] Bushaltestellen mit Glasdach-Sprite
- [ ] Spieler kann in Bus einsteigen (Nähe + F, fährt mit)
- [x] Fahrradwege rot in Kreuzungen (2026-12-30 15:00, foerde-krieg-stdl-1500, <sha>, drawBikeLaneAtIntersection zeichnet 2-px ocker-roten Teppich an jede rwidth>=10-Zufahrt mit bikelaneRed 5 Nuancen: hi 0xc4612e / mid 0x9a4820 / sh 0x5e2a10 / ao 0x2c1206 / var 0xa84828, Hi-Oberkante + Sh-Innenkante + AO-Umrandung + Var-Abrieb-Pixel)
- [ ] Radfahrer-NPCs (schneller als Fußgänger)
- [ ] Straßennamen-Beschriftung an längeren Straßen
- [x] Gullys und Kanaldeckel (3 Grauton-Varianten, Rost-Flecken) (2026-12-30 15:00, foerde-krieg-stdl-1500, <sha>, makeGullySprite 10x10 Gusseisen-Deckel mit 5 Nuancen gullyIron: hi 0x5c5848 / mid 0x3e3a30 / sh 0x28251e / ao 0x14120c / var 0x7a3a18 Rost, 4 Schlitze als AO-Linien und 2 Rost-Pixel, 752 Deckel zufaellig alle 90-135 px auf drivable roads seitlich versetzt)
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
- [x] Noise-Generator Pflasterstein + Asphalt (Perlin + Voronoi) (2026-12-30 13:00, foerde-krieg-stdl-1300, d036260, asphalt Hi 0x3a383f/Mid 0x232128/Sh 0x14121a/AO 0x080810/Var 0x2d2520, pflaster Hi 0x6f6b52/Mid 0x55523e/Sh 0x3a3828/AO 0x1e1d14/Var 0x4a3e2e, pipeline/textures.py mit tilebar Perlin+Voronoi, TileSprite-Overlays mit GeometryMask)
- [x] Noise-Generator Gras + Erdboden (Perlin) (2026-12-30 13:00, foerde-krieg-stdl-1300, d036260, Hi 0x6d8a38/Mid 0x4a5a24/Sh 0x30401a/AO 0x1c260f/Var 0x766228, pipeline/textures.py, Park-Overlay als TileSprite mit GeometryMask)
- [ ] Wikidata-Query für Landmark-Erkennung
- [ ] GeoJSON-Simplify für Gebäude-Polygone (shapely.simplify)
- [ ] Vector-Tile-System in Chunks
- [ ] Textur-Atlas aller Dachtypen (eine PNG + Palette-JSON)
- [ ] Dachtyp-Erkenner aus Grundriss-Geometrie
- [ ] Industrie-vs-Wohnhaus-Erkenner (OSM landuse)
- [x] Palette-Generator aus Satellitenbild (k-means, 5 Nuancen pro Flächentyp) (2026-12-30 13:00, foerde-krieg-stdl-1300, d036260, pipeline/palette.py mit Mini-k-means, data/textures/*_palette.json als Ziel, default_nuances-Fallback ohne Bild)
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
