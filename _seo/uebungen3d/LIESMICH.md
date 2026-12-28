# Übungserklärungen in 3D

Ein 3D-Modell für alle Übungen, live berechnet mit WebGL2, ohne Bibliothek. Ergebnis: `drei.js` und `drei.bin` im Hauptordner.

- `gelenke.py`, `haut.py`, `muskeln.py`, `binden.py`: erzeugen `modell.bin` und `modell.json` aus BodyParts3D (© The Database Center for Life Science, CC BY 4.0). Die STL-Dateien liegen nicht hier.
- `drei_kern.js`: Skelett, Muskelverformung, Darstellung, Kamera. `geraete.js`: Geräte. `posen.js`: alle Übungen. `ansicht.js`: Ablauf und Knackpunkte im Info-Fenster.
- `baue.py <Zielordner>`: setzt `drei.js` und `drei.bin` zusammen (braucht `modell.bin` und `modell.json`).
- `pruef.js`: prüft Reichweite und Bodenkontakt. `pruefbilder.py`: Bildtafeln aller Knackpunkte.

Neue Übung: Eintrag in `EXA` und `EX_MUS` (app.html) und eine Haltung in `posen.js`. Ohne Haltung zeigt die App die Strichzeichnung.
