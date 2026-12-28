# Übungserklärungen in 3D

Ein 3D-Modell für alle Übungen, live berechnet mit WebGL2, ohne Bibliothek. Ergebnis: `drei.js` im Hauptordner.

- `gelenke.py`, `haut.py`, `muskeln.py`, `binden.py`: erzeugen `modell.bin` und `modell.json` aus BodyParts3D (© The Database Center for Life Science, CC BY 4.0). Die STL-Dateien liegen nicht hier.
- `drei_kern.js`: Skelett, Muskelverformung, Darstellung, Kamera. `geraete.js`: Geräte. `posen.js`: alle Übungen. `ansicht.js`: Ablauf und Knackpunkte im Info-Fenster.
- `baue.py <Zielordner>`: setzt `drei.js` zusammen (braucht `modell.bin` und `modell.json`).
- `pruef.js`: prüft Reichweite und Bodenkontakt. `pruefbilder.py`: Bildtafeln aller Knackpunkte.

Cardio-Bewegungen laufen im Kreis: `kreis` in `EXA` (Sekunden je Umlauf) und in `UEB3D`, `pose(v)` ist dann über v = 0 bis 1 geschlossen.

Neue Übung: Eintrag in `EXA` und `EX_MUS` (app.html) und eine Haltung in `posen.js`. Ohne Haltung zeigt die App die Strichzeichnung.
