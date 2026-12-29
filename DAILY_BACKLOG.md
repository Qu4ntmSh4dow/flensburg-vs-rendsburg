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

## v0.4 - Noch mehr Detail (daily backlog, oberster Punkt zuerst)

- [ ] **Multi-Frame Lauf-Animation**: 4 Frames pro Richtung (nicht nur Hop), Beine wechseln.
- [ ] **Busse mit Fahrsystem**: Haltestellen aus OSM extrahieren, Busse fahren Route ab, Spieler kann einsteigen (fahren zur naechsten Haltestelle, 2x Speed).
- [ ] **Hafen-Props**: Kraene, Container, Poller, Festmachen-Seile zu den Schiffen.
- [ ] **Tag/Nacht-Zyklus** (3-5 Minuten Echtzeit = 1 Spiel-Tag). Ambient-Farbe aendert sich, Laternen leuchten bei Nacht.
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
