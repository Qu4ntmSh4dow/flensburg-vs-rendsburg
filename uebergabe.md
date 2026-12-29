# Uebergabe flensburg-vs-rendsburg

Stand: 2026-12-29 22:00, Strassen-3D v1 gelandet.

## Was gerade live auf main ist
- Commit 458d9e9 "Strassen-3D v1: Schatten, Lichtbordstein, offensivere Markierungen"
- Commit 39eed95 STREET_DESIGN.md SHA-Referenzen.

## Was neu in index.html
- V8 Strassen-Schatten (+3,+4 Shift, alpha 0.28, width+2) als erster Pass im Road-Block.
- V1 drawLitCurb (neue Methode nach drawDashedLine): hell NW / dunkel SE pro Segment.
- V5 Markierungs-Schwellen gesenkt: Mittellinie ab w>=8, Seitenlinien ab w>=7; bei w>=11 neue drawDoubleDashedLine fuer Doppel-Mittellinie.

## Offen fuer naechste Builds
- AGENDA.md Tag 2 abends: Rathaus Flensburg mit Giebelfassade, Uhr.
- Woche 2 Strassen-Themen stehen noch komplett (Zebrastreifen, Verkehrszeichen, Ampeln, parkende Autos ...).
- Kreuzungs-Pass (STREET_DESIGN.md Abschnitt 4 Frage 2) weiter offen - stapelnde Bordsteine an Kreuzungen sind noch sichtbar.
- Nacht-Modus mit V10 Spotlights (STREET_DESIGN.md Abschnitt 4 Frage 1) noch nicht angefasst.
- RenderTexture-Cache noch nicht noetig, aber sobald Dots/Hatches dazukommen Pflicht.

## Wichtige Pfade
- Rendering: index.html Zeile ~953 highways.forEach, Helper ab Zeile ~2050.
- Design-Analyse: STREET_DESIGN.md.
- Agenda: AGENDA.md.
- Screenshots: research/screenshots/2026-12-29_strassen-3d-v1_zentrum.jpg.
