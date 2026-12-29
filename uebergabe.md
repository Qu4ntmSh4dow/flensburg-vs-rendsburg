# Uebergabe flensburg-vs-rendsburg

Stand: 2026-12-29, 21:04 (scheduled Research-Lauf "strassen-3d-analyse-21uhr")

## Zuletzt erledigt
- Strassen-3D Analyse-Lauf: 3 Screenshots (Zentrum, Hafen, Exe) in
  `research/screenshots/`.
- `STREET_DESIGN.md` neu: Bestandsaufnahme der Road-Pipeline
  (index.html:943-1001), 10 Design-Varianten, Top-3-Empfehlung
  (V8 Schatten, V1 Bordstein mit Lichtrichtung, V5
  Fahrbahnmarkierungen offensiver).
- Commit `e886e13` nach origin/main gepusht.

## Offen / Naechster Lauf (22:00)
- Die drei empfohlenen Varianten V8 -> V1 -> V5 (in Reihenfolge)
  tatsaechlich in `index.html` umsetzen. Keine Logik-Aenderung am Spiel
  noetig, nur Rendering im Road-Block.
- Vor dem 22:00-Lauf nicht noetig: Nacht-Modus, RenderTexture-Cache,
  Kreuzungs-Pass - Fragen 1-3 in Abschnitt 4 von STREET_DESIGN.md.

## Wichtige Pfade
- `index.html` (2427 Zeilen, Monolith, Road-Code Zeilen 943-1001,
  Layer-Setup 685-694, Helpers 2043-2067).
- `STREET_DESIGN.md` (neu, Design-Analyse).
- `research/screenshots/2026-12-29_*.jpg` (Bestandsaufnahme).
- `serve.ps1` startet den lokalen HTTP-Server auf 127.0.0.1:8765.
