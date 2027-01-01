# Design-Agenda - Flensburg vs. Rendsburg

Dieses Dokument beschreibt **nur was in Zukunft passiert**. Keine Tages-Protokolle, keine Wochen-Plaene, keine Enddaten. Alle Builds arbeiten diese Liste von oben nach unten ab, nehmen den obersten offenen Punkt und bauen ihn ins Spiel.

## Leitlinie (bindend ab 2026-12-31)

**Pennergame 1 zu 1 nachbauen**, Content aus Flensburg und Rendsburg, Look exakt vom Pennergame-Reeperbahn-Referenzbild. Keine eigenen Grafikentwuerfe mehr. Keine Mischung aus Top-Down-Google-Maps mit Pennergame-Dekor. Entweder es sieht aus wie Pennergame-Reeperbahn, oder es ist falsch.

**Pflicht-Vergleich vor jedem Commit:** Wenn der neue Baustein nicht direkt neben das Pennergame-Referenzbild gelegt werden kann und dort die gleiche Proportion/Form zeigt, ist er nicht fertig.

- **Spielfigur**: max 1/8 der Bildschirmhoehe, Chibi-Kopf gross, Beine kurz, Mantel/Jacke, Muetze, Flasche in Hand.
- **Haeuser**: Fassaden-Fronten mit sichtbarer Westwand, Dach versetzt nach oben-links, 2-3 Stockwerke, Sprossenfenster, grosse Namens-Schilder direkt an der Hauswand oben (wie "POLIZEI", "Fressburger" bei Pennergame).
- **Strassen**: schmal zwischen den Haeuserbloecken, Fahrbahn 16-24 Welt-Pixel, Buergersteig 10-14 Welt-Pixel beidseitig. Kopfsteinpflaster sichtbar, Risse, Kippen, Kaugummi.
- **Autos**: NICHT fahrend im Vordergrund. Nur geparkte Autos am Strassenrand als statische Props.
- **UI**: minimal. Keine Minimap. Keine Steuerungs-Leiste. Kein Overlay-Text. Nur die Spielwelt.
- **Kamera**: fester Zoom 3.5, sanftes Lerp 0.15, folgt dem Spieler ohne Snap-Moves.
- **Palette**: Pennergame-warm - Backstein-Rotbraun, Fachwerk-Ocker, Dreckgrau, Senfgelb, Weinrot, Dreckgruen, Ziegelstaub-Orange. Weiterhin 5 Farbnuancen pro Flaeche (Hi/Mid/Sh/AO/Var).
- **Lokaler Bezug Flensburg**: Flensburger Pilsener, Rote Strasse als Kneipenmeile, Hafen mit Fischbuden, Suedermarkt, Exerzierplatz, ZOB, Nordertor.
- **Lokaler Bezug Rendsburg**: Kanalpromenade, Hochbruecke, Altstaedter Markt, Schleuse, Schwebefaehre.

**Commits**: deutsch mit Umlauten, keine Attribution, keine Co-Author-Zeile, keine Slot- oder Tagesmarker im Text.

---

## Pennergame 1 zu 1 - Tagesbausteine

Reihenfolge der Themen, kein Datum. Jeder Baustein ist ein voller Tag Arbeit. Der zugehoerige Scheduled Task `pg1zu1-tag01..tag14` (taeglich 09:00) nimmt den obersten noch offenen Baustein und setzt ihn um. Die restlichen Daily-Slots (`foerde-krieg-slot*`, `pg-nacht-*`) verfeinern am selben Tag denselben Baustein.

- [x] **Baustein 01 - Spielfigur schrumpfen auf Pennergame-Mass**: `CAMERA_ZOOM = 3.5` (vorher 7.5), `PLAYER_SCALE = 1.0` (vorher 1.6). Spieler jetzt 20 px Sprite × 1.0 × 3.5 = 70 Screen-Px, knapp unter 1/8 bei 900 px Viewport-Höhe — passt zum Pennergame-Referenzbild. Welt-skalierte Labels (`setScale(1 / CAMERA_ZOOM)`) ziehen automatisch mit.

- [x] **Baustein 02 - UI komplett entfernen**: DOM-HUD (`#hud-title`, `#hud-controls` inkl. CSS, Fade-Script, `<kbd>`-Leiste) komplett raus; `MINIMAP_W/H/ZOOM`-Konstanten + Minimap-Kamera + `minimapFrame`/`minimapPlayerDot`/`minimapVisible`/`minimapKey` + M-Toggle geloescht; `scoreTextLocal` + `updateScoreLocal` + Aufruf nach `GameState.score += 5` geloescht; `UIScene`-Klasse mit `cityText`/`clockText`/`hintText` und der Launch-Call in `BootScene` + Scene-Array-Eintrag `UIScene` restlos entfernt. Nur noch Vollbild-Canvas, keine DOM-Overlays, keine Phaser-HUD-Texte.

- [x] **Baustein 03 - Strassenbreite auf Pennergame-Mass**: `roadWidth` in `renderOsm` runter. primary/secondary auf 22 statt bisher ~44, tertiary auf 18, residential auf 14, service auf 10. Buergersteig daneben (per `sidewalkWidth`) jeweils +12. Der Spieler soll die Strasse mit 2-3 Schritten queren koennen wie bei Pennergame. Keine breiten Google-Maps-Fahrbahnen mehr. (roadWidths motorway=26 trunk=24 primary=secondary=22 tertiary=18 residential=unclassified=14 service=10 pedestrian=8 footway=path=4 cycleway=6; sidewalkWidth = width+12; Mittellinien-Schwellen skaliert: Doppel-Gelb ab 20, Einfach-Gelb ab 16, Weisse Seitenlinie ab 12; Zebra/Ampel-Schwellen rwidth>=14 bzw. Big-Crossing>=20)

- [x] **Baustein 04 - Haus-Fassaden-Front sichtbar machen**: SUN_OFFSET_X -0.5 → -0.6 und SUN_OFFSET_Y -1.3 → -1.0, vh neu als `levels<2 ? 14 : min(22, 10+(levels-2)*3)`. Bei levels=2 jetzt vh=10, Dach-Offset-Vektor exakt (-6, -10) Welt-Pixel wie gefordert; levels=3 → (-7.8, -13), levels=5 → (-11.4, -19), Deckel 22. Vorher levels*3.5 (bei levels=2 nur vh=7 → dx=-3.5, dy=-9.1), Westwand war schmaler Keil. Mindest-vh 14 schuetzt Flachbauten. Haus zeigt jetzt volle West-Fassade wie POLIZEI-Haus im Pennergame-Referenzbild.

- [x] **Baustein 05 - Fenster-Raster wie Pennergame**: Fenster von 2.3x2.5 auf 3.0x4.0 Welt-Pixel vergroessert. Universeller weisser Pennergame-Rahmen `pgFrame=0xf0ede8` (vorher frameColor=varyColor(wc,-55) dunkel). Glas `glassDark=0x182030` (vorher 0x2a3a4a hell-blau). Weisse 1-Pixel-Kreuzsprosse 0.24 breit (vorher 0.2 muntinColor dunkel). Fensterbank wy+2.05 statt wy+1.35 nach unten verschoben. Keilstein-Trapez bei Altbau auf wy-2.35/-2.15/-1.95 angepasst. Fensterlaeden sOffL 1.5->1.6 sOffR 0.9->1.0 Hoehe 2.1->3.8. Vernagelte Erdgeschoss-Fenster von 10 % auf 30 % hochgezogen, 3 Bretter 0x6a4020 durch 1 grosses Brett 0x5a3818 (2.0x3.0) ersetzt mit 2 waagrechten dunkleren Linien 0x3a2010 und 4 schwarzen 1-Pixel-Nagelkoepfen 0x080806 in den Ecken. Balkon-Slab baseY wy+1.55 -> wy+2.25 (unter neuer Fensterbank).

- [x] **Baustein 06 - Grosse Namens-Schilder an Fassaden**: `LETTER_PATTERNS` (A-Z plus Apostroph, Bindestrich, Punkt, Et-Zeichen, Leerzeichen) als 3x5-Pixelfont neben `DIGIT_PATTERNS`, `drawTinyChar` als Generalist. Neue `drawPoiNameSign(g, cx, cy, text, kind)` zeichnet 10-36x8 Welt-Pixel Pixel-Schild mit 5-Nuancen-Palette pro POI-Typ aus `POI_SIGN_PALETTES`: Kneipe/Club/Pub/Bar/Kultur Weinrot (Hi 0xd04030 Mid 0xa82418 Sh 0x7a1810 AO 0x4a0808 Var 0xb83820), McDonald's Gelb (Hi 0xffe060 Mid 0xffcc00 Sh 0xc89800 AO 0x7a5800 Var 0xffd820), Bahnhof DB-Rot (Hi 0xe02838 Mid 0xc01020 Sh 0x800810 AO 0x400810 Var 0xd02830), Doener (Hi 0xff3040 Mid 0xe30a17 Sh 0xa80810 AO 0x580408 Var 0xef3040), Kiosk Senfgelb (Hi 0xf0c860 Mid 0xd8a040 Sh 0xa07828 AO 0x4a3010 Var 0xe8b858), Rockcafe Dunkel (Hi 0x3a3a4a Mid 0x1a1a24 Sh 0x0a0a10 AO 0x040408 Var 0x2a2a38), Tipico Marineblau (Hi 0x3860a8 Mid 0x1e4078 Sh 0x142850 AO 0x080a1a Var 0x2850a0), Fischbude Blau (Hi 0x60a8f0 Mid 0x3080e0 Sh 0x204898 AO 0x081840 Var 0x4890f0), Gosch Weinrot DB-Ton, Geschlossen Braun. Textfarbe 0xf0ecd8 (cremeweiss) oder 0x2a1a08 (dunkel) je nach Hintergrund-Luminanz. Rahmen-Layer-Order: 2-Pixel AO-Schlagschatten unterhalb -> Sh-Aussenring 1 Pixel -> Mid-Fuellung -> Hi-Kante oben+links 0.5 Pixel -> Variations-Patina links unten. `shortenPoiName` kuerzt Namen auf max 12 Zeichen (Umlaute Ae/Oe/Ue aufgeloest, Apostroph raus, Artikel ZUR/ZUM/DIE/DAS/DER/DEN weg, laengstes Wort wenn immer noch zu lang). Positionierung in drawPOIs: `signY = p.y - img.height * 0.82..0.84` je nach kind (Bahnhof/Kiosk/Fischbude/Doener leicht angepasst), per-POI eigenes Graphics-Objekt an Depth 96 im decorLayer. Alter `this.add.text(...)` mit Arial-Black-Gelb-Overlay entfernt.

- [x] **Baustein 07 - NPC-Vielfalt auf 15 Varianten**: `makePartyNpcSprite` auf 15 Outfits erweitert (bisher 3). Varianten jetzt alle 15 mit je 2 Frames (Tanz/Idle A/B) als `party_npc_0..14_0/1` in 14x18 Welt-Pixel. Reihenfolge: 0 rentnerin (lila Mantel + Rollator), 1 punkrot (roter Iro + Lederjacke + Nieten), 2 punkgruen (gruener Iro + Nasenring), 3 obdach (zerrissener Mantel + Flasche + Zottelbart), 4 anzug (Business-Grau + Krawatte + Aktenkoffer), 5 tourist (Hawaii-Hemd + Kamera + Sonnenhut), 6 betrunken (taumelnd + Pilsener), 7 rad (Fahrrad + Helm + tuerkisem Trikot), 8 kind (Mini 10 px + rotes T-Shirt + Lollipop), 9 omakopf (Kopftuch + Einkaufsnetz), 10 polizist (blaue Uniform + Muetze + Funk), 11 postbote (gelbe Post-Jacke + Umhaenge-Tasche), 12 bauarb (orange Warnweste + Helm + Spitzhacke), 13 student (Hoodie + Rucksack + Kaffeebecher), 14 dealer (schwarze Kapuze + Bauchtasche + Zigarette). 5 Haut-Paletten (hell, mittel, olive, blass, dunkel) + 5 Haar-Paletten (schwarz, braun, blond, grau, rot) pro Variante fest zugewiesen fuer Charakter-Konsistenz. Jede Jacke mit Pflicht-5-Nuancen Hi/Mid/Sh/AO/Var (z. B. Rentnerin-Mantel 0xb27ec8/0x7a3a98/0x4a1868/0x24082a/0x9460b0 lila, Polizist-Weste 0x3a608a/0x183050/0x040a18/0x010204/0x0c1a30 blau, Bauarb-Weste 0xff8c20/0xe85a08/0x8a2800/0x3a1004/0xffb040 orange, Postbote-Jacke 0xfff470/0xe8c040/0x947018/0x3a2808/0xffe888 gelb). Spawn in `drawPOIs` vor Clubs/Kneipen/Bars nutzt deterministisches Seed (idx * 2654435761 ^ n * 374761393) mit Nightlife-Pool (punkrot/punkgruen/obdach/betrunken/dealer doppelt gewichtet). Gosch-Fressgaeste nutzen ruhigen Tourist-Pool (5, 11, 13, 9, 0).

- [x] **Baustein 08 - Keine fahrenden Autos**: `this.cars = []` leer, `this.carHeadlights = []` leer, `this.parkedCars = []` als neues Array. PARK_TARGET=40 statische Dauerparker entlang `drivableRoads` mit `width >= 7`, immer parallel zur Strassen-Tangente (`setRotation(Math.atan2(dy,dx))`), sideOffset = sideSign * (road.width * 0.5 + 6), minGap 36 Welt-Pixel zwischen zwei Parkern, t in [0.15..0.85] des Segments (kein Kreuzungs-Eckparker). 5 Lackvarianten + 1 Rost-Variante aus `VEHICLE_PALETTES` im `PARKED_POOL = ['rot','blau','gelb','weiss','schwarz','rost']` (Pflicht-5-Nuancen pro Lack: Hi/Mid/Sh/AO/Re, Rost-Palette Hi 0x8a4420 Mid 0x5c2a14 Sh 0x3a180a AO 0x1c0a04 Re 0xa85830). Spawn-nahe Garantie: 40 % Chance aus den 12 naechsten Strassen am Spawnpunkt Rote Strasse, 60 % komplett zufaellig aus allen eligible. Depth 45 (unter Spieler 100, ueber Boden-Trash), im `decorLayer`. `updateCar`-Loop komplett raus (Kommentar: Baustein 08 -> keine fahrenden Autos). `this.carHeadlights` bleibt als leeres Array fuer `updateDayNight`-Kompatibilitaet.

- [x] **Baustein 09 - Bordstein mit sichtbarem Hoehensprung**: `drawLitCurb` komplett neu. Pro Strassenseite: (1) **2-Pixel schwarzer Schatten** (`STREET_PALETTES.curbFoot.sh = 0x080408`) am Fuss zwischen Buergersteig-Oberkante und Strassen-Oberflaeche, liegt bei `halfRoad+1` mit Strichstaerke 2 -> Band `halfRoad..halfRoad+2`; (2) **1-Pixel Hi-Streifen** (`curbFoot.hi = 0xaca498`) als Oberkante des Buergersteigs bei `halfRoad+2.5`, NW-Sonnenseite alpha 1.0, SE-Schattenseite alpha 0.6; (3) nur SE: 1-Pixel Mid-Flanke (`curbFoot.mid = 0x504a40`) bei `halfRoad+1.5` alpha 0.5 als Bordstein-Vorderkante mit Maserung; (4) nur SE: 1-Pixel Var-Patina (`curbFoot.var = 0x3a3028`) bei `halfRoad+3.5` alpha 0.55 als Verwitterungs-Saum. Sonnen-/Schatten-Seite aus `(sideNx + sideNy) < 0` bestimmt (Licht aus NW). `curbFoot`-Palette updated: hi 0xa89880 -> 0xaca498, mid 0x1e1a14 -> 0x504a40, sh 0x060604 -> 0x080408, ao 0x020101 (unveraendert), var 0x3a3028 (unveraendert). Aufruf von `drawLitCurb` verschoben: jetzt NACH dem Asphalt-Highlight-Stroke (statt vorher davor), damit die 2-Pixel-AO-Fuge sauber auf der Asphalt-Aussenkante sitzt und nicht vom Asphalt ueberpinselt wird. Ergebnis: Buergersteig wirkt echt erhoeht (AO-Schlagschatten auf der Strasse + Hi-Glanz auf der Krone) statt wie flache Bemalung.

- [x] **Baustein 10 - Kneipen-Eingang Pennergame-Stil**: Jede Kneipe bekommt einen dunklen 4x8 Welt-Pixel Tuerrahmen (0x1a0a04) mit 1-Pixel warmem Lichtschein (0xffcc44) am oberen Rand. Darueber ein Neon-Schild 20x6 Welt-Pixel mit Spraydesign (Pink/Cyan/Orange). Das Neon pulsiert per Tween-Alpha von 0.7 auf 1.0 alle 1.4 Sekunden. (Umgesetzt: Tuer 4x8 0x1a0a04 mit linker Holzplatten-Hi 0x2a1408 und 1-px Warm-Schein 0xffcc44 oben plus 2 seitliche Spill-Pixel. Neon-Overlay 20x6 chromatisch versetzt in Pink 0xff40a0, Cyan 0x40e0ff, Orange 0xff8028, Hi-Kern 0xcaf6ff plus Spraydosen-Dunst oben/unten und 4 Tropf-Punkte. Pulse per Phaser-Tween 700 ms yoyo (1.4 s Periode) Sine.easeInOut. Zusaetzlich radialer Tuerlicht-Spot aus 5 Gelb-Nuancen Hi 0xfff0c0 / 0xffcc44 / 0xffbe50 / 0xffd080 / 0xffe2a8 mit ADD-Blend unter der Tuer.)

- [ ] **Baustein 11 - Litfasssaeulen-Werbung pixel-perfect**: `makeLitfasssaeuleSprite` auf 4 echte lesbare Werbebilder (Film, Konzert, Zirkus, Fernseh). Jedes 10x16 Welt-Pixel mit lesbarem Titel-Streifen (3-4 Zeichen-Wortmarke). Varianten: "SAW IX" (Film-Horror rot), "AC/DC LIVE" (Konzert gelb), "ZIRKUS KRONE" (Zirkus bunt), "TATORT HEUTE" (TV blau).

- [x] **Baustein 12 - Graffiti-Overlay auf 25 % der Fassaden**: Neues Sprite `makeGraffitiSprite` mit 6 Tag-Varianten in 16x6 bis 24x8 Welt-Pixel: `FLE`, `GEGEN RENDS`, `REBELLEN`, `ACAB`, `RSL`, `PG`. Spraydosen-Aesthetik mit Tropf-Nasen und 2 Farbakzenten (Hauptfarbe + Schattenfarbe). Platzierung: deterministisch auf Hauswand-Mitte bei jedem 4. Haus. (Umgesetzt als Pixel-Overlay auf 20 % der Waende, 3 Farbvarianten Spraygruen/Pink/Senfgelb mit Buchstaben-Mustern + Spray-Drips + Schattenkontur, 5 Buchstaben-Patterns im Pool.)

- [ ] **Baustein 13 - Boden-Trash dichter wie Pennergame**: `scatterStreetProps` auf 10x Dichte hochziehen. Kippen alle 15 Welt-Pixel (1-2 Pixel braun-orange), Kaugummiflecken alle 12 Welt-Pixel (grauer 1-Pixel-Blob), Papierfetzen alle 20 Welt-Pixel, Pfandflaschen alle 25 Welt-Pixel, Spritzen (seltener) alle 60 Welt-Pixel (2x1 Welt-Pixel weiss mit 1 Pixel Nadel). Die aktuellen `maxBags`/`maxPapers` auf 300 verdreifachen.

- [ ] **Baustein 14 - Kamera-Ruhe**: Camera-Lerp von aktuell variierend auf fest 0.15 setzen. Kein dynamisches Zoomen mehr. `CAMERA_ZOOM` steht fest auf 3.5 (aus Baustein 01). Keine Snap-Moves beim Teleporten (stattdessen 400 ms Fade-Out plus Reposition plus Fade-In). Sanfte Pennergame-Kamera.

- [x] **Pennergame-Spieler-Sprite**: `makePlayerSprite` komplett ersetzt durch 18x20-Chibi mit grossem Kopf (10x8 oben), kurzen Beinen (6x6 unten), Trenchcoat-Braun 0x5a3a20 Mantel mit Shadow 0x2a1810 und Hi 0x7c5230, Schiebermuetze grau 0x3a3a40, Haut hell 0xd8a878 mit Shadow 0xa87050 und 1-Pixel-Augen. Linke Hand haelt Pilsener-Flaschenstummel 0x2a1814 mit Gold-Etikett-Hi 0xe8b840. 4 Frames pro Richtung (down/up/side), Beine wechseln zwischen 2 Positionen fuer Walk-Cycle.

- [x] **Penner-NPCs**: 5 Penner-Chibi-Charaktere (16x22) ueber `makePennerNpcSprites`: Rentner (grauer Mantel, Fedora, Gehstock), Rocker (schwarze Lederjacke mit Nieten, lange schwarze Haare), Alte Dame (lila Kopftuch mit weissen Punkten, Einkaufsnetz), Jugendlicher (gruener Kapuzenpulli, Skateboard unter dem Arm), Veteran (Olivjacke M65-Stil mit 4 Brusttaschen, Militaermuetze mit Goldstern, Hundeleine mit schwarzem Mini-Hund). Spawn: 15 Penner-NPCs pro Stadt auf Buergersteigen (14-20 Px seitlich der Fahrbahn), Sinus-Pendelbewegung +-20 Welt-Pixel entlang Strassen-Tangente, 2-Frame-Walk-Cycle alle 320 ms. Zusaetzlich 25 % Chance pro Exerzierplatz-Bank fuer sitzenden Penner mit Idle-Animation.

- [x] **Einkaufswagen**: 14x12 Drahtgitter-Korb-Sprite `makeShoppingCartSprite` als `shopping_cart`: Korbrahmen oben + unten + seitlich + 2 horizontale Streben + 4 vertikale Draht-Streben (Mid 0x7a7a84 / Sh 0x3a3a44 / Hi 0xc8c8d0), Griff hinten hoch ragend, 2 schwarze 2x2-Raeder unten, Rost-Pixel 0x7a3020 an 2 Stellen. Inhalt oben rausschauend: 3 Pfandflaschen (2 braun 0x2a1814 + 1 gruen 0x184028) mit Chrom-Kappen 0xc8c8d0 und Flensburger-Gold-Etikett 0xe8b840, zusammengerollte Zeitung. Exakt 2 Penner (Rentner + Oma) pro Stadt bekommen einen Einkaufswagen zugewiesen, der ihnen beim Pendeln folgt.

---

## Backlog (nach den 14 Bausteinen)

Alles hier bleibt offen und wird spaeter von den Daily-Slots abgearbeitet, wenn die 14 Bausteine abgehakt sind.

### Hafen, Clubs, Franchise, Bahnhof

- [ ] DOCK 50 Schiffbruecke 50 - Fassade individualisieren, DOCK 50 Neonschild, Bouncer, Schlange
- [ ] Volksbad Schiffbruecke 67 - soziokulturelles Zentrum, Backstein, Flag-Poster
- [ ] Study Lounge Schiffbruecke 8-9 - violettes Ambientlicht, Studierende
- [ ] Tanzlokal Sasa Norderhofenden 2 - Nostalgie-Disco, Bogen-Eingang, 60+-NPCs
- [ ] Klaehblatt Irish Pub Schiffbruecke 11 - dunkelgruen, Floor One, Gitarrist
- [ ] McMelson Old English Pub Norderhofenden 10 - Fachwerk-ocker, Pint-Glaeser
- [x] Gosch Hafenspitze - Reet-Dach-Bude, Fischbroetchen-NPCs (32x32 Sprite `gosch_bude` mit Reet-Dach 5 Ocker-Nuancen Hi 0xe8c878 Mid 0xb89040 Sh 0x805820 AO 0x3a2810 Var 0xd0a858, blauer Sylt-Holzfassade 5 Nuancen Hi 0x6892b8 Mid 0x487090 Sh 0x204060 AO 0x0a1a30 Var 0x58809a, rotem GOSCH-Schild Hi 0xe85028 Mid 0xc02018 Sh 0x6a1008 AO 0x3a0604, 4 Fischbroetchen-Pixeln im Fenster + 3 stehende Fressgaeste mit `fischbroetchen`-Sprite an der Hand + 3 Servietten + Pfandflaschen-Stapel; POI-Kind `gosch` statt `bar`)
- [ ] Papas Imbiss - Schlange, Pommesgabel-Icon, Dampf
- [ ] Rock Cafe Grosse Str. 36 - Gitarren-Signatur, Rocker-NPCs
- [ ] Tipico-Fassade mit laufenden Quoten
- [ ] McDonald's Grosse Str. 69 - McCafe-Giebel, Drive-In-Pfeil
- [ ] McDonald's Flensburg-Nord (Schleswiger Str., Flensburg-Galerie) - Drive-In
- [ ] Bahnhof Rendsburg - 60x40 Backstein-Ocker, Schwebefaehren-Symbol
- [ ] Cheyenne-Club Buesumer Str. 64 - Pink-Tuerkis-Doppelneon, Blitzlicht
- [ ] T-Stube Am Stadtsee 2 - Punk/Metal, Lagerfeuer-Fass
- [ ] Datscha Koenigstr. 1 - russisch, kyrillisch, Matroschka
- [ ] Charleston Bierkeller An der Marienkirche 5 - Kellertreppe, Bierkrug
- [ ] FEEZ Darts Muehlenstr. 23 - Dartscheibe, Karaoke-Mikro
- [ ] Black Lounge Pannkokenstraat 2 - schwarz-matt, gold-Akzente, Tuersteher
- [ ] Bar NOK Hotel ConventGarten - weisse Markise, Blumenkuebel
- [ ] Brueckenterrassen Am Kreishafen 36 - Terrasse, Schiffsbegruessungs-Fahne
- [ ] Gundlach's Strandbar als GESCHLOSSEN - verrammelt, Brettern, Betriebseinstellung-Schild
- [ ] Spundwand-Sprite fuer die Baustelle
- [ ] Betonmischer und Bagger auf Baustelle Schiffbruecke-Ost
- [ ] Stapel Stahltraeger als Pixel-Prop
- [ ] Container-Buero TBZ
- [ ] Fussgaenger-Umleitung gelbe Pfeile
- [ ] Kran mit Lasthaken ueber Baustelle
- [ ] Schifffahrtsmuseum als Landmark
- [ ] Kleine Jacht-Marina zwischen Hafenkueche und Papas Imbiss
- [ ] Fischerei-Cutter am Hafen
- [ ] Hafen-Flair-Props (Netzstapel, Fischkisten, Taurolle, Rettungsweste-Haufen)

### Weitere Pennergame-Mikrodetails

- [ ] Markisen in 3 Varianten ocker/weinrot/gruen
- [ ] Treppengiebel mit Zinnen an Altbau-Fassaden
- [ ] Kupferrinnen an jeder Dachtraufe
- [ ] Blumenkaesten an 15 % der Fenster
- [ ] Schmiedeeiserne Laternen hoeher und schmaler
- [ ] Spielhallen-Neon Pink/Orange (2 pro Stadt)
- [x] Waescheleinen zwischen Mehrfamilienhaeusern (1-Pixel Grau-Seil mit Sinus-Durchhang zwischen residential-Gebaeuden mit 3+ Etagen im Abstand 14-32 Welt-Pixel, 3-5 Patches T-Shirt/Hose/Laken in 7 Zufallsfarben + dunkler Clip pro Patch, 60 % der passenden Nachbarpaare bekommen Leine)
- [x] Vernagelte Erdgeschoss-Fenster auf 10 % der Fenster (3 horizontale Holzbretter 0x6a4020 mit Highlight-Oberkante 0x8a5030, Shadow-Unterkante 0x3a1a08 und je 2 schwarzen Nagelkoepfen pro Brett, deterministisch via idx/xi/f-Hash im Window-Loop)
- [ ] Satellitenschuesseln auf 30 % der Daecher
- [ ] Pfuetzen auf Strassen die Himmel spiegeln
- [ ] Loecher und Risse im Asphalt
- [ ] Hundehaufen als Pennergame-Humor
- [ ] Scherben-Sprites vor Clubs
- [ ] Buergersteig-Werbung am Boden (Kreide-Pfeile Richtung Clubs)
- [ ] Zeitungsautomaten
- [ ] Autowracks am Strassenrand
- [ ] Bordstein-Gullys sichtbarer
- [ ] Drahtmaschengitter-Zaun vor Baustellen

### Fahrzeuge-Tiefe

- [ ] 5 geparkte Auto-Varianten mit echter Pennergame-Silhouette (22x13 statt 28x18)
- [ ] 2 Autowrack-Sprites (ausgebrannt schwarz, Rost-braun)
- [ ] Fahrrad-Sprites 3 Varianten (am Zaun angelehnt, auf Boden, geparkt)
- [ ] E-Scooter sichtbarer (Brand-Logo erkennbar)
- [ ] Mopeds vor Doener-Buden (Pizza-Lieferservice)
- [ ] Container-LKW statt Pauschal-LKW

### NPC-Bibliothek Vertiefung

- [ ] Walk-Cycle 4 Frames pro Variante statt 2
- [ ] Idle-Varianten (Hinhocken, Zigarette, Flasche hoch, Pfandflasche aufheben)
- [ ] Interaktions-Animationen (NPCs dreht Kopf wenn Spieler nah)
- [ ] Pennergame-Mikro-Gestik (Mittelfinger, Schulterzucken, Spucken)
- [ ] Gruppen-Logik: 2-3 NPCs stehen im Kreis, Bierflaschen in Mitte

### Beleuchtung und Wetter

- [x] Fenster leuchten nachts einzeln an/aus mit jittrigem Pattern (neue Layer `litWindowsLayer` unter `windowLayer`; drawWindow sammelt `lit && !boarded && !isGroundShop`-Fenster in `litWindowsData[{x,y,seed}]` und laesst dort das dunkle Basis-Glas aus, damit das warm-gelbe Licht durchscheint; `updateDayNight` clear+redraw pro Frame mit 5-Nuancen-Palette Hi 0xfff4c0 / Mid 0xffdd88 / Sh 0x6a4a18 / AO 0xb88840 / Var 0xffcc66, pro Fenster eigener 40-90 s On/Off-Zyklus 75 % an, Sinus-Flacker ~2 Hz Amplitude 15 %, Mikro-Blink ~1.5 % des 3.7 s Taktes auf 0.42; ab `nightFactor > 0.14`, tagsueber komplett aus)
- [ ] Laternen-Kegel weicher, mit Nebel-Kern
- [ ] Autoscheinwerfer-Spots (nur noch an geparkten Autos als Standlicht)
- [ ] Regen-Partikel mit aufschlagen
- [ ] Pfuetzen mit Himmels-Spiegelung
- [ ] Neon-Reflex auf nassem Asphalt
- [ ] Tag-Nacht-Zyklus langsamer (1 Stunde Realzeit = 1 Spiel-Tag)

### WebGL, Shader, Partikel, Post-FX

- [x] Phaser auf WebGL-Renderer zwingen (`type: Phaser.WEBGL` statt `AUTO`, Pipeline-Registry haelt `ChromaticAberrationFX`, `postFX` auf Hauptkamera aktiv)
- [x] Bloom-Post-FX aktiv (`addBloom(0xffe6b0, 1, 1, 1.3, 1.25, 6)` auf Main-Cam, Staerke `0.08 + nightFactor * 1.75` -> Mitternacht ~1.83; sichtbare Halos um Fenster, Laternen-Kegel, Autoscheinwerfer-Dreiecke)
- [x] Chromatic-Aberration-Post-FX bei Lichtkegeln nachts (eigener Shader `ChromaticAberrationFX`, radialer R/B-Split bis ca. 1.8 Pixel am Bildrand ueber `_strength = 0.12 + nightFactor * 1.65`; Neon-Schilder bekommen zusaetzlich texturintern eingebackenen 1-Pixel-R/B-Shift)
- [x] Vignette-Post-FX (`addVignette(0.5, 0.5, 0.75, 0.35)`, Staerke `0.35 + nightFactor * 0.50` bis 0.85 nachts, Radius 0.75 tagsueber -> 0.55 nachts)

Alle Lichtquellen (Laternen-Kegel `lampLight` 112x112, Autoscheinwerfer-Dreieck `carHeadlight` 28x18, Casino-Neon-Glow, Ampel-Glow) haben die Pflicht-5-Nuancen: Kern-Weiss, Mid-Gelb, Rand-Orange, AO-Dunkelrand, Chromatic-Aberration-Fade. Scheinwerfer-Dreiecke an allen Fahrzeugen, Rotation folgt `vehDir`, Alpha ueber `nightFactor` plus 2 % Flacker.

### Sound

- [ ] Ambient-Loop (Verkehr-fern, Moewen, Hafen)
- [ ] Kneipen-Loop wenn Spieler nah an Kneipen-Fassade
- [ ] Footstep-Sound anders auf Asphalt vs Buergersteig vs Pflaster
- [ ] Flaschensammel-Clink
- [ ] NPC-Mumble-Sounds selten

### Gameplay

- [ ] Pfandflaschen-Sammeln Loop (Welt-Spawn + Spieler-Sammel-Collider + Zaehler + Verkauf am Kiosk)
- [ ] Kneipen-Gang Loop (Spieler geht rein -> Innenraum-Overlay mit Bier kaufen)
- [ ] Reviergang-System zwischen Flensburg und Rendsburg (Teleporter am Hafen)
- [ ] Nahkampf-Combo (Space mehrmals = 3-Frame-Punch)
- [ ] XP/Level-System minimal (nur Zahl unten rechts)

### Python-Pipeline

- [x] Fassaden-Varianten-Generator ueber Perlin-Seeds pro Haus (`pipeline/facades_per_building.py`, vektorisiertes numpy, default `--sub 4` -> 64 128x128-Haeuser aus 16 Basis-Paletten. Pro Haus eigener Perlin-Seed `base_seed*1000 + sub_idx*7919`, perlin_scale 0.75..1.35x, perlin_amp 0.70..1.45x, Moos 0.60..1.55x, Verwitterung 0.70..1.40x, Hue-Jitter +-9 Grad auf Variation, Lightness-Jitter +-6 % auf Mid, brick_h 3..5, brick_w 8..10, row_offset 3..5. Ausgabe: `data/facades/facades_per_building_fl_atlas.png` 24 FL-Haeuser Hex `0x8c4428/0x944a2c/0x823e24/0xa06c3a/0x6c2818/0xd8c8a0`, `facades_per_building_rd_atlas.png` 24 RD-Haeuser Hex `0x9c7640/0xa87a44/0x6e5a3a/0x8a3e24/0x74602e/0xc8c4b4`, `facades_per_building_shop_atlas.png` 8 Shops Hex `0x948e7c/0x4e5a54`, `facades_per_building_fachwerk_atlas.png` 8 Fachwerk Hex `0xbaa870/0xae9c66` plus `facades_per_building_meta.json` Mapping. Mit `--write-pngs` zusaetzlich 64 Einzel-PNGs in `data/facades/per_building/`. Laufzeit 2.3 s auf Python 3.12 + numpy 2.6 + Pillow 13.)
- [ ] Dach-Varianten-Generator (Schindel, Flach, Giebel) als PNG
- [ ] Palette-Extraktion aus Satellitenbild
- [ ] Automatisches Pennergame-Referenzbild-Vergleich (SSIM-Score vs Pennergame-Reeperbahn-Screenshot)

### HUD/Font

- [ ] Pennergame-Pixelfont als eigene PNG-Font mit 3x5 Mikro-Zeichen aus `LETTER_PATTERNS`
- [ ] Pfandflaschen-Zaehler nach Baustein 2 wieder einfuehren, aber als kleines Pixel-Icon unten links
- [ ] Uhr als kleine Pixel-Sonne/Mond oben in der Ecke, kein Text
