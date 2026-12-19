#!/usr/bin/env python3
"""Erzeugt Übungslexikon, Ratgeber und Rechner (Deutsch + Englisch) für meintrainingstagebuch.com.
Daten (Übungen, Beschreibungen, Icons) kommen direkt aus app.html.
Aufruf im Repo-Hauptordner:  node _seo/extract.js && python3 _seo/generate.py
Neuer Ratgeber-Artikel: in _seo/articles.py (und optional _seo/articles_en.py) ergänzen, dann neu erzeugen."""
import json, os, re, html, datetime, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from muscles import M
from articles import ARTICLES
from articles_en import ARTICLES_EN
from en_terms import en as tr_en
from articles_more import MORE, MORE_EN
ARTICLES = ARTICLES + MORE; ARTICLES_EN = ARTICLES_EN + MORE_EN
D = json.load(open(os.path.join(HERE, 'data.json')))
SITE = 'https://meintrainingstagebuch.com'
TODAY = datetime.date.today().isoformat()
E = html.escape

def slugify(s):
    s = re.sub(r'\s*\(.*?\)', '', s).lower()
    for a, b in (('ä', 'ae'), ('ö', 'oe'), ('ü', 'ue'), ('ß', 'ss')): s = s.replace(a, b)
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')

# ---------------- Sprachen ----------------
CATS = ['Brust', 'Rücken', 'Beine', 'Po', 'Schultern', 'Arme', 'Bauch', 'Cardio']
L = {
 'de': dict(ex='uebungen', gd='ratgeber', calc='rechner', pl='trainingsplaene', app='fitness-app', nut='ernaehrung', rev='bewertungen.html', nav_rev='Bewertungen', nav_nut='Ernährung', nav_pl='Trainingspläne', nav_app='App & Vergleich', photo='Fotos', via='via Unsplash', home='/', lang='de', locale='de_DE', og='og-image.png',
   catslug={'Brust': 'brust', 'Rücken': 'ruecken', 'Beine': 'beine', 'Po': 'po', 'Schultern': 'schultern', 'Arme': 'arme', 'Bauch': 'bauch', 'Cardio': 'cardio'},
   cattitle={'Brust': 'Brustübungen', 'Rücken': 'Rückenübungen', 'Beine': 'Beinübungen', 'Po': 'Po-Übungen', 'Schultern': 'Schulterübungen', 'Arme': 'Armübungen (Bizeps & Trizeps)', 'Bauch': 'Bauchübungen', 'Cardio': 'Cardio-Übungen'},
   catintro={
     'Brust': 'Mit diesen Übungen trainierst du die Brustmuskulatur, von der oberen bis zur unteren Brust, mit Langhantel, Kurzhanteln, Kabelzug, Maschinen oder dem eigenen Körpergewicht.',
     'Rücken': 'Ein starker Rücken sorgt für eine gute Haltung und mehr Kraft bei fast allen Übungen. Hier findest du Zugübungen für Latissimus, mittleren und unteren Rücken.',
     'Beine': 'Beintraining macht stark und verbrennt viel Energie. Die Übungen trainieren Quadrizeps, Beinbeuger, Gesäß und Waden.',
     'Po': 'Die besten Übungen für einen kräftigen, runden Po: vom Hip Thrust bis zur Abduktoren-Maschine.',
     'Schultern': 'Breite, stabile Schultern: Drückübungen und Seitheben für vordere, seitliche und hintere Schulter.',
     'Arme': 'Bizeps und Trizeps gezielt trainieren, mit Kurzhanteln, Langhantel, SZ-Stange, Kabelzug und Maschinen.',
     'Bauch': 'Übungen für einen starken Rumpf: gerader und schräger Bauchmuskel, unterer Bauch und Core-Stabilität.',
     'Cardio': 'Ausdauertraining für Herz und Kreislauf, zum Aufwärmen, als Ergänzung zum Krafttraining oder zum Kalorienverbrauch.'},
   nav_ex='Übungen', nav_gd='Ratgeber', nav_calc='Rechner', nav_try='Gratis testen', home_name='Startseite', other='English',
   disclaimer='Hinweis: Keine medizinische Beratung. Training auf eigene Verantwortung – bei Schmerzen abbrechen und ärztlichen Rat einholen.',
   foot=[('/', 'Trainingstagebuch'), ('/uebungen/', 'Übungen'), ('/trainingsplaene/', 'Trainingspläne'), ('/ratgeber/', 'Ratgeber'), ('/ernaehrung/', 'Ernährung & Meal Prep'), ('/rechner/', 'Rechner'), ('/fitness-app/', 'App & Vergleich'), ('/impressum.html', 'Impressum'), ('/datenschutz.html', 'Datenschutz')],
   cta_t='Jedes Training ein bisschen stärker', cta_x='Deinen Fortschritt bei {n} verfolgen',
   cta_p='Das Trainingstagebuch zeigt dir bei jeder Übung sofort, was du letztes Mal geschafft hast, und schlägt dir das Ziel für heute vor. Über 100 Übungen mit Animation, Abzeichen und Rangliste mit Freunden.',
   cta_b='7 Tage gratis testen', cta_s='Kein Abo · kein Konto · danach einmalig 4,99 €',
   pm='Hauptmuskeln', sm='Hilfsmuskeln', eq='Ausrüstung', cat='Kategorie', none='–',
   h1_ex='{n}: Ausführung, Muskeln &amp; Tipps', intro='{n}{en} ist eine Übung für <b>{pm}</b>', intro_sm=', unterstützt von {sm}', also=' (englisch: <i>{x}</i>)',
   howto='So führst du {n} richtig aus', tips=['Bewegung kontrolliert ausführen, nicht mit Schwung arbeiten.', 'Gewicht so wählen, dass alle Wiederholungen sauber gelingen.', 'Vor dem ersten Arbeitssatz ein bis zwei leichte Aufwärmsätze.'],
   faq_h='Häufige Fragen', similar='Ähnliche {c}', all_c='Alle {c} ansehen →', guides_h='Passende Ratgeber', min='Min.', read='Min. Lesezeit',
   q_mus='Welche Muskeln trainiert {n}?', a_mus='{n} trainiert vor allem {pm}', a_mus2='. Mitbeteiligt sind {sm}.', q_eq='Was brauche ich für {n}?', a_eq='Ausrüstung: {eq}.',
   q_cardio='Wie lange sollte ich {n} machen?', a_cardio='Zum Aufwärmen 5–10 Minuten, für die Ausdauer 20–45 Minuten in lockerem Tempo.',
   q_time='Wie lange sollte ich {n} halten?', a_time='Einsteiger 3 × 15–30 Sekunden, Fortgeschrittene 3 × 45–90 Sekunden.',
   q_reps='Wie viele Sätze und Wiederholungen bei {n}?', a_reps='Für Muskelaufbau 3–4 Sätze mit 6–12 Wiederholungen, für Kraft 3–5 Sätze mit 3–6 Wiederholungen. Steigere Gewicht oder Wiederholungen von Training zu Training.',
   reps_cardio='''<h2>Dauer und Intensität</h2><table><tr><th>Ziel</th><th>Empfehlung</th></tr><tr><td>Aufwärmen</td><td>5–10 Minuten locker</td></tr><tr><td>Grundlagenausdauer</td><td>20–45 Minuten, du kannst dich noch unterhalten</td></tr><tr><td>Intervalle</td><td>z. B. 8–10 × 30 Sek. zügig, 60 Sek. locker</td></tr></table>''',
   reps_time='''<h2>Sätze und Dauer</h2><table><tr><th>Level</th><th>Empfehlung</th></tr><tr><td>Einsteiger</td><td>3 × 15–30 Sekunden</td></tr><tr><td>Fortgeschritten</td><td>3 × 45–90 Sekunden</td></tr></table><p>Steigere die Zeit schrittweise, sobald du die Position sauber halten kannst.</p>''',
   reps='''<h2>Sätze und Wiederholungen</h2><table><tr><th>Ziel</th><th>Sätze × Wdh.</th><th>Pause</th></tr><tr><td>Kraft</td><td>3–5 × 3–6</td><td>2–4 Min.</td></tr><tr><td>Muskelaufbau</td><td>3–4 × 6–12</td><td>1–2 Min.</td></tr><tr><td>Kraftausdauer</td><td>2–3 × 12–20</td><td>30–60 Sek.</td></tr></table>
<p>Dein Maximalgewicht und passende Trainingsgewichte berechnest du mit dem <a href="/rechner/1rm-rechner.html">1RM-Rechner</a>. Mehr dazu: <a href="/ratgeber/wiederholungen-kraft-muskelaufbau-ausdauer.html">Wie viele Wiederholungen für dein Ziel?</a></p>''',
   t_ex='{n} richtig ausführen – Muskeln & Tipps | Trainingstagebuch', d_ex='{n} richtig ausführen: trainierte Muskeln ({pm}), Ausrüstung, Sätze und Wiederholungen. Mit Animation und Tipps.',
   h1_cat='{t} im Gym: alle {k} Übungen im Überblick', which='Welche Übung trainiert was?', th=('Übung', 'Hauptmuskeln', 'Ausrüstung'), more_groups='Weitere Muskelgruppen',
   t_cat='{t}: {k} Übungen mit Anleitung | Trainingstagebuch', d_cat='{t} im Fitnessstudio: {k} Übungen mit Anleitung, trainierten Muskeln und Ausrüstung. ',
   h1_hub='Übungslexikon: {k} Übungen fürs Fitnessstudio', lead_hub='Alle Übungen aus dem Trainingstagebuch mit Anleitung, trainierten Muskeln, Ausrüstung und Empfehlungen für Sätze und Wiederholungen.',
   t_hub='Übungslexikon: {k} Gym-Übungen mit Anleitung | Trainingstagebuch', d_hub='{k} Übungen fürs Fitnessstudio mit Anleitung, Muskeln und Ausrüstung: Brust, Rücken, Beine, Po, Schultern, Arme, Bauch und Cardio.',
   ex_in_art='Übungen aus diesem Artikel', more_read='Weiterlesen', author='Oliver Quadt',
   h1_gd='Ratgeber: Krafttraining verstehen und besser trainieren', lead_gd='Trainingspläne, Grundlagen und Übungen: verständlich erklärt, damit du jedes Training ein bisschen stärker wirst.',
   by_group='Übungen nach Muskelgruppe', t_gd='Ratgeber Krafttraining: Trainingspläne & Tipps | Trainingstagebuch', d_gd='Krafttraining verständlich erklärt: Trainingspläne, RPE, Supersätze, Dropsätze, Satzpausen, Trainingsvolumen, Deload, Aufwärmen und Muskelaufbau ohne Zunehmen.',
   calc_links='Kostenlose Rechner',
 ),
 'en': dict(ex='en/exercises', gd='en/guides', calc='en/calculators', pl='en/workout-plans', app='en/app', nut='en/nutrition', rev='en/reviews.html', nav_rev='Reviews', nav_nut='Nutrition', nav_pl='Workout plans', nav_app='App & comparison', photo='Photos', via='via Unsplash', home='/', lang='en', locale='en_US', og='og-image-en.png',
   catslug={'Brust': 'chest', 'Rücken': 'back', 'Beine': 'legs', 'Po': 'glutes', 'Schultern': 'shoulders', 'Arme': 'arms', 'Bauch': 'abs', 'Cardio': 'cardio'},
   cattitle={'Brust': 'Chest exercises', 'Rücken': 'Back exercises', 'Beine': 'Leg exercises', 'Po': 'Glute exercises', 'Schultern': 'Shoulder exercises', 'Arme': 'Arm exercises (biceps & triceps)', 'Bauch': 'Ab exercises', 'Cardio': 'Cardio exercises'},
   catintro={
     'Brust': 'These exercises train your chest from top to bottom, with barbell, dumbbells, cables, machines or bodyweight.',
     'Rücken': 'A strong back means better posture and more strength in almost every lift. Here are pulling exercises for the lats, mid back and lower back.',
     'Beine': 'Leg training makes you strong and burns a lot of energy. These exercises train quads, hamstrings, glutes and calves.',
     'Po': 'The best exercises for strong, round glutes: from the hip thrust to the hip abduction machine.',
     'Schultern': 'Broad, stable shoulders: pressing and raises for front, side and rear delts.',
     'Arme': 'Target biceps and triceps with dumbbells, barbell, EZ bar, cables and machines.',
     'Bauch': 'Exercises for a strong core: rectus abdominis, obliques, lower abs and core stability.',
     'Cardio': 'Cardio for heart and lungs, for warming up, alongside strength training or to burn calories.'},
   nav_ex='Exercises', nav_gd='Guides', nav_calc='Calculators', nav_try='Try free', home_name='Home', other='Deutsch',
   disclaimer='Note: Not medical advice. Train at your own risk – stop if you feel pain and seek medical advice.',
   foot=[('/', 'Trainingstagebuch'), ('/en/exercises/', 'Exercises'), ('/en/workout-plans/', 'Workout plans'), ('/en/guides/', 'Guides'), ('/en/nutrition/', 'Nutrition & meal prep'), ('/en/calculators/', 'Calculators'), ('/en/app/', 'App & comparison'), ('/impressum.html', 'Imprint'), ('/datenschutz.html', 'Privacy')],
   cta_t='Get a little stronger every workout', cta_x='Track your progress on the {n}',
   cta_p='The Trainingstagebuch app shows your last set the moment you open an exercise and suggests your target for today. 100+ exercises with animations, badges and a leaderboard with friends. Works in English.',
   cta_b='Start 7-day free trial', cta_s='No subscription · no account · then a one-time €4.99',
   pm='Primary muscles', sm='Secondary muscles', eq='Equipment', cat='Category', none='–',
   h1_ex='{n}: How to, Muscles Worked &amp; Tips', intro='The {n} is an exercise for the <b>{pm}</b>', intro_sm=', assisted by the {sm}', also='',
   howto='How to do the {n}', tips=['Move with control, don\'t use momentum.', 'Pick a weight you can lift cleanly for every rep.', 'Do one or two light warm-up sets before your first working set.'],
   faq_h='FAQ', similar='Similar {c}', all_c='See all {c} →', lc=True, guides_h='Related guides', min='min', read='min read',
   q_mus='What muscles does the {n} work?', a_mus='The {n} mainly works the {pm}', a_mus2='. The {sm} assist.', q_eq='What equipment do I need for the {n}?', a_eq='Equipment: {eq}.',
   q_cardio='How long should I do the {n}?', a_cardio='5–10 minutes to warm up, 20–45 minutes at an easy pace for endurance.',
   q_time='How long should I hold the {n}?', a_time='Beginners 3 × 15–30 seconds, advanced 3 × 45–90 seconds.',
   q_reps='How many sets and reps for the {n}?', a_reps='For muscle growth 3–4 sets of 6–12 reps, for strength 3–5 sets of 3–6 reps. Add weight or reps from session to session.',
   reps_cardio='''<h2>Duration and intensity</h2><table><tr><th>Goal</th><th>Recommendation</th></tr><tr><td>Warm-up</td><td>5–10 minutes, easy</td></tr><tr><td>Base endurance</td><td>20–45 minutes, you can still talk</td></tr><tr><td>Intervals</td><td>e.g. 8–10 × 30 s fast, 60 s easy</td></tr></table>''',
   reps_time='''<h2>Sets and duration</h2><table><tr><th>Level</th><th>Recommendation</th></tr><tr><td>Beginner</td><td>3 × 15–30 seconds</td></tr><tr><td>Advanced</td><td>3 × 45–90 seconds</td></tr></table><p>Increase the time gradually once you can hold the position cleanly.</p>''',
   reps='''<h2>Sets and reps</h2><table><tr><th>Goal</th><th>Sets × reps</th><th>Rest</th></tr><tr><td>Strength</td><td>3–5 × 3–6</td><td>2–4 min</td></tr><tr><td>Muscle growth</td><td>3–4 × 6–12</td><td>1–2 min</td></tr><tr><td>Endurance</td><td>2–3 × 12–20</td><td>30–60 s</td></tr></table>
<p>Work out your max and training weights with the <a href="/en/calculators/one-rep-max-calculator.html">one rep max calculator</a>. More: <a href="/en/guides/how-many-reps.html">How many reps for your goal?</a></p>''',
   t_ex='{n}: How to Do It, Muscles Worked & Tips | Trainingstagebuch', d_ex='How to do the {n} with proper form: muscles worked ({pm}), equipment, sets and reps. With animation and tips.',
   h1_cat='{t}: all {k} gym exercises', which='Which exercise works what?', th=('Exercise', 'Primary muscles', 'Equipment'), more_groups='Other muscle groups',
   t_cat='{t}: {k} Exercises with Instructions | Trainingstagebuch', d_cat='{t} for the gym: {k} exercises with instructions, muscles worked and equipment. ',
   h1_hub='Exercise library: {k} gym exercises', lead_hub='Every exercise from the Trainingstagebuch app with instructions, muscles worked, equipment and set and rep recommendations.',
   t_hub='Exercise Library: {k} Gym Exercises with Instructions | Trainingstagebuch', d_hub='{k} gym exercises with instructions, muscles and equipment: chest, back, legs, glutes, shoulders, arms, abs and cardio.',
   ex_in_art='Exercises in this guide', more_read='Keep reading', author='Oliver Quadt',
   h1_gd='Guides: understand strength training and train smarter', lead_gd='Workout plans, basics and exercises explained simply, so you get a little stronger every workout.',
   by_group='Exercises by muscle group', t_gd='Strength Training Guides: Workout Plans & Tips | Trainingstagebuch', d_gd='Beginner, full-body and push/pull/legs workout plans, progressive overload, rep ranges and the best glute exercises.',
   calc_links='Free calculators',
 ),
}
def exname(x, l):
    n = x['name'] if l == 'de' else (D['NAME_EN'].get(x['id']) or x['name'])
    return re.sub(r'\s*\((Sekunden|seconds)\)', '', n)
def timed(x): return 'Sekunden' in x['name']
EX = D['BUILTIN']
for x in EX:
    x['slug_de'] = slugify(x['name']); x['slug_en'] = slugify(D['NAME_EN'].get(x['id']) or x['name'])
for l in L: assert len({x['slug_' + l] for x in EX}) == len(EX), 'doppelte Slugs ' + l
BYID = {x['id']: x for x in EX}
def mus(x, l):
    pm, sm, eq = M[x['id']]
    return (pm, sm, eq) if l == 'de' else (tr_en(pm), tr_en(sm), tr_en(eq))
def exurl(x, l): return f'/{L[l]["ex"]}/{x["slug_" + l]}.html'
def caturl(c, l): return f'/{L[l]["ex"]}/{L[l]["catslug"][c]}.html'
ART = {'de': ARTICLES, 'en': ARTICLES_EN}
def arturl(a, l): return f'/{L[l]["gd"]}/{a["slug"]}.html'
DE2EN = {a['de']: a for a in ARTICLES_EN}
def svg(x, size=64):
    return f'<svg class="ex" viewBox="0 0 64 64" width="{size}" height="{size}" aria-hidden="true">{D["ICONS"].get(x["icon"], D["ICONS"]["generic"])}</svg>'

CSS = '''
:root{--accent:#3987e5}*{box-sizing:border-box}
html,body{margin:0;background:#0f1012;color:#f2f3f5;font-family:-apple-system,BlinkMacSystemFont,"SF Pro Text","Segoe UI",Roboto,sans-serif;-webkit-font-smoothing:antialiased}
a{color:#7fb3f0}a:hover{color:#a9cdf6}
.w{max-width:860px;margin:0 auto;padding:0 22px}
header{position:sticky;top:0;z-index:5;background:rgba(15,16,18,.86);backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px);border-bottom:1px solid #1f2125}
header .w{max-width:1080px}.hbar{display:flex;align-items:center;justify-content:space-between;height:58px;gap:10px}
.tabs{display:flex;align-items:center;gap:4px}.tabs a{padding:7px 12px;border-radius:999px;text-decoration:none;color:#c9cdd3;font-size:14.5px;font-weight:550;white-space:nowrap}
.tabs a:hover{background:rgba(255,255,255,.08);color:#fff}.tabs a.on{background:rgba(57,135,229,.18);color:#fff}.tabs-m{display:none}
.brand{display:flex;align-items:center;gap:9px;font-weight:700;text-decoration:none;color:#f2f3f5;font-size:16px}
.brand img{width:30px;height:30px;border-radius:8px}
.btn{display:inline-flex;align-items:center;justify-content:center;height:46px;padding:0 20px;border-radius:13px;font-weight:700;font-size:16px;text-decoration:none;background:var(--accent);color:#fff!important;border:0;cursor:pointer}
.btn.sm{height:36px;padding:0 13px;font-size:14px;border-radius:10px}
.crumbs{font-size:13px;color:#8b9098;margin:22px 0 6px}.crumbs a{color:#8b9098;text-decoration:none}
h1{font-size:clamp(28px,5vw,40px);line-height:1.1;letter-spacing:-.02em;margin:6px 0 14px}
h2{font-size:22px;margin:34px 0 10px;letter-spacing:-.01em}h3{font-size:18px;margin:22px 0 8px}
p,li{line-height:1.65;color:#d3d6db;font-size:16.5px}ul{padding-left:20px}
.lead{font-size:18px;color:#c9cdd3}.meta{font-size:13px;color:#8b9098}
.hero{display:flex;gap:22px;align-items:center;margin:8px 0 8px}
.fig{flex:none;width:120px;height:120px;border-radius:26px;background:#16181b;border:1px solid #23262b;display:grid;place-items:center;color:var(--accent)}
svg.ex{display:block;overflow:visible}svg.ex .fg{fill:none;stroke:currentColor;stroke-width:4.2;stroke-linecap:round;stroke-linejoin:round}
svg.ex .hd{fill:currentColor}svg.ex .eq{fill:none;stroke:#8b9098;stroke-width:3;stroke-linecap:round;stroke-linejoin:round}svg.ex .eqf{fill:#8b9098}svg.ex .gr{stroke:#2c2f35;stroke-width:2}
.facts{display:grid;grid-template-columns:repeat(2,1fr);gap:10px;margin:18px 0}
.facts div{background:#16181b;border:1px solid #23262b;border-radius:14px;padding:12px 14px}.facts b{display:block;font-size:12px;color:#8b9098;text-transform:uppercase;letter-spacing:.06em;margin-bottom:4px;font-weight:600}
table{width:100%;border-collapse:collapse;margin:10px 0;font-size:15px}th,td{text-align:left;padding:10px 8px;border-bottom:1px solid #23262b;color:#d3d6db}th{color:#8b9098;font-weight:600;font-size:13px}
.cta{margin:34px 0;padding:24px;border-radius:22px;background:linear-gradient(180deg,rgba(57,135,229,.18),rgba(57,135,229,.05));border:1px solid rgba(57,135,229,.35)}
.cta h2{margin-top:0}.cta p{margin:0 0 16px}.cta small{display:block;margin-top:10px;color:#8b9098}
.tiles{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:10px;margin:12px 0}
.tile{display:flex;flex-direction:column;align-items:center;gap:8px;padding:14px 10px;border-radius:16px;background:#16181b;border:1px solid #23262b;text-decoration:none;color:#e7e9ec!important;text-align:center;font-size:14px;font-weight:600;line-height:1.3}
.tile svg{color:var(--accent)}.tile:hover{border-color:#3a3e45}
.cards{display:grid;gap:12px;margin:14px 0}.card{display:block;padding:18px;border-radius:16px;background:#16181b;border:1px solid #23262b;text-decoration:none}
.card b{display:block;color:#f2f3f5;font-size:17px;margin:4px 0 6px}.card span{color:#a3a8b0;font-size:15px;line-height:1.5}
details{background:#16181b;border:1px solid #23262b;border-radius:14px;padding:14px 18px;margin-bottom:10px}summary{cursor:pointer;font-weight:650}details p{margin:8px 0 0}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin:10px 0 4px}.chips a{padding:7px 12px;border-radius:99px;background:#16181b;border:1px solid #23262b;text-decoration:none;color:#d3d6db;font-size:14px}
.calc{background:#16181b;border:1px solid #23262b;border-radius:20px;padding:20px;margin:18px 0}
.calc label{display:block;font-size:13px;color:#8b9098;font-weight:600;margin:0 0 6px}
.calc input,.calc select{width:100%;height:50px;border-radius:12px;border:1px solid #2c2f35;background:#0f1012;color:#f2f3f5;font-size:20px;font-weight:700;padding:0 14px}
.row{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-bottom:12px}
.res{margin-top:16px;padding:18px;border-radius:16px;background:rgba(57,135,229,.12);border:1px solid rgba(57,135,229,.35);text-align:center}
.res .big{font-size:44px;font-weight:800;letter-spacing:-.02em;color:#fff}.res small{color:#a3a8b0}
.plates label.pl{display:inline-flex;align-items:center;gap:6px;margin:0 12px 8px 0;font-size:15px;color:#d3d6db;font-weight:600}.plates label.pl input{width:20px;height:20px}
.bar{display:flex;align-items:center;justify-content:center;gap:3px;min-height:150px;margin:10px 0}
.bar .rod{height:10px;width:70px;background:#8b9098;border-radius:3px}.bar .sl{height:22px;width:16px;background:#a3a8b0;border-radius:3px}
.bar .p{border-radius:5px;display:grid;place-items:center;font-size:11px;font-weight:800;color:#fff;writing-mode:vertical-rl}
footer{border-top:1px solid #1f2125;margin-top:50px;padding:26px 0 44px;color:#8b9098;font-size:13.5px;line-height:1.6}.flinks{display:flex;flex-wrap:wrap;gap:6px 18px}footer a{color:#a3a8b0}
html,body{overflow-x:clip}
@media(max-width:760px){.hero{flex-direction:column;align-items:flex-start}.facts{grid-template-columns:1fr}.tabs-d{display:none}
 .tabs-m{display:flex;flex-wrap:wrap;justify-content:center;gap:6px;padding:0 0 10px}.tabs-m a{background:rgba(255,255,255,.06);font-size:13.5px}}
.js .rv{opacity:0;transform:translate3d(0,40px,0);transition:opacity .8s cubic-bezier(.2,.7,.2,1),transform .8s cubic-bezier(.2,.7,.2,1)}.js .rv.in{opacity:1;transform:none}
@media (prefers-reduced-motion:reduce){.js .rv{opacity:1;transform:none;transition:none}}

.ban{position:relative;overflow:hidden;isolation:isolate;display:flex;align-items:flex-end;min-height:310px;margin:14px -22px 18px;padding:26px 22px;background:linear-gradient(160deg,#16202c,#0b0c0e)}
@media(min-width:761px){.ban{margin:16px 0 22px;border-radius:26px;min-height:360px;padding:34px}}
.ban img{position:absolute;left:0;top:-10%;width:100%;height:120%;object-fit:cover;z-index:-2}
.ban::after{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(180deg,rgba(15,16,18,.1) 0%,rgba(15,16,18,.55) 45%,rgba(15,16,18,.94) 100%)}
.ban h1{margin:0 0 10px;text-shadow:0 2px 24px rgba(0,0,0,.45)}.ban .lead{margin:0;color:#e3e6ea;max-width:620px}
.ban .bt{animation:banIn 1s cubic-bezier(.2,.7,.2,1) both}@keyframes banIn{from{opacity:0;transform:translate3d(0,28px,0)}to{opacity:1;transform:none}}
@supports (animation-timeline: view()){.ban img{animation:banPar linear both;animation-timeline:view()}@keyframes banPar{from{transform:translate3d(0,-7%,0)}to{transform:translate3d(0,7%,0)}}}
.icards{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:14px;margin:14px 0}
.icard{position:relative;display:flex;flex-direction:column;justify-content:flex-end;min-height:230px;border-radius:20px;overflow:hidden;isolation:isolate;text-decoration:none;background:linear-gradient(160deg,#1d2733,#101114);border:1px solid #23262b}
.icard img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:-2;transition:transform .8s cubic-bezier(.2,.7,.2,1)}.icard:hover img{transform:scale(1.06)}
.icard::after{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(180deg,rgba(15,16,18,0) 15%,rgba(15,16,18,.93) 85%)}
.tag{display:inline-block;padding:5px 11px;border-radius:999px;background:rgba(57,135,229,.15);color:#bcd6f5;font-size:13.5px;font-weight:600}
ul.ing{columns:2;column-gap:28px}ul.ing li{break-inside:avoid;margin:0 0 6px}@media(max-width:600px){ul.ing{columns:1}}
ol.stepsl li{margin:0 0 10px}
.days{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:12px;margin:14px 0}.day{background:#16181b;border:1px solid #23262b;border-radius:16px;padding:14px 16px}.day.prep{border-color:rgba(57,135,229,.45)}
.day h3{margin:0 0 8px;font-size:17px;display:flex;justify-content:space-between;align-items:baseline;gap:8px}.day h3 small{color:#9fb8d8;font-size:13px;font-weight:600;white-space:nowrap}.day p{margin:0 0 6px;font-size:14.5px;line-height:1.4}.day p span{display:block;font-size:11.5px;text-transform:uppercase;letter-spacing:.06em;color:#7d838c;font-weight:700}.day .pd{color:#9cc4f5;font-weight:600;font-size:13.5px}table.wk td,table.wk th{font-size:14px}table.wk small{color:#9aa0a8}
.icard.ar{padding-top:150px}.icard.ar::after{background:linear-gradient(180deg,rgba(15,16,18,0) 0,rgba(15,16,18,.15) 100px,rgba(15,16,18,.97) 185px)}
.icard div{padding:18px}.icard b{display:block;color:#fff;font-size:18px;margin:4px 0 6px}.icard span{color:#c9cdd3;font-size:14.5px;line-height:1.45}.icard .meta{color:#9fb8d8}
.feat{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:12px;margin:14px 0}
.feat>div{background:#16181b;border:1px solid #23262b;border-radius:16px;padding:16px}.feat b{display:block;color:#f2f3f5;margin:6px 0 4px}.feat span{color:#a3a8b0;font-size:15px;line-height:1.5}.feat i{font-style:normal;font-size:22px}
td.y{color:#4ade80;font-weight:700}td.n{color:#a3a8b0}
.steps{counter-reset:s;display:grid;gap:10px;margin:14px 0}.step{position:relative;padding:14px 16px 14px 56px;background:#16181b;border:1px solid #23262b;border-radius:16px}
.step::before{counter-increment:s;content:counter(s);position:absolute;left:14px;top:13px;width:28px;height:28px;border-radius:50%;background:var(--accent);color:#fff;display:grid;place-items:center;font-weight:800;font-size:14px}
.pday{margin:22px 0 6px;display:flex;align-items:baseline;gap:10px;flex-wrap:wrap}.pday small{color:#8b9098;font-weight:500;font-size:14px}
.week{display:grid;grid-template-columns:repeat(7,1fr);gap:6px;margin:12px 0}.week div{background:#16181b;border:1px solid #23262b;border-radius:12px;padding:10px 4px;text-align:center;font-size:12px;color:#8b9098}
.week div b{display:block;color:#f2f3f5;font-size:13px;margin-top:4px;line-height:1.25}.week div.on{border-color:rgba(57,135,229,.6);background:rgba(57,135,229,.12)}
@media(max-width:520px){.week{grid-template-columns:repeat(4,1fr)}}
.tw{overflow-x:auto;-webkit-overflow-scrolling:touch}
@media(max-width:760px){.facts.s{grid-template-columns:1fr 1fr}}
@media (prefers-reduced-motion:reduce){.ban .bt,.ban img{animation:none!important}}
'''

URLS = []
IMG = {
 'lex': ('https://images.unsplash.com/photo-1734630341082-0fec0e10126c', 'Jason Grant'),
 'gd': ('https://images.unsplash.com/photo-1511871893393-82e9c16b81e3', 'JESHOOTS.COM'),
 'calc': ('https://images.unsplash.com/photo-1689514226761-336eaf77e311', 'Alex Saks'),
 'plans': ('https://images.unsplash.com/photo-1758875568547-f0ac61f1c7ad', 'Vitaly Gariev'),
 'women': ('https://images.unsplash.com/photo-1758875568800-29fb434c7b17', 'Vitaly Gariev'),
 'app': ('https://images.unsplash.com/photo-1719239163994-6413670c4e9f', 'Kobe Clata'),
 'food': ('https://images.unsplash.com/photo-1543352632-5a4b24e4d2a6', 'Ella Olsson'),
 'vs': ('https://images.unsplash.com/photo-1625834317364-b32c140fd360', 'Towfiqu barbhuiya'),
 'band': ('https://images.unsplash.com/photo-1623874514711-0f321325f318', 'Samuel Girven'),
 'pl_hub': ('https://images.unsplash.com/photo-1728486145245-d4cb0c9c3470', 'Rick Barrett'),
 'pl_beg': ('https://images.unsplash.com/photo-1790094181041-add24d34ccfd', 'Stefan Vibes'),
 'pl_fb2': ('https://images.unsplash.com/photo-1517836357463-d25dfeac3438', 'Victor Freitas'),
 'pl_5x5': ('https://images.unsplash.com/photo-1574680096145-d05b474e2155', 'Sven Mieke'),
 'pl_ppl': ('https://images.unsplash.com/photo-1690731033723-ad718c6e585a', 'Shoham Avisrur'),
 'pl_ul': ('https://images.unsplash.com/photo-1604233098531-90b71b1b17a6', 'Alexander Red'),
 'c_hub': ('https://images.unsplash.com/photo-1775993703558-e7afab02b7bd', 'Palak Pitroda'),
 'c_pr': ('https://images.unsplash.com/photo-1529411081224-84ac0d0bf6ab', 'Thought Catalog'),
 'c_bmi': ('https://images.unsplash.com/photo-1522844990619-4951c40f7eda', 'i yunmai'),
 'c_bf': ('https://images.unsplash.com/photo-1523901839036-a3030662f220', 'Siora Photography'),
 'c_ff': ('https://images.unsplash.com/photo-1605296867304-46d5465a13f1', 'Anastase Maragos'),
 'c_wu': ('https://images.unsplash.com/photo-1791388891306-8bff414568d2', 'Speedy Sandy'),
 'c_wd': ('https://images.unsplash.com/photo-1646492169621-d8da8016354a', 'Benjamin Brunner'),
 'c_pl': ('https://images.unsplash.com/photo-1671321666765-f4630f7eb5f6', 'Tim Bish'),
 'a_hub': ('https://images.unsplash.com/photo-1544033527-b192daee1f5b', 'Luis Reyes'),
 'a_noabo': ('https://images.unsplash.com/photo-1607863680198-23d4b2565df0', 'Andre Taissin'),
 'a_plan': ('https://images.unsplash.com/photo-1585342565162-3704ff9b221d', 'Sebastian Pociecha'),
 'a_gym': ('https://images.unsplash.com/photo-1580983693000-5654250f64d1', 'ThisisEngineering'),
 'a_work': ('https://images.unsplash.com/photo-1652363722833-509b3aac287b', 'Michael DeMoya'),
 'a_women': ('https://images.unsplash.com/photo-1567598317136-3cd762432241', 'Benjamin Klaver'),
 'a_cycle': ('/img/app/a_cycle', 'Logan Weaver'),
 'a_food': ('/img/app/a_food', 'Abdul Raheem Kannath'),
 'a_off': ('https://images.unsplash.com/photo-1558611848-73f7eb4001a1', 'Jelmer Assink'),
 'g_rpe': ('/img/ratgeber/g_rpe', 'Victor Freitas'),
 'g_ss': ('/img/ratgeber/g_ss', 'Vitaly Gariev'),
 'g_drop': ('/img/ratgeber/g_drop', 'Şule Makaroğlu'),
 'g_wu': ('/img/ratgeber/g_wu', 'Vitaly Gariev'),
 'g_vol': ('/img/ratgeber/g_vol', 'Rick Barrett'),
 'g_recomp': ('/img/ratgeber/g_recomp', 'Ella Olsson'),
 'g_deload': ('/img/ratgeber/g_deload', 'Joachim Schnürle'),
 'g_rest': ('/img/ratgeber/g_rest', 'William Warby'),
 'g_bench': ('https://images.unsplash.com/photo-1793393448086-002623ad08be', 'Aiden Craver'),
 'w_erdbeer': ('https://images.unsplash.com/photo-1579954115545-a95591f28bfc', 'Sebastian Coman Photography'),
 'f_bowl': ('/img/ernaehrung/f_bowl', 'MealPro'),
 'f_chili': ('/img/ernaehrung/f_chili', 'Svitlana'),
 'f_oats': ('/img/ernaehrung/f_oats', 'Alisha Hieb'),
 'f_curry': ('/img/ernaehrung/f_curry', 'Abdelrahman Muhammed'),
 'f_bolo': ('/img/ernaehrung/f_bolo', 'Frédéric Dupont'),
 'f_lachs': ('/img/ernaehrung/f_lachs', 'Christine Siracusa'),
 'f_pancake': ('/img/ernaehrung/f_pancake', 'nikldn'),
 'f_salat': ('/img/ernaehrung/f_salat', 'Gloria'),
 'f_eggs': ('/img/ernaehrung/f_eggs', 'Kaitlyn Chow'),
 'f_burrito': ('/img/ernaehrung/f_burrito', 'joe boshra'),
 'f_hub': ('/img/ernaehrung/f_hub', 'Karsten Winegeart'),
 'f_guide': ('/img/ernaehrung/f_guide', 'Kevin Wang'),
 'f_muscle': ('/img/ernaehrung/f_muscle', 'amirali mirhashemian'),
 'f_diet': ('/img/ernaehrung/f_diet', 'Anna Pelzer'),
 'q_hub': ('/img/ernaehrung/q_hub', 'Or Hakim'),
 'q_shake': ('/img/ernaehrung/q_shake', 'Elena Leya'),
 'q_skyr': ('/img/ernaehrung/q_skyr', 'Shayna Douglas'),
 'q_toast': ('/img/ernaehrung/q_toast', 'Monaz Hastam'),
 'q_wrap': ('/img/ernaehrung/q_wrap', 'Cymo Tome'),
 'q_egg': ('/img/ernaehrung/q_egg', 'David Marquez'),
 'q_pasta': ('/img/ernaehrung/q_pasta', 'Snappr'),
 'q_quark': ('/img/ernaehrung/q_quark', 'Elena Leya'),
 'q_porr': ('/img/ernaehrung/q_porr', 'Dimitris Asproloupos'),
 'r_rice': ('/img/ernaehrung/r_rice', 'Christopher Alvarenga'),
 'r_pot': ('/img/ernaehrung/r_pot', 'Egidijus Bielskis'),
 'r_curry': ('/img/ernaehrung/r_curry', 'Tricia Timney'),
 'r_kakao': ('/img/ernaehrung/r_kakao', 'Yi Mun Loo'),
 'r_omel': ('/img/ernaehrung/r_omel', 'Amin Zabardast'),
 'r_greek': ('/img/ernaehrung/r_greek', 'Teo Zac'),
 'r_smoothie': ('/img/ernaehrung/r_smoothie', 'Eiliv Aceron'),
 'r_lachs': ('/img/ernaehrung/r_lachs', 'Konstantinos Papadopoulos'),
 's_balls': ('/img/ernaehrung/s_balls', 'AnaCristina Smith'),
 's_apple': ('/img/ernaehrung/s_apple', 'Aasiya Khan'),
 's_griess': ('/img/ernaehrung/s_griess', 'Ellie Ellien'),
}
# Titelbild je Ratgeber (Schlüssel = deutscher Slug)
ART_IMG = {'trainingstagebuch-fuehren': 'gd', 'progressive-ueberlastung': 'pl_5x5', 'wiederholungen-kraft-muskelaufbau-ausdauer': 'c_ff',
 'ganzkoerpertraining-2x-pro-woche': 'pl_fb2', 'trainingsplan-anfaenger-fitnessstudio': 'pl_beg', 'po-training-beste-uebungen': 'women',
 'plateau-ueberwinden': 'pl_hub', 'push-pull-beine-split': 'pl_ppl', 'muskelkater-was-hilft': 'c_wu',
 'rpe-rir-erklaert': 'g_rpe', 'supersaetze': 'g_ss', 'dropsaetze': 'g_drop', 'aufwaermen-krafttraining': 'g_wu',
 'saetze-pro-muskel-pro-woche': 'g_vol', 'muskelaufbau-ohne-zunehmen': 'g_recomp', 'deload-entlastungswoche': 'g_deload', 'satzpause-wie-lange': 'g_rest',
 'oberkoerper-unterkoerper-split': 'pl_ul', 'bankdruecken-steigern': 'g_bench'}
def aimg(a): return ART_IMG.get(a.get('de', a['slug']))
def iu(k, w=1400):
    if IMG[k][0].startswith('/'): return f'{IMG[k][0]}-{800 if w <= 800 else 1400}.jpg'  # selbst gehostet, Markenzeichen weichgezeichnet
    return IMG[k][0] + f'?auto=format&fit=crop&w={w}&q=70'
def ogu(k): return (SITE + IMG[k][0] + '-og.jpg') if IMG[k][0].startswith('/') else IMG[k][0] + '?auto=format&fit=crop&w=1200&h=630&q=75'
def banner(k, h1, lead, meta=''):
    return f'''<div class="ban"><img src="{iu(k)}" alt="" fetchpriority="high" onerror="this.remove()"><div class="bt">{f'<p class="meta" style="color:#c9cdd3;margin:0 0 6px">{meta}</p>' if meta else ''}<h1>{h1}</h1><p class="lead">{lead}</p></div></div>'''
def icard(k, href, title, text, meta='', cls=''):
    return f'<a class="icard{cls}" href="{href}"><img src="{iu(k, 800)}" alt="" loading="lazy" onerror="this.remove()"><div><span class="meta">{meta}</span><b>{title}</b><span>{text}</span></div></a>'
def page(l, path, title, desc, body, ld=None, crumbs=None, og_type='website', alt=None, script='', credit=(), ogimg=None):
    T = L[l]; url = SITE + '/' + path.replace('index.html', '')
    lds = [ld] if isinstance(ld, dict) else list(ld or [])
    if crumbs:
        lds.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + u} for i, (n, u) in enumerate(crumbs)]})
        body = '<div class="crumbs">' + ' › '.join(f'<a href="{u}">{E(n)}</a>' for n, u in crumbs[:-1]) + ' › ' + E(crumbs[-1][0]) + '</div>' + body
    ldh = ''.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in lds)
    hre = ''; sw = ''
    if alt:
        other = 'en' if l == 'de' else 'de'; urls = {l: url, other: SITE + alt.replace('index.html', '')}
        hre = ''.join(f'<link rel="alternate" hreflang="{k}" href="{v}">' for k, v in urls.items()) + f'<link rel="alternate" hreflang="x-default" href="{urls["de"]}">'
        sw = f'<a href="{alt.replace("index.html", "")}" hreflang="{other}">{T["other"]}</a>'
    exhub, gdhub, calchub = f'/{T["ex"]}/', f'/{T["gd"]}/', f'/{T["calc"]}/'
    cur = '/' + path
    tabs = ''.join(f'<a href="{u}"{" class=on" if cur.startswith(u) else ""}>{n}</a>' for u, n in [(exhub, T['nav_ex']), (f'/{T["pl"]}/', T['nav_pl']), (gdhub, T['nav_gd']), (f'/{T["nut"]}/', T['nav_nut']), (calchub, T['nav_calc']), (f'/{T["rev"]}', T['nav_rev'])])
    cr = list(dict.fromkeys(IMG[k][1] for k in credit))
    crh = f'<p style="margin:10px 0 0;font-size:12.5px;color:#6f747c">{T["photo"]}: {E(", ".join(cr))} {T["via"]}</p>' if cr else ''
    doc = f'''<!DOCTYPE html>
<html lang="{T["lang"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{url}">{hre}
<meta name="robots" content="index,follow">
<meta property="og:type" content="{og_type}"><meta property="og:locale" content="{T["locale"]}"><meta property="og:site_name" content="Trainingstagebuch">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{url}">
<meta property="og:image" content="{ogimg or (SITE + '/' + T["og"])}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.ico" sizes="any"><link rel="icon" type="image/png" sizes="48x48" href="/favicon-48.png"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta name="theme-color" content="#0f1012">
<style>{CSS}</style>
{ldh}
</head>
<body>
<header><div class="w">
  <div class="hbar"><a class="brand" href="/"><img src="/apple-touch-icon.png" alt="">Trainingstagebuch</a>
  <nav class="tabs tabs-d">{tabs}{sw}</nav><a class="btn sm" href="/app.html">{T["nav_try"]}</a></div>
  <nav class="tabs tabs-m">{tabs}{sw}</nav>
</div></header>
<main class="w">
{body}
</main>
<footer><div class="w">
<p style="margin:0 0 10px;font-size:13px;color:#8b9098">{T["disclaimer"]}</p>
<div class="flinks">{"".join(f'<a href="{u}">{E(n)}</a>' for u, n in T["foot"])}</div>{crh}
</div></footer>
<script>document.documentElement.classList.add('js');(function(){{var els=document.querySelectorAll('main .card,main .tile,main .cta,main .calc,main details,main table,main .icard,main .feat>div,main .step,main h2');
if(!('IntersectionObserver' in window))return;els.forEach(function(e){{e.classList.add('rv');var p=e.parentNode,i=[].indexOf.call(p.children,e);if(p.children.length>1&&!/H2|TABLE|DETAILS/.test(e.tagName))e.style.transitionDelay=(i%4)*70+'ms'}});var io=new IntersectionObserver(function(es){{es.forEach(function(e){{e.target.classList.toggle('in',e.isIntersecting)}})}},{{threshold:.08}});els.forEach(function(e){{io.observe(e)}})}})();</script>
{script}
</body>
</html>
'''
    full = os.path.join(ROOT, path); os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, 'w').write(doc); URLS.append(url)

def cta(l, name=None):
    T = L[l]; t = T['cta_x'].format(n=E(name)) if name else T['cta_t']
    return f'<div class="cta"><h2>{t}</h2><p>{T["cta_p"]}</p><a class="btn" href="/app.html">{T["cta_b"]}</a><small>{T["cta_s"]}</small></div>'
def card(a, l):
    T = L[l]
    if aimg(a): return icard(aimg(a), arturl(a, l), E(a['title']), E(a['desc']), f'{E(a["cat"])} · {a["min"]} {T["min"]}', ' ar')
    return f'<a class="card" href="{arturl(a, l)}"><span class="meta">{E(a["cat"])} · {a["min"]} {T["min"]}</span><b>{E(a["title"])}</b><span>{E(a["desc"])}</span></a>'
def tile(x, l): return f'<a class="tile" href="{exurl(x, l)}">{svg(x, 48)}{E(exname(x, l))}</a>'
def linkify(body, l):
    def r(m):
        i, _, t = m.group(1).partition('|'); x = BYID[i]; return f'<a href="{exurl(x, l)}">{E(t or exname(x, l))}</a>'
    return re.sub(r'\[\[([a-z]+(?:\|[^\]]+)?)\]\]', r, body)

# ---------------- Rechner ----------------
CALC_JS = r'''<script>
(function(){
var LANG=document.documentElement.lang, de=LANG==='de';
function num(v){return parseFloat(String(v).replace(',','.'))}
function fmt(n){var r=Math.round(n*2)/2;return de?String(r).replace('.',','):String(r)}
function fx(n){var r=Math.round(n*100)/100;return de?String(r).replace('.',','):String(r)}
var orm=document.getElementById('orm');
if(orm){
  var w=document.getElementById('w'),r=document.getElementById('r'),out=document.getElementById('out'),tb=document.getElementById('tb'),gl=document.getElementById('goals');
  var P=[[100,1],[95,2],[90,4],[85,6],[80,8],[75,10],[70,12],[65,15],[60,20],[55,24],[50,30]];
  function calc(){
    var W=num(w.value),R=Math.round(num(r.value));
    if(!(W>0)||!(R>=1)||R>30){out.innerHTML='<small>'+(de?'Gewicht und Wiederholungen (1–30) eingeben':'Enter weight and reps (1–30)')+'</small>';tb.innerHTML='';gl.innerHTML='';return}
    var m=R===1?W:(W*(1+R/30)+(R<37?W*36/(37-R):W*(1+R/30)))/2;
    out.innerHTML='<div class="big">'+fmt(m)+' kg</div><small>'+(de?'geschätztes Maximalgewicht (1RM)':'estimated one rep max (1RM)')+'</small>';
    tb.innerHTML='<tr><th>%</th><th>'+(de?'Gewicht':'Weight')+'</th><th>'+(de?'ca. Wiederholungen':'approx. reps')+'</th></tr>'+P.map(function(p){return '<tr><td>'+p[0]+' %</td><td><b>'+fmt(m*p[0]/100)+' kg</b></td><td>'+p[1]+'</td></tr>'}).join('');
    var G=de?[['Kraft (3–5 Wdh.)',.85,.9],['Muskelaufbau (6–12 Wdh.)',.7,.8],['Kraftausdauer (12–20 Wdh.)',.55,.65]]:[['Strength (3–5 reps)',.85,.9],['Muscle growth (6–12 reps)',.7,.8],['Endurance (12–20 reps)',.55,.65]];
    gl.innerHTML=G.map(function(g){return '<tr><td>'+g[0]+'</td><td><b>'+fmt(m*g[1])+'–'+fmt(m*g[2])+' kg</b></td></tr>'}).join('');
  }
  w.oninput=r.oninput=calc;calc();
}
var pc=document.getElementById('pc');
if(pc){
  var t=document.getElementById('t'),b=document.getElementById('b'),o=document.getElementById('pout'),bar=document.getElementById('bar');
  var C={25:'#d94040',20:'#3a6fd8',15:'#e0b020',10:'#2f9e5a',5:'#e8e8e8',2.5:'#d94040',1.25:'#9aa0a8',0.5:'#9aa0a8'};
  function calc2(){
    var T=num(t.value),B=num(b.value),av=[].slice.call(document.querySelectorAll('.plates input:checked')).map(function(i){return num(i.value)}).sort(function(a,b){return b-a});
    if(!(T>0)){o.innerHTML='';bar.innerHTML='';return}
    if(T<B){o.innerHTML='<small>'+(de?'Das Zielgewicht ist leichter als die Stange.':'Target is lighter than the bar.')+'</small>';bar.innerHTML='';return}
    var side=(T-B)/2,rest=side,use=[];
    av.forEach(function(p){while(rest>=p-1e-9){use.push(p);rest=Math.round((rest-p)*1000)/1000}});
    var got=B+2*(side-rest);
    var cnt={};use.forEach(function(p){cnt[p]=(cnt[p]||0)+1});
    var list=Object.keys(cnt).sort(function(a,b){return b-a}).map(function(p){return cnt[p]+' × '+fx(+p)+' kg'}).join(' + ');
    o.innerHTML='<div class="big" style="font-size:26px">'+(list||(de?'keine Scheiben':'no plates'))+'</div><small>'+(de?'pro Seite':'per side')+(rest>0?' · '+(de?'erreichbar: ':'closest: ')+fx(got)+' kg':' · '+(de?'genau ':'exactly ')+fx(got)+' kg')+'</small>';
    var h=function(p){return 50+p*4}, side_html=use.map(function(p){return '<div class="p" style="height:'+h(p)+'px;width:'+(p>=10?22:16)+'px;background:'+C[p]+(p==5?';color:#222':'')+'">'+fx(p)+'</div>'});
    bar.innerHTML=side_html.slice().reverse().join('')+'<div class="sl"></div><div class="rod"></div><div class="sl"></div>'+side_html.join('');
  }
  [t,b].forEach(function(e){e.oninput=calc2});[].forEach.call(document.querySelectorAll('.plates input'),function(e){e.onchange=calc2});calc2();
}
})();
</script>'''

CALC = {
 'de': dict(
  orm_path='rechner/1rm-rechner.html', pl_path='rechner/scheiben-rechner.html', hub='rechner/index.html',
  orm_t='1RM-Rechner: Maximalgewicht berechnen (kostenlos) | Trainingstagebuch',
  orm_d='Kostenloser 1RM-Rechner: Berechne dein Maximalgewicht aus Gewicht und Wiederholungen und erhalte Trainingsgewichte für Kraft, Muskelaufbau und Ausdauer.',
  orm_h1='1RM-Rechner: Wie viel schaffst du maximal?',
  orm_lead='Gib ein, wie viel Gewicht du wie oft geschafft hast. Der Rechner schätzt dein Maximalgewicht für eine Wiederholung (1RM) und zeigt dir passende Trainingsgewichte.',
  w='Gewicht (kg)', r='Wiederholungen', pct='Prozent vom Maximalgewicht', goals='Trainingsgewichte für dein Ziel',
  orm_text='''<h2>Was ist das 1RM?</h2><p>Das 1RM (One-Repetition Maximum) ist das Gewicht, das du bei einer Übung genau einmal sauber bewegen kannst. Statt es riskant auszutesten, schätzt du es aus einem Satz mit mehreren Wiederholungen.</p>
<h2>Wie genau ist der Rechner?</h2><p>Der Rechner nutzt den Mittelwert der bekannten Formeln von Epley und Brzycki. Am genauesten ist das Ergebnis bei 2–10 Wiederholungen. Bei sehr hohen Wiederholungszahlen wird die Schätzung ungenauer.</p>
<h2>Wofür brauche ich mein 1RM?</h2><p>Viele Trainingspläne geben Gewichte in Prozent vom Maximalgewicht an, z. B. 5 × 5 mit 80 %. Mit der Tabelle oben siehst du sofort, welches Gewicht das für dich ist. Mehr zu den Bereichen: <a href="/ratgeber/wiederholungen-kraft-muskelaufbau-ausdauer.html">Wie viele Wiederholungen für Kraft, Muskelaufbau oder Ausdauer</a>.</p>''',
  faq=[('Wie berechne ich mein Maximalgewicht?', 'Nimm einen Satz, den du bis kurz vor dem Muskelversagen trainiert hast, und gib Gewicht und Wiederholungen in den Rechner ein. Er schätzt daraus dein 1RM mit den Formeln von Epley und Brzycki.'),
       ('Sollte ich mein 1RM wirklich testen?', 'Für die meisten ist das nicht nötig. Eine Schätzung aus 3–8 Wiederholungen ist sicherer und reicht für die Trainingsplanung völlig aus.')],
  pl_t='Scheiben-Rechner: Welche Hantelscheiben auf die Stange? | Trainingstagebuch',
  pl_d='Kostenloser Scheiben-Rechner: Gib dein Zielgewicht ein und sieh sofort, welche Hantelscheiben du pro Seite auf die Langhantel packen musst.',
  pl_h1='Scheiben-Rechner: Welche Scheiben auf die Stange?',
  pl_lead='Zielgewicht eingeben, Stange wählen und sofort sehen, welche Hantelscheiben pro Seite drauf müssen, ohne Kopfrechnen zwischen den Sätzen.',
  target='Zielgewicht (kg)', barl='Stange', bars=[('20', 'Langhantel 20 kg'), ('15', 'Frauenstange 15 kg'), ('10', 'SZ-Stange 10 kg'), ('7', 'SZ-Stange 7 kg'), ('0', 'ohne Stange')], avail='Verfügbare Scheiben',
  pl_text='''<h2>So funktioniert der Scheiben-Rechner</h2><p>Vom Zielgewicht wird das Gewicht der Stange abgezogen, der Rest wird gleichmäßig auf beide Seiten verteilt, mit möglichst wenigen und großen Scheiben. Fehlen dir bestimmte Scheiben im Studio, nimm sie einfach aus der Auswahl.</p>
<h2>Wie schwer ist eine Langhantelstange?</h2><p>Eine olympische Langhantel wiegt 20 kg, die Frauenstange 15 kg. SZ-Stangen wiegen meist 7–10 kg, kurze Stangen oft nur 5–10 kg. Im Zweifel steht das Gewicht auf der Stange oder du fragst im Studio nach.</p>''',
  faq2=[('Wie viele Scheiben brauche ich für 100 kg?', 'Mit einer 20-kg-Stange kommen pro Seite 40 kg drauf, z. B. 1 × 25 kg + 1 × 15 kg oder 2 × 20 kg.'),
        ('Zählen die Verschlüsse mit?', 'Normale Federverschlüsse wiegen kaum etwas und werden meist nicht mitgezählt. Wettkampfverschlüsse wiegen je 2,5 kg.')],
  hub_t='Kostenlose Fitness-Rechner: 1RM & Hantelscheiben | Trainingstagebuch', hub_d='Kostenlose Rechner fürs Krafttraining: 1RM-Rechner für dein Maximalgewicht und Scheiben-Rechner für die Langhantel.',
  hub_h1='Kostenlose Rechner fürs Krafttraining', hub_lead='Schnelle Helfer fürs Gym, kostenlos und ohne Anmeldung.',
  orm_card='Berechne dein Maximalgewicht und passende Trainingsgewichte aus einem Satz.', pl_card='Welche Hantelscheiben pro Seite? Sofort ausgerechnet.', orm_name='1RM-Rechner', pl_name='Scheiben-Rechner', tools='Rechner',
 ),
 'en': dict(
  orm_path='en/calculators/one-rep-max-calculator.html', pl_path='en/calculators/plate-calculator.html', hub='en/calculators/index.html',
  orm_t='One Rep Max Calculator (1RM): Free & Instant | Trainingstagebuch',
  orm_d='Free one rep max calculator: estimate your 1RM from weight and reps and get training weights for strength, muscle growth and endurance.',
  orm_h1='One Rep Max Calculator: How Much Can You Lift?',
  orm_lead='Enter how much weight you lifted for how many reps. The calculator estimates your one rep max (1RM) and shows matching training weights.',
  w='Weight (kg)', r='Reps', pct='Percentage of your max', goals='Training weights for your goal',
  orm_text='''<h2>What is a one rep max?</h2><p>Your 1RM (one-repetition maximum) is the weight you can lift exactly once with good form. Instead of testing it, which is risky, you can estimate it from a set of several reps.</p>
<h2>How accurate is it?</h2><p>The calculator averages the well-known Epley and Brzycki formulas. It is most accurate for 2–10 reps and less precise for very high rep counts.</p>
<h2>Why do I need my 1RM?</h2><p>Many programs prescribe weights as a percentage of your max, e.g. 5 × 5 at 80%. The table above shows you that weight instantly. More on rep ranges: <a href="/en/guides/how-many-reps.html">how many reps for strength, muscle or endurance</a>.</p>''',
  faq=[('How do I calculate my one rep max?', 'Take a set you did close to failure and enter the weight and reps. The calculator estimates your 1RM with the Epley and Brzycki formulas.'),
       ('Should I actually test my 1RM?', 'For most people it is not necessary. An estimate from 3–8 reps is safer and good enough for planning your training.')],
  pl_t='Plate Calculator: Which Plates Go on the Barbell? | Trainingstagebuch',
  pl_d='Free barbell plate calculator: enter your target weight and instantly see which plates to load on each side of the bar.',
  pl_h1='Plate Calculator: Which Plates Go on the Bar?',
  pl_lead='Enter your target weight, choose your bar and instantly see which plates go on each side, no mental math between sets.',
  target='Target weight (kg)', barl='Bar', bars=[('20', 'Olympic bar 20 kg'), ('15', "Women's bar 15 kg"), ('10', 'EZ bar 10 kg'), ('7', 'EZ bar 7 kg'), ('0', 'no bar')], avail='Available plates',
  pl_text='''<h2>How the plate calculator works</h2><p>The bar weight is subtracted from your target and the rest is split evenly across both sides, using as few and as large plates as possible. If your gym lacks certain plates, just untick them.</p>
<h2>How much does a barbell weigh?</h2><p>An Olympic barbell weighs 20 kg, a women's bar 15 kg. EZ bars usually weigh 7–10 kg. If in doubt, the weight is printed on the bar or ask at your gym.</p>''',
  faq2=[('What plates do I need for 100 kg?', 'With a 20 kg bar you need 40 kg per side, e.g. 1 × 25 kg + 1 × 15 kg, or 2 × 20 kg.'),
        ('Do collars count?', 'Regular spring collars weigh next to nothing and usually are not counted. Competition collars weigh 2.5 kg each.')],
  hub_t='Free Fitness Calculators: 1RM & Barbell Plates | Trainingstagebuch', hub_d='Free strength training calculators: one rep max calculator and barbell plate calculator.',
  hub_h1='Free strength training calculators', hub_lead='Quick gym helpers, free and without sign-up.',
  orm_card='Estimate your max and training weights from one set.', pl_card='Which plates on each side? Calculated instantly.', orm_name='One rep max calculator', pl_name='Plate calculator', tools='Calculators',
 ),
}

def faqld(f): return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in f]}
def faqhtml(l, f): return f'<h2>{L[l]["faq_h"]}</h2>' + ''.join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in f)
def app_ld(name, url, desc): return {"@context": "https://schema.org", "@type": "WebApplication", "name": name, "url": url, "description": desc, "applicationCategory": "HealthApplication", "operatingSystem": "Web", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"}}

def other(l): return 'en' if l == 'de' else 'de'

for l in ('de', 'en'):
    T = L[l]; C = CALC[l]; O = CALC[other(l)]
    home = (T['home_name'], '/')
    # ----- Übungsseiten -----
    for x in EX:
        nm = exname(x, l); pm, sm, eq = mus(x, l); c = x['cat']
        enn = T['also'].format(x=E(exname(x, 'en'))) if l == 'de' and exname(x, 'en').lower() != nm.lower() else ''
        intro = T['intro'].format(n=E(nm), en=enn, pm=E(pm)) + (T['intro_sm'].format(sm=E(sm)) if sm != '–' else '') + '.'
        desc_txt = D['DESC'].get(x['id'], '') if l == 'de' else D['DESC_EN'].get(x['id'], '')
        rel = [y for y in EX if y['cat'] == c and y['id'] != x['id']][:9]
        arts_de = [a for a in ARTICLES if f'[[{x["id"]}' in a['body']][:3] or [a for a in ARTICLES if a['slug'] in ('progressive-ueberlastung', 'trainingstagebuch-fuehren')]
        arts = arts_de if l == 'de' else [DE2EN[a['slug']] for a in arts_de if a['slug'] in DE2EN]
        faq = [(T['q_mus'].format(n=nm), T['a_mus'].format(n=nm, pm=pm) + (T['a_mus2'].format(sm=sm) if sm != '–' else '.')), (T['q_eq'].format(n=nm), T['a_eq'].format(eq=eq))]
        if c == 'Cardio': faq.append((T['q_cardio'].format(n=nm), T['a_cardio'])); reps = T['reps_cardio']
        elif timed(x): faq.append((T['q_time'].format(n=nm), T['a_time'])); reps = T['reps_time']
        else: faq.append((T['q_reps'].format(n=nm), T['a_reps'])); reps = T['reps']
        ct = T['cattitle'][c]
        body = f'''<div class="hero"><div class="fig">{svg(x, 92)}</div><div><h1>{T["h1_ex"].format(n=E(nm))}</h1><p class="lead" style="margin:0">{intro}</p></div></div>
<div class="facts"><div><b>{T["pm"]}</b>{E(pm)}</div><div><b>{T["sm"]}</b>{E(sm)}</div><div><b>{T["eq"]}</b>{E(eq)}</div><div><b>{T["cat"]}</b><a href="{caturl(c, l)}">{E(ct)}</a></div></div>
<h2>{T["howto"].format(n=E(nm))}</h2><p>{E(desc_txt)}</p><ul>{"".join(f"<li>{E(t)}</li>" for t in T["tips"])}</ul>
{reps}{cta(l, nm)}{faqhtml(l, faq)}
<h2>{T["similar"].format(c=E(ct[0].lower() + ct[1:] if T.get('lc') else ct))}</h2><div class="tiles">{"".join(tile(y, l) for y in rel)}</div>
<p><a href="{caturl(c, l)}">{T["all_c"].format(c=E(ct[0].lower() + ct[1:] if T.get('lc') else ct))}</a></p>''' + (f'<h2>{T["guides_h"]}</h2><div class="icards">' + ''.join(card(a, l) for a in arts) + '</div>' if arts else '')
        page(l, exurl(x, l)[1:], T['t_ex'].format(n=nm), T['d_ex'].format(n=nm, pm=pm)[:158], body, faqld(faq),
             [home, (T['nav_ex'], f'/{T["ex"]}/'), (ct, caturl(c, l)), (nm, exurl(x, l))], alt=exurl(x, other(l)), credit=[aimg(a) for a in arts])
    # ----- Kategorien -----
    for c in CATS:
        xs = [x for x in EX if x['cat'] == c]; t = T['cattitle'][c]
        rows = ''.join(f'<tr><td><a href="{exurl(x, l)}">{E(exname(x, l))}</a></td><td>{E(mus(x, l)[0])}</td><td>{E(mus(x, l)[2])}</td></tr>' for x in xs)
        body = f'''<h1>{E(T["h1_cat"].format(t=t, k=len(xs)))}</h1><p class="lead">{E(T["catintro"][c])}</p><div class="tiles">{"".join(tile(x, l) for x in xs)}</div>
<h2>{T["which"]}</h2><table><tr>{"".join(f"<th>{h}</th>" for h in T["th"])}</tr>{rows}</table>{cta(l)}
<h2>{T["more_groups"]}</h2><div class="chips">{"".join(f'<a href="{caturl(c2, l)}">{E(T["cattitle"][c2])}</a>' for c2 in CATS if c2 != c)}</div>'''
        ld = {"@context": "https://schema.org", "@type": "ItemList", "name": t, "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": SITE + exurl(x, l), "name": exname(x, l)} for i, x in enumerate(xs)]}
        page(l, caturl(c, l)[1:], T['t_cat'].format(t=t, k=len(xs)), (T['d_cat'].format(t=t, k=len(xs)) + T['catintro'][c])[:158], body, ld,
             [home, (T['nav_ex'], f'/{T["ex"]}/'), (t, caturl(c, l))], alt=caturl(c, other(l)))
    # ----- Lexikon-Übersicht -----
    body = banner('lex', E(T["h1_hub"].format(k=len(EX))), T["lead_hub"]) + '<div class="chips">' + ''.join(f'<a href="{caturl(c, l)}">{E(T["cattitle"][c])}</a>' for c in CATS) + '</div>'
    for c in CATS:
        body += f'<h2><a href="{caturl(c, l)}" style="color:inherit;text-decoration:none">{E(T["cattitle"][c])}</a></h2><div class="tiles">' + ''.join(tile(x, l) for x in EX if x['cat'] == c) + '</div>'
    body += cta(l)
    page(l, f'{T["ex"]}/index.html', T['t_hub'].format(k=len(EX)), T['d_hub'].format(k=len(EX)), body, None, [home, (T['nav_ex'], f'/{T["ex"]}/')], alt=f'/{L[other(l)]["ex"]}/index.html', credit=['lex'])
    # ----- Ratgeber -----
    for a in ART[l]:
        _i = ART[l].index(a); _n = len(ART[l]); others = [ART[l][(_i + k) % _n] for k in (1, 2, 3)]
        ids = re.findall(r'\[\[([a-z]+)', a['body']); exs = list(dict.fromkeys(ids))[:8]
        head = banner(aimg(a), E(a["title"]), E(a["desc"]), f'{E(a["cat"])} · {a["min"]} {T["read"]}') if aimg(a) else f'''<p class="meta">{E(a["cat"])} · {a["min"]} {T["read"]}</p><h1>{E(a["title"])}</h1><p class="lead">{E(a["desc"])}</p>'''
        body = f'''{head}
{linkify(a["body"], l)}{cta(l)}''' + (f'<h2>{T["ex_in_art"]}</h2><div class="tiles">' + ''.join(tile(BYID[i], l) for i in exs) + '</div>' if exs else '') + \
            f'<h2>{T["more_read"]}</h2><div class="icards">' + ''.join(card(b, l) for b in others) + '</div>'
        ld = {"@context": "https://schema.org", "@type": "Article", "headline": a['title'], "description": a['desc'], "inLanguage": l,
              "author": {"@type": "Person", "name": T['author']}, "publisher": {"@type": "Organization", "name": "Trainingstagebuch", "logo": {"@type": "ImageObject", "url": SITE + '/icon-512.png'}},
              "image": ogu(aimg(a)), "datePublished": a.get('date', '2026-12-01'), "dateModified": TODAY, "mainEntityOfPage": SITE + arturl(a, l)}
        if l == 'de': alt = arturl(next((b for b in ARTICLES_EN if b['de'] == a['slug'])), 'en') if a['slug'] in DE2EN else None
        else: alt = f'/ratgeber/{a["de"]}.html'
        page(l, arturl(a, l)[1:], a['title'] + ' | Trainingstagebuch', a['desc'], body, ld, [home, (T['nav_gd'], f'/{T["gd"]}/'), (a['title'], arturl(a, l))], 'article', alt=alt, credit=[aimg(a)] + [aimg(b) for b in others], ogimg=ogu(aimg(a)))
    body = banner('gd', T["h1_gd"], T["lead_gd"]) + '<div class="icards">' + ''.join(card(a, l) for a in sorted(ART[l], key=lambda a: a.get('date', '2026-12-01'), reverse=True)) + '</div>' + \
        f'<h2>{T["calc_links"]}</h2><div class="chips"><a href="/{C["orm_path"]}">{C["orm_name"]}</a><a href="/{C["pl_path"]}">{C["pl_name"]}</a><a href="/{T["calc"]}/">{T["nav_calc"]} →</a></div><h2>{T["nav_pl"]}</h2><div class="chips"><a href="/{T["pl"]}/">{T["nav_pl"]} →</a></div>' + \
        f'<h2>{T["by_group"]}</h2><div class="chips">' + ''.join(f'<a href="{caturl(c, l)}">{E(T["cattitle"][c])}</a>' for c in CATS) + '</div>' + cta(l)
    page(l, f'{T["gd"]}/index.html', T['t_gd'], T['d_gd'], body, None, [home, (T['nav_gd'], f'/{T["gd"]}/')], alt=f'/{L[other(l)]["gd"]}/index.html', credit=['gd'] + [aimg(a) for a in ART[l]])
    # ----- Rechner -----
    body = banner('calc', C["orm_h1"], C["orm_lead"]) + f'''
<div class="calc" id="orm"><div class="row"><div><label for="w">{C["w"]}</label><input id="w" type="number" inputmode="decimal" min="1" step="0.5" value="80"></div><div><label for="r">{C["r"]}</label><input id="r" type="number" inputmode="numeric" min="1" max="30" value="8"></div></div>
<div class="res" id="out"></div></div>
<h2>{C["goals"]}</h2><table id="goals"></table><h2>{C["pct"]}</h2><table id="tb"></table>
{cta(l)}{C["orm_text"]}{faqhtml(l, C["faq"])}
<h2>{T["calc_links"]}</h2><div class="chips"><a href="/{C["pl_path"]}">{C["pl_name"]}</a><a href="/{T["calc"]}/">{T["nav_calc"]} →</a><a href="/{T["ex"]}/">{T["nav_ex"]}</a></div>'''
    page(l, C['orm_path'], C['orm_t'], C['orm_d'], body, [faqld(C['faq']), app_ld(C['orm_name'], SITE + '/' + C['orm_path'], C['orm_d'])],
         [home, (C['tools'], '/' + C['hub'].replace('index.html', '')), (C['orm_name'], '/' + C['orm_path'])], alt='/' + O['orm_path'], script=CALC_JS, credit=['calc'])
    plates = ''.join(f'<label class="pl"><input type="checkbox" value="{p}" checked> {p.replace(".", ",") if l == "de" else p} kg</label>' for p in ['25', '20', '15', '10', '5', '2.5', '1.25'])
    body = banner('c_pl', C["pl_h1"], C["pl_lead"]) + f'''
<div class="calc" id="pc"><div class="row"><div><label for="t">{C["target"]}</label><input id="t" type="number" inputmode="decimal" min="0" step="1.25" value="100"></div>
<div><label for="b">{C["barl"]}</label><select id="b">{"".join(f'<option value="{v}">{E(n)}</option>' for v, n in C["bars"])}</select></div></div>
<label>{C["avail"]}</label><div class="plates">{plates}</div><div class="bar" id="bar"></div><div class="res" id="pout"></div></div>
{cta(l)}{C["pl_text"]}{faqhtml(l, C["faq2"])}
<h2>{T["calc_links"]}</h2><div class="chips"><a href="/{C["orm_path"]}">{C["orm_name"]}</a><a href="/{T["calc"]}/">{T["nav_calc"]} →</a><a href="/{T["ex"]}/">{T["nav_ex"]}</a></div>'''
    page(l, C['pl_path'], C['pl_t'], C['pl_d'], body, [faqld(C['faq2']), app_ld(C['pl_name'], SITE + '/' + C['pl_path'], C['pl_d'])],
         [home, (C['tools'], '/' + C['hub'].replace('index.html', '')), (C['pl_name'], '/' + C['pl_path'])], alt='/' + O['pl_path'], script=CALC_JS, credit=['c_pl'])
for _f in ('extra_plans.py', 'extra_calc.py', 'extra_app.py', 'extra_food.py', 'extra_quick.py', 'extra_reviews.py'):
    exec(open(os.path.join(HERE, _f), encoding='utf-8').read())

# ---------------- Sitemap ----------------
base = [(SITE + '/', '1.0'), (SITE + '/app.html', '0.6'), (SITE + '/impressum.html', '0.1'), (SITE + '/datenschutz.html', '0.1')]
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
for u, p in base: sm += f'  <url><loc>{u}</loc><lastmod>{TODAY}</lastmod><priority>{p}</priority></url>\n'
for u in URLS:
    p = '0.8' if u.endswith('/') or 'rechner' in u or 'calculator' in u else ('0.7' if '/ratgeber/' in u or '/guides/' in u or '/ernaehrung/' in u or '/nutrition/' in u else '0.6')
    sm += f'  <url><loc>{u}</loc><lastmod>{TODAY}</lastmod><priority>{p}</priority></url>\n'
open(os.path.join(ROOT, 'sitemap.xml'), 'w').write(sm + '</urlset>\n')
print(len(URLS), 'Seiten erzeugt')

# Rezepte für den App-Reiter „Ernährung“ aktualisieren
import app_food
print(app_food.inject(), 'Rezepte in app.html')
