# Muskelkarte neu erzeugen

**Quellen**

- Körper und Muskeln: BodyParts3D, © The Database Center for Life Science, CC BY 4.0. Geladen über `git clone https://github.com/Kevin-Mattheus-Moerman/BodyParts3D` in den Ordner `bp/`
- Köpfe: ICT-FaceKit, © 2020 USC Institute for Creative Technologies, MIT. `git clone https://github.com/USC-ICT/ICT-FaceKit`
- Hilfsfunktionen in `kopf/kopf.py` laden beim Start noch das MakeHuman-Grundnetz (CC0), im Ergebnis wird es nicht verwendet

Beide Nennungen stehen in der App (Einstellungen, Körperbild) und in `img/koerper/LIZENZ.txt`. Sie müssen bleiben.

**Ablauf** (die Pfade in den Skripten zeigen auf `/home/claude/work/{mk,kopf2,ict}`)

1. `gcc -O3 -march=native -ffast-math -shared -fPIC ras.c -o ras.so -lm`
2. `python3 laden.py` liest die Muskeln aus `teile.py` ein
3. Je Körper: `MKS=2 python3 kopf/export_neutral.py m aus2/ 540 54` (auch `f` und `d`) schreibt die Bilder `*-4.webp` für `img/koerper/` und die Flächen `flaechen-*.json` für den Block `BODY` in `app.html`
4. Geänderte Bilder brauchen einen neuen Dateinamen oder eine neue Cache-Version in `sw.js`

**Wo was steht:** `kopf/ziele.py` Gesichtsmaße und Ausdruck, `kopf/haare.py` Frisuren, Brauen, Augen und Hautfarbe, `kopf/neu.py` Licht und Transparenz der Haut, `karte.py` Sichtbarkeit der Muskeln, `koerper.py` Körperform Frau und Divers.

**Kopf (seit 27.12.2026):** neutral ohne Gesicht, für alle gleich und nur verschieden groß: `kopf/kantig.py` (Form aus den Scans, Augenhöhlen und Nase nur angedeutet) und `kopf/neutral.py` (Hals, Durchsichtigkeit; `glas` ist online, `matt` wäre die graue Fassung). Die Fassung mit Gesichtern und Haaren erzeugt weiterhin `kopf/export.py`.
