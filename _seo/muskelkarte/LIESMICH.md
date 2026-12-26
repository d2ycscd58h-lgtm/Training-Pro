# Muskelkarte neu erzeugen

Quelle: BodyParts3D, © The Database Center for Life Science, CC BY 4.0 (https://dbarchive.biosciencedbc.jp/en/bodyparts3d/lic.html). Geladen über `git clone https://github.com/Kevin-Mattheus-Moerman/BodyParts3D` in den Ordner `bp/`.

1. `gcc -O3 -march=native -ffast-math -shared -fPIC ras.c -o ras.so -lm`
2. `python3 laden.py` liest die Muskeln aus `teile.py` ein (rund 25 s)
3. `python3 export.py aus/ 480 60` schreibt sechs Bilder nach `img/koerper/` und die Flächen `flaechen.json` (Block `BODY` in `app.html`)

`koerper.py` formt Frau und Divers aus demselben Modell, `karte.py` legt fest, welcher Muskel wo sichtbar ist, `probe.py` enthält Farben und Licht.
