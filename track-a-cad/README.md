# track-a-cad

Gedruckte Teile, gebaut mit dem `solidcraft-cad`-Skill (`.agents/skills`, Submodule).

- Alle Maße stehen in `config.json`, die Rezepte in `recipes/`. Rezepte mit `_` am Anfang werden nicht gebaut (Archiv).
- Bauen, prüfen und STEP/STL exportieren: `python3 .agents/skills/solidcraft-cad/scripts/sc_build.py`
- Bambu-Platten slicen (P1S): `python3 track-a-cad/tools/print_plates.py`, danach prüfen mit
  `python3 -I .agents/skills/solidcraft-cad/scripts/check_3mf.py --machine "Bambu Lab P1S 0.4 nozzle" --filament "Bambu PETG HF @BBL P1S 0.4 nozzle" track-a-cad/out/plates/*.3mf`
- Ausgabe landet in `out/` (nicht in git).

## BreMounta-Halter: U-Klemme + Andruckplatte

Eine U-Klemme umgreift die Tischplatte (15 mm) und die darunterliegende BreMounta (58 × 42 mm, Steckdosen nach unten).

- Die Leiste liegt auf einer quadratischen Andruckplatte (`bremounta_pad`, 16 × 16 × 8,6 mm). Sie sitzt verdrehsicher in einer 5 mm tiefen Tasche. Eine M6x25 drückt sie von unten hoch und presst die Leiste gegen die Tischplatte.
- Der Hub der Schraube ist durch die Geometrie begrenzt: Die Platte hebt maximal 3,5 mm und bleibt immer 1,2 mm gerade in der Tasche geführt.
- Vorne hält ein 14 mm hoher Haken die Leiste, 9,4 mm davon greifen über die Leiste, im ungünstigsten Fall (voller Hub, Filz) immer noch 5,9 mm. Ein Anschlag an der Stirnseite (3 × 15 mm) verhindert, dass die Leiste in Längsrichtung rutscht.
- Oben setzt die Lippe erst 6 mm nach der Tischkante auf, davor liegt eine 3 mm hohe Aussparung. So berührt die Klemme auch eine scharfe Tischkante nicht.

**Aufteilung:** 2 Leisten = 4 Klemmen. Pro Leiste eine normale und eine gespiegelte Klemme, die Anschläge zeigen nach außen. Dazu 4 Andruckplatten. Zwischen den beiden Leisten erst einmal 10–15 mm Abstand lassen.

**Montage:**
1. Mutter seitlich in den Schlitz schieben, M6x25 von unten eindrehen.
2. Andruckplatte mit 1 mm Filz oben in die Tasche legen.
3. Die beiden Klemmen von den Enden auf die Leiste schieben.
4. Das Paket von hinten auf die Tischkante schieben.
5. Die Schrauben handfest anziehen, nur so weit, bis die Leiste nicht mehr klappert.

Zusätzlich 1 mm Filz unter die obere Lippe kleben, aber erst ab der Aussparung.

**Drucken:** `out/plates/petg_bremounta_2strips.3mf`
- P1S mit 0,4-mm-Düse, Bambu PETG HF, 0,20 mm Schichthöhe, 5 Wände, 40 % Gyroid, Textured PEI, keine Supports.
- Die Klemmen liegen auf der Fläche mit Anschlag und offenem Mutternschlitz, die Platten flach.

**Lasten** (`config.json` → `load`):
- Eigengewicht: etwa 0,75 kg, also etwa 4 N pro Klemme.
- Stecker nach unten herausziehen: 50 N pro Klemme.
- Schraube handfest angezogen: 150 N pro Klemme.
- Wandstärken: Rücken 14 mm, obere und untere Lippe je 12 mm.
- Kombinierter Fall für die Sicherheit: Schraubenkraft + Steckerzug + Eigengewicht.
- Die Klemme biegt sich bei 150 N rechnerisch um 1,26 mm auf (E = 2050 MPa). Das ist im Schraubenhub schon abgezogen.
- Rechnung: PETG mit 45 MPa in der Schichtebene, Querschnitt mit Faktor 0,88 für den Druck abgemindert (5 Wände, 40 % Infill), geforderte Sicherheit ≥ 3.
- Die Sicherheiten in `cad_gate.json` sind dimensionslos. Das Skill-Skript schreibt trotzdem „mm“ dahinter.

**Am Teil zu verifizieren:**
- Schlitz und Bohrung mit echter M6-Mutter und -Schraube anprobieren (Ø6,8 / 10,5 × 5,7 mm).
- Die ersten 25 mm jedes Endes der Leiste müssen auf der Steckdosenseite eben sein, ohne USB oder Schalter.
- Das Kabel muss an der Stirnseite oberhalb des 15-mm-Anschlags austreten.
- Die Leiste muss nach 24 h und nach 7 Tagen noch fest sitzen (PETG kriecht unter Dauerlast).
- Ein Stecker muss sich herausziehen lassen, ohne dass die Klemme nachgibt.
- Am ersten Teil die Brücke über der Tasche ansehen (16,6 mm frei gespannt) und prüfen, ob sie durchhängt.

Archiv: `_v1_snap_pins.json` (Arm mit Rastbolzen durch die Löcher der Leiste). Verworfen: Die Zungen sind 0,9 mm dünn, die Einschnapp-Reserve beträgt 0,1 mm, und die Mutternfalle war nach unten offen.
