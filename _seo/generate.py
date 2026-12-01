#!/usr/bin/env python3
"""Erzeugt Übungslexikon (/uebungen/) und Ratgeber (/ratgeber/) für meintrainingstagebuch.com.
Daten (Übungen, Beschreibungen, Icons) kommen direkt aus app.html.
Aufruf:  node _seo/extract.js && python3 _seo/generate.py   (im Repo-Hauptordner)"""
import json, os, re, html, datetime, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from muscles import M
from articles import ARTICLES
D = json.load(open(os.path.join(HERE, 'data.json')))
SITE = 'https://meintrainingstagebuch.com'
TODAY = datetime.date.today().isoformat()
E = html.escape

CATS = [('Brust', 'brust', 'Brustübungen'), ('Rücken', 'ruecken', 'Rückenübungen'), ('Beine', 'beine', 'Beinübungen'),
        ('Po', 'po', 'Po-Übungen'), ('Schultern', 'schultern', 'Schulterübungen'), ('Arme', 'arme', 'Armübungen (Bizeps & Trizeps)'),
        ('Bauch', 'bauch', 'Bauchübungen'), ('Cardio', 'cardio', 'Cardio-Übungen')]
CATSLUG = {c: s for c, s, _ in CATS}; CATTITLE = {c: t for c, _, t in CATS}
CATINTRO = {
 'Brust': 'Mit diesen Übungen trainierst du die Brustmuskulatur, von der oberen bis zur unteren Brust, mit Langhantel, Kurzhanteln, Kabelzug, Maschinen oder dem eigenen Körpergewicht.',
 'Rücken': 'Ein starker Rücken sorgt für eine gute Haltung und mehr Kraft bei fast allen Übungen. Hier findest du Zugübungen für Latissimus, mittleren und unteren Rücken.',
 'Beine': 'Beintraining macht stark und verbrennt viel Energie. Die Übungen trainieren Quadrizeps, Beinbeuger, Gesäß und Waden.',
 'Po': 'Die besten Übungen für einen kräftigen, runden Po: vom Hip Thrust bis zur Abduktoren-Maschine.',
 'Schultern': 'Breite, stabile Schultern: Drückübungen und Seitheben für vordere, seitliche und hintere Schulter.',
 'Arme': 'Bizeps und Trizeps gezielt trainieren, mit Kurzhanteln, Langhantel, SZ-Stange, Kabelzug und Maschinen.',
 'Bauch': 'Übungen für einen starken Rumpf: gerader und schräger Bauchmuskel, unterer Bauch und Core-Stabilität.',
 'Cardio': 'Ausdauertraining für Herz und Kreislauf, zum Aufwärmen, als Ergänzung zum Krafttraining oder zum Kalorienverbrauch.',
}

def slugify(s):
    s = re.sub(r'\s*\(.*?\)', '', s).lower()
    for a, b in (('ä', 'ae'), ('ö', 'oe'), ('ü', 'ue'), ('ß', 'ss')): s = s.replace(a, b)
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')

EX = [x for x in D['BUILTIN']]
for x in EX: x['slug'] = slugify(x['name']); x['en'] = D['NAME_EN'].get(x['id'], ''); x['desc'] = D['DESC'].get(x['id'], '')
assert len({x['slug'] for x in EX}) == len(EX), 'doppelte Slugs'
BYID = {x['id']: x for x in EX}

def svg(x, size=64):
    return f'<svg class="ex" viewBox="0 0 64 64" width="{size}" height="{size}" aria-hidden="true">{D["ICONS"].get(x["icon"], D["ICONS"]["generic"])}</svg>'

def clean(x): return re.sub(r'\s*\(Sekunden\)', '', x['name'])
def timed(x): return 'Sekunden' in x['name']

CSS = '''
:root{--accent:#3987e5}*{box-sizing:border-box}
html,body{margin:0;background:#0f1012;color:#f2f3f5;font-family:-apple-system,BlinkMacSystemFont,"SF Pro Text","Segoe UI",Roboto,sans-serif;-webkit-font-smoothing:antialiased}
a{color:#7fb3f0}a:hover{color:#a9cdf6}
.w{max-width:860px;margin:0 auto;padding:0 22px}
header{position:sticky;top:0;z-index:5;background:rgba(15,16,18,.86);backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px);border-bottom:1px solid #1f2125}
header .w{display:flex;align-items:center;justify-content:space-between;height:58px;gap:10px;max-width:1080px}
.brand{display:flex;align-items:center;gap:9px;font-weight:700;text-decoration:none;color:#f2f3f5;font-size:16px}
.brand img{width:30px;height:30px;border-radius:8px}
nav{display:flex;align-items:center;gap:16px;font-size:15px}nav a{color:#c9cdd3;text-decoration:none}
.btn{display:inline-flex;align-items:center;justify-content:center;height:46px;padding:0 20px;border-radius:13px;font-weight:700;font-size:16px;text-decoration:none;background:var(--accent);color:#fff!important}
.btn.sm{height:36px;padding:0 13px;font-size:14px;border-radius:10px}
.crumbs{font-size:13px;color:#8b9098;margin:22px 0 6px}.crumbs a{color:#8b9098;text-decoration:none}
h1{font-size:clamp(28px,5vw,40px);line-height:1.1;letter-spacing:-.02em;margin:6px 0 14px}
h2{font-size:22px;margin:34px 0 10px;letter-spacing:-.01em}h3{font-size:18px;margin:22px 0 8px}
p,li{line-height:1.65;color:#d3d6db;font-size:16.5px}ul{padding-left:20px}
.lead{font-size:18px;color:#c9cdd3}
.meta{font-size:13px;color:#8b9098}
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
footer{border-top:1px solid #1f2125;margin-top:50px;padding:26px 0 44px;color:#8b9098;font-size:13.5px;line-height:1.6}footer a{color:#a3a8b0;margin-right:16px}
@media(max-width:600px){.hero{flex-direction:column;align-items:flex-start}.facts{grid-template-columns:1fr}nav .hm{display:none}}
'''

def page(path, title, desc, body, ld=None, crumbs=None, og_type='website'):
    url = SITE + '/' + path.replace('index.html', '')
    lds = [ld] if isinstance(ld, dict) else (ld or [])
    if crumbs:
        lds.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + u} for i, (n, u) in enumerate(crumbs)]})
        cr = ' › '.join(f'<a href="{u}">{E(n)}</a>' for n, u in crumbs[:-1]) + ' › ' + E(crumbs[-1][0])
        body = f'<div class="crumbs">{cr}</div>' + body
    ldh = ''.join(f'<script type="application/ld+json">{json.dumps(l, ensure_ascii=False)}</script>' for l in lds)
    doc = f'''<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index,follow">
<meta property="og:type" content="{og_type}"><meta property="og:locale" content="de_DE"><meta property="og:site_name" content="Trainingstagebuch">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/og-image.png">
<link rel="icon" type="image/png" href="/apple-touch-icon.png"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta name="theme-color" content="#0f1012">
<style>{CSS}</style>
{ldh}
</head>
<body>
<header><div class="w">
  <a class="brand" href="/"><img src="/apple-touch-icon.png" alt="">Trainingstagebuch</a>
  <nav><a href="/uebungen/">Übungen</a><a class="hm" href="/ratgeber/">Ratgeber</a><a class="btn sm" href="/app.html">Gratis testen</a></nav>
</div></header>
<main class="w">
{body}
</main>
<footer><div class="w">
<p style="margin:0 0 10px;font-size:13px;color:#8b9098">Hinweis: Keine medizinische Beratung. Training auf eigene Verantwortung – bei Schmerzen abbrechen und ärztlichen Rat einholen.</p>
<a href="/">Trainingstagebuch</a><a href="/uebungen/">Übungen</a><a href="/ratgeber/">Ratgeber</a><a href="/impressum.html">Impressum</a><a href="/datenschutz.html">Datenschutz</a>
</div></footer>
</body>
</html>
'''
    full = os.path.join(ROOT, path); os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, 'w').write(doc)
    return url

def cta(name=None):
    t = f'Deinen Fortschritt bei {E(name)} verfolgen' if name else 'Jedes Training ein bisschen stärker'
    return f'''<div class="cta"><h2>{t}</h2>
<p>Das Trainingstagebuch zeigt dir bei jeder Übung sofort, was du letztes Mal geschafft hast, und schlägt dir das Ziel für heute vor. Über 100 Übungen mit Animation, Abzeichen und Rangliste mit Freunden.</p>
<a class="btn" href="/app.html">7 Tage gratis testen</a><small>Kein Abo · kein Konto · danach einmalig 4,99 €</small></div>'''

def exlink(i, text=None, rel='/uebungen/'):
    x = BYID[i]; return f'<a href="{rel}{x["slug"]}.html">{E(text or clean(x))}</a>'

def reps(x):
    if x['cat'] == 'Cardio':
        return '''<h2>Dauer und Intensität</h2><table><tr><th>Ziel</th><th>Empfehlung</th></tr>
<tr><td>Aufwärmen</td><td>5–10 Minuten locker</td></tr><tr><td>Grundlagenausdauer</td><td>20–45 Minuten, du kannst dich noch unterhalten</td></tr>
<tr><td>Intervalle</td><td>z. B. 8–10 × 30 Sek. zügig, 60 Sek. locker</td></tr></table>'''
    if timed(x):
        return '''<h2>Sätze und Dauer</h2><table><tr><th>Level</th><th>Empfehlung</th></tr>
<tr><td>Einsteiger</td><td>3 × 15–30 Sekunden</td></tr><tr><td>Fortgeschritten</td><td>3 × 45–90 Sekunden</td></tr></table>
<p>Steigere die Zeit schrittweise, sobald du die Position sauber halten kannst.</p>'''
    return '''<h2>Sätze und Wiederholungen</h2><table><tr><th>Ziel</th><th>Sätze × Wdh.</th><th>Pause</th></tr>
<tr><td>Kraft</td><td>3–5 × 3–6</td><td>2–4 Min.</td></tr><tr><td>Muskelaufbau</td><td>3–4 × 6–12</td><td>1–2 Min.</td></tr><tr><td>Kraftausdauer</td><td>2–3 × 12–20</td><td>30–60 Sek.</td></tr></table>
<p>Mehr dazu: <a href="/ratgeber/wiederholungen-kraft-muskelaufbau-ausdauer.html">Wie viele Wiederholungen für dein Ziel?</a></p>'''

def linkify(body):
    def r(m):
        i, _, t = m.group(1).partition('|'); return exlink(i, t or None)
    return re.sub(r'\[\[([a-z]+(?:\|[^\]]+)?)\]\]', r, body)

urls = []
art_by_ex = {}
for a in ARTICLES:
    for i in set(re.findall(r'\[\[([a-z]+)', a['body'])): art_by_ex.setdefault(i, []).append(a)

# ---------- Übungsseiten ----------
for x in EX:
    pm, sm, eq = M[x['id']]; nm = clean(x); c = x['cat']
    en = f' (englisch: <i>{E(x["en"])}</i>)' if x['en'] and x['en'].lower() != nm.lower() else ''
    intro = f'{E(nm)}{en} ist eine Übung für <b>{E(pm)}</b>' + (f', unterstützt von {E(sm)}' if sm != '–' else '') + '.'
    rel = [y for y in EX if y['cat'] == c and y['id'] != x['id']][:9]
    arts = art_by_ex.get(x['id'], [])[:3] or [a for a in ARTICLES if a['slug'] in ('progressive-ueberlastung', 'trainingstagebuch-fuehren')]
    faq = [(f'Welche Muskeln trainiert {nm}?', f'{nm} trainiert vor allem {pm}' + (f'. Mitbeteiligt sind {sm}.' if sm != '–' else '.')),
           (f'Was brauche ich für {nm}?', f'Ausrüstung: {eq}.')]
    if c == 'Cardio': faq.append((f'Wie lange sollte ich {nm} machen?', 'Zum Aufwärmen 5–10 Minuten, für die Ausdauer 20–45 Minuten in lockerem Tempo.'))
    elif timed(x): faq.append((f'Wie lange sollte ich {nm} halten?', 'Einsteiger 3 × 15–30 Sekunden, Fortgeschrittene 3 × 45–90 Sekunden.'))
    else: faq.append((f'Wie viele Sätze und Wiederholungen bei {nm}?', 'Für Muskelaufbau 3–4 Sätze mit 6–12 Wiederholungen, für Kraft 3–5 Sätze mit 3–6 Wiederholungen. Steigere Gewicht oder Wiederholungen von Training zu Training.'))
    body = f'''<div class="hero"><div class="fig">{svg(x, 92)}</div><div><h1>{E(nm)}: Ausführung, Muskeln &amp; Tipps</h1><p class="lead" style="margin:0">{intro}</p></div></div>
<div class="facts"><div><b>Hauptmuskeln</b>{E(pm)}</div><div><b>Hilfsmuskeln</b>{E(sm)}</div><div><b>Ausrüstung</b>{E(eq)}</div><div><b>Kategorie</b><a href="/uebungen/{CATSLUG[c]}.html">{E(CATTITLE[c])}</a></div></div>
<h2>So führst du {E(nm)} richtig aus</h2><p>{E(x["desc"])}</p>
<ul><li>Bewegung kontrolliert ausführen, nicht mit Schwung arbeiten.</li><li>Gewicht so wählen, dass alle Wiederholungen sauber gelingen.</li><li>Vor dem ersten Arbeitssatz ein bis zwei leichte Aufwärmsätze.</li></ul>
{reps(x)}
{cta(nm)}
<h2>Häufige Fragen</h2>''' + ''.join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in faq) + f'''
<h2>Ähnliche {E(CATTITLE[c])}</h2><div class="tiles">''' + ''.join(f'<a class="tile" href="{y["slug"]}.html">{svg(y, 48)}{E(clean(y))}</a>' for y in rel) + f'''</div>
<p><a href="/uebungen/{CATSLUG[c]}.html">Alle {E(CATTITLE[c])} ansehen →</a></p>
<h2>Passende Ratgeber</h2><div class="cards">''' + ''.join(f'<a class="card" href="/ratgeber/{a["slug"]}.html"><span class="meta">{E(a["cat"])} · {a["min"]} Min.</span><b>{E(a["title"])}</b><span>{E(a["desc"])}</span></a>' for a in arts) + '</div>'
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}
    desc = f'{nm} richtig ausführen: trainierte Muskeln ({pm}), Ausrüstung, Sätze und Wiederholungen. Mit Animation und Tipps.'[:158]
    urls.append(page(f'uebungen/{x["slug"]}.html', f'{nm} richtig ausführen – Muskeln & Tipps | Trainingstagebuch', desc, body, ld,
                     [('Startseite', '/'), ('Übungen', '/uebungen/'), (CATTITLE[c], f'/uebungen/{CATSLUG[c]}.html'), (nm, f'/uebungen/{x["slug"]}.html')]))

# ---------- Kategorieseiten ----------
for c, s, t in CATS:
    xs = [x for x in EX if x['cat'] == c]
    rows = ''.join(f'<tr><td><a href="{x["slug"]}.html">{E(clean(x))}</a></td><td>{E(M[x["id"]][0])}</td><td>{E(M[x["id"]][2])}</td></tr>' for x in xs)
    body = f'''<h1>{E(t)} im Gym: alle {len(xs)} Übungen im Überblick</h1><p class="lead">{E(CATINTRO[c])}</p>
<div class="tiles">''' + ''.join(f'<a class="tile" href="{x["slug"]}.html">{svg(x, 48)}{E(clean(x))}</a>' for x in xs) + f'''</div>
<h2>Welche Übung trainiert was?</h2><table><tr><th>Übung</th><th>Hauptmuskeln</th><th>Ausrüstung</th></tr>{rows}</table>
{cta()}
<h2>Weitere Muskelgruppen</h2><div class="chips">''' + ''.join(f'<a href="{s2}.html">{E(t2)}</a>' for c2, s2, t2 in CATS if c2 != c) + '</div>'
    ld = {"@context": "https://schema.org", "@type": "ItemList", "name": t, "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": f'{SITE}/uebungen/{x["slug"]}.html', "name": clean(x)} for i, x in enumerate(xs)]}
    urls.append(page(f'uebungen/{s}.html', f'{t}: {len(xs)} Übungen mit Anleitung | Trainingstagebuch', f'{t} im Fitnessstudio: {len(xs)} Übungen mit Anleitung, trainierten Muskeln und Ausrüstung. {CATINTRO[c]}'[:158], body, ld,
                     [('Startseite', '/'), ('Übungen', '/uebungen/'), (t, f'/uebungen/{s}.html')]))

# ---------- Übungs-Übersicht ----------
body = f'''<h1>Übungslexikon: {len(EX)} Übungen fürs Fitnessstudio</h1>
<p class="lead">Alle Übungen aus dem Trainingstagebuch mit Anleitung, trainierten Muskeln, Ausrüstung und Empfehlungen für Sätze und Wiederholungen.</p>
<div class="chips">''' + ''.join(f'<a href="{s}.html">{E(t)}</a>' for c, s, t in CATS) + '</div>'
for c, s, t in CATS:
    xs = [x for x in EX if x['cat'] == c]
    body += f'<h2><a href="{s}.html" style="color:inherit;text-decoration:none">{E(t)}</a></h2><div class="tiles">' + ''.join(f'<a class="tile" href="{x["slug"]}.html">{svg(x, 48)}{E(clean(x))}</a>' for x in xs) + '</div>'
body += cta()
urls.insert(0, page('uebungen/index.html', f'Übungslexikon: {len(EX)} Gym-Übungen mit Anleitung | Trainingstagebuch',
                    f'{len(EX)} Übungen fürs Fitnessstudio mit Anleitung, Muskeln und Ausrüstung: Brust, Rücken, Beine, Po, Schultern, Arme, Bauch und Cardio.', body, None,
                    [('Startseite', '/'), ('Übungen', '/uebungen/')]))

# ---------- Ratgeber ----------
for a in ARTICLES:
    others = [b for b in ARTICLES if b is not a][:3]
    exs = sorted(set(re.findall(r'\[\[([a-z]+)', a['body'])), key=lambda i: a['body'].index('[[' + i))[:8]
    body = f'''<p class="meta">{E(a["cat"])} · {a["min"]} Min. Lesezeit</p><h1>{E(a["title"])}</h1><p class="lead">{E(a["desc"])}</p>
{linkify(a["body"])}
{cta()}''' + (('<h2>Übungen aus diesem Artikel</h2><div class="tiles">' + ''.join(f'<a class="tile" href="/uebungen/{BYID[i]["slug"]}.html">{svg(BYID[i], 48)}{E(clean(BYID[i]))}</a>' for i in exs) + '</div>') if exs else '') + \
        '<h2>Weiterlesen</h2><div class="cards">' + ''.join(f'<a class="card" href="{b["slug"]}.html"><span class="meta">{E(b["cat"])} · {b["min"]} Min.</span><b>{E(b["title"])}</b><span>{E(b["desc"])}</span></a>' for b in others) + '</div>'
    ld = {"@context": "https://schema.org", "@type": "Article", "headline": a['title'], "description": a['desc'], "inLanguage": "de",
          "author": {"@type": "Person", "name": "Oliver Quadt"}, "publisher": {"@type": "Organization", "name": "Trainingstagebuch", "logo": {"@type": "ImageObject", "url": SITE + '/icon-512.png'}},
          "image": SITE + '/og-image.png', "datePublished": a.get('date', TODAY), "dateModified": TODAY, "mainEntityOfPage": f'{SITE}/ratgeber/{a["slug"]}.html'}
    urls.append(page(f'ratgeber/{a["slug"]}.html', a['title'] + ' | Trainingstagebuch', a['desc'], body, ld,
                     [('Startseite', '/'), ('Ratgeber', '/ratgeber/'), (a['title'], f'/ratgeber/{a["slug"]}.html')], 'article'))
body = '<h1>Ratgeber: Krafttraining verstehen und besser trainieren</h1><p class="lead">Trainingspläne, Grundlagen und Übungen: verständlich erklärt, damit du jedes Training ein bisschen stärker wirst.</p><div class="cards">' + \
    ''.join(f'<a class="card" href="{a["slug"]}.html"><span class="meta">{E(a["cat"])} · {a["min"]} Min.</span><b>{E(a["title"])}</b><span>{E(a["desc"])}</span></a>' for a in ARTICLES) + '</div>' + \
    '<h2>Übungen nach Muskelgruppe</h2><div class="chips">' + ''.join(f'<a href="/uebungen/{s}.html">{E(t)}</a>' for c, s, t in CATS) + '</div>' + cta()
urls.insert(1, page('ratgeber/index.html', 'Ratgeber Krafttraining: Trainingspläne & Tipps | Trainingstagebuch',
                    'Trainingspläne für Anfänger, Ganzkörper und Push/Pull/Beine, progressive Überlastung, Wiederholungsbereiche und die besten Po-Übungen.', body, None,
                    [('Startseite', '/'), ('Ratgeber', '/ratgeber/')]))

# ---------- Sitemap ----------
base = [(SITE + '/', '1.0'), (SITE + '/app.html', '0.6'), (SITE + '/impressum.html', '0.1'), (SITE + '/datenschutz.html', '0.1')]
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
for u, p in base: sm += f'  <url><loc>{u}</loc><lastmod>{TODAY}</lastmod><priority>{p}</priority></url>\n'
for u in urls:
    p = '0.8' if u.endswith('/') else ('0.7' if '/ratgeber/' in u else '0.6')
    sm += f'  <url><loc>{u}</loc><lastmod>{TODAY}</lastmod><priority>{p}</priority></url>\n'
open(os.path.join(ROOT, 'sitemap.xml'), 'w').write(sm + '</urlset>\n')
print(len(urls), 'Seiten erzeugt')
