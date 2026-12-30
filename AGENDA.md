# Design-Agenda â€“ Flensburg vs. Rendsburg

Dieses Dokument beschreibt **nur was in Zukunft passiert** â€“ keine Tages-Protokolle, keine Wochen-PlÃ¤ne. Alle Builds arbeiten diese Liste von oben nach unten ab, nehmen den obersten offenen Punkt und bauen ihn ins Spiel.

## Leitlinie

Alles was von hier an gebaut wird, ist **Design-Verbesserung in Richtung Pennergame-Ã„sthetik, verortet in Flensburg und Rendsburg**: warme, verranzte Pixel-Welt, isometrisch-schrÃ¤ge Vogelperspektive, comic-Ã¼berzeichnete Details, GroÃŸÂ­stadt-Milieu von unten. Keine neuen Features ohne gestalterischen Nutzen. Jeder sichtbare Punkt im Bild bekommt mindestens 5 FarbtÃ¶ne (Highlight, Mid, Shadow, Ambient Occlusion, Variation). Platte FarbflÃ¤chen sind verboten.

**Referenz-Look â€“ PENNERGAME (bindend, verdrÃ¤ngt den alten GTA-2-Fokus)**:
- **Perspektive**: isometrische 2.5D-Pseudo-Vogelperspektive mit ca. 30Â° Neigung (Side-Walls sichtbar, Dach versetzt). Nicht reines Top-Down.
- **Palette**: warme, erdige GrundtÃ¶ne â€“ Backstein-Rotbraun, Fachwerk-Ocker, Dreckgrau, Senfgelb, Weinrot, DreckgrÃ¼n, Ziegelstaub-Orange. Keine knallige GTA-2-Neon-Palette. Kalte TÃ¶ne (Kanalwasser, Nacht, Laternen) erlaubt als Kontrast.
- **GebÃ¤ude**: schmale 2â€“3-stÃ¶ckige MietshÃ¤user in Reihe, teils mit **Graffiti** an WÃ¤nden, teils mit **vernagelten Fenstern**, farbige Markisen (Ocker, Weinrot, DreckgrÃ¼n), WÃ¤scheleinen zwischen HÃ¤usern, schmale HaustÃ¼ren mit Klingelschild, **SatellitenschÃ¼sseln** und **Antennen** auf jedem Dach.
- **StraÃŸen**: Kopfsteinpflaster mit **Zigarettenkippen**, Kaugummi-Flecken, nassen PfÃ¼tzen, Risse. Gullys und Kanaldeckel klar sichtbar. Fahrbahnbemalung angegriffen.
- **Props (charakteristisch)**: Pfandflaschen-Stapel, graue/grÃ¼ne MÃ¼lltonnen (Ã¶ffenbar), schmiedeeiserne BÃ¤nke, klassische Berlin-Laternen, Kneipen-Schilder, DÃ¶nerbuden, Kiosk-Schaufenster, Spielhallen-Neon, Zeitungsautomaten, Baustellenabsperrung, Autowracks am StraÃŸenrand.
- **Figuren**: Chibi-artige Pixel-Charaktere mit grossen Koepfen und kurzen Beinen, Trenchcoat/Jacke, MÃ¼tze/SchiebermÃ¼tze, Flasche in Hand, Einkaufswagen voller Pfandflaschen.
- **Lokaler Bezug Flensburg**: **Flensburger Pilsener** (BÃ¼gelverschluss-Flasche als Deko-Item), **Rote StraÃŸe** als Kneipenmeile, **Hafen** mit Fischbuden, **SÃ¼dermarkt** mit MarktstÃ¤nden, **Exerzierplatz** als Flaschensammler-Spot, **ZOB** mit Pennerecke, **Nordertor** als Wahrzeichen.
- **Lokaler Bezug Rendsburg**: **Kanalpromenade** am Nord-Ostsee-Kanal, **HochbrÃ¼cke** dominant im Hintergrund, **AltstÃ¤dter Markt**, **Schleuse**, **SchwebefÃ¤hre** unter der BrÃ¼cke.
- **HUD/Font**: nostalgisch-grunge Pixelfont-Optik, dunkelbraun-ocker Rahmen statt der aktuellen schwarzen Boxen.
- **Stimmung**: oft DÃ¤mmerung, Regen, Nacht. Wenn's ungemÃ¼tlich aussieht, ist es richtig. Wenn's clean wie ein Google-Street-View-Rendering wirkt, falsch.

Wenn's wie **Pennergame in Flensburg** aussieht, richtig. Wenn's wie Google Maps aussieht, falsch. Wenn's wie Sim City 4 aussieht, falsch.

**Bild-Smoothness**: Fenster-Vollbild, 60 Hz stabil, Input-Reaktion unter 1 Frame (ACCEL â‰¥ 0.4, DECEL â‰¥ 0.5), Kamera folgt eng (Lerp â‰¥ 0.2) aber ohne Jitter, Zoom-Wechsel sauber interpoliert.

**Feines Pixel-Raster (bindend fÃ¼r alle FlÃ¤chen-Texturen)**:
- Dachziegel-Schindel-Reihen **alle 2 Pixel** (nicht alle 4 â€“ so grob wie zuletzt war zu blass)
- Mauerwerk-Fugen **alle 3 Pixel** horizontal, versetzt alle 6 Pixel vertikal
- Fensterrahmen mindestens **1-Pixel-Rahmen + 1-Pixel-Sprosse** innen
- Bordstein-Highlight **1-Pixel-Oberkante hell, 2-Pixel-FuÃŸ dunkel**
- Pflasterstein-Pattern **4Ã—4-Pixel-Steine** mit 1-Pixel-Fuge dazwischen
- Grastuffs **einzelne Pixel**, nicht FlÃ¤chen â€“ mindestens 1 Variation-Pixel alle 8Ã—8 Pixel
- Wasser-Schaumlinie **1-Pixel-Streifen** am Ufer

**Commits**: nur sachlich-deutsch mit Umlauten, keine Attribution, keine Co-Author-Zeile, keine Slot-/Tagesmarker im Message-Text.

---

## Nahe Zukunft (das nÃ¤chste Design-Upgrade)

Alles hier verÃ¤ndert das Spielbild binnen weniger Builds und ist handwerklich klein geschnitten.

### Pennergame-Qualitaet 1 zu 1 kopieren (HOECHSTE PRIORITAET)

Referenzbild liegt vor: Pennergame-2-Screenshot mit POLIZEI-Backsteingebaeude,
FRESSBURGER-Imbiss, Litfasssaeule, Verkehrsschildern, Buergersteig-Platten.
CAMERA_ZOOM steht auf 7.5, PLAYER_SCALE 1.6 (wirklicher Pennergame-Nahzoom),
Buergersteig-Streifen in 0x9a9488 neben jeder Fahrbahn >=5. Jeder einzelne
Punkt hier soll ein Pennergame-Detail ins Game bringen. Immer 5 Pflicht-
Nuancen pro Flaeche.

JETZT WICHTIG (Nacht-Prio):
- Spieler, Autos, NPCs sehen bei CAMERA_ZOOM 7.5 zu grob aus - alle
  Char-Sprites muessen auf 24x32 (von 20x28) vergroessert werden, mit
  erkennbarem Schatten, Mantel-Faltenwurf, Muetze mit Krempe, Augenpaar.
- Autos auf 22x13 verkleinern aber mit echter Pennergame-Silhouette:
  gewoelbte Motorhaube, trapezfoermige Windschutzscheibe, Dach schmaler
  als Karosserie, kurzer Kofferraum, rote Rueckleuchten und gelbe
  Blinker als 1-px-Reflexe.
- Haeuser muessen das Pennergame-POLIZEI-Volumen zeigen: hohe Side-Wall
  West mit sichtbaren Backstein-Fugen, Dach mit Kupferpatina-First, 2-3
  Reihen Sprossen-Fenster, Rundbogen-Eingang mit Keilstein. Besonders
  an den POIs (DOCK 50, Rockcafe, Volksbad, Rathaus, Bahnhof).

- [x] **Gebaeude-3D wie POLIZEI-Haus im Pennergame-Screenshot**: 3 Stockwerke mit sichtbarer Westwand links (Schatten), hohe schmale Sprossen-Fenster mit weissem Rahmen, Dach aus dunklen Schindeln mit Kupferpatina-Streifen, Keilsteine ueber dem Eingang. Mindestens 5 Nuancen Backstein Hi/Mid/Sh/AO/Var + Dach + Fenster + Keilstein. Teste an mindestens 3 Haeusern in Flensburg-Innenstadt. (2026-12-30, Pennergame-Altbau-Flag `isAltbau` fuer ~30 % der Innenstadt-Wohnhaeuser mit `levels>=2` deterministisch per idx-Hash. Neue Palette-Felder in beiden Staedten je 5 Nuancen Hi/Sh darueber hinaus: `roofCopper` 0x5e9478 + `roofPatina` 0x244c38 als Kupferkante+Patina-Streifen an jedem Dachgrat/First/Pyramide/Flachdach-Attika; `keystone` 0xe0c08c FL / 0xd8be8a RB + `keystoneSh` 0x6a4e28 FL / 0x6a4a24 RB als Sandstein-Keilstein 3-Pixel-Trapez ueber jedem Altbau-Fenster + AO-Schattenstreifen darunter; `altbauFrame` 0xede4c8 FL / 0xf0e4c0 RB + `altbauFrameSh` 0x7a6c48 FL / 0x7a5e34 RB als warm-weisser Sprossenrahmen mit Kreuzsprosse; Westwand/Nord-Wand (`brightness<0.3`) bekommt zusaetzlichen 35 %-hohen AO-Trapez-Schattenschlag aus `buildingAO` 0x3a0e08 FL / 0x3a2a14 RB. Wirkt an ~30 % der Haeuser Grosse Str / Suedermarkt / Rote Str automatisch.)
- [x] **Litfasssaeule** als Pixel-Sprite 12x22 mit 4 bunten Werbeplakaten, Betonkappe und Zacken-Krone; `scatterStreetProps` platziert sie auf Nebenstrassen-Buergersteigen bis 24/Stadt. (2026-12-30, makeLitfasssaeuleSprite in BootScene)
- [x] **Vorfahrt- und Pfeil-Schilder** auf Pfosten (10x18, gelbes Diamant bzw. blauer Kreis mit weissem Pfeil), `scatterStreetProps` verteilt sie an Hauptstrassen-Enden bis 40/Stadt. (2026-12-30, makeVorfahrtSchildSprite + makePfeilSchildSprite)
- [x] **Kleine Baken** rot-weiss 6x16, 2er-Reihen auf schmalen Buergersteigen bis 60/Stadt. (2026-12-30, makeKleineBakeSprite)
- [x] **Buergersteig-Plattenmuster** sichtbar: alle 12 px eine 1-px-Fuge quer zur Gehrichtung (Rautenmuster oder Running-Bond). Variations-Pixel in grasVar als Moos in den Fugen, 5 % Dichte. (Palette `sidewalkSlab` Hi 0xaca498 / Mid 0x9a9488 / Sh 0x807a70 / AO 0x4e4a40 / Var 0x8a8678 / Moss 0x3a5a2a; `drawSidewalkSlabs` zeichnet Querfugen alle 12 px, Running-Bond +6 px auf SE, aeussere AO-Randfuge, NW-Hi-Oberkante, Moos in 5 %, Var-Pixel in 12 %.)
- [x] **Hausnummern-Schilder** (6x4 Pixel schwarz mit weisser 1-2-stelliger Zahl) an jedem 2. Haus direkt rechts neben der Haustuer. (5-Nuancen Alu-Rahmen 0x2a2820 / Hi 0xf0ecd8 / Emaille 0x080808 / Ziffer 0xf8f4e8 / Patina 0x2a3828, Schild 1.0x0.72 Welt-Einheiten, 3x5-Mikrofont per DIGIT_PATTERNS. Ersetzt auch leeres Shop-Platzhalter-Rechteck.)
- [ ] **Markisen in 3 Varianten** (ocker/weinrot/gruen gestreift) ueber Ladeneingaengen an Fussgaengerzone Grosse Strasse und am Suedermarkt, 16x5 Pixel mit 5 Nuancen.
- [ ] **Treppengiebel mit Zinnen** an Altbau-Fassaden (wie Pennergame-Polizei-Dach): 3-Stufen-Rampe aus Backstein pro Giebelseite, dunkle Fugen.
- [ ] **Kupferrinnen** an jeder Dachtraufe (1 px gruene Patina 0x3a7050 + 1 px heller Kupfer 0x5e9478).
- [ ] **Blumenkaesten** an 15 % der Fenster (3 x 1 Pixel-Patches rot/pink/gelb, Grundton gruen).
- [ ] **Schmiedeeiserne Laternen hoeher und schmaler** (20 px Pfost + 6x6 Bogen + Globe, aktuell zu gedrungen).
- [ ] **Auto-Silhouetten echter**: Motorhaube versetzt (abgerundet), Windschutzscheibe trapezfoermig schraeg, Dach schmaler als Karosserie, Kofferraum kuerzer als Motor. 22x13 statt 28x18. 5 Lackvarianten je 5 Nuancen. Rueckleuchten rot-glow nachts.
- [x] **Bahnhof Flensburg** (54.7812/9.4361): grosses 90x60-Backsteingebaeude mit Mittelturm + 2 Seitenfluegeln + Giebeluhr + 3 Rundbogen-Portalen + "FLENSBURG"-Schriftzug in Kupfer + grossem Vorplatz mit Taxi-Standplatz, 2 Bahnsteige noerdlich mit je 2 Gleisen + 1 stehender rot-weisser Regio-Zug (4 Waggons a 20x10). Backstein Hi 0xc65040 Mid 0x8c4428 Sh 0x6a2018 AO 0x3a0e08 Var 0x7a382a; Kupfer-Dachkante+Schriftzug cuHi 0x7eb49a cuMid 0x5e9478 cuSh 0x244c38 Gold 0xd8a830; Sandstein-Keilsteine stoneHi 0xe8d0a0 stoneMid 0xc0a070 stoneSh 0x806040; Regio-Zug rot 0xc01020/0xe02838/0x801018 + Fensterband 0xf0ede8.
- [ ] **Bahnhof Rendsburg** (54.2988/9.6652): kleineres 60x40-Gebaeude in Rendsburg-Backstein-Ocker, Bahnsteig mit einem Gleis, Schwebefaehren-Symbol auf dem Giebel.
- [ ] **Pennergame-Palette-Vergleich** alle Fassaden-Grundtoene: Flensburg-Rot gedeckter (0x8c4428 statt 0x9c4428), Ocker gedeckter, Dreckgrau tiefer. Direkt gegen das Pennergame-Referenzbild gelegt und verschoben wo zu bunt.
- [ ] **Bordsteinkante schwarz unten** (2 Pixel) zwischen Buergersteig und Asphalt, damit der Hoehensprung klar ist (aktuell fehlt der Schwarzton am Fuss).
- [ ] **Kanaldeckel-Platzierung sichtbarer**: aktuell 90-135 px Abstand - auf 60 px verdichten und zufaelliger seitwaerts versetzen damit sie im Bild oefter auftauchen.
- [ ] **Drahtmaschengitter-Zaun** vor Baustellen zusaetzlich zum Bauzaun (dunne 1 px vertikale Striche alle 2 px), als `makeMaschendrahtSprite()` 24x16.
- [ ] **Schraeg-Spundwand am Hafen** (Wellblech-Streifen) ersetzt die aktuelle Pauschal-Kaikante, als eigenes Sprite 32x12 mit Rost-Variation.
- [ ] **Pennergame-Buergersteig-Werbung** am Boden: 4x4-Pixel-Werbe-Kreide-Pfeile Richtung Clubs ("DOCK 50 ->"), verblasst mit alpha 0.55.
- [ ] **Loecher und Risse im Asphalt** stochastisch alle ca. 80 px, 3-6 Pixel grosse dunkle Blobs mit heller Umrandung.
- [ ] **Zigarettenstummel/Kippen** auf Buergersteig 5 % Dichte (1-2 px braun-orange Pixel).
- [ ] **Hundehaufen** als braune 3x3-Pixel-Blobs auf Gehwegen (seltene Variation, Pennergame-Humor).
- [ ] **Scherben-Sprites** (2 Pixel Glass, blaugruen+weiss Hi) vor Clubs auf dem Buergersteig (3 Pfadlaengen).

### Hafen, Clubs, Franchise, Bahnhof (bleibt hohe PrioritÃ¤t)

Spawn liegt am Hafen Schiffbruecke (startPos 54.7896/9.4335). POI-System in
index.html rendert city.pois als Fassaden + feiernde NPCs; Baustelle
Schiffbruecke-Ost mit Bauzaun/Schutt/Baken + Schild "Sperrung bis 26.03.2027".
Recherche steht in research/hafen_clubs_bahnhof_recherche_2026-12-30.md.
Die naechsten Punkte sollen aus den Platzhalter-Fassaden erkennbare,
kuenstlerisch unterschiedliche Orte machen.

- [x] **Spawn an den Hafen** (Schiffbruecke-Promenade statt Innenstadt), Teleporter zur Hafenspitze verschoben
- [x] **Abgebrochene Promenade Schiffbruecke-Ost** mit Bauzaun, Schutt, Baken und Schild (echte Baustelle Block I-IV, Sturmflut 2023)
- [x] **POI-System mit 15 Clubs/Bars/Pubs in Flensburg** (DOCK 50, Study Lounge, Volksbad, Klaehblatt, Hafen Pub, Hafenkueche, Tanzlokal Sasa, McMelson, Gosch, Papas Imbiss, Rock Cafe, Tipico, 2x McDonald's, Bahnhof) plus 11 in Rendsburg (Bar NOK, Brueckenterrassen, Gundlach's Strandbar als 'geschlossen', Datscha, Charleston, FEEZ, Black Lounge, Cheyenne, T-Stube, McDonald's, Bahnhof)
- [x] **Feiernde NPCs vor Clubs** mit Tanz-Animation (3 Chibi-Varianten, 2 Frames, Flasche in Hand)
- [ ] **DOCK 50 Schiffbruecke 50**: Fassade individualisieren - 3 Stockwerke statt 2, grosses "DOCK 50"-Neonschild mit Zahlen als Pixel-Letter, 2 Bouncer-NPCs in schwarzer Jacke vor der Tuer, Schlange von 4-6 wartenden Gaesten links der Tuer. Pink Pulse auf Neon jede 1.8 s.
- [ ] **Volksbad Schiffbruecke 67**: Soziokulturelles Zentrum mit Backstein-Fassade, grossem Flag-Poster seitlich (Antifa-Bunt), Lastenrad davor, Veranstaltungsplakat als Kreidetafel am Eingang.
- [ ] **Study Lounge Schiffbruecke 8-9**: Lounge-Charakter - violettes Ambientlicht durch grosse Panoramascheibe, Studierende mit Kapuzenpulli stehen rauchend davor (2 NPCs).
- [ ] **Tanzlokal Sasa Norderhofenden 2**: Nostalgie-Disco der aelteren Semester - Bogen-Eingang, gold-rotes Schild, 2-3 NPCs im Mantel 60+, Walzer-Schritt (Tanz-Tween horizontal statt vertikal).
- [ ] **Klaehblatt Irish Pub Schiffbruecke 11**: dunkelgruener Anstrich, "Floor One"-Nebeneingang, Gitarrist-NPC mit Akustikgitarre vor der Tuer (statt tanzen), rauchige Lichter orange.
- [ ] **McMelson Old English Pub Norderhofenden 10**: Fachwerk-ocker, dunkle Holzbalken, zwei Pint-Glaeser als Schild-Icon, 3 Rauchende NPCs.
- [ ] **Gosch Hafenspitze**: weisse Reet-Dach-Bude mit Terrasse Richtung Foerde, 4-5 NPCs mit Fischbroetchen in der Hand (eigenes 'fischbroetchen_npc'-Frame).
- [ ] **Papas Imbiss**: 3 NPCs in der Schlange + 1 am Fenster, Pommesgabel-Icon im Schaufenster, Dampf-Partikel aus dem Dach steigt auf.
- [ ] **Rock Cafe Grosse Str. 36 (korrigierte Adresse, war 54.7846)**: Bruecke-Element zur Fussgaengerzone, Gitarren-Signatur an der Fassade gross, 2 Rocker-NPCs (Lederjacke, lange Haare) mit Flasche in der Hand.
- [ ] **Tipico-Fassade mit laufenden Quoten**: 4 Fernseher mit per Tween wechselnden Quotenfarben (gelb/rot/gruen), Kettenraucher-NPC davor mit Kapuze.
- [ ] **McDonald's Grosse Str. 69 Flensburg**: zweistoeckig mit McCafe-Giebel, Drive-In-Pfeil, 2 Teenager-NPCs auf der Bank vorm Eingang, Pappbecher-Prop auf dem Boden.
- [ ] **McDonald's Flensburg-Nord (Schleswiger Str., Flensburg-Galerie)**: Drive-In-Variante mit Bestellterminal-Sprite, Parkplatz mit 3 parkenden Autos.
- [ ] **Bahnhof Flensburg** (54.7812/9.4361): Platzhalter-Fassade durch detailliertes Sprite ersetzen - 3 echte Rundbogen-Portale, Giebeluhr groesser, "FLENSBURG"-Schriftzug in Kupferbuchstaben, 2 Bahnsteige mit je 2 Gleisen (je 4 Gleis-Tiles), ein stehender Zug (Regio-Rot, 4 Waggons).
- [ ] **Bahnhof Rendsburg** (54.2988/9.6652): kleineres aber charakteristisches Gebaeude mit Schwebefaehren-Anschluss, 1 Bahnsteig, Schild "Rendsburg", roter Backstein wie das Original.
- [ ] **Cheyenne-Club Buesumer Str. 64**: einzige klassische Diskothek in Rendsburg - Pink-Tuerkis-Doppelneon, Vorplatz mit 6 feiernden NPCs, Blitzlicht (1 Pixel weiss, 80 ms, alle 2-3 s).
- [ ] **T-Stube Am Stadtsee 2**: Punk/Metal-Kultur - lila-schwarze Fassade, Punks als NPCs (Iro-Frisur, Nietengurt), Lagerfeuer-Fass vor der Tuer mit Flammen-Partikel.
- [ ] **Datscha Koenigstr. 1 Rendsburg**: Russische Bar - kyrillisches Schild, rot-gold Akzent, Matroschka-Prop im Fenster.
- [ ] **Charleston Bierkeller An der Marienkirche 5**: Kellertreppe runter als 3D-Effekt (schwarzer Trapez), Bierkrug-Schild mit Schaumkrone.
- [ ] **FEEZ Darts Muehlenstr. 23**: Dartscheibe gross an der Fassade (rot/gruen Segmente), Karaoke-Mikrofon-Icon.
- [ ] **Black Lounge Pannkokenstraat 2**: schwarz-matte Fassade mit goldenen Akzenten, Tuersteher in Anzug.
- [ ] **Bar NOK Hotel ConventGarten**: elegante Hotelbar - weisse Markise, Blumenkuebel, gepolsterte Bank vor der Tuer.
- [ ] **Brueckenterrassen Am Kreishafen 36**: maritimes Restaurant mit Terrasse Richtung Kanal, Schiffsbegruessungs-Fahne, 3 NPCs am Tisch mit Bierglas.
- [ ] **Gundlach's Strandbar als "GESCHLOSSEN"**: verrammelter Eingang mit Brettern, Schild "Betrieb eingestellt 31.12.2026", Sand-Rest auf dem Boden (Papier-Ascher).
- [ ] **Spundwand-Sprite fuer die Baustelle**: statt generischem Bauzaun 2-Pixel-Stahlplatten (Wellblech) vor der Kaikante, Rost-Variation, hoeher als Bauzaun.
- [ ] **Betonmischer und Bagger** als statische Fahrzeuge auf dem Baustellengelaende Schiffbruecke-Ost (2 Sprites, gelb-schwarz, Hi/Mid/Sh/AO/Var).
- [ ] **Stapel Stahltraeger** als Pixel-Prop (I-Profil, 10 pro Stapel, rost-silber).
- [ ] **Container-Buero** der Baustelle (Portakabin, hellgrau, "TBZ"-Schild).
- [ ] **Fussgaenger-Umleitung** als gelbe Pfeile auf dem Asphalt (jeder 2. Pfeil blinkt per Tween-Alpha).
- [ ] **Kran mit Lasthaken ueber der Baustelle** (anstelle des Standard-Hafenkrans), baumelnder Haken mit Last (Beton-Element).
- [ ] **Schifffahrtsmuseum** als eigenes Landmark-Sprite am Suedende der Baustelle (klassizistisches Gebaeude, weisses Portal, 3 Saeulen).
- [ ] **Kleine Jacht-Marina** zwischen Hafenkueche und Papas Imbiss: 4 Segelboote am Steg, 2 Motorboote, Steg-Planken als Pixel-Reihe.
- [ ] **Fischerei-Cutter** am Hafen (bauen mit braunem Rumpf + weisser Kabine + Netz als dunkles Pixel-Dreieck ueber dem Deck).
- [ ] **Hafen-Flair-Props**: Netzstapel (3 Nuancen braun), Fischkisten (holz mit Fisch-Konturen), Taurolle, Rettungsweste-Haufen.

### Pennergame-Umbau (oberste PrioritÃ¤t â€“ muss morgen frÃ¼h sichtbar sein)
- [x] **Palette-Umbau**: Flensburg-/Rendsburg-GrundtÃ¶ne auf Pennergame-Warmbraun, Ocker, Dreckgrau, Senfgelb umstellen. Keine knalligen Farben als Grundton mehr â€“ nur Akzente (Weinrot fÃ¼r Kneipen, Senfgelb fÃ¼r Markisen, TÃ¼rkis-Kalt nur fÃ¼r Kanal und Nacht) (2026-12-30, GrundtÃ¶ne bereits in ef02b57; jetzt Pennergame-Akzente kneipe/markise/graffiti/pilsener je 5 Nuancen Hi/Mid/Sh/AO/Var: kneipe 0xe25028/0xc03018/0x8a2010/0x4a0e08/0xa82418, markise 0xd09c40/0x9c7020/0x6a4810/0x382408/0xb07820, graffiti 0x90e078/0x58c050/0x3a8028/0x184a20/0xc06040, pilsener 0x4a3024/0x2a1814/0x180c08/0x080402/0xe8b840)
- [x] **Isometrische VerstÃ¤rkung**: Side-Walls der GebÃ¤ude 1,4Ã— hÃ¶her, Dach-Offset nach oben-links verstÃ¤rken (dramatischerer 2.5D-Look) (2026-12-30, vh von min(16, levels*2.5) auf min(22, levels*3.5) = 1,4Ã— â€” SUN_OFFSET_X von -0.35 auf -0.5 und SUN_OFFSET_Y von -1.0 auf -1.3 fÃ¼r dramatischere Nord-West-Verschiebung des Dachs)
- [x] **Flensburger-Pilsener-BÃ¼gelverschluss-Flaschen** als Boden-Props an MÃ¼lltonnen, BÃ¤nken, HauseingÃ¤ngen (Pfandflaschen-Stapel, ca. 10 pro Standort) (2026-12-30, Glas Hi 0x4a3024 / Mid 0x2a1814 / Sh 0x180c08 / AO 0x080402 / Var 0xe8b840 Etikett + Cap 0xc8c8d0 Chrom + Wire 0x707078 Draht + Logo 0xc02030 Rot; Kasten Hi 0x8a6440 / Mid 0x6a4830 / Sh 0x3a2810 / AO 0x180c04 / Var 0x9c4020 Kiosk-Rot; pfand_bottle 4x9 mit Hals/Schulter/Etikett/Buegelverschluss, pfand_crate_brown und pfand_crate_red 20x14 mit 8 Flaschenkoepfen im 2x4-Raster und 2 Trennrillen; Kasten+2 Einzelflaschen=10 Flaschen neben jeder 5. Muelltonne sowie an jedem 8. Hauseingang Sued-Fassade)
- [x] **MÃ¼lltonnen** grau/grÃ¼n mit Deckel (12Ã—14 Pixel, 5 Grauton-Nuancen, dreckige Stellen, Rost), an jeder dritten Hausecke (2026-12-30, grau Hi 0x4c5250/Mid 0x343a38/Sh 0x24282a/AO 0x12161a/Rost 0x6a2a18, gruen Hi 0x56783a/Mid 0x3a5230/Sh 0x253418/AO 0x101a08; 3822 Tonnen, jede 21. gruen, Pfandstapel alle 15)
- [x] **Schmiedeeiserne Berlin-Laternen** statt der aktuellen Lampen (hoher Pfosten, bogenfÃ¶rmig, Globe-Schirm) â€“ bestehendes `makeLampSprite` upgraden (2026-12-30, 18x32 Textur, Mast 2px x 22px Schmiedeeisen 0x0a0a10 mit 3 Zier-Ringen 4x2px bei y=15/20/25, kurzer 3-Pixel-Bogen nach links von Mast-Kopf zum Globus, Globus r=3.4 bei (5, 9) mit 5 Nuancen 0x3a2810->0xd08020->0xe8a040->0xffd060->0xfff8c8 Hotspot oben-rechts, 1-Pixel-Aufhaengung, Sockel 8x4px mit 3 Rippen-Highlights, AO-Ellipse 14x3 am Boden, Lichtkegel-Spawn auf (lx-4, ly-7) relativ zum Globus verschoben)
- [x] **Kneipen-EingÃ¤nge**: dunkle TÃ¼r mit **Neon-Schild** (Flensburger-Pilsener-Logo, "Dittmer's Eck", "Zur roten Laterne") an 8 Orten in Flensburg Rote StraÃŸe, 4 in Rendsburg AltstÃ¤dter Markt
- [x] **DÃ¶nerbuden und Kioske** mit beleuchtetem Schaufenster (gelb-warm), Werbe-Aufsteller davor
- [ ] **Spielhallen-Neon** in Pink/Orange (seltene Spots, 2 in jeder Stadt)
- [ ] **Graffiti-Tags** auf 20 % der GebÃ¤udewÃ¤nde (Spray-Buchstaben, 3 Farbvarianten pro Tag, 8Ã—6 bis 16Ã—10 Pixel)
- [ ] **Vernagelte Fenster** an 10 % der Erdgeschoss-Fenster (3 waagerechte Holz-Bretter, NÃ¤gel als 1-Pixel-Highlights)
- [ ] **WÃ¤scheleinen** zwischen MehrfamilienhÃ¤usern Ã¼ber schmalen InnenhÃ¶fen (T-Shirts, Hosen, Laken als Pixel-Patches)
- [ ] **SatellitenschÃ¼sseln** auf 30 % der DÃ¤cher (12Ã—12 Pixel grauer Teller mit schwarzem Arm)
- [ ] **Zigarettenkippen und Kaugummi-Flecken** auf BÃ¼rgersteigen (1â€“2 Pixel groÃŸe braune/schwarze Punkte, prozedural verteilt, 5 % Dichte)
- [ ] **PfÃ¼tzen** auf StraÃŸen, die nach Regen Himmel spiegeln (dunkelgraue Blobs mit 1-Pixel-Highlight-Linie)
- [ ] **Autowracks** als seltene StraÃŸenprops (2 pro Stadt, grau-verrostet mit kaputter Scheibe)
- [ ] **Schmiedeeiserne BÃ¤nke** an MarktplÃ¤tzen und Promenaden (Holzlatten + schwarzer Gusseisen-Rahmen)
- [ ] **Zeitungsautomaten und BriefkÃ¤sten** gelbe/rote 1-Pixel-Akzente an Hausecken
- [ ] **Pennergame-Spieler-Sprite**: Chibi-Figur mit grossem Kopf, Mantel, MÃ¼tze, Flaschenhand (18Ã—20 Pixel, 4 Frames pro Richtung, warme Erd-Palette)
- [ ] **Penner-NPCs**: Mantel + MÃ¼tze, Flasche in Hand, teils mit Einkaufswagen, teils auf BÃ¤nken sitzend (5 Charakter-Varianten: Rentner, Rocker, alte Dame, Jugendlicher, Veteran)
- [ ] **Einkaufswagen voller Pfandflaschen**: Pixel-Prop (14Ã—12), RÃ¤der mit Schatten, Flaschen-Stapel oben
- [ ] **Flensburger-Pilsener-Fass** irgendwo als Easter Egg (12Ã—14 Pixel, Holzmaserung, MetallbÃ¤nder)
- [ ] **Kanalpromenade Rendsburg** mit GelÃ¤nder, BÃ¤nken, Pollern (echte Prom entlang Nord-Ostsee-Kanal)
- [ ] **HUD im Pennergame-Stil**: dunkelbraun-ocker Rahmen statt schwarzer Boxen, Pixelfont, Ikonen-Bar (Pfand-MÃ¼nze, Flasche, Herz) am unteren Bildrand
- [ ] **Anklickbare Pfandflaschen** auf Boden (Spieler lÃ¤uft drauf â†’ Flasche verschwindet, Pfand-Counter +0,25 â‚¬)

### Wahrzeichen als echte Pixel-Sprites (Pennergame-Stil, kein generischer GebÃ¤ude-Blob)
- [x] **Nordertor Flensburg** (2026-12-30, makeNordertorSprite 48x56 Pixel in BootScene, Backstein-5-Nuancen aus FLENSBURG.palette.building* (Hi 0xc65040 / Mid 0x8c4428 / Sh 0x6a2018 / AO 0x3a0e08 / Var 0x7a382a) + buildingMort 0x2a140a als Lagerfugen alle 3 Pixel, zwei Treppengiebel links/rechts je 3 Stufen a 4 Pixel, mittiger Spitzbogen-Durchgang 8x16 dunkel 0x1a0a04, Wappen 6x8 Gold 0xd8a830 mit Hi 0xf0c860 / Sh 0xa07820 und rotem Pixel 0xc02030, gruene Kupfer-Zier 0x3a7050 auf jeder Giebel-Stufe mit copperHi 0x5e9478 + Patina 0x244c38; drawNordertor platziert das Sprite depth 90 origin 0.5/1 am Landmark lat 54.7918/lon 9.4318 plus zwei 20x14 Pfeiler-Kollider): historisches Stadttor aus rotem Backstein mit zwei runden Treppengiebeln und mittigem Spitzbogen-Durchgang.
- [x] **Exerzierplatz (Exe) / Friesischer Berg** (2026-12-30, Dreckgruen-Rasen 200x140 aus grasSh/grasMid, Trampelpfad-Kreuz 0x6a5540, 12 Kastanien ringsum als chestnut-Sprite 22x26 mit 5 Gruennuancen 0x0a1a08/0x1a3a14/0x2e5a22/0x4a7a3a/0x6ea054 und rotbraunen Kastanien-Pixeln 0x6a2e10, 6 schmiedeeiserne Baenke bench 16x8 mit 3 Holztoenen 0x4a2810/0x6a4020/0x8a5428 auf Guss-Rahmen 0x0c0c0c/0x1a1a1a, 2 Flaschensammler-Spots mit pfand_crate_brown + 8 pfand_bottle als Flaschenhaufen rund um den Kasten + einkaufswagen 14x12 mit 4 Raedern/Gittergrau/Flaschenkoepfen 0x1e4a20/Pfand-Highlight 0xe8b840; Jahrmarktbuden bleiben als Wochenend-Variante obendrauf): groÃŸe FreiflÃ¤che mit DreckgrÃ¼n-Rasen, ringsum alte Kastanien-BÃ¤ume (dickerer Stamm, breite Krone), 4â€“6 schmiedeeiserne BÃ¤nke verteilt, 2 Flaschensammler-Spots (Haufen von Pilsener-Flaschen + Einkaufswagen). Markt-Zelte am SÃ¼drand bei Volksfest-Variante.
- [x] **Hafen-Casino beim ZOB** (2026-12-30, makeHafenCasinoSprite 72x52 Pixel in BootScene: Fassade 3 Grau-Beige-Nuancen 0x7a7868/0x5a5848/0x3a3828 + AO 0x1a1810, 6 verspiegelte Scheiben 0x0a1218 mit tuerkiser Highlight-Kante 0x40c0d0, goldene Eingangstuer 8x12 0xd8a830 mit Hi 0xf0c860/Sh 0xa07820, rot-weisser Teppich 16x4 0xc03018 + 0xf0e8d8 mit Fransen, Neon-Schriftzug "CASINO" 48x10 Pink 0xff40a0 + Tuerkis-Aberration 0x40c0d0 + Pink-Shadow 0x600830 ueber Helper `_drawCasinoLetters`; makePalmSprite 10x18 Pixel brauner Stamm 3 Nuancen + 5 Blatt-Dreiecke in 3 Gruen-Nuancen; separate Textur `casinoNeon` 48x10 fuer ADD-Blend Nacht-Glow; drawHafenCasino setzt Gebaeude depth 85, 2 Palmen depth 86 je 14 Pixel neben Tuer, Neon-Glow depth 86 mit `ADD`-Blend; updateDayNight pulst Glow mit nightFactor*1.1*0.35 + 3 % Flacker bei 0.3 Hz; Platzierung 20 Pixel suedlich vom ZOB-Spot lat 54.7818/lon 9.4395 plus 60x30 Gebaeude-Kollider): breites flaches GebÃ¤ude mit groÃŸem Neon-Schriftzug "CASINO" in Pink/TÃ¼rkis auf dem Dach, verspiegelte dunkle Scheiben, Palmen-Deko links und rechts der EingangstÃ¼r, rot-weiÃŸer Teppich davor.
- [x] **ZOB Flensburg mit fahrenden Bussen** (2026-12-30, makeZobPlatzSprite 80x60 Pflaster-Textur 0x5a5848 mit 6 nummerierten Haltebuchten (gelbe 20x2-Streifen 0xd8c030 oben+unten in 3er-Reihen, 3x3-Minimal-Ziffern 1..6 in Weiss 0xf0e8d8) + 4x4-Pflasterfugen + Streu-Variations-Pixel + 1px Platz-Umrandung; makeBusStopSprite 16x14 Glas-Haeuschen 0x3a4a5a mit 4 Scheiben + schwarzem 1px-Rahmen 0x0a0a10 + Dach-Streifen 0x2a2a30/0x4a4a52 + Fahrplan-Aushang 6x4 Papier-Weiss 0xd0c898 mit 3 Tinten-Zeilen 0x1a1a10; makeBusSprite erzeugt 2 Varianten je 28x12: autobus_autokraft (Karosserie Rot-Weiss 0xc03018+0xd8d0c8 Fensterband) und autobus_nahsh (Gelb-Blau 0xd8c030+0x204868 Fensterband), je 5 Fenster-Highlights, Design-Streifen, 4 Raeder je 2x2 Pixel 0x0a0a0a mit 1-px-Highlight 0x5a5a5a, Scheinwerfer-Punkt vorn 0xffe488 + Rueckleuchte 0xc02018; drawZOBPlatz platziert Platz depth 3 bei (cx, cy-65), 3 Haeuschen depth 70 ueber den Top-Haltebuchten, 2 Busse depth 70 auf gegenueberliegenden Start-Haltebuchten (0 und 3); updateZOBBuses laeuft aus update(time, delta) mit State-Machine halting->accelerating->moving, 3 s Standzeit pro Halt, Beschleunigungsrampe 0->80 px/s ueber 0.8 s, 240-px-Rundkurs 4*30 + 2*60; ping-pong-Blinker 1x1 Gelb 0xd8c030 links beim Anhalten / rechts beim Losfahren bei 1 Hz, seitlich 7 px + vorne 10 px vom Bus-Zentrum berechnet): gepflasterter Platz mit 6 nummerierten Haltebuchten (gelbe Linien), 3 Bushaltestellen-HÃ¤uschen aus Glas mit Fahrplan-Aushang, **2 fahrende Autobus-Sprites** (28Ã—12 Pixel, Autokraft-Rot-WeiÃŸ oder NAH.SH-Gelb-Blau), die am ZOB entlangfahren und an den Haltebuchten kurz stehen bleiben.

### Palette-Vertiefung
- [x] Palette Flensburg: Highlight-Rot-Dach + Shadow-Rot-Dach + AO-Rot-Dach als eigene Hex-Konstanten (nicht on-the-fly berechnet) (2026-12-30 12:08, foerde-krieg-stdl-1200, 39f4ca7)
- [ ] Palette Rendsburg: Fachwerkbalken-Braun vs. Putz-Ocker als Paar-Hex ausarbeiten (Giebel-Lesbarkeit)
- [x] Rasen-GrÃ¼n in **5 Nuancen** auslagern (nicht nur `ground` und `park`), fÃ¼r zufÃ¤llige Grastuffs (2026-12-30, Flensburg grasHi 0x6d8a38/grasMid 0x4a5a24/grasSh 0x30401a/grasAO 0x1c260f/grasVar 0x766228; Rendsburg grasHi 0x6a8838/grasMid 0x485a20/grasSh 0x2e3e18/grasAO 0x1a240d/grasVar 0x746028; stadtspezifische 64x64-Gras-Noise-Kachel inkl. 8x8-Variationsraster, weltweiter groundTile depth -1 ersetzt den platten Camera-BG-Fill; Park-Overlay bekommt dieselbe Stadtkachel, alpha von 0.55 auf 0.65 erhoeht)
- [x] Wasser-Blau in **5 Nuancen** inkl. SchaumweiÃŸ und Ufer-AO (2026-12-30, Flensburg FÃ¶rde waterHi 0x3a7098 / Mid 0x204868 / Sh 0x12304a / AO 0x061828 / Foam 0xa8c8d8; Rendsburg Kanal waterHi 0x2a68a4 / Mid 0x14407a / Sh 0x0a2a56 / AO 0x04142c / Foam 0xa0bcd4; 4 px breiter AO-Rand, Sh-GrundflÃ¤che, 1 px Foam-Schaumlinie an jeder Uferkante, Hi als dÃ¼nner Glanzstreifen auf groÃŸen FlÃ¤chen; waterway mit AO-Spur + Sh-Mitte + Hi-Glanz + Foam-Rand)
- [ ] Asphalt-Schwarzton + 3 Grau-Flecken fÃ¼r Perlin-Noise-Unterlage
- [ ] Nachtpalette als eigene Objekte: Fensterlicht warmweiÃŸ 0xffd080, Laterne kalt 0x8ac0ff, Neon-Akzente Magenta/TÃ¼rkis

### GebÃ¤ude-Volumen und Fassade
- [x] Mauerwerk-Fugen prozedural: 2-Pixel-dunkle Linien in Backstein-Raster auf allen Wohnhaus-WÃ¤nden (2026-12-30 12:08, foerde-krieg-stdl-1200, 39f4ca7; 2026-12-30 23:41, heute-2330, a22577f, drawWallFiveTones zieht jetzt auf JEDER Wand 3 Backstein-Baender + Glanzkante + AO-Sockel, Fugen-Gate von 10x6 auf 6x4 gesenkt, mindestens 5 Nuancen pro Wand)
- [x] Dachziegel als horizontale Schindel-Reihen (statt flacher Farbe) mit 4 RottÃ¶nen (2026-12-30 12:08, foerde-krieg-stdl-1200, 39f4ca7; 2026-12-30 23:41, heute-2330, a22577f, drawShingleOverlay rotiert 4 Rottoene plus AO alle 6 und varCol alle 11 Reihen, applyRoofDetailPass fuegt Glanzlinie/AO-Traufen/Moos auf jedem Dachtyp, mindestens 5 Nuancen pro Dach)
- [x] Moos-Pixel auf Nordseiten-DÃ¤chern (seltene grÃ¼ne Punkte) (2026-12-30 12:08, foerde-krieg-stdl-1200, 39f4ca7; 2026-12-30 23:41, heute-2330, a22577f, applyRoofDetailPass streut Grundmoos auf JEDES Dach, nicht nur Nord-Slopes)
- [ ] Fensterrahmen mit Sprossen-Kreuz (dunkler Rahmen + hellem Innenlicht)
- [ ] FensterlÃ¤den geschlossen/offen prozedural (3 HolztÃ¶ne, Scharnier-AO)
- [x] Verwitterte Flecken auf Hafen-IndustriegebÃ¤uden (Rost-Streifen, abgeplatzter Putz) (2026-12-30 23:41, heute-2330, a22577f, drawWallFiveTones kind=concrete: Beton-Baender + 2 waagrechte Rost-Streifen + Tropfer, Trigger ueber industrialTag industrial/warehouse/factory/hangar/garage/shed/storage_tank)
- [ ] LadeneingÃ¤nge mit farbigen Streifen-Markisen (Ocker, Rot, GrÃ¼n, Blau)
- [ ] BlumenkÃ¤sten vor Innenstadt-Fenstern (bunte Pixel-Patches)
- [ ] Regenrinnen mit Silber-Highlight und Rost-Punkten
- [ ] Hausnummern-Schilder (klassisch WeiÃŸ, modern Schwarz)
- [ ] Werbeschilder an Hausecken (abstrahierte Marken-BlÃ¶cke, Neon-Varianten)

### Landmarks mit erkennbarer Silhouette
- [ ] SchwebefÃ¤hre Rendsburg (animiert hin und her Ã¼ber den Kanal)
- [x] Hafenspitze Flensburg mit rot-weiÃŸem Leuchtfeuer und Lichtstrahl nachts (2026-12-30 14:00, foerde-krieg-stdl-1400, a6c7fd6)
- [ ] Westindienspeicher am Hafen (4 Backstein-RottÃ¶ne, rostiges Stahldach)
- [ ] Museumsberg mit Treppenstufen und GelÃ¤nder
- [x] Deutsches Haus mit SÃ¤ulenfront (2026-12-30 14:00, foerde-krieg-stdl-1400, a6c7fd6)
- [ ] ZOB mit Bussteigen und transluzentem Glasdach
- [ ] Bahnhof Flensburg mit Gleis-Schotter und Schwellen
- [ ] Bahnhof Rendsburg mit SchwebefÃ¤hren-Abfahrt
- [ ] Marienkirche Flensburg (Innenstadt) mit Spitzdach
- [ ] Alter Friedhof mit Backstein-UmzÃ¤unung
- [ ] Marktplatz Rendsburg mit Brunnen (Wasser-Partikel)
- [ ] Spielplatz Volkspark Flensburg mit bunten Pixel-GerÃ¤ten

### StraÃŸen, Bordsteine, Belag
- [ ] Verkehrszeichen (Stoppschild, Vorfahrt-gewÃ¤hren) mit RÃ¼ckseite
- [x] Ampeln an groÃŸen Kreuzungen, Rot-Gelb-GrÃ¼n-Zyklus mit Glow nachts (2026-12-30 15:00, foerde-krieg-stdl-1500, 5f617ec, 109 Ampeln an rwidth>=10-Kreuzungen, 12x28 Pixel-Sprite mit 3 Lampen, ampelRed 0xd42828 + ampelYellow 0xe8b028 + ampelGreen 0x30c050 + ampelHousing 0x2a2a2d je 5 Nuancen, 9.5-s-Phasenzyklus, additive 10x10 Glow-Texturen am Tag 0.15 Alpha, nachts 0.28 Alpha)
- [ ] Parkende Autos entlang StraÃŸenrand (10 % Anteil, 5 Lackfarben)
- [ ] Autos biegen an Kreuzungen (statt U-Turn)
- [ ] Bushaltestellen mit Glasdach-Sprite
- [ ] Spieler kann in Bus einsteigen (NÃ¤he + F, fÃ¤hrt mit)
- [x] Fahrradwege rot in Kreuzungen (2026-12-30 15:00, foerde-krieg-stdl-1500, 5f617ec, drawBikeLaneAtIntersection zeichnet 2-px ocker-roten Teppich an jede rwidth>=10-Zufahrt mit bikelaneRed 5 Nuancen: hi 0xc4612e / mid 0x9a4820 / sh 0x5e2a10 / ao 0x2c1206 / var 0xa84828, Hi-Oberkante + Sh-Innenkante + AO-Umrandung + Var-Abrieb-Pixel)
- [ ] Radfahrer-NPCs (schneller als FuÃŸgÃ¤nger)
- [ ] StraÃŸennamen-Beschriftung an lÃ¤ngeren StraÃŸen
- [x] Gullys und Kanaldeckel (3 Grauton-Varianten, Rost-Flecken) (2026-12-30 15:00, foerde-krieg-stdl-1500, 5f617ec, makeGullySprite 10x10 Gusseisen-Deckel mit 5 Nuancen gullyIron: hi 0x5c5848 / mid 0x3e3a30 / sh 0x28251e / ao 0x14120c / var 0x7a3a18 Rost, 4 Schlitze als AO-Linien und 2 Rost-Pixel, 752 Deckel zufaellig alle 90-135 px auf drivable roads seitlich versetzt)
- [ ] Mittelstreifen durchbrochen auf HauptstraÃŸen, durchgezogen im Kreisverkehr
- [ ] Pflasterstein-Textur fÃ¼r FuÃŸgÃ¤ngerzonen (Noise-generiert, 5 Grau-/BeigetÃ¶ne)
- [ ] Kreisverkehr mit begrÃ¼nter Mittelinsel
- [ ] Tankstellen (Shell-Gelb, Aral-Blau) an AusfallstraÃŸen
- [ ] ParkplÃ¤tze (OSM amenity=parking) mit Markierungslinien
- [ ] Baustellen-Absperrungen (orange-rot gestreift) auf 2 StraÃŸen
- [ ] Taxis (gelb, Dachschild) und Polizeiautos (grÃ¼n-silber)
- [ ] Auto-Formen variieren (Hatchback, Kombi, Transporter, Cabrio)
- [ ] Transporter mit Firmen-Logo (DHL-Rot, UPS-Braun abstrahiert)
- [ ] Zaun-Varianten (JÃ¤gerzaun, Maschendraht, Gussgitter)
- [ ] PapierkÃ¶rbe und MÃ¼lltonnen am StraÃŸenrand

### Vegetation, Wasser, Hafen
- [ ] Baumschatten dynamisch mit Sonnenstand
- [ ] Hecken an GÃ¤rten (OSM barrier=hedge, 3 GrÃ¼ntÃ¶ne)
- [ ] Blumenbeete in Parks (6 BlÃ¼tenfarben, zufÃ¤llig)
- [x] Wasserwellen-Animation (animierter Shader, 5 BlautÃ¶ne) (2026-12-30 17:00, foerde-krieg-stdl-1700, waterGlintLayer mit 3 Sinus-Glanzlinien + Foam pro Bounds, siehe index.html update())
- [ ] Spiegelung von GebÃ¤uden auf Wasser (Reflexion)
- [ ] MÃ¶wen Ã¼ber dem Hafen (fliegende Partikel-Sprites)
- [ ] Fische springen aus dem Wasser (seltene Animation)
- [x] KrÃ¤ne am Flensburger Hafen (StahlgerÃ¼st, Gegengewicht, Haken) (2026-12-30 17:00, foerde-krieg-stdl-1700, hafenkran 24x44 Fachwerkmast mit X-Verstrebungen, gelber Kabine, Ausleger, Gegengewicht und rost-orangem Lasthaken; 2 pro Haupthafen)
- [x] Container-Terminals mit stapelbaren Containern (5 Grundfarben) (2026-12-30 17:00, foerde-krieg-stdl-1700, container_rot/blau/gruen/gelb/grau 24x12 mit Riffel-Rippen + Tuerpanel + Rost, 2-3 Stapel 2-4 hoch pro Hafen)
- [ ] FÃ¤hre Flensburg-DÃ¤nemark (mit Autodeck)
- [ ] Alkoholbuden am Hafen, FischbrÃ¶tchen-Stand
- [x] Gras-Textur mit 5 GrÃ¼ntÃ¶nen plus LÃ¶wenzahn-Pixel (2026-12-30 17:00, foerde-krieg-stdl-1700, VEGETATION_PALETTES loewenzahn/kleeblatt + loewenzahn/pusteblume/kleeblatt 3x3-Sprites, scatterHarborProps streut ~1 pro 400 px^2 in Parks)
- [ ] WasseroberflÃ¤che mit Schaumlinie am Ufer
- [ ] Felsen und Steine am Hafen (dunkle Pixel-Cluster, 4 GrautÃ¶ne)
- [ ] Segelboote (beige Rumpf + weiÃŸes Segel), Motorboote im Kanal
- [x] Hafenpoller, Rettungsringe (rot-weiÃŸ) an Kaikanten (2026-12-30 17:00, foerde-krieg-stdl-1700, poller 8x14 Pilz-Guss + poller_seil mit beige Seil + rettungsring 10x10; 10-18 Poller pro Hafen alle 22 px, jeder 4. mit Ring)
- [ ] Wochenmarkt-StÃ¤nde an MarktplÃ¤tzen (Freitag/Samstag)

### Beleuchtung, Tag/Nacht, Wetter
- [ ] Fenster leuchten nachts zufÃ¤llig ein/aus (2 LichtwÃ¤rme-TÃ¶ne)
- [ ] Laternen-Lichtkegel mit radialem Gradient, AO-Ring am FuÃŸ
- [ ] Autoscheinwerfer-Dreiecke nachts
- [ ] Mondlicht und Sternenhimmel (3 BlautÃ¶ne)
- [ ] Sonnenauf-/untergang (2 Min orange-rot-warm)
- [ ] GebÃ¤ude-Schattenwurf dreht sich mit Sonne
- [ ] Spieler-Schatten hart und richtungsabhÃ¤ngig
- [ ] Neon-Schilder an Bars (Flackern + Chromatic Aberration)
- [ ] PfÃ¼tzen-Reflexionen nach Regen
- [ ] Nebel am frÃ¼hen Morgen und Abend (weiÃŸer Overlay mit Tiefen-Fade)
- [ ] Blitze bei Gewitter (selten, 1 Sekunde Taghimmel-Flash)
- [ ] Schneeflocken-Partikel (Winter)
- [ ] Regen-Partikel mit Aufschlag-Kreisen
- [ ] Rotes Blinklicht an FunktÃ¼rmen nachts
- [ ] Ampel-Reflexionen auf Asphalt nachts
- [ ] RÃ¼cklichter rot bei fahrenden Autos nachts

### WebGL, Shader, Partikel, Post-FX
- [ ] FX-Pipeline aktivieren (Phaser.WEBGL, setPostPipeline)
- [ ] Custom-Pipeline-Shader fÃ¼r GebÃ¤ude (Fake-Normal-Map)
- [ ] Bloom-Post-FX auf Dachkanten, Fenster, Laternen
- [ ] Partikelsystem fÃ¼r Auto-Auspuff
- [ ] Partikelsystem fÃ¼r Wasserspritzer bei Schiffen
- [ ] Wind-Shader fÃ¼r Baumkronen (horizontales Wiggle)
- [ ] Chromatic-Aberration auf Neon
- [ ] Vignette dezent global
- [ ] Camera-Shake bei Attacke / ZerstÃ¶rung
- [ ] Noise-Shader fÃ¼r Asphalt (kÃ¶rnig statt flach)
- [ ] Ambient-Occlusion-Shader an GebÃ¤udekanten
- [ ] Palette-Shader der GrundtÃ¶ne Tag/Nacht live verschiebt (ohne Sprite-Swap)

### Python-Pipeline (`pipeline/`) â€” damit die Grafik offline mehr Detail bekommt
- [ ] HÃ¶hendaten aus SH-Open-Data (DGM1), z-Wert pro GebÃ¤ude
- [x] Spritesheet-Generator Fahrzeuge (10 Varianten, 4 Richtungen, 5 Lackfarben) (2026-12-30 16:00, foerde-krieg-stdl-1600, ac1158f, 5 Lackfarben rot/blau/gelb/weiss/schwarz x 4 Richtungen east/south/west/north + Polizei/Taxi/LKW als Overlay-Varianten = 32 Fahrzeug-Frames, VEHICLE_PALETTES mit 5 Pflicht-Nuancen pro Lack: Hi-Dach/Mid-Karosserie/Sh-Flanke/AO-Unterboden/Reflex-Chrom; pipeline/sprites.py als Pillow-Pendant, data/sprites/vehicles_palette.json als Spiegel, updateCar nutzt setTexture(veh_key_dir) statt setRotation)
- [x] Spritesheet-Generator NPCs (Fussgaenger, Radfahrer, Polizist, Tourist) (2026-12-30 16:00, foerde-krieg-stdl-1600, ac1158f, 6 Jacken flensburg_blau/rendsburg_rot/polizei_gruen/warnweste_gelb/tourist_braun/punker_lila x 4 Richtungen down/right/up/left = 24 NPC-Frames, JACKET_PALETTES mit 5 Nuancen Hi-Schulter/Mid-Koerper/Sh-Flanke/AO-Saum/Reflex-Reissverschluss, Enemy/Peds nutzen neue Keys, Ped-Update wechselt Richtungs-Frame nach vx/vy)
- [x] Noise-Generator Pflasterstein + Asphalt (Perlin + Voronoi) (2026-12-30 13:00, foerde-krieg-stdl-1300, d036260, asphalt Hi 0x3a383f/Mid 0x232128/Sh 0x14121a/AO 0x080810/Var 0x2d2520, pflaster Hi 0x6f6b52/Mid 0x55523e/Sh 0x3a3828/AO 0x1e1d14/Var 0x4a3e2e, pipeline/textures.py mit tilebar Perlin+Voronoi, TileSprite-Overlays mit GeometryMask; verfeinert 2026-12-30 20:30 heute-2030: 3 Asphalt-Varianten main/patched/worn und 3 Pflaster-Varianten altstadt/grau/rot als 256x256-PNGs unter data/textures/ mit HSV-Palette-Shift pro Variante, mehr Risse und Oel, data/textures/manifest.json)
- [x] Noise-Generator Gras + Erdboden (Perlin) (2026-12-30 13:00, foerde-krieg-stdl-1300, d036260, Hi 0x6d8a38/Mid 0x4a5a24/Sh 0x30401a/AO 0x1c260f/Var 0x766228, pipeline/textures.py, Park-Overlay als TileSprite mit GeometryMask; verfeinert 2026-12-30 20:30 heute-2030: 3 Gras-Varianten park/trocken/wild als 256x256-PNGs, gelbe Loewenzahn-Einzelpixel 0xe8b820, Park-TileSprite in CityScene uebernimmt tex_gras_park wenn vorhanden)
- [ ] Wikidata-Query fÃ¼r Landmark-Erkennung
- [ ] GeoJSON-Simplify fÃ¼r GebÃ¤ude-Polygone (shapely.simplify)
- [ ] Vector-Tile-System in Chunks
- [ ] Textur-Atlas aller Dachtypen (eine PNG + Palette-JSON)
- [ ] Dachtyp-Erkenner aus Grundriss-Geometrie
- [ ] Industrie-vs-Wohnhaus-Erkenner (OSM landuse)
- [x] Palette-Generator aus Satellitenbild (k-means, 5 Nuancen pro FlÃ¤chentyp) (2026-12-30 13:00, foerde-krieg-stdl-1300, d036260, pipeline/palette.py mit Mini-k-means, data/textures/*_palette.json als Ziel, default_nuances-Fallback ohne Bild; erweitert 2026-12-30 20:30 heute-2030: pipeline/palettes.py als Batch-Generator baut mit einem Aufruf alle Flaechensorten gleichzeitig, DEFAULT_NOISE haelt Perlin/Voronoi/Pattern-Defaults in der JSON, k-means wahlweise auf Satellitenbild oder per --kind einzeln)
- [x] Fassaden-Variations-Generator (128Ã—128 PNG pro GebÃ¤ude) (2026-12-30 20:00, foerde-krieg-stdl-2000, 047558d, pipeline/facades.py baut 16 Varianten als 128x128-PNG mit Perlin + Backstein-Raster + Variation-Spots + Sockel-Moos + Ecken-AO, Paletten in data/facades/facades_palette.json je 5 Pflicht-Nuancen Hi/Mid/Sh/AO/Var + Mortar, FACADE_VARIANTS_FL/RD als JS-Spiegel, Zuweisung per idx*374761393 Hash)
- [x] Dach-Variations-Generator (64Ã—64 Schindel-Pattern, 6 Varianten) (2026-12-30 20:00, foerde-krieg-stdl-2000, 047558d, pipeline/roofs.py baut 8 Varianten (Ochsenblut, Rotbraun, Verwittert, Altbau, Kupferpatina, Schiefer, Blech-Industrie, Reet-Nordfriesisch) als 64x64-PNG mit Ziegel-Pattern + Perlin + Moos-Cluster + First-Reihe, Palette data/roofs/roofs_palette.json je 5 Nuancen, ROOF_VARIANTS als JS-Spiegel, renderRoof nimmt roofVariant-Parameter)
- [ ] Street-Furniture-Spritesheet (BÃ¤nke, PapierkÃ¶rbe, Poller, BlumenkÃ¤sten)

### Smoothness und Interface
- [ ] Kamera-Lerp verfeinern (Spring-Physics statt linearer Lerp)
- [ ] Deadzone der Kamera adaptiv (bei Sprint grÃ¶ÃŸer, beim Stehen kleiner)
- [ ] Minimap-Edges mit sanftem Fade statt hartem Rand
- [ ] HUD-Elemente mit `transition: opacity` einblenden
- [ ] Zoom-ÃœbergÃ¤nge interpoliert (bei Teleport, Innenstadt-NÃ¤he)
- [ ] Speed-Lines beim Sprint als Post-FX
- [ ] Pause-Overlay (P-Taste), halb-transparent, Spiel eingefroren
- [ ] Minimap folgt Vollbild-Resize (unten rechts bleibt unten rechts)

---

### WeiterfÃ¼hrende Themenlisten (werden von den Autobuilds abgearbeitet, so lange noch `- [ ]` da sind)

#### Fahrzeug- und Verkehrs-Tiefe
- [ ] 6 Lackfarben zusaetzlich (weinrot, petrol, tuerkis, perlmutt, dunkelgruen, bordeaux) mit 5 Nuancen pro Lack
- [ ] Transporter DHL-Gelb mit Werbung (28x14 statt 24x12)
- [ ] Taxi NAH.SH-Hellcreme mit Dachschild und TAXI-Pixel-Schrift
- [ ] Polizeiwagen gruen-silber mit blauem Lichtbalken-Pulse
- [ ] Rettungswagen weiss-rot (Kreuz-Pixel auf der Flanke)
- [ ] Autokraft-Bus rot-weiss doppelstoeckig
- [ ] Biogas-Bus NAH.SH gelb-blau mit "H2" Aufkleber
- [ ] Fahrraeder (stadtfahrrad grau + Rennrad weinrot + E-Bike Akku-Pixel)
- [ ] E-Scooter stehend an jeder 5. Hausecke (TIER-Orange, VOI-Mint, LIME-Gruen)
- [ ] Autos biegen an T-Kreuzung statt U-Turn, Blinker-Pulse links/rechts 400 ms
- [ ] Vorfahrt-Regel: an ungeregelten Kreuzungen stoppt rechts vor links
- [ ] Autos bremsen vor roter Ampel, warten bis gruen
- [ ] Bus faehrt die ganze ZOB-Route ab (6 Haltebuchten, 25 s Standzeit pro Halt)
- [ ] Fahrrad-NPCs (eigenes Sprite, 2 Trittfrequenzen, bevorzugen roten Fahrradweg)

#### NPC-Bibliothek
- [ ] Rollator-Omi mit Einkaufsnetz (langsam, 1/3 Speed)
- [ ] Jogger mit Kopfhoerer (doppelt so schnell, Schwitz-Partikel im Sommer)
- [ ] Kinder-Gruppe (3 kleinere Sprites, folgen einem groesseren Lehrer)
- [ ] Tourist mit Kamera (bleibt an Landmarks stehen, Blitz-Partikel 1 Frame)
- [ ] Zeitungsverkaeufer am Nordertor ("FLENSBORG AVIS"-Chat-Bubble alle 20 s)
- [ ] Strassenmusiker mit Gitarre (statisch, Noten-Partikel steigen auf)
- [ ] Jugendliche mit E-Scooter (fahren schnell, kleine Hop-Animation ueber Bordsteine)
- [ ] Hund-Partner-NPC (laeuft dem Spieler hinterher, wenn Spieler H drueckt)
- [ ] Katze auf Mauer (stationaer, leckt Pfote als 3-Frame-Animation)
- [ ] Moewe stiehlt Fischbroetchen wenn Spieler 10 Sek stehen bleibt (Partikel + Pfand-Verlust)
- [ ] Baustellenarbeiter mit Warnweste (an jeder Bau-Position 1-2 NPCs, Hammer-Animation)
- [ ] Rockergang mit Lederjacken (4-er Gruppe, bevorzugt Rock Cafe)
- [ ] Studentische Kneipentour-Gruppe (5 NPCs, gehen von Volksbad zu Klaehblatt zu DOCK 50)

#### Haus-Tiefe
- [ ] 10 Haus-Grundrisse im Pool variieren (L-Form, U-Form, Hufeisen, Trapez, versetzt)
- [ ] Erker an Innenstadt-Haeusern (2x2 Pixel Vorsprung an der Fassade)
- [ ] Balkone mit Blumenkaesten (3 bunte Pixel-Patches) an 15 % der Haeuser
- [ ] Hausnummern-Schilder (schwarzer Rand + weisse Zahl 1-99)
- [ ] Klingelschild-Streifen neben der Haustuer (6 kleine weisse Streifen)
- [ ] Briefkasten gelb oder rot an jeder 3. Haustuer
- [ ] Fussmatte vor jedem Eingang (braun, rechteckig)
- [ ] Kellerfenster (vergitterte 2x2 Pixel am Fuss der Fassade)
- [ ] Vordaecher ueber Haustueren (2 Pixel breit, Rotdach)
- [ ] Dachluken auf 20 % der Dachflaechen (4x4 Pixel schraeg, mit Fenster)
- [ ] Schornsteine auf jedem Dach mit Rauch-Partikel im Winter
- [ ] Blitzableiter an Giebeln (1 Pixel Edelstahl)
- [ ] Antennen auf 30 % der Daecher (verschiedene Hoehen)
- [ ] Wetterfahnen auf Kirchen/Rathaeusern (dreieckig schwarz, dreht sich)
- [ ] Giebelzinnen aus Zink an Altbau-Dachkanten (zeichnet 2 Pixel hoch)
- [ ] Rundbogen-Eingaenge mit Keilstein in der Mitte
- [ ] Ziegel-Variations-Shift pro Haus (deterministisch aus lat/lon-Seed, kein Nachbarhaus identisch)

#### Interieur andeuten (Fenster von aussen)
- [ ] Tagsueber: durch Fenster dunkle Umrisse von Moebeln (Sofa, Tisch)
- [ ] Nachts: warmes Licht + Silhouette eines TV-Flackerns (RGB-Pulse)
- [ ] Kuechenfenster: Pfannen-Silhouette, bewegt sich leicht
- [ ] Wohnzimmerfenster: Lampenschirm-Blob
- [ ] Badezimmer-Milchglas: weiss diffus, selten mit Schatten
- [ ] Vorhang-Pixel-Reihe (2 Nuancen) an jedem Fenster
- [ ] Blumen am Fenster (ein bunter Pixel innen am unteren Rand)

#### Strassen-Mikro-Details
- [ ] Zebrastreifen-Pflicht an jeder ampelgeregelten Kreuzung
- [ ] Kurzparkzonen-Schilder (blau/weiss)
- [ ] Parkscheinautomat als Sprite (grau mit gelbem Display)
- [ ] Hundekot-Beutel-Spender an 10 Orten (gruen, mit Henkel)
- [ ] E-Ladesaeule weiss-tuerkis mit kleinem Display
- [ ] Alt-Papier-Container (blau mit Schlitz)
- [ ] Alt-Glas-Container (3 bunte Varianten weiss/gruen/braun)
- [ ] Postbriefkasten gelb klassisch
- [ ] Zebrastreifen mit Mittelinsel (gross) an Hauptstrassen
- [ ] Bushaltestelle mit digitaler Anzeige (LED-rot "4 Min")
- [ ] Baustellen-Umleitungspfeil (gelb, blinkend)
- [ ] Fussgaengersignal zusaetzlich zur Ampel

#### Promenade, Hafen, Wasser
- [ ] Hafenbecken-Innenkante als Spundwand (Stahlplatten, Rost)
- [ ] Anlegestelle fuer Kreuzfahrer am Hafen Nord
- [ ] Faehrterminal Flensburg-Daenemark (grosse Halle, gelbes Banner "FAEHRE")
- [ ] Alte Werft-Halle (verrostet, grosse Fensterfront)
- [ ] Westindienspeicher-Sprite (4 Backstein-Nuancen, rostiges Stahldach)
- [ ] Museumshafen-Steg mit 3 Holzbooten (Oldtimer-Segler)
- [ ] Lotsen-Bootssteg (klein, orange Boje davor)
- [ ] Hafen-Promenade Belag aus Granitplatten (groesserer Pflasterstein, grau-blau)
- [ ] Fischerei-Cutter mit braunem Rumpf, weisser Kabine, Netz als Dreieck

#### Kanal Rendsburg
- [ ] Schleuse mit Wassertor-Animation (6 Phasen offen-zu)
- [ ] Schwebefaehre haengt unter der Hochbruecke und faehrt alle 15 s hin/her
- [ ] Containerschiffe passieren den Kanal (grosse Sprites 80x30, langsam)
- [ ] Lotsen-Stationshaus am Kanalufer
- [ ] Kanal-Boeschung mit Steinwall-Pattern
- [ ] Angler-NPCs am Kanalufer (mit Rute)
- [ ] Hundespaziergaenger-NPCs am Kanalweg

#### Beleuchtung, Nacht und Wetter
- [ ] Fensterlichter leuchten gestaffelt zwischen 17:30 und 22:30 ein
- [ ] Laternenkegel radial mit Partikel-Nebel
- [ ] Autoscheinwerfer 2 Kegel vor dem Auto (gelb, 30 % Alpha)
- [ ] Ruecklichter rot bei fahrenden Autos nachts
- [ ] Neon-Flackern an DOCK 50 (10 % Chance pro Sekunde)
- [ ] Neon-Flackern am Tipico-Schild
- [ ] Vollmond-Spiegelung im Wasser (silberner Streifen)
- [ ] Nebel am frueh Morgen (grauer Overlay 0.3 Alpha, verschwindet gegen 09:00)
- [ ] Regen (Partikel, Aufschlag-Kreise auf Pfuetzen)
- [ ] Schnee (langsamere Partikel, Daecher werden weiss)
- [ ] Gewitter (Blitz 2 Frame grell weiss, Donner-Sound spaeter)
- [ ] Sturmflut-Effekt: Wasser steigt 4 Pixel ueber Kai (seltenes Event)
- [ ] Sonnenuntergang als Himmels-Gradient orange-rot-violett
- [ ] Mondschein: Welle-Highlight Silber statt Blau
- [ ] Discolicht-Kegel aus Club-Dach (bunt rotierend)

#### Shader und Post-FX
- [ ] WebGL-Pipeline aktivieren (Phaser.WEBGL als Default-Renderer)
- [ ] Bloom staerker an Neon (strength 2.0 nachts)
- [ ] Chromatic-Aberration an Neon (Rot-Blau-Split 1 Pixel)
- [ ] Vignette global 0.15 Alpha
- [ ] Noise-Shader fuer Asphalt (koernig)
- [ ] AO-Shader an Gebaeudekanten (dunkler 1-2 Pixel-Rand)
- [ ] Camera-Shake beim Attacke-Treffer
- [ ] Freeze-Frame 50 ms bei Boss-Kill
- [ ] Partikelsystem fuer Zigaretten-Rauch an Rauchern
- [ ] Hitzeflimmern ueber Papas-Imbiss-Dach (vertikale Wavy-Shift-Shader)

#### Sound (ab Infrastruktur steht)
- [ ] Hintergrundmusik - 3 Loops (Chill-Pub, Club-Techno, Hafen-Wind)
- [ ] Moewen-Geraeusche am Hafen
- [ ] Autos-Vorbei-Rauschen
- [ ] Bass-Thump an Clubs lauter wenn Spieler naeher
- [ ] Papas-Imbiss Fritteusen-Zischen
- [ ] Spielermusik umschaltbar (M-Taste)
- [ ] Zug-Pfeif am Bahnhof zu jeder vollen Stunde
- [ ] Schiffshorn an der Foerde alle 15 Minuten

#### Gameplay (wenn das Design steht - nicht vorher)
- [ ] Interaktion mit POIs (F-Taste): Papas Imbiss verkauft Fischbroetchen, kostet 3 Pfand, Hunger -30
- [ ] Hunger-/Pfand-System: laeuft, braucht Essen, Pfand-Sammeln hilft Geld verdienen
- [ ] Clubs sind zu bestimmten Zeiten offen (DOCK 50 ab 22:00, Volksbad ab 19:00, Papas 11:00-22:00, McDonald's 06:00-02:00)
- [ ] Oeffentliche Verkehrsmittel: Bus am ZOB einsteigen (F), faehrt eine Runde, Spieler kann aussteigen
- [ ] Taxi rufen per Handy (Minimap-Icon klickbar, Taxi kommt)
- [ ] Pfandflaschen auf dem Boden einsammeln
- [ ] Faustkampf-Mechanik (NPCs weichen, Score)
- [ ] Wanted-Level 0-5 mit Polizei-NPCs (erscheinen bei Zerstoerung)
- [ ] Stealth-Modus (ducken, krieche, langsamer aber nicht sichtbar fuer NPCs)

#### Python-Pipeline-Ausbau
- [ ] Hoehendaten SH-Open-Data DGM1, z-Wert pro Gebaeude
- [ ] Textur-Atlas aller Dachtypen (1 PNG + Palette-JSON)
- [ ] Dachtyp-Erkenner aus Grundriss-Geometrie
- [ ] Industrie-vs-Wohnhaus-Erkenner (OSM landuse)
- [ ] Street-Furniture-Spritesheet (Baenke, Papierkoerbe, Poller)
- [x] Palette-Generator aus Satellitenbild (echter k-means, 5 Nuancen) (2026-12-30 20:30, heute-2030, pipeline/palettes.py mit kmeans(points, k=5, iters=30) nach k++-Init, nuances_from_centroids ordnet Hi/Mid/Sh/AO/Var nach Luminanz plus Hue-Abstand, build_all([image]) schreibt data/textures/<kind>_palette.json fuer asphalt/pflaster/gras auf einen Streich oder per --kind einzeln)
- [ ] Fassaden-Variations-Generator (128x128 pro Gebaeude, deterministisch aus lat/lon)
- [ ] Dach-Variations-Generator (64x64 Schindel, 6 Varianten, 6 Rottoene)
- [ ] NPC-Jacken-Spritesheet (12 Varianten, 4 Richtungen, 4 Walk-Frames)
- [ ] Vehicle-Spritesheet (15 Varianten, 4 Richtungen, 5 Lackfarben)
- [ ] Wikidata-Query fuer Landmark-Erkennung
- [ ] GeoJSON-Simplify fuer Gebaeude-Polygone (shapely.simplify)
- [ ] Vector-Tile-System in Chunks (fuer groessere BBox ohne Laderuckler)
- [ ] Overpass-Offline-Cache als .json.gz im Repo (OSM-Snapshot)

#### UI, Menu und Smoothness
- [ ] Hauptmenu mit Start/Spielstand/Einstellungen/Credits
- [ ] Pause-Menu (P-Taste) mit halbtransparentem Overlay
- [ ] Minimap-Toggle mit Icon
- [ ] Stadtwechsel-Animation (Fade in/out mit "ZUG FAEHRT" Zwischenbild)
- [ ] HUD-Pennergame-Rahmen (dunkelbraun-ocker) statt schwarzer Boxen
- [ ] Pixel-Font (statt Courier New), passend zur Pennergame-Aesthetik
- [ ] Settings: Zoom (2.5/3.3/4.5), Musik, Sound, Minimap on/off
- [ ] Savegame via LocalStorage (Spieler-Position, Pfand, Hunger, Wanted-Level)
- [ ] Spielzeit-Zaehler oben rechts
- [ ] FPS-Overlay (nur in Debug-Modus mit F3)

## Ferne Zukunft (wenn das Design steht)

### Gameplay-Tiefe
- [ ] Inventar-System (F fÃ¼r Interact, Items aufsammeln)
- [ ] Fahrzeuge einsteigen und fahren
- [ ] Wanted-Level 0â€“5 mit Polizei-NPCs
- [ ] Missionen von HÃ¤ndlern annehmen
- [ ] Stealing-Mechanik fÃ¼r E-Scooter
- [ ] Hunger und ErschÃ¶pfung
- [ ] Taxi-Rufen via Handy
- [ ] Kaufen in LÃ¤den
- [ ] Punkte-System fÃ¼r zerstÃ¶rte Props
- [ ] Verfolgungsjagd-Logik mit Polizei-Autos
- [ ] Savegame via LocalStorage mit Versions-Fallback

### Content
- [ ] 50 Landmarks pro Stadt statt 20
- [ ] NPC-Stile: Punks, Rentner, Touristen, Studenten
- [ ] Jahreszeiten-Zyklus (Winter = Schnee + kahle BÃ¤ume)
- [ ] Veranstaltungen (Weihnachtsmarkt Flensburg, Hafenfest Sommer)
- [ ] Lokal-Flair: Flensburger Rum-Fass irgendwo versteckt, Tierpark Kieker
- [ ] 50 Autos gleichzeitig statt 30

### Multiplayer und Release
- [ ] WebRTC-Multiplayer-Stub (2 Spieler)
- [ ] Chat-Bubble Ã¼ber Spieler
- [ ] Deployment auf itch.io
- [ ] Deployment auf GitHub Pages
- [ ] Trailer-GIFs
- [ ] Release-Trailer

---

## Regeln fÃ¼r jeden Build

1. **Oberster offener `- [ ]`-Punkt zuerst**, Keyword-Filter bei Nacht-Slots.
2. **5 Farbnuancen pro FlÃ¤che** sind Pflicht (Highlight, Mid, Shadow, AO, Variation).
3. **Vollbild-Smoothness**: nichts darf bei Resize brechen, keine 30-fps-Drops.
4. **Umlaute (Ã¤, Ã¶, Ã¼, ÃŸ)** in jedem Commit-Text und jeder Notiz.
5. **Keine Co-Author-Zeile, keine Claude-Attribution, kein Slot-/Tagesmarker** im Commit-Text.
6. **Commits deutsch und sachlich**: beschreibe die Farbe oder das Detail, nicht den Ablauf.
7. Erledigt wird hier in dieser Agenda als `- [x]` markiert, zusammen mit kurzem Hex-Hinweis falls Palette betroffen (z. B. `- [x] Rasen tiefer (0x4a6b1e statt 0x7ca040)`).
