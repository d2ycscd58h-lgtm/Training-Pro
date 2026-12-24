"""Erzeugt die Druckvorlagen in /downloads/ (A4, wenig Tinte). Aufruf: python3 _seo/vorlage_pdf.py"""
import os
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor as C, white
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); F = '/usr/share/fonts/truetype/google-fonts/Poppins-'
for n in ('Regular', 'Medium', 'Bold', 'MediumItalic'): pdfmetrics.registerFont(TTFont(n, F + n + '.ttf'))
W, H = A4; M = 36; INK, GR, LN, BL, HE = C('#14171c'), C('#5b626c'), C('#aab1bb'), C('#1f6fd0'), C('#eef3fa')
T = {
 'de': dict(t='Trainingstagebuch', day='Trainingstag', f=['Datum', 'Training (z. B. Brust, Beine)', 'Beginn', 'Ende', 'Körpergewicht'], ex='Übung', set='Satz', kg='kg', reps='Wdh.', nxt='Nächstes Mal', notes='Notizen (Schlaf, Energie, was lief gut?)',
   foot='Kostenlose Vorlage von meintrainingstagebuch.com · zum Ausdrucken und Kopieren für dich und deine Trainingspartner', free='Gibt es auch als kostenlose App: meintrainingstagebuch.com',
   prog='Mein Fortschritt', progs='Trag einmal pro Woche deinen besten Satz ein, z. B. 60 × 8.', date='Datum', exs='Beispiel: So füllst du das Blatt aus',
   tips=['Trag jeden Satz direkt danach ein, nicht erst zu Hause.', 'Schau vor dem ersten Satz nach, was letztes Mal ging.', 'Schaffst du in allen Sätzen die obere Wiederholungszahl, nimm nächstes Mal etwas mehr Gewicht.', 'Aufwärmsätze brauchst du nicht aufzuschreiben.'], tipt='Vier Regeln, die reichen',
   ev=['21.12.2026', 'Brust und Trizeps', '18:05', '19:10', '78,4 kg'], er=[('Bankdrücken', [('60', '10'), ('60', '9'), ('60', '8')], '60 × 10'), ('Schrägbankdrücken KH', [('22', '10'), ('22', '10'), ('22', '10')], '24 kg'), ('Butterfly', [('45', '12'), ('45', '11'), ('45', '10')], '45 × 12'), ('Trizepsdrücken', [('25', '12'), ('25', '12'), ('25', '11')], '25 × 12')], en='Gut geschlafen. Bankdrücken lief leichter als letzte Woche.',
   pt='Anfängerplan zum Eintragen', ps='Ganzkörper, 3× pro Woche: A und B im Wechsel. Pro Kästchen: Gewicht × Wiederholungen.', pd='Training',
   A=[('Beinpresse', '3 × 10–12', 3), ('Brustpresse Maschine', '3 × 10–12', 3), ('Latzug', '3 × 10–12', 3), ('Seitheben', '2–3 × 12–15', 3), ('Crunches', '2–3 × 12–15', 3)],
   B=[('Goblet Squat', '3 × 10–12', 3), ('Schrägbankdrücken KH', '3 × 10–12', 3), ('Rudermaschine sitzend', '3 × 10–12', 3), ('Hip Thrust', '3 × 10–12', 3), ('Plank', '3 × 30–60 Sek.', 3)],
   rule='Schaffst du in allen Sätzen die obere Zahl, erhöh beim nächsten Mal das Gewicht um die kleinste Stufe. Vorher 5 Minuten aufwärmen und 1–2 leichte Sätze machen.', warn='Bei Schmerzen abbrechen und ärztlich abklären lassen.', files=('trainingstagebuch-vorlage.pdf', 'trainingsplan-anfaenger-zum-eintragen.pdf'), sub='Vorlage zum Ausdrucken'),
 'en': dict(t='Workout log', day='Training day', f=['Date', 'Workout (e.g. chest, legs)', 'Start', 'End', 'Body weight'], ex='Exercise', set='Set', kg='wt.', reps='reps', nxt='Next time', notes='Notes (sleep, energy, what went well?)',
   foot='Free template from meintrainingstagebuch.com · print and copy it for yourself and your training partners', free='Also available as a free app: meintrainingstagebuch.com',
   prog='My progress', progs='Once a week, write down your best set, e.g. 135 × 8.', date='Date', exs='Example: how to fill in the sheet',
   tips=['Log every set right after you finish it, not at home.', 'Before your first set, check what you did last time.', 'If you hit the top of the rep range in every set, add a little weight next time.', 'You don’t need to write down warm-up sets.'], tipt='Four rules that are enough',
   ev=['Dec 21, 2026', 'Chest and triceps', '6:05 pm', '7:10 pm', '173 lb'], er=[('Bench press', [('135', '10'), ('135', '9'), ('135', '8')], '135 × 10'), ('Incline dumbbell press', [('50', '10'), ('50', '10'), ('50', '10')], '55 lb'), ('Pec deck', [('100', '12'), ('100', '11'), ('100', '10')], '100 × 12'), ('Triceps pushdown', [('55', '12'), ('55', '12'), ('55', '11')], '55 × 12')], en='Slept well. Bench press felt easier than last week.',
   pt='Beginner plan with log', ps='Full body, 3× per week: alternate A and B. Each box: weight × reps.', pd='Workout',
   A=[('Leg press', '3 × 10–12', 3), ('Chest press machine', '3 × 10–12', 3), ('Lat pulldown', '3 × 10–12', 3), ('Lateral raise', '2–3 × 12–15', 3), ('Crunches', '2–3 × 12–15', 3)],
   B=[('Goblet squat', '3 × 10–12', 3), ('Incline dumbbell press', '3 × 10–12', 3), ('Seated row machine', '3 × 10–12', 3), ('Hip thrust', '3 × 10–12', 3), ('Plank', '3 × 30–60 sec', 3)],
   rule='If you hit the top number in every set, add the smallest weight step next time. Warm up for 5 minutes and do 1–2 light sets first.', warn='Stop if you feel pain and have it checked by a doctor.', files=('workout-log-template.pdf', 'beginner-workout-plan-with-log.pdf'), sub='Printable template')}
class B:
    def __init__(s, l, i, titel):
        s.t = T[l]; s.pfad = os.path.join(ROOT, 'downloads', s.t['files'][i]); s.c = canvas.Canvas(s.pfad, pagesize=A4, lang=l, invariant=1); s.c.setTitle(titel); s.c.setAuthor('meintrainingstagebuch.com'); s.c.setSubject(s.t['sub'])
    def tx(s, x, y, t, f='Regular', g=9, col=INK, mitte=False):
        s.c.setFont(f, g); s.c.setFillColor(col); (s.c.drawCentredString if mitte else s.c.drawString)(x, y, t)
    def kopf(s, titel, unter=''):
        s.c.setFillColor(BL); s.c.roundRect(M, H - 62, 6, 26, 3, stroke=0, fill=1); s.tx(M + 16, H - 57, titel, 'Bold', 21)
        if unter: s.tx(M + 16, H - 74, unter, 'Regular', 9, GR)
    def fuss(s):
        s.tx(M, 24, s.t['foot'], 'Regular', 7.2, GR); s.c.linkURL('https://meintrainingstagebuch.com/', (M, 18, W - M, 34)); s.c.showPage()
    def linie(s, x1, y1, x2, y2, w=.6, col=LN): s.c.setStrokeColor(col); s.c.setLineWidth(w); s.c.line(x1, y1, x2, y2)
    def umbruch(s, x, y, t, b, g=9, col=INK, z=13):
        zl = ''
        for w in t.split():
            if pdfmetrics.stringWidth(zl + ' ' + w, 'Regular', g) > b: s.tx(x, y, zl, 'Regular', g, col); y -= z; zl = w
            else: zl = (zl + ' ' + w).strip()
        s.tx(x, y, zl, 'Regular', g, col); return y - z
    def blatt(s, y, reihen, hoehe, voll=None, saetze=5):
        t = s.t; X = [M, M + 128]; sw = (W - 2 * M - 128 - 62) / saetze
        # Kopfzeile mit Angaben
        fw = [82, 190, 62, 62, W - 2 * M - 82 - 190 - 124]; x = M
        for i, n in enumerate(t['f']):
            s.tx(x, y, n, 'Medium', 7.4, GR); s.linie(x, y - 22, x + fw[i] - 10, y - 22, .8)
            if voll: s.tx(x + 2, y - 18, t['ev'][i], 'MediumItalic', 11, BL)
            x += fw[i]
        y -= 42; s.c.setFillColor(HE); s.c.rect(M, y - 26, W - 2 * M, 26, stroke=0, fill=1); s.tx(M + 7, y - 16.5, t['ex'], 'Bold', 9)
        for i in range(saetze):
            x = X[1] + i * sw; s.tx(x + sw / 2, y - 11, f'{t["set"]} {i + 1}', 'Bold', 8.4, INK, True); s.tx(x + sw / 4, y - 21.5, t['kg'], 'Regular', 6.8, GR, True); s.tx(x + sw * .75, y - 21.5, t['reps'], 'Regular', 6.8, GR, True)
        s.tx(W - M - 31, y - 16.5, t['nxt'], 'Bold', 7.4, INK, True); o = y; y -= 26
        for r in range(reihen):
            if voll and r < len(t['er']):
                n, st, nx = t['er'][r]; s.tx(M + 6, y - hoehe / 2 - 3.5, n, 'MediumItalic', 10 if len(n) < 19 else 8.8, BL)
                for i, (a, b) in enumerate(st): x = X[1] + i * sw; s.tx(x + sw / 4, y - hoehe / 2 - 3.5, a, 'MediumItalic', 10.5, BL, True); s.tx(x + sw * .75, y - hoehe / 2 - 3.5, b, 'MediumItalic', 10.5, BL, True)
                s.tx(W - M - 31, y - hoehe / 2 - 3.5, nx, 'MediumItalic', 9.4, BL, True)
            y -= hoehe; s.linie(M, y, W - M, y)
        for i in range(saetze + 1): s.linie(X[1] + i * sw, o, X[1] + i * sw, y, .9 if i in (0, saetze) else .7)
        for i in range(saetze): s.linie(X[1] + (i + .5) * sw, o - 26, X[1] + (i + .5) * sw, y, .3)
        s.c.setStrokeColor(LN); s.c.setLineWidth(.9); s.c.rect(M, y, W - 2 * M, o - y, stroke=1, fill=0); return y
    def notizen(s, y, n, voll=None):
        s.tx(M, y, s.t['notes'], 'Medium', 8, GR)
        if voll: s.tx(M + 2, y - 19, voll, 'MediumItalic', 10.5, BL)
        for i in range(n): s.linie(M, y - 24 - i * 22, W - M, y - 24 - i * 22, .5)
def vorlage(l):
    t = T[l]; b = B(l, 0, f'{t["t"]}: {t["sub"]}')
    b.kopf(t['t'], t['day']); y = b.blatt(H - 98, 10, 46); b.notizen(y - 20, 4); b.fuss()
    b.kopf(t['prog'], t['progs']); y = H - 96; cw = (W - 2 * M - 128) / 8; o = y
    b.c.setFillColor(HE); b.c.rect(M, y - 32, W - 2 * M, 32, stroke=0, fill=1); b.tx(M + 7, y - 20, t['ex'], 'Bold', 9)
    for i in range(8): b.tx(M + 128 + cw * (i + .5), y - 10, t['date'], 'Regular', 6.4, GR, True)
    y -= 32
    for _ in range(18): y -= 34; b.linie(M, y, W - M, y)
    for i in range(8): b.linie(M + 128 + cw * i, o, M + 128 + cw * i, y, .6)
    b.c.setStrokeColor(LN); b.c.rect(M, y, W - 2 * M, o - y, stroke=1, fill=0); b.fuss()
    b.kopf(t['exs']); y = b.blatt(H - 98, 5, 40, True); b.notizen(y - 20, 1, t['en']); y -= 92; b.tx(M, y, t['tipt'], 'Bold', 14); y -= 26
    for i, x in enumerate(t['tips']):
        b.c.setFillColor(BL); b.c.circle(M + 9, y + 3.4, 9, stroke=0, fill=1); b.tx(M + 9, y, str(i + 1), 'Bold', 9.5, white, True); y = b.umbruch(M + 28, y, x, W - 2 * M - 40, 10.5, INK, 15) - 13
    b.c.setFillColor(HE); b.c.roundRect(M, y - 40, W - 2 * M, 38, 9, stroke=0, fill=1); b.tx(W / 2, y - 25, t['free'], 'Bold', 11, BL, True); b.c.linkURL('https://meintrainingstagebuch.com/app.html', (M, y - 40, W - M, y - 2)); b.fuss(); b.c.save(); return b.pfad
def plan(l):
    t = T[l]; b = B(l, 1, t['pt'])
    for k in 'AB':
        b.kopf(f'{t["pt"]}: {t["pd"]} {k}', t['ps']); y = H - 96; o = y; n0 = 142; cw = (W - 2 * M - n0) / 8; b.c.setFillColor(HE); b.c.rect(M, y - 32, W - 2 * M, 32, stroke=0, fill=1); b.tx(M + 7, y - 20, t['ex'], 'Bold', 9)
        for i in range(8): b.tx(M + n0 + cw * (i + .5), y - 10, t['date'], 'Regular', 6.4, GR, True)
        y -= 32
        for n, s_, k_ in t[k]:
            b.tx(M + 7, y - 40, n, 'Bold', min(9.6, 9.6 * (n0 - 24 - 13) / pdfmetrics.stringWidth(n, 'Bold', 9.6))); b.tx(M + 7, y - 54, s_, 'Regular', 8.6, GR)
            for j in range(k_):
                b.tx(M + n0 - 14, y - 21, str(j + 1), 'Regular', 7.5, GR, True); y -= 34; b.linie(M + (n0 - 24 if j < k_ - 1 else 0), y, W - M, y, .35 if j < k_ - 1 else 1)
        for i in range(8): b.linie(M + n0 + cw * i, o, M + n0 + cw * i, y, .6)
        b.linie(M + n0 - 24, o - 32, M + n0 - 24, y, .3); b.c.setStrokeColor(LN); b.c.setLineWidth(.9); b.c.rect(M, y, W - 2 * M, o - y, stroke=1, fill=0)
        y = b.umbruch(M, y - 22, t['rule'], W - 2 * M, 9.4, INK, 14); b.tx(M, y - 2, t['warn'], 'Regular', 8.4, GR); b.fuss()
    b.c.save(); return b.pfad
if __name__ == '__main__':
    for l in T:
        for f in (vorlage, plan): p = f(l); print(os.path.relpath(p, ROOT), os.path.getsize(p) // 1024, 'KB')
