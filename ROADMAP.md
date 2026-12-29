# Roadmap

## v0.1 - Graybox-Prototyp (ERLEDIGT)

- [x] Projektgeruest
- [x] Zwei spielbare Szenen (Flensburg, Rendsburg)
- [x] Spieler-Bewegung (WASD + Pfeiltasten)
- [x] Teleporter zwischen den Staedten
- [x] Zerstoerbare Objekte mit HP
- [x] Simple Gegner-KI (Random-Patrol)
- [x] Score-System + Win-Condition
- [x] Attack-Mechanik mit Radius und Screen-Shake

## v0.2 - Content-Pass (naechste 1-2 Wochen)

- [ ] **Google-Maps-Vorlage zeichnen**: Google Maps von Flensburger Innenstadt und Rendsburger Altstadt oeffnen, Umriss der Hauptstrassen und Landmarks skizzieren (Papier reicht). Nordertor, Rathaus, Hafen, Foerde (Flensburg) / Hochbruecke, Kanal, Altstadt (Rendsburg).
- [ ] **Tiled Map Editor** installieren und die zwei Staedte als Tilemaps nachbauen (16x16-Tiles, ca. 50x50 pro Stadt).
- [ ] **Tileset waehlen**: Erste Runde mit kostenlosen Top-Down-Tilesets von [Kenney.nl](https://kenney.nl/assets/roguelike-city-pack) oder [OpenGameArt](https://opengameart.org/). Spaeter (v0.4) eigenes Tileset in Aseprite.
- [ ] **Spieler-Sprite** als animierte Pixel-Figur (Walk-Cycle in 4 Richtungen). Kenney oder eigenes Aseprite-Sprite.
- [ ] **Fraktionen**: Flensburger (Spieler) kann nur in Rendsburg Schaden machen, nicht in Flensburg (oder umgekehrt, je nach Spielmodus).
- [ ] **Soundeffekte**: Attacke, Zerstoerung, Teleport-Woosh - freesound.org.
- [ ] **Hintergrund-Musik**: 8-bit-Chiptune aus itch.io.

## v0.3 - Spielgefuehl & Polish (danach 2-3 Wochen)

- [ ] **Vite-Build-Setup**: Code auf Module splitten (src/scenes/, src/entities/, src/config/), TypeScript optional.
- [ ] **Teleport-Transition**: Loading-Animation mit beiden Stadt-Namen, kein harter Scene-Cut.
- [ ] **Bessere Gegner-KI**: Verfolgt den Spieler auf Sichtweite, Patrouillen-Routen.
- [ ] **Waffen-Varianten**: Nahkampf (Fischbroetchen?), Fernkampf (Senfschleuder?). Flensburg-Humor.
- [ ] **Powerups**: Kurze Buffs (schneller laufen, mehr Schaden).
- [ ] **Hauptmenu + Pause**: Start-Screen, Credits-Seite, Pause-Menu.
- [ ] **High-Score lokal speichern** (localStorage).

## v0.4 - Custom-Art-Pass

- [ ] **Aseprite** kaufen (ca. 20 EUR Steam/itch).
- [ ] Eigene Landmarks pixeln: Nordertor, Flensburger Hafen, Rendsburger Hochbruecke, Schwebefaehre.
- [ ] Custom-Charakter-Sprites fuer Flensburger und Rendsburger Figuren.
- [ ] Partikel-Effekte verbessern.

## v1.0 - Oeffentliches Release (Ziel: Ende Februar 2027)

- [ ] **Deployment** auf [itch.io](https://itch.io) als Browser-Game. Kostenlos.
- [ ] **GitHub Pages** als zweites Deployment.
- [ ] Trailer-GIFs fuer Social Media.
- [ ] Rueckmeldungen einholen (Freundeskreis, lokale Reddit-Threads r/Flensburg, r/Rendsburg).

## Spaeter / Optional (Stretch Goals)

- [ ] **Multiplayer** (PvP oder Co-op) ueber WebSockets.
- [ ] Mehr Staedte als freischaltbare Level (Kiel, Schleswig, Luebeck).
- [ ] Story-Modus mit Dialogen.
- [ ] Mobile-Touch-Steuerung fuer iPad-Tauglichkeit.

## Harte Regeln fuer das Projekt

- **Keine echten Markennamen** als Game-Assets (Flensburger Pilsener, Foerde-Sparkasse etc.).
- **Kein Karikieren realer Personen**.
- **Alle externen Assets lizenzieren** und in `assets/LICENSES.md` auflisten.
- **Immer spielbar halten**: Jeder Commit soll die `index.html` so lassen, dass sie sich oeffnen und spielen laesst. Keine kaputten Zwischenstaende auf main.
