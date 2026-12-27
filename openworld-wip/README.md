# Open World 2.0, unfertiger Zwischenstand

Sicherung der neuen Teile. Das Spiel (`index.html`) ist unverändert und nutzt diesen Ordner nicht.

- `00-core.js`, `patches.py`: gemeinsamer Kern (zu Fuß gehen, ein- und aussteigen)
- `10` Welt, `20` Figur, `30` Fahrzeuge, `40` Leute und Verkehr, `50` Quests, `60` Läden, `70` Oberfläche, `80` Kampf und Polizei
- Bauen: `index.html` von Commit `f8c2cf8` als `base.html` in diesen Ordner kopieren, dann `python3 build.py out/all.html`
- Fertig und einzeln getestet: 30, 40, 70. Noch zu prüfen: 10, 20, 50, 60, 80 und alles zusammen
- Bekannt offen: Tanken in 60 passt noch nicht zu 30; Taxi, Van und Lieferwagen lassen sich noch nicht ausleihen; Taste J ist doppelt belegt
- `lib.js` und `slot.sh` enthalten feste Pfade der Arbeitsumgebung
