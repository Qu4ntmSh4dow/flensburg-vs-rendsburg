# Flensburg vs. Rendsburg - Foerde-Krieg

Ein Top-Down-Pixel-Art-Browsergame, in dem die Flensburger und die Rendsburger aufeinandertreffen. Spieler koennen zwischen beiden Staedten teleportieren und die Infrastruktur der Gegenstadt zerlegen. Je mehr Schaden in der Feindstadt, desto naeher der Sieg.

Entwickelt als erstes Spieleprojekt des Quantum-Shadow-Teams (Joschka + Marvin). Ziel: schnelle Lernerfahrung mit echtem Browser-Deployment, bevor wir uns an das groessere Unreal-Projekt wagen.

## Status

**Version 0.2 - OSM-Pipeline**. Echte Karten von Flensburger Innenstadt (Nordertor bis Suedermarkt) und Rendsburger Altstadt (Markt bis Kanalhafen), live aus OpenStreetMap geladen via Overpass API. Pixel-Art-Spieler, Kamera-Follow, Minimap, Teleporter zwischen den Staedten. Zerstoerungsmechanik kommt in v0.4 zurueck.

Die Entwicklung laeuft **taeglich automatisch**: Ein Scheduled Task arbeitet den obersten Punkt aus [DAILY_BACKLOG.md](DAILY_BACKLOG.md) ab, commitet und pusht. So waechst das Projekt ohne tagtaegliche manuelle Arbeit.

## Spielen

Zwei Wege, das Spiel zu starten:

**Variante 1 - Doppelklick** (einfachster Weg):
Doppelklick auf `index.html`. Oeffnet sich in deinem Standard-Browser. Phaser wird aus dem CDN (jsdelivr) geladen - du brauchst Internet beim ersten Start.

**Variante 2 - Lokaler Server** (empfohlen fuer Entwicklung):
Falls Python installiert ist, in diesem Ordner:
```
python -m http.server 8000
```
Dann im Browser `http://localhost:8000` oeffnen.

### Steuerung

| Taste | Aktion |
|-------|--------|
| WASD / Pfeiltasten | Laufen |
| Leertaste | Attacke (Treffer-Radius um Spieler) |
| E | Teleporter benutzen (wenn Spieler in der Naehe) |

### Spielziel

Zerstoere 5 Objekte in der **Gegenstadt**. Wenn du 5 Objekte in Rendsburg zerstoerst, gewinnt Flensburg. Wenn du 5 in Flensburg zerstoerst, gewinnt Rendsburg.

Der aktive Teleporter (unten rechts) bringt dich in die jeweils andere Stadt.

## Technik-Stack

- **Phaser.js 3.80** - 2D-Browser-Game-Framework. Per CDN geladen, kein Build-Step noetig.
- **Reines HTML + JS**, keine Node.js/npm-Abhaengigkeit fuer den Prototyp.
- **Arcade Physics** - einfache 2D-Physik, reicht fuer Top-Down-Gameplay.
- Spaeter (v0.3+): Umstieg auf **Vite** als Build-Tool + Aufteilung in einzelne ES-Module, sobald die Codebase waechst.

## Projektstruktur

```
flensburg-vs-rendsburg/
├── index.html         # Enthaelt aktuell den kompletten Game-Code (v0.1)
├── README.md
├── ROADMAP.md         # Was ist fuer v0.2 / v0.3 / v1.0 geplant
├── LICENSE            # MIT
├── .gitignore
├── assets/            # Spaetere Pixel-Art-Assets (noch leer)
└── src/               # Spaeter: aufgeteilte Module (noch leer)
    ├── scenes/
    ├── entities/
    └── config/
```

## Bekannte Einschraenkungen (v0.1)

- Keine Pixel-Art: alle Figuren und Gebaeude sind farbige Rechtecke
- Keine echten Flensburger/Rendsburger Landmarks - nur Text-Labels auf Highlight-Kaesten
- Gegner-KI patrouilliert zufaellig, greift nicht gezielt an
- Kein Sound
- Kein Pause-Menu, kein Hauptmenu
- Teleport ist nur Scene-Wechsel, keine Transition-Animation zwischen den Staedten
- Score zaehlt alle Zerstoerungen gleich - Fraktionslogik ("Flensburger darf nur in Rendsburg zerstoeren") ist nicht implementiert

## Credits

- **Design & Code**: Quantum Shadow
- **Engine**: [Phaser.js](https://phaser.io) (MIT-Lizenz)

## Lizenz

MIT - siehe [LICENSE](LICENSE). Code frei verwendbar. Spaeter hinzugefuegte Pixel-Art-Assets koennen eigene Lizenzen haben; die werden in `assets/LICENSES.md` dokumentiert, sobald sie kommen.
