# Strassen-3D Design-Analyse

Research-Lauf 2026-12-29, 21:00. Keine Code-Aenderung, nur Bestandsaufnahme
und Vorschlaege fuer den 22:00-Lauf.

Screenshots: `research/screenshots/2026-12-29_zentrum.jpg`,
`..._hafen.jpg`, `..._exe.jpg`.

---

## 1. Bestandsaufnahme

### 1.1 Rendering-Pipeline (index.html:943-1001)

- Alle Strassen landen in genau einem `this.roadLayer` (Phaser.Graphics).
- Z-Order (index.html:685-694): `waterLayer -> parkLayer -> roadLayer ->
  railLayer -> buildingLayer`. Strassen liegen also UNTER den Gebaeuden
  (deren Pseudo-3D-Schatten + Side-Walls auf die Strasse fallen koennen),
  aber UEBER dem Rasen - was das aktuelle "Streifen auf Wiese"-Gefuehl
  erklaert.
- Pro OSM-Way werden vier Phaser-Linien uebereinander gezogen:
  1. Bordstein: `lineStyle(width + 2, 0x5a5048, 1)` - feste braune Kante.
  2. Asphalt: `lineStyle(width, color, 1)` - `pal.road=0x3a3a42` fuer
     Hauptstrassen, `pal.roadMinor=0x7a7868` fuer Nebenstrassen.
  3. Highlight: `lineStyle(max(1,width-4), varyColor(color,15), 0.5)` -
     schmaler leicht hellerer Mittelstreifen (halbtransparent).
  4. Bei `width>=9` zusaetzlich gelbe gestrichelte Mittellinie, bei
     `width>=10` auch weisse Seitenlinien (gestrichelt, 30% alpha).
- Breiten pro `highway`-Tag: motorway 14, trunk 12, primary 11, secondary
  10, tertiary 9, residential 7, unclassified 7, service 4,
  pedestrian 5, footway 2, path 2, cycleway 3.
- Fussgaengerzonen bekommen zusaetzlich ein Dot-Noise (`fillRect(x,y,1,1)`
  mit leichter Jitter) als Pflaster-Hint.

### 1.2 Was existiert (Aspekt fuer Aspekt)

**Breitenvariation**: Vorhanden, aber flach. Motorway (14 px) und residential
(7 px) sehen nur wie "dicker Strich" vs. "duenner Strich" aus - der
Groessenunterschied fuehlt sich nicht dramatisch an, weil kein Zusatz-Effekt
die Hierarchie verstaerkt (Fahrbahnmarkierungen, Bordstein-Stufe,
Lichtkegel).

**Bordstein**: Existiert als `width+2` braune Linie. Problem: Er ist auf
BEIDEN Seiten gleich und hat keinerlei Lichtrichtung. Ein echter
3D-Bordstein waere auf der "Nord-West"-Seite hell (Sonne) und auf der
"Suedost"-Seite dunkel (wie die Gebaeude es bereits machen).

**Mittellinie**: Existiert bei width>=9 (primary, secondary, trunk,
motorway, tertiary), gelbe gestrichelte Linie, 70% alpha. Wirkt in-game
ok, aber sieht bei Kurven aus wie aufgeklebt (keine perspektivische
Streckung).

**Seitenlinien**: Weisse gestrichelte Linien bei width>=10 (secondary,
primary, trunk, motorway), 30% alpha. Sichtbar nur bei starkem Zoom -
der Spieler sieht sie im normalen Kameraflug (CAMERA_ZOOM 2.6) kaum.

**Schatten/Tiefe**: KEINE. Weder droppen Strassen einen Schatten in
Gegenden niedriger (wie Bordstein haben wuerde), noch liegt ueber
Hochstrassen ein eigener Schatten.

**Textur**: KEINE echte Textur. Das `varyColor(color, 15)`-Highlight ist
ein gleichmaessiger schmaler Streifen, keine Noise, keine Pflaster-Dots,
keine Risse, keine Oel-Flecken.

**Kreuzungen**: Werden implizit gemalt - jeder Way zieht sein eigenes
Bordstein-Rechteck, sie ueberlappen sich einfach. An Kreuzungen stapeln
sich Bordsteine zu dunklen Quadraten, Mittellinien knallen gegeneinander.

**Fahrbahnhierarchie-Farbe**: Haupt- vs. Nebenstrasse werden farblich
getrennt (anthrazit vs. beige-grau), aber beide sind monochrom.
Residential hat die beige-graue Farbe, was auf satt-gruenem Rasen fast
wie "nackte Erde" wirkt und den GTA-2-Grossstadt-Look verwaessert.

**Fuss/Rad**: footway 2 px, cycleway 3 px, pedestrian 5 px + Pflaster-Dots
- Pflaster sieht okay aus, aber Radwege sind von Fusswegen visuell nicht
unterscheidbar.

### 1.3 Visueller Gesamteindruck (aus den Screenshots)

- Zentrum: Strassen wirken wie **Papierstreifen auf einer Wiese**. Die
  Gebaeude mit ihren Side-Walls und Schlagschatten ragen sichtbar heraus,
  die Strassen bleiben platt daneben.
- Hafen: Die breite Strasse (Flensburger Hafenstrasse) ist erkennbar
  dicker, aber ohne Fahrbahnmarkierungen auf Zoom-Level 2.6 wirkt sie wie
  ein Dicker Grauer Fluss.
- Exe: Enge Nebenstrassen rund um den Friesischen Berg sehen aus wie
  aufgetragene Pinselstriche. Kein Hinweis dass man "zwischen" Haeusern
  geht, kein Gefuehl von Schluchten.

**GTA-2-Referenz**: Im Original wirken Strassen 3D, weil (a) die Gebaeude
hohe, satte Side-Walls haben (passt bei uns schon), (b) **Bordsteine eine
sichtbare Kantenhoehe andeuten**, (c) **Fahrbahnmarkierungen und
Richtungspfeile bei fast jedem Strassentyp sichtbar sind** und (d) die
**Farbdynamik stark ist** (dunkler Asphalt, grelle Markierungen,
kontrastreiche Buerger-/Parkplatz-Zonen daneben). Unser Spiel erfuellt
nur (a), die anderen drei Faktoren fehlen weitgehend.

---

## 2. Design-Varianten (10 Vorschlaege)

Bewertung je Variante: **Aufwand** (einfach/mittel/hoch), **Wirkung**
(schwach/mittel/stark) und **Risiko** (Perf, Optik-Konflikt mit Gebaeuden,
OSM-Daten-Lueckenhaftigkeit).

### V1 - Bordstein mit Lichtrichtung
**Idee**: Statt einer einheitlichen braunen Bordstein-Linie `width+2` zwei
leicht versetzte Linien zeichnen - eine `width+2` hell (0xa89880) auf der
Nordwest-Seite der Kante, eine `width+2` dunkel (0x2a251c) auf der
Suedost-Seite. Kante wird so wie bei den Gebaeuden eine beleuchtete
Stufe.
**Umsetzung (Phaser)**: In `highways.forEach` vor dem Asphalt pro Segment
die Kantennormalen berechnen (dx/dy wie bei den Gebaeuden), Pts um
`+/-1 px * normal` versetzen, zweimal `strokePolyline` mit heller und
dunkler Farbe.
**Aufwand**: mittel. **Wirkung**: stark. **Risiko**: An Kurven koennen
heller/dunkler Rand kippen, braucht Segment-weise Logik statt globalem
polyline-stroke.

### V2 - Perspektivische Mittelstreifen
**Idee**: Statt gleich lange Dashes ueber die ganze Polyline zu malen,
die Dash-Laenge entlang der Strecke moduliert aufrufen: vom Spieler weg
werden die Striche kuerzer (Punkt-Richtung-Horizont-Illusion). Da die
Kamera top-down ist, geht das nur begrenzt - echter Horizont-Effekt
braeuchte isometrische Verzerrung.
**Umsetzung (Phaser)**: `drawDashedLine` erweitern um einen
Pos-abhaengigen `scale(0.7..1.3)` basierend auf Abstand zur
Kamera-Mitte. Alternativ dashLen von der Strassen-Richtung relativ zum
Spieler abhaengig machen (laengs vs. quer).
**Aufwand**: mittel. **Wirkung**: mittel. **Risiko**: In einer
Vogelperspektive bleibt der Effekt subtil; kann unnatuerlich wirken wenn
alle Strassen gleichzeitig "weg-vom-Spieler" tapern.

### V3 - Variable Breite innerhalb der gleichen Highway-Class
**Idee**: Bisher ist z.B. jede primary-Strasse genau 11 px. Mit einem
pseudo-zufaelligen Modulator (basierend auf way-id) +/-2 px pro Way
variieren. Zusaetzlich die Breite am ersten/letzten Punkt leicht
verjuengen (sanfter Uebergang zu schmalerer Nebenstrasse).
**Umsetzung (Phaser)**: In der `highways.forEach`-Schleife statt
`width = roadWidths[type]` -> `width = roadWidths[type] +
hash(w.id)%3 - 1`. Verjuengung: pro Segment eigenes `lineStyle` mit
interpoliertem width - teurer aber machbar.
**Aufwand**: einfach (ohne Verjuengung), mittel (mit).
**Wirkung**: mittel. **Risiko**: Kreuzungs-Anschluesse werden visuell
unsauberer.

### V4 - Pflasterstein-Textur fuer Altstadt / Nebenstrassen
**Idee**: Alle `residential`/`unclassified`-Strassen in Innenstadt-Naehe
(Entfernung < 500 px von einem Landmark aus der `landmarks`-Liste)
bekommen die gleiche Dot-Textur wie Fussgaengerzonen, nur mit
groesseren (2x2 statt 1x1) Dots und in warmerem Grau
(0x9a8a78 statt 0x4a4038). Simuliert Historisches Pflaster.
**Umsetzung (Phaser)**: Zusaetzliche Schleife nach der Haupt-Loop, die
die Strassen mit `isCobblestone=true` markiert und per fillRect-Noise
belegt. Deterministische Positionen via Hash.
**Aufwand**: mittel. **Wirkung**: stark (Innenstadt-Charakter).
**Risiko**: Perf - Overpass liefert oft 500+ residential-Ways, pro Way
dutzende Dots = Tausende fillRects. Besser als One-off RenderTexture
cachen.

### V5 - Fahrbahn-Markierungen generell einschalten
**Idee**: Weisse Seitenlinien (bisher nur bei width>=10, alpha 0.3)
schon ab width>=7 und mit alpha 0.5. Zusaetzlich die gelbe Mittellinie
bei width>=8 (statt 9). Bei width>=11 eine DOPPEL-Mittellinie (zwei
Striche parallel mit 2 px Abstand). Unterschied zu heute: deutlich
mehr Mittellinien-Kontrast.
**Umsetzung (Phaser)**: `drawDashedLine` bleibt, nur die Schwellen und
Alpha-Werte anpassen. Doppellinie: zwei Calls mit perpendikularen Offset
(wieder normalen-basiert pro Segment).
**Aufwand**: einfach. **Wirkung**: mittel-stark. **Risiko**: Gering, aber
kann im extremen Zoom-out wimmelbuchig wirken.

### V6 - Schadensflecken und Oel-Patches
**Idee**: Pseudo-zufaellig (deterministisch via way-id-hash) auf 10-20%
der Asphaltstrassen dunkle Rechtecke (0x1a1a1a, 40% alpha) als Oel-Pfuetze
oder Flickstelle streuen. Groesse 3-6 px, gedreht entlang der
Strassenrichtung.
**Umsetzung (Phaser)**: Nach dem Asphalt-Zeichnen pro Way mit
Wahrscheinlichkeit p=0.15 einen `fillRect` mit Rotation setzen (ueber
Mini-Graphics-Translate oder polygon via moveTo/lineTo).
**Aufwand**: mittel. **Wirkung**: mittel (gibt "lived-in"-Look).
**Risiko**: Perf okay, aber Spieler koennte Flecken mit Hindernissen
verwechseln -> farblich klar von Bordstein trennen.

### V7 - Schienen-ueber-Strassen-Mix (Bahnuebergaenge)
**Idee**: An Punkten, wo `railways` eine Strasse kreuzt (Schnittpunkt der
Polylines), rot-weisse Balken (Andreas-Kreuz-Zone) 10 px links/rechts
vom Schnittpunkt zeichnen. Kein echter 3D-Effekt, aber starker
Erkennungs-Zoom in die Strasse.
**Umsetzung (Phaser)**: Segment-Schnittpunkt-Test
(Line-Line-Intersection) zwischen allen railways-Ways und allen
drivable-Ways. An jedem Schnitt 4 kleine `fillRect` (rot/weiss
alternierend).
**Aufwand**: mittel. **Wirkung**: mittel (lokal, aber auffallend).
**Risiko**: O(N*M) kann bei Flensburg teuer werden; cachbar wenn ein-
mal pro City berechnet.

### V8 - Strassen-Schatten (dropShadow)
**Idee**: Vor dem Zeichnen jeder Strasse eine zweite Kopie mit `+2 px`
in Suedost-Richtung verschoben, Farbe 0x000000, alpha 0.25. Die Strasse
wirft so einen kleinen Schatten auf die Umgebung - als ob die
Fahrbahndecke um 1-2 Hoeheneinheiten erhoben ist. Passt zur
Sun-Direction der Gebaeude (SUN_OFFSET_X=-0.35, SUN_OFFSET_Y=-1.0 =>
Sonne von Nordwesten -> Schatten nach Suedosten).
**Umsetzung (Phaser)**: Extra Schleife ganz am Anfang des Road-Blocks,
genauso wie der Buildings-Schatten in index.html:1026-1035. Ein neuer
`this.roadShadowLayer` oder direkt in `this.roadLayer` vor dem
Bordstein.
**Aufwand**: einfach. **Wirkung**: stark (sofortiger Hochrelief-Effekt).
**Risiko**: Doppelte Anzahl Polyline-Strokes. Auf Flensburg (~2000 Ways)
wahrscheinlich noch im Rahmen.

### V9 - Bodenrelief bei Hauptstrassen (seitliche Schraffur)
**Idee**: Entlang der Auto-fahrbaren Hauptstrassen (motorway, trunk,
primary) alle 20 px eine kleine quer-liegende Schraffur (3 px lang,
0x2a2a2a, alpha 0.4) rechts und links der Fahrbahn - erweckt den
Eindruck von Bordstein-Segmenten oder schraegen Pflastersteinen am Rand.
**Umsetzung (Phaser)**: Neue Hilfsfunktion `drawSideHatches(pts, width,
color, alpha, spacing, hatchLen)` die aehnlich wie `drawDashedLine`
funktioniert, aber Dashes quer zur Fahrtrichtung setzt.
**Aufwand**: mittel. **Wirkung**: stark (wirkt wie "Ruettelstreifen"
oder "Betonkante"). **Risiko**: Kann in Serpentinen flimmern; nur fuer
grade-ish Segmente einschalten (Vektor-Winkel-Check).

### V10 - Spotlights unter Laternen (Nachtmodus oder Tag-Vignette)
**Idee**: An jeder vorhandenen Laterne (Laternen-Code lebt in
index.html:1308+) einen hellen Kreis (0xfff0b0, radial-gradient-Fake via
mehrere konzentrische `fillCircle` mit abnehmender Alpha) als Lichtkegel
auf die Strasse projizieren. Auch im Tagmodus wirkt das wie "nasse
Pfuetze mit Reflexion" oder "Licht aus der Laterne tagsueber". Zieht das
Auge auf die Fahrbahn.
**Umsetzung (Phaser)**: Neuen `this.roadLightLayer` zwischen `roadLayer`
und `buildingLayer`. Pro Laterne 3-5 konzentrische `fillCircle(x, y,
r*(1-i*0.25), light, 0.08)`.
**Aufwand**: einfach. **Wirkung**: mittel (tagsueber) bis stark
(Nacht-Modus wenn er kommt). **Risiko**: Perf vernachlaessigbar, Konflikt
mit Laternen-Zerstoerbarkeit (Spot verschwindet wenn Laterne weg).

---

## 3. Empfehlung fuer den 22:00-Lauf (Top 3)

Die drei Varianten mit dem besten **Wirkung / Aufwand**-Verhaeltnis und
ohne Perf-Risiko sollten **V8, V1 und V5** sein - in genau dieser
Reihenfolge implementiert, damit jede Variante auf dem Vorgaenger
aufbaut:

### E1 (zuerst): V8 - Strassen-Schatten in Suedost-Richtung
Grund: Minimaler Code-Eingriff (eine zusaetzliche Schleife im gleichen
Stil wie der existierende Gebaeude-Schatten), aber sofortige
3D-Anmutung. Loest das Hauptproblem "Strasse wirkt platt auf Rasen"
und harmoniert mit der bereits gewaehlten Sonnenrichtung der
Gebaeude. Jeder weitere Effekt wirkt danach glaubwuerdiger, weil das
Grund-Relief steht.
[x] UMGESETZT (Strassen-3D v1, Commit folgt am Ende dieses Laufs).
    Shadow-Pass vor Bordstein/Asphalt, (+3,+4) Shift, alpha 0.28,
    width+2. Screenshot: `research/screenshots/2026-12-29_strassen-3d-v1_zentrum.jpg`.

### E2 (danach): V1 - Bordstein mit Lichtrichtung
Grund: Nutzt das selbe Sonnen-Modell wie der neue Schatten und wie die
Gebaeudewaende. Macht aus den aktuellen monochromen braunen
Bordsteinlinien eine echte Kante mit Hell/Dunkel - das ist der
klassische GTA-2-Trick. Aufwand mittel (Normalen pro Segment), aber
nachdem wir im Buildings-Rendering schon fast identische Logik haben
(nx/ny-Check in index.html:1072-1077), ist das Pattern bekannt.
[x] UMGESETZT (Strassen-3D v1). `drawLitCurb` pro Segment: hell
    (0xa89880) auf NW-Normal-Seite, dunkel (0x1e1a14) auf SE-Normal-
    Seite, darunter eine dunkle Grundlinie gegen Kurven-Luecken.

### E3 (zuletzt, wenn Zeit): V5 - Fahrbahnmarkierungen offensiver
Grund: Reiner Parameter-Umbau (Schwellen senken, Alpha erhoehen,
optional Doppel-Mittelline). Minimal-invasiv, liefert aber den letzten
Punch, damit die Hauptstrassen sichtbar als "Fahrbahnen" lesbar sind.
Sollte am Ende kommen, weil V8+V1 die Markierungen hervortreten
lassen muessen, bevor man sie heller dreht - sonst wirkt es nur grell.
[x] UMGESETZT (Strassen-3D v1). Mittellinie jetzt ab width>=8 (statt
    9), alpha 0.85 (statt 0.7). Seitenlinien ab width>=7 (statt 10),
    alpha 0.5 (statt 0.3). Bei width>=11 Doppel-Mittellinie via neuer
    `drawDoubleDashedLine` (2 px Querversatz).

Nicht in die Top 3: V4 (schoen, aber Perf-Risiko ohne RenderTexture-
Cache), V6/V7 (nur lokal spuerbar), V2 (bei echter Top-down-Kamera zu
subtil), V9 (Zusatzeffekt, funktioniert aber erst ueberzeugend wenn V1
steht), V3 (zu bastelig, Kreuzungen werden haesslicher), V10 (gehoert in
den Nacht-Modus-Lauf).

---

## 4. Offene Fragen fuer naechste Iterationen

1. **Nacht-Modus**: Lohnt ein eigener Palette-Umschalter (Himmel dunkel,
   Fenster leuchten, Laternen-Spots aktiv)? Haette V10 auf die
   Prio-Liste geholt.
2. **Kreuzungs-Pass**: Lohnt ein eigener O(N^2)-Pass, der Schnittpunkte
   aller `drivableRoads` findet und dort einen Kreuzungs-Patch zeichnet
   (dunkler Vollkreis + Zebrastreifen)?
3. **RenderTexture-Cache**: Bei den aktuellen OSM-Mengen laeuft es
   fluessig, aber sobald wir Dots/Hatches/Schatten stapeln sollte die
   fertige Road-Graphics einmalig in eine `RenderTexture` gebacken
   werden - vermutlich Pflicht fuer V4.
