# Rezepte für den Reiter „Ernährung“ in der App: aus food_data.py erzeugen und in app.html zwischen
# /*FOOD:START*/ und /*FOOD:END*/ einsetzen. Aufruf: python3 _seo/app_food.py (läuft auch am Ende von generate.py).
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from food_data import NUT, R, Q, PHASES

# Stückzutaten: Einzahl/Mehrzahl (de, en)
PCS = {'banana': ('Banane', 'Bananen', 'banana', 'bananas'), 'egg': ('Ei', 'Eier', 'egg', 'eggs'), 'avocado': ('Avocado', 'Avocados', 'avocado', 'avocados'),
       'pepper': ('Paprika', 'Paprika', 'bell pepper', 'bell peppers'), 'onion': ('Zwiebel', 'Zwiebeln', 'onion', 'onions'), 'apple': ('Apfel', 'Äpfel', 'apple', 'apples'),
       'zucchini': ('Zucchini', 'Zucchini', 'zucchini', 'zucchini'), 'cucumber': ('Gurke', 'Gurken', 'cucumber', 'cucumbers'), 'carrot': ('Möhre', 'Möhren', 'carrot', 'carrots'),
       'tortilla': ('Vollkorn-Wrap', 'Vollkorn-Wraps', 'whole wheat tortilla', 'whole wheat tortillas'),
       'dates': ('Dattel', 'Datteln', 'date', 'dates')}
# Mengeneinheiten: Einzahl/Mehrzahl (de, en); 'sp' = Löffel (keine Grammangabe)
UNITS = {'Dose': ('Dose', 'Dosen', 'can', 'cans'), 'Dosen': ('Dose', 'Dosen', 'can', 'cans'), 'kleine Dose': ('kleine Dose', 'kleine Dosen', 'small can', 'small cans'),
         'Filets': ('Filet', 'Filets', 'fillet', 'fillets'), 'Bund': ('Bund', 'Bund', 'bunch', 'bunches'), 'Messlöffel': ('Messlöffel', 'Messlöffel', 'scoop', 'scoops'),
         'Scheiben': ('Scheibe', 'Scheiben', 'slice', 'slices'), 'EL': ('EL', 'EL', 'tbsp', 'tbsp'), 'TL': ('TL', 'TL', 'tsp', 'tsp')}

def num(s): return 0.5 if s == '½' else float(s)
def ing(i, g, disp):
    nm = [NUT[i][4], NUT[i][5]]
    o = {'g': g, 'nm': nm}
    if not disp: o['k'] = 'g'; return o
    de = disp.split('|')[0]
    if de.endswith(' ml'): o['k'] = 'ml'; o['v'] = float(de[:-3]); return o
    if re.fullmatch(r'[\d½]+', de):
        o['k'] = 'pcs'; o['n'] = num(de); o['u'] = list(PCS[i]); return o
    m = re.fullmatch(r'([\d½]+) (.+?)(?: \((\d+) g\))?', de)
    unit = m.group(2)
    o['n'] = num(m.group(1)); o['u'] = list(UNITS[unit]); o['k'] = 'sp' if unit in ('EL', 'TL') else 'cnt'
    if unit in ('Dose', 'Dosen', 'kleine Dose'): o['nm'] = [nm[0].replace(' (Dose)', ''), nm[1].replace('canned ', '')]  # kein doppeltes „Dose“
    return o

def pack(r, kind):
    # Neue Rezepte dürfen statt eines selbst gehosteten Bildes ein Unsplash-Foto nutzen (Feld imgurl, ohne ?-Parameter)
    d = {'id': r['id'], 'kind': kind, 'img': (r['imgurl'] + '?auto=format&fit=crop&w=800&q=70') if r.get('imgurl') else f'/img/ernaehrung/{r["img"]}-800.jpg', 'serv': r['serv'], 'n': r['n'],
         'time': r['time'] if kind == 'quick' else r['prep'] + r['cook'], 'ing': [ing(i, g, dp) for i, g, dp in r['ing']]}
    if kind == 'quick': d['ph'] = list(r['phases'])
    else: d['fridge'] = '2–3' if r['id'] == 'lachs' else r['fridge']; d['freeze'] = r['freeze']; d['tags'] = list(r['tags']); d['maxd'] = r['fridge']  # Tage-Regler höchstens bis zur Haltbarkeit im Kühlschrank
    for l in ('de', 'en'):
        X = r[l]; base = 'ernaehrung' if l == 'de' else 'en/nutrition'
        d[l] = {'name': X['name'], 'short': X['short'], 'extra': X['extra'], 'steps': X['steps'], 'tips': X['tips'], 'url': f'/{base}/{X["slug"]}.html'}
        if kind == 'quick': d[l]['when'] = X['when']
    return d

FOOD = {'phases': {k: [v['icon'], v['de'], v['en']] for k, v in PHASES.items()}, 'recipes': [pack(q, 'quick') for q in Q] + [pack(r, 'prep') for r in R]}

def inject(path=os.path.join(HERE, '..', 'app.html')):
    s = open(path, encoding='utf-8').read()
    new = '/*FOOD:START*/const FOOD = ' + json.dumps(FOOD, ensure_ascii=False, separators=(',', ':')) + ';/*FOOD:END*/'
    s2 = re.sub(r'/\*FOOD:START\*/.*?/\*FOOD:END\*/', lambda m: new, s, flags=re.S)
    if s2 == s and '/*FOOD:START*/' not in s: raise SystemExit('Marker /*FOOD:START*/ fehlt in app.html')
    if s2 != s: open(path, 'w', encoding='utf-8').write(s2)
    return len(FOOD['recipes'])

if __name__ == '__main__': print(inject(), 'Rezepte in app.html')
