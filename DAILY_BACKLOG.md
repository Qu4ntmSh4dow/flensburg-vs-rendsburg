# Daily Build Backlog

Der Daily Autobuild arbeitet diese Liste von oben nach unten ab. Jeder Lauf nimmt den obersten Punkt, der noch `[ ]` ist, bringt ihn ins Spiel, commitet, markiert ihn `[x]` und zieht die naechste Zeile hoch. Ziel: Taeglich etwas besser statt alles auf einmal.

## v0.2 - OSM-Basis (ERLEDIGT 2026-12-29)

- [x] Overpass-API-Call fuer Gebaeude, Strassen, Wasser, Parks
- [x] Lat/Lon-zu-Pixel-Projektion
- [x] Rendern von Gebaeude-Polygonen mit Schatten
- [x] Strassen mit Bordstein + Mittellinie
- [x] Wasser und Gruenflaechen
- [x] Pixel-Spieler-Sprite mit Schatten
- [x] Kamera die dem Spieler folgt, Zoom
- [x] Minimap
- [x] Teleporter zwischen den Staedten
- [x] Landmark-Marker mit Namen
- [x] LocalStorage-Cache fuer OSM-Daten
- [x] Autos auf Strassen, Baeume in Parks, Laternen

## v0.3 - ERLEDIGT (2026-12-29)

- [x] Welt 10x groesser (WORLD_SCALE 100000), BBox erweitert bis Citypark/Echse
- [x] Kollisionen fuer Gebaeude (AABB)
- [x] Wasser-Splash + Slow-Modus
- [x] Schiffe im Hafen (bewegen sich autonom)
- [x] Spieler-Sprite groesser mit 4 Richtungen
- [x] Lauf-Hop-Animation
- [x] Fenster auf Gebaeuden
- [x] Dachziegel-Linien

## v0.4 - GTA-Flensburg (ERLEDIGT 2026-12-29)

- [x] GTA-1/2-Palette: duester, grittier
- [x] Strassen: gestrichelte gelbe Mittellinie, weisse Seitenlinien, breiterer Asphalt
- [x] Kopfsteinpflaster-Dots fuer Fussgaengerzonen
- [x] Fahrende Autos (bis zu 30) folgen OSM-Strassen autonom
- [x] Bus aus ZOB-Gelb mit Fenstern, faehrt Hauptstrasse ab
- [x] Zerstoerbare Laternen (3 HP, Space fuer Attacke, Funken-Partikel)
- [x] Score-HUD fuer zerstoerte Objekte
- [x] Spawn-Validierung (teleport auf freie Strasse wenn im Gebaeude)

## v0.6+0.7 - ERLEDIGT (2026-12-29 Abend)

- [x] Zoom 2.0 -> 3.3 (GTA-3-Nahzoom)
- [x] Smoothe Spieler-Bewegung (Acceleration-Lerp)
- [x] Friesische Str. 73 korrekt auf 54.7811, 9.4271 (Stadtteil Exe)
- [x] Pseudo-3D-Gebaeude: Side-Walls + versetztes Dach (GTA-2-Volumen)
- [x] Gebaeudehoehe aus OSM building:levels oder Flaeche
- [x] Fenster jetzt auf den sichtbaren Wand-Flaechen, pro Stockwerk
- [x] Zweiter Autobuild 19:17 abends (Grafik-Fokus)

## v0.8 - Mehr Grafik, Live-Daten (daily backlog)

- [ ] **Live-Busse von NAH.SH/Busradar**: Recherche GTFS-Realtime fuer Flensburg
   (nah.sh, VBN, Bus-Netz SH), Proxy-Fetch (CORS-Problem), Overlay echter Bus-
   Positionen auf der Karte. **Hinweis Busradar.de**: Vermutlich scraped, keine
   oeffentliche API, Direct-Scrape im Browser durch CORS blockiert. Loesung:
   kleiner Node-Proxy oder Fallback auf offizielle NAH.SH-GTFS-RT-Daten.
- [ ] **Multi-Frame-Walk-Animation**: 4-Frame-Loop pro Richtung.
- [ ] **In Busse einsteigen**: Naehe-Check, E-Taste, Spieler wird ins Bus-Dach
   geloaded und faehrt die Route mit.
- [ ] **Fussgaenger-NPCs** die rumlaufen und bei Attacke wegrennen.
- [ ] **Hafen-Props**: Kraene, Container, Poller.
- [ ] **Tag/Nacht-Zyklus**.
- [ ] **Point-Lights** fuer Laternen (Radial-Gradient-Overlay).
- [ ] **Richtige Pixel-Art-Daecher**: statt Dachkante jede Gebaeudeflaeche mit Dachziegel-Pattern texturieren (helle Linien im Winkel).
- [ ] **Fenster auf Gebaeuden**: kleine helle Rechtecke basierend auf Gebaeudegroesse automatisch platzieren.
- [ ] **Kopfsteinpflaster-Textur** fuer Fussgaengerzonen und kleine Plaetze.
- [ ] **Animiertes Wasser**: Wellen-Shader, der Wasseroberflaeche leicht wogen laesst.
- [ ] **Partikel-Effekte**: Rauchfahnen aus Schornsteinen, Blaetter von Baeumen.
- [ ] **Animierter Spieler**: 4-Richtungen-Walk-Cycle (jeweils 4 Frames).
- [ ] **Autos fahren**: Autos bewegen sich entlang der Strassen, nicht statisch.
- [ ] **NPC-Fussgaenger**: zufaellige NPCs die durch die Stadt laufen.

## v0.4 - Gameplay

- [ ] **Zerstoerbare Gebaeude**: wenn in Gegenstadt, koennen Gebaeude mit X Treffern gesprengt werden.
- [ ] **Score-System** mit Flensburg-/Rendsburg-Fraktion.
- [ ] **Waffen**: Nahkampf (Fischbroetchen fuer Flensburger, Brezel fuer Rendsburger), Fernkampf (Senfschleuder).
- [ ] **Gegner-KI** die den Spieler verfolgt.
- [ ] **Powerups**: Speed-Boost, Damage-Boost.
- [ ] **Health-System** fuer Spieler.

## v0.5 - Content & Polish

- [ ] **Sound-Effekte**: Schritte, Attacke, Zerstoerung, Teleport (freesound.org, lokal).
- [ ] **Hintergrundmusik**: Chiptune-Loop pro Stadt (verschieden).
- [ ] **Hauptmenu** mit Stadt-Auswahl und Fraktionswahl.
- [ ] **Pausemenu**.
- [ ] **High-Score** in localStorage.
- [ ] **Tutorial-Overlay** bei erstem Start.

## v0.6 - Multiplayer Vorbereitung

- [ ] **Entity-Komponenten-System** einfuehren.
- [ ] **State-Synchronisation** vorbereiten (WebSocket Hooks).
- [ ] **PeerJS oder einfacher Node-Server** fuer 2-4-Spieler-Testlauf.

## v1.0 - Release

- [ ] Deployment auf [itch.io](https://itch.io).
- [ ] Deployment auf GitHub Pages.
- [ ] Trailer-GIFs.
- [ ] Release-Trailer.
