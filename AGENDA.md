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

### Pennergame-Umbau (oberste PrioritÃ¤t â€“ muss morgen frÃ¼h sichtbar sein)
- [x] **Palette-Umbau**: Flensburg-/Rendsburg-GrundtÃ¶ne auf Pennergame-Warmbraun, Ocker, Dreckgrau, Senfgelb umstellen. Keine knalligen Farben als Grundton mehr â€“ nur Akzente (Weinrot fÃ¼r Kneipen, Senfgelb fÃ¼r Markisen, TÃ¼rkis-Kalt nur fÃ¼r Kanal und Nacht) (2026-12-30, GrundtÃ¶ne bereits in ef02b57; jetzt Pennergame-Akzente kneipe/markise/graffiti/pilsener je 5 Nuancen Hi/Mid/Sh/AO/Var: kneipe 0xe25028/0xc03018/0x8a2010/0x4a0e08/0xa82418, markise 0xd09c40/0x9c7020/0x6a4810/0x382408/0xb07820, graffiti 0x90e078/0x58c050/0x3a8028/0x184a20/0xc06040, pilsener 0x4a3024/0x2a1814/0x180c08/0x080402/0xe8b840)
- [x] **Isometrische VerstÃ¤rkung**: Side-Walls der GebÃ¤ude 1,4Ã— hÃ¶her, Dach-Offset nach oben-links verstÃ¤rken (dramatischerer 2.5D-Look) (2026-12-30, vh von min(16, levels*2.5) auf min(22, levels*3.5) = 1,4Ã— â€” SUN_OFFSET_X von -0.35 auf -0.5 und SUN_OFFSET_Y von -1.0 auf -1.3 fÃ¼r dramatischere Nord-West-Verschiebung des Dachs)
- [x] **Flensburger-Pilsener-BÃ¼gelverschluss-Flaschen** als Boden-Props an MÃ¼lltonnen, BÃ¤nken, HauseingÃ¤ngen (Pfandflaschen-Stapel, ca. 10 pro Standort) (2026-12-30, Glas Hi 0x4a3024 / Mid 0x2a1814 / Sh 0x180c08 / AO 0x080402 / Var 0xe8b840 Etikett + Cap 0xc8c8d0 Chrom + Wire 0x707078 Draht + Logo 0xc02030 Rot; Kasten Hi 0x8a6440 / Mid 0x6a4830 / Sh 0x3a2810 / AO 0x180c04 / Var 0x9c4020 Kiosk-Rot; pfand_bottle 4x9 mit Hals/Schulter/Etikett/Buegelverschluss, pfand_crate_brown und pfand_crate_red 20x14 mit 8 Flaschenkoepfen im 2x4-Raster und 2 Trennrillen; Kasten+2 Einzelflaschen=10 Flaschen neben jeder 5. Muelltonne sowie an jedem 8. Hauseingang Sued-Fassade)
- [x] **MÃ¼lltonnen** grau/grÃ¼n mit Deckel (12Ã—14 Pixel, 5 Grauton-Nuancen, dreckige Stellen, Rost), an jeder dritten Hausecke (2026-12-30, grau Hi 0x4c5250/Mid 0x343a38/Sh 0x24282a/AO 0x12161a/Rost 0x6a2a18, gruen Hi 0x56783a/Mid 0x3a5230/Sh 0x253418/AO 0x101a08; 3822 Tonnen, jede 21. gruen, Pfandstapel alle 15)
- [ ] **Schmiedeeiserne Berlin-Laternen** statt der aktuellen Lampen (hoher Pfosten, bogenfÃ¶rmig, Globe-Schirm) â€“ bestehendes `makeLampSprite` upgraden
- [ ] **Kneipen-EingÃ¤nge**: dunkle TÃ¼r mit **Neon-Schild** (Flensburger-Pilsener-Logo, "Dittmer's Eck", "Zur roten Laterne") an 8 Orten in Flensburg Rote StraÃŸe, 4 in Rendsburg AltstÃ¤dter Markt
- [ ] **DÃ¶nerbuden und Kioske** mit beleuchtetem Schaufenster (gelb-warm), Werbe-Aufsteller davor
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
- [x] **Exerzierplatz (Exe) / Friesischer Berg** (2026-12-30, Dreckgruen-Rasen 200x140 aus grasSh/grasMid, Trampelpfad-Kreuz 0x6a5540, 12 Kastanien ringsum als chestnut-Sprite 22x26 mit 5 Gruennuancen 0x0a1a08/0x1a3a14/0x2e5a22/0x4a7a3a/0x6ea054 und rotbraunen Kastanien-Pixeln 0x6a2e10, 6 schmiedeeiserne Baenke bench 16x8 mit 3 Holztoenen 0x4a2810/0x6a4020/0x8a5428 auf Guss-Rahmen 0x0c0c0c/0x1a1a1a, 2 Flaschensammler-Spots mit pfand_crate_brown + 3 pfand_bottle + einkaufswagen 14x12 mit 4 Raedern/Gittergrau/Flaschenkoepfen 0x1e4a20/Pfand-Highlight 0xe8b840; Jahrmarktbuden bleiben als Wochenend-Variante obendrauf): groÃŸe FreiflÃ¤che mit DreckgrÃ¼n-Rasen, ringsum alte Kastanien-BÃ¤ume (dickerer Stamm, breite Krone), 4â€“6 schmiedeeiserne BÃ¤nke verteilt, 2 Flaschensammler-Spots (Haufen von Pilsener-Flaschen + Einkaufswagen). Markt-Zelte am SÃ¼drand bei Volksfest-Variante.
- [ ] **Hafen-Casino beim ZOB**: breites flaches GebÃ¤ude mit groÃŸem Neon-Schriftzug "CASINO" in Pink/TÃ¼rkis auf dem Dach, verspiegelte dunkle Scheiben, Palmen-Deko links und rechts der EingangstÃ¼r, rot-weiÃŸer Teppich davor. Bei Nacht leuchtet das Neon doppelt stark. Platzierung beim ZOB (lat 54.7818 / lon 9.4395).
- [ ] **ZOB Flensburg mit fahrenden Bussen**: gepflasterter Platz mit 6 nummerierten Haltebuchten (gelbe Linien), 3 Bushaltestellen-HÃ¤uschen aus Glas mit Fahrplan-Aushang, **2 fahrende Autobus-Sprites** (28Ã—12 Pixel, Autokraft-Rot-WeiÃŸ oder NAH.SH-Gelb-Blau), die am ZOB entlangfahren und an den Haltebuchten kurz stehen bleiben.

### Palette-Vertiefung
- [x] Palette Flensburg: Highlight-Rot-Dach + Shadow-Rot-Dach + AO-Rot-Dach als eigene Hex-Konstanten (nicht on-the-fly berechnet) (2026-12-30 12:08, foerde-krieg-stdl-1200, 39f4ca7)
- [ ] Palette Rendsburg: Fachwerkbalken-Braun vs. Putz-Ocker als Paar-Hex ausarbeiten (Giebel-Lesbarkeit)
- [x] Rasen-GrÃ¼n in **5 Nuancen** auslagern (nicht nur `ground` und `park`), fÃ¼r zufÃ¤llige Grastuffs (2026-12-30, Flensburg grasHi 0x6d8a38/grasMid 0x4a5a24/grasSh 0x30401a/grasAO 0x1c260f/grasVar 0x766228; Rendsburg grasHi 0x6a8838/grasMid 0x485a20/grasSh 0x2e3e18/grasAO 0x1a240d/grasVar 0x746028; stadtspezifische 64x64-Gras-Noise-Kachel inkl. 8x8-Variationsraster, weltweiter groundTile depth -1 ersetzt den platten Camera-BG-Fill; Park-Overlay bekommt dieselbe Stadtkachel, alpha von 0.55 auf 0.65 erhoeht)
- [x] Wasser-Blau in **5 Nuancen** inkl. SchaumweiÃŸ und Ufer-AO (2026-12-30, Flensburg FÃ¶rde waterHi 0x3a7098 / Mid 0x204868 / Sh 0x12304a / AO 0x061828 / Foam 0xa8c8d8; Rendsburg Kanal waterHi 0x2a68a4 / Mid 0x14407a / Sh 0x0a2a56 / AO 0x04142c / Foam 0xa0bcd4; 4 px breiter AO-Rand, Sh-GrundflÃ¤che, 1 px Foam-Schaumlinie an jeder Uferkante, Hi als dÃ¼nner Glanzstreifen auf groÃŸen FlÃ¤chen; waterway mit AO-Spur + Sh-Mitte + Hi-Glanz + Foam-Rand)
- [ ] Asphalt-Schwarzton + 3 Grau-Flecken fÃ¼r Perlin-Noise-Unterlage
- [ ] Nachtpalette als eigene Objekte: Fensterlicht warmweiÃŸ 0xffd080, Laterne kalt 0x8ac0ff, Neon-Akzente Magenta/TÃ¼rkis

### GebÃ¤ude-Volumen und Fassade
- [x] Mauerwerk-Fugen prozedural: 2-Pixel-dunkle Linien in Backstein-Raster auf allen Wohnhaus-WÃ¤nden (2026-12-30 12:08, foerde-krieg-stdl-1200, 39f4ca7)
- [x] Dachziegel als horizontale Schindel-Reihen (statt flacher Farbe) mit 4 RottÃ¶nen (2026-12-30 12:08, foerde-krieg-stdl-1200, 39f4ca7)
- [x] Moos-Pixel auf Nordseiten-DÃ¤chern (seltene grÃ¼ne Punkte) (2026-12-30 12:08, foerde-krieg-stdl-1200, 39f4ca7)
- [ ] Fensterrahmen mit Sprossen-Kreuz (dunkler Rahmen + hellem Innenlicht)
- [ ] FensterlÃ¤den geschlossen/offen prozedural (3 HolztÃ¶ne, Scharnier-AO)
- [ ] Verwitterte Flecken auf Hafen-IndustriegebÃ¤uden (Rost-Streifen, abgeplatzter Putz)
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
- [x] Noise-Generator Pflasterstein + Asphalt (Perlin + Voronoi) (2026-12-30 13:00, foerde-krieg-stdl-1300, d036260, asphalt Hi 0x3a383f/Mid 0x232128/Sh 0x14121a/AO 0x080810/Var 0x2d2520, pflaster Hi 0x6f6b52/Mid 0x55523e/Sh 0x3a3828/AO 0x1e1d14/Var 0x4a3e2e, pipeline/textures.py mit tilebar Perlin+Voronoi, TileSprite-Overlays mit GeometryMask)
- [x] Noise-Generator Gras + Erdboden (Perlin) (2026-12-30 13:00, foerde-krieg-stdl-1300, d036260, Hi 0x6d8a38/Mid 0x4a5a24/Sh 0x30401a/AO 0x1c260f/Var 0x766228, pipeline/textures.py, Park-Overlay als TileSprite mit GeometryMask)
- [ ] Wikidata-Query fÃ¼r Landmark-Erkennung
- [ ] GeoJSON-Simplify fÃ¼r GebÃ¤ude-Polygone (shapely.simplify)
- [ ] Vector-Tile-System in Chunks
- [ ] Textur-Atlas aller Dachtypen (eine PNG + Palette-JSON)
- [ ] Dachtyp-Erkenner aus Grundriss-Geometrie
- [ ] Industrie-vs-Wohnhaus-Erkenner (OSM landuse)
- [x] Palette-Generator aus Satellitenbild (k-means, 5 Nuancen pro FlÃ¤chentyp) (2026-12-30 13:00, foerde-krieg-stdl-1300, d036260, pipeline/palette.py mit Mini-k-means, data/textures/*_palette.json als Ziel, default_nuances-Fallback ohne Bild)
- [ ] Fassaden-Variations-Generator (128Ã—128 PNG pro GebÃ¤ude)
- [ ] Dach-Variations-Generator (64Ã—64 Schindel-Pattern, 6 Varianten)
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
