# Harte Agenda - 4 Wochen Grafik-Polish

Jeder Tag hat EIN konkretes Grafik-Thema. Die Autobuilds (07:16 + 19:31) arbeiten strikt von oben nach unten. Wenn ein Tag-Thema fertig wird, abhaken und zum naechsten. Wenn ein Thema an einem Tag nicht ganz fertig wird, Unterpunkte im Backlog anlegen und am naechsten Tag weitermachen - die Agenda wartet.

## Woche 1 - Gebaeude-Volumen und Landmarks (29.12.2026 - 04.01.2027)

- [x] **Tag 1 (29.12 morgens)**: Pseudo-3D-Grundgeruest, Side-Walls, versetztes Dach (v0.7)
- [ ] **Tag 1 (29.12 abends)**: Spezialrendering fuer Nordertor als 3D-Backsteintor mit Bogen und Spitzdach
- [ ] **Tag 2 (30.12 morgens)**: Johanniskirche mit Turm und Spitze
- [ ] **Tag 2 (30.12 abends)**: Rathaus Flensburg mit Giebelfassade, Uhr
- [ ] **Tag 3 (31.12 morgens)**: Marienkirche Rendsburg als 3D-Backsteinbau
- [ ] **Tag 3 (31.12 abends)**: Hochbruecke Rendsburg als Stahlkonstruktion ueber den Kanal
- [ ] **Tag 4 (01.01 morgens)**: Vier Dachtypen prozedural: Satteldach, Walmdach, Flachdach, Zeltdach (je nach Grundriss)
- [ ] **Tag 4 (01.01 abends)**: Schornsteine mit animiertem Rauch (3 Partikel pro Sekunde)
- [ ] **Tag 5 (02.01 morgens)**: Antennen, Sat-Schuesseln auf Daechern
- [ ] **Tag 5 (02.01 abends)**: Giebelfassaden mit Fenster-Rahmen und Fensterlaeden
- [ ] **Tag 6 (03.01 morgens)**: Balkone an Mehrfamilienhaeusern (automatisch anhand building:levels)
- [ ] **Tag 6 (03.01 abends)**: Ladeneingaenge an Erdgeschoss von Strassenhaeusern (farbige Markise)
- [ ] **Tag 7 (04.01 morgens)**: Graffitis / Werbe-Tags auf grossen Waenden (procedurale Platzierung)
- [ ] **Tag 7 (04.01 abends)**: Hauseingaenge markieren (dunkle Oeffnung mit Nummer) am Spieler-Zuhause

## Woche 2 - Strassen und Verkehr (05.01 - 11.01)

- [ ] **Tag 8 morgens**: Zebrastreifen an Kreuzungen (automatisch an highway-intersections)
- [ ] **Tag 8 abends**: Verkehrszeichen (Stoppschilder, Vorfahrt-gewaehren)
- [ ] **Tag 9 morgens**: Ampeln an grossen Kreuzungen, animiert (Rot-Gelb-Gruen)
- [ ] **Tag 9 abends**: Parkende Autos entlang Strassenrand (statisch, 10% der Autos)
- [ ] **Tag 10 morgens**: Multi-Frame-Walk-Animation Spieler (4 Frames pro Richtung)
- [ ] **Tag 10 abends**: Autos biegen an Kreuzungen (nicht nur umkehren)
- [ ] **Tag 11 morgens**: Bushaltestellen aus OSM extrahieren, mit Wartehaus-Sprite
- [ ] **Tag 11 abends**: Spieler kann in Bus einsteigen (naehe + F, faehrt mit)
- [ ] **Tag 12 morgens**: Fahrradwege sichtbar (helle Linie an Strassenrand)
- [ ] **Tag 12 abends**: Radfahrer-NPCs (schneller als Fussgaenger, auf Radwegen)
- [ ] **Tag 13 morgens**: Strassennamen-Beschriftung (OSM-Name an laengeren Strassen)
- [ ] **Tag 13 abends**: Hausnummern an Gebaeuden im Innenstadtbereich
- [ ] **Tag 14 morgens**: Bordstein-Textur verfeinern (helle Oberkante, dunkler Fuss)
- [ ] **Tag 14 abends**: Gullys und Kanalisation-Deckel auf Strassen

## Woche 3 - Beleuchtung und Tag/Nacht (12.01 - 18.01)

- [ ] **Tag 15 morgens**: Tag/Nacht-Zyklus Grundgeruest (3 Min = 1 Tag, Ambient aendert sich)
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

- [ ] **Tag 22 morgens**: Fuenf Baumsorten (Eiche, Birke, Tanne, Linde, Buche) je nach OSM-Tag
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

## Backlog-Prinzip

- Autobuild (morgens oder abends) nimmt oberstes offenes Tag-Item.
- Nach Erledigung: `[x] (yyyy-mm-dd, morgens/abends, git-sha)` eintragen.
- Falls ein Tag-Item in einem Lauf nicht komplett wird, Unteritems anhaengen und am naechsten Lauf abarbeiten.
- Niemand ueberspringt die Agenda. Code-Cleanup und Refactoring ist verboten. Nur sichtbare Grafik.
- Nach Woche 4: Neue Agenda, bis Release.
