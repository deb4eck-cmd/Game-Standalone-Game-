# Open World 2.0, Quellen der neuen Teile

Fertig und in `index.html` eingebaut. Hier liegen die einzelnen Teile, zum Weiterbauen.

- `00-core.js`, `patches.py`: gemeinsamer Kern (zu Fuss gehen, ein- und aussteigen)
- `10` Welt, `20` Figur, `30` Fahrzeuge, `40` Leute und Verkehr, `50` Quests, `60` Laeden, `70` Oberflaeche, `80` Kampf und Polizei
- Bauen: `git show f8c2cf8:index.html > base.html`, dann `python3 build.py out/all.html`, testen, nach `../index.html` kopieren. Nie `index.html` direkt aendern, sonst geht es beim naechsten Bauen verloren.
- Waffen: realistische, erfundene Modelle in `80-combat.js` (`co_parts`), Bilder mit `vw.js`/`vh.js`. Bordwaffen nur fuer Kampfjets (`ARMJ` in patches-weapons.py, Test `tj.js`).
- Artefakt: gleiche Datei, aber Speichername `skyrush` statt `standalonegame`. Online geht dort ueber die Artefakt-Faehigkeit `room` (patches-online.py, Test: tn.js), auf GitHub ueber PeerJS.
- Tests (`./slot.sh node X`): `tq.js 0 2` Quests, `ts.js 0 3` Laeden, `tc.js` Waffen und Polizei, `tr.js` Raub und Reisen, `th.js` Figur und Menues, `tw.js` Orte und Touch, `to.js 0 2` alte Fahrzeuge und Jobs, `ty.js` klassischer Flug, `tz.js` echter Start, `tq2.js low` Grafikstufen
- Natur und Burg aus Blender: Skripte in `blender/` (`pip install bpy`; `plants.py <art> <ordner>`, `rocks.py`, `castle.py`, dann `pack.py <ordner>` -> `assets.json`). Einbau: `patches-nature.py` und `12-nature.js`. Bauen geht ohne Blender. Tests: `ta.js` Felsentore, `tb.js` Burg, `rt.js` Zeichenzeit, `sv.js`/`cl.js` Bilder.
