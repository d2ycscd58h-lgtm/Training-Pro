# Ernährung & Meal Prep (per exec() aus generate.py): Rezepte, Wochenpläne, Meal-Prep-Ratgeber, Übersicht
import math
from food_data import NUT, R, RBY, SN, PLANS, day_totals, nut, Q, QBY, PHASES

FU = {
 'de': dict(dir='ernaehrung', nav='Ernährung', ln='de',
   hub_t='Meal Prep & Ernährungspläne für Muskelaufbau und Abnehmen | Trainingstagebuch',
   hub_d='Meal-Prep-Rezepte, schnelle Fitness-Rezepte für vor und nach dem Training und 7-Tage-Ernährungspläne für Muskelaufbau und Abnehmen. Mit Nährwerten.',
   hub_h1='Meal Prep & Ernährung fürs Krafttraining', hub_lead='Zweimal pro Woche kochen, jeden Tag gut essen: Rezepte mit Nährwerten, fertige Wochenpläne und alles, was du für den Start brauchst.',
   plans='Ernährungspläne', recipes='Meal-Prep-Rezepte', start='Einstieg', overview='Alle Rezepte im Überblick',
   th=('Rezept', 'kcal', 'Eiweiß', 'Hält im Kühlschrank'), days='Tage', tools='Passende Rechner',
   tool_links=[('/rechner/kalorienbedarf-rechner.html', 'Kalorienbedarf-Rechner'), ('/rechner/protein-rechner.html', 'Protein-Rechner'), ('/ratgeber/muskelaufbau-ohne-zunehmen.html', 'Muskelaufbau ohne Zunehmen'), ('/fitness-app/fitness-app-mit-rezepten.html', 'Rezepte in der App')],
   train='Ernährung und Training gehören zusammen', train_p='Gutes Essen liefert die Bausteine, das Training den Reiz. Mit dem Trainingstagebuch siehst du bei jeder Übung, was du letztes Mal geschafft hast, und ob deine Gewichte steigen. So merkst du schnell, ob Ernährung und Training zusammenpassen.',
   portions='Portionen', time='Zubereitung', min='Min.', per='pro Portion', kcal='Kalorien', p='Eiweiß', c='Kohlenhydrate', f='Fett',
   ing='Zutaten für {n} Portionen', how='Zubereitung', nutr='Nährwerte pro Portion', nutr_note='Berechnet aus durchschnittlichen Nährwerten der Zutaten. Je nach Marke können die Werte etwas abweichen.',
   mp='Meal-Prep-Tipps', keep='Im Kühlschrank: {d} Tage', keep_frz='Einfrieren: bis zu 3 Monate', keep_nofrz='Einfrieren: nicht empfohlen',
   reheat='Aufwärmen: in der Mikrowelle oder Pfanne, bis alles durchgehend heiß ist.', cold='Wird kalt gegessen, nicht aufwärmen.',
   more_r='Weitere Meal-Prep-Rezepte', in_plan='Kommt in diesem Plan vor', tags={'high-protein': 'Viel Eiweiß', 'vegetarian': 'Vegetarisch', 'breakfast': 'Frühstück', 'low-carb': 'Low Carb'},
   wd=['So', 'Mo', 'Di', 'Mi', 'Do', 'Fr', 'Sa'], wdl=['Sonntag', 'Montag', 'Dienstag', 'Mittwoch', 'Donnerstag', 'Freitag', 'Samstag'], prepday='Meal-Prep-Tag', wk='Dein Wochenplan', wth=('Tag', 'Frühstück', 'Mittag', 'Abend', 'Snacks', 'kcal', 'Eiweiß'),
   avg='Ø pro Tag', prep_h='Meal Prep: zweimal pro Woche kochen', prep_p='Am {d1} kochst du für {n1} Tage ({d1} bis {e1}), am {d2} für die restlichen {n2} Tage. Zum Kochen brauchst du jeweils etwa 1,5 bis 2 Stunden.',
   batch='{r}: Rezept ×{x} ({s} Portionen)', left='{n} Portion übrig – einfrieren oder als Extra-Mahlzeit', lefts='{n} Portionen übrig – einfrieren oder als Extra-Mahlzeit',
   shop='Einkaufsliste für den {d}', shop_note='Mengen für die Rezepte oben, ohne Gewürze, Knoblauch und Snacks.',
   for_who='Für wen ist der Plan?', snacks_h='Snacks im Plan', recipes_in='Rezepte in diesem Plan', mult_note='Mittag- und Abendessen: je {m} Portionen.',
   facts=('Ø kcal pro Tag', 'Ø Eiweiß pro Tag', 'Kochtage pro Woche', 'Rezepte'), x='×', g='g',
   g_t='Meal Prep für Anfänger: So planst und kochst du für die ganze Woche | Trainingstagebuch',
   g_d='Meal Prep für Anfänger: Schritt-für-Schritt-Anleitung, Haltbarkeit im Kühlschrank, die richtigen Boxen, Einkaufsliste und einfache Rezepte für Muskelaufbau und Abnehmen.',
   g_h1='Meal Prep für Anfänger: In 2 Stunden für die ganze Woche', g_lead='Meal Prep heißt: Du kochst ein- bis zweimal pro Woche vor und hast jeden Tag fertiges Essen dabei. Das spart Zeit und Geld, und du isst automatisch so, wie es zu deinem Training passt.',
   g_card='Schritt für Schritt, Haltbarkeit, Boxen und Einkaufsliste.',
 ),
 'en': dict(dir='en/nutrition', nav='Nutrition', ln='en',
   hub_t='Meal Prep & Meal Plans for Building Muscle and Losing Fat | Trainingstagebuch',
   hub_d='Meal prep recipes, quick pre- and post-workout recipes and 7-day meal plans for building muscle and losing weight. With nutrition facts.',
   hub_h1='Meal Prep & Nutrition for Strength Training', hub_lead='Cook twice a week, eat well every day: recipes with nutrition facts, ready-made weekly plans and everything you need to get started.',
   plans='Meal plans', recipes='Meal prep recipes', start='Getting started', overview='All recipes at a glance',
   th=('Recipe', 'kcal', 'Protein', 'Keeps in the fridge'), days='days', tools='Useful calculators',
   tool_links=[('/en/calculators/calorie-calculator.html', 'Calorie calculator'), ('/en/calculators/protein-calculator.html', 'Protein calculator'), ('/en/guides/body-recomposition.html', 'Build muscle without gaining weight'), ('/en/app/fitness-app-with-recipes.html', 'Recipes in the app')],
   train='Nutrition and training go together', train_p='Good food provides the building blocks, training provides the stimulus. Trainingstagebuch shows you what you lifted last time for every exercise and whether your weights are going up. That way you quickly see whether your nutrition and training fit together.',
   portions='Servings', time='Prep time', min='min', per='per serving', kcal='Calories', p='Protein', c='Carbs', f='Fat',
   ing='Ingredients for {n} servings', how='Instructions', nutr='Nutrition per serving', nutr_note='Calculated from average nutrition values of the ingredients. Values may vary slightly by brand.',
   mp='Meal prep tips', keep='In the fridge: {d} days', keep_frz='Freezer: up to 3 months', keep_nofrz='Freezer: not recommended',
   reheat='Reheat in the microwave or a pan until piping hot throughout.', cold='Eaten cold, no reheating needed.',
   more_r='More meal prep recipes', in_plan='Part of this plan', tags={'high-protein': 'High protein', 'vegetarian': 'Vegetarian', 'breakfast': 'Breakfast', 'low-carb': 'Low carb'},
   wd=['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'], wdl=['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'], prepday='Meal prep day', wk='Your weekly plan', wth=('Day', 'Breakfast', 'Lunch', 'Dinner', 'Snacks', 'kcal', 'Protein'),
   avg='Daily average', prep_h='Meal prep: cook twice a week', prep_p='On {d1} you cook for {n1} days ({d1} to {e1}), on {d2} for the remaining {n2} days. Each session takes about 1.5 to 2 hours.',
   batch='{r}: recipe ×{x} ({s} servings)', left='{n} serving left over – freeze it or eat it as an extra meal', lefts='{n} servings left over – freeze them or eat them as extra meals',
   shop='Shopping list for {d}', shop_note='Amounts for the recipes above, without spices, garlic and snacks.',
   for_who='Who is this plan for?', snacks_h='Snacks in the plan', recipes_in='Recipes in this plan', mult_note='Lunch and dinner: {m} servings each.',
   facts=('Avg. kcal per day', 'Avg. protein per day', 'Cooking days per week', 'Recipes'), x='×', g='g',
   g_t='Meal Prep for Beginners: How to Plan and Cook for the Whole Week | Trainingstagebuch',
   g_d='Meal prep for beginners: step-by-step guide, how long food keeps in the fridge, the right containers, a shopping list and simple recipes for building muscle and losing fat.',
   g_h1='Meal Prep for Beginners: The Whole Week in 2 Hours', g_lead='Meal prep means cooking once or twice a week so you have ready-made food every day. It saves time and money, and you automatically eat in a way that fits your training.',
   g_card='Step by step, storage times, containers and shopping list.',
 )}

GUIDE = {
 'de': dict(slug='meal-prep-anfaenger', body='''
<h2>Warum Meal Prep beim Krafttraining hilft</h2>
<p>Muskeln wachsen nicht nur im Gym, sondern auch durch das, was du danach isst. Wer jeden Tag spontan entscheidet, landet schnell beim Bäcker oder Lieferdienst. Mit vorbereiteten Boxen ist die gute Wahl die bequeme Wahl: genug Eiweiß, die richtige Menge Kalorien und kein Nachdenken mehr.</p>
<ul><li><b>Zeit sparen:</b> 2 Stunden am Sonntag statt jeden Tag 45 Minuten kochen und spülen.</li><li><b>Geld sparen:</b> Größere Packungen kaufen, weniger wegwerfen, keine teuren Mittagessen unterwegs.</li><li><b>Ziele erreichen:</b> Du weißt genau, was in jeder Box steckt.</li></ul>
<h2>In 5 Schritten zum ersten Meal Prep</h2>
<h3>1. Ziel festlegen</h3>
<p>Willst du Muskeln aufbauen oder abnehmen? Davon hängt die Kalorienmenge ab. Den Startwert liefert der <a href="/rechner/kalorienbedarf-rechner.html">Kalorienbedarf-Rechner</a>, die Eiweißmenge der <a href="/rechner/protein-rechner.html">Protein-Rechner</a>.</p>
<h3>2. Wenige Rezepte wählen</h3>
<p>Für den Anfang reichen drei Rezepte: ein Frühstück und zwei Hauptgerichte. Nimm Gerichte, die sich gut halten, zum Beispiel Chili, Curry oder eine Reis-Bowl. Mehr Abwechslung kommt später.</p>
<h3>3. Einkaufsliste schreiben</h3>
<p>Rechne die Zutaten für alle Portionen zusammen. Basics wie Reis, Haferflocken, Hülsenfrüchte in der Dose und Gewürze kannst du auf Vorrat kaufen.</p>
<h3>4. Clever kochen</h3>
<p>Starte mit dem, was am längsten dauert: Reis oder Nudeln aufsetzen, Ofen vorheizen. Während das läuft, schneidest du Gemüse und brätst Fleisch. Ein Blech im Ofen und zwei Töpfe auf dem Herd reichen für drei Gerichte.</p>
<h3>5. Schnell abkühlen und portionieren</h3>
<p>Verteile alles auf Boxen und lass es nicht stundenlang offen stehen. Flach ausgebreitet kühlt Essen schneller ab. Spätestens nach etwa zwei Stunden gehört es in den Kühlschrank, besonders Reis.</p>
<h2>Wie lange hält Meal Prep im Kühlschrank?</h2>
<table><tr><th>Lebensmittel</th><th>Kühlschrank</th><th>Gefrierfach</th></tr>
<tr><td>Gekochtes Hähnchen, Pute, Hackfleisch</td><td>3–4 Tage</td><td>2–3 Monate</td></tr>
<tr><td>Fisch (z. B. Lachs)</td><td>2–3 Tage</td><td>bis 2 Monate</td></tr>
<tr><td>Gekochter Reis, Nudeln</td><td>3–4 Tage, schnell abkühlen</td><td>bis 2 Monate</td></tr>
<tr><td>Eintöpfe, Chili, Curry, Saucen</td><td>3–4 Tage</td><td>bis 3 Monate</td></tr>
<tr><td>Gekochte Eier, Eiermuffins</td><td>3–4 Tage</td><td>bis 2 Monate (Muffins)</td></tr>
<tr><td>Overnight Oats</td><td>3–4 Tage</td><td>nicht empfohlen</td></tr>
<tr><td>Salat mit Dressing</td><td>1–2 Tage (Dressing getrennt: 3 Tage)</td><td>nicht geeignet</td></tr></table>
<p class="meta">Richtwerte bei 4 °C oder kälter. Im Zweifel gilt: Riecht oder sieht es komisch aus, wegwerfen. Aufgewärmtes Essen sollte durchgehend heiß sein.</p>
<h2>Die richtigen Boxen</h2>
<ul><li><b>Glas</b> ist ideal: hält lange, verfärbt sich nicht und kann in Mikrowelle und Ofen.</li><li><b>Kunststoff</b> ist leichter zum Mitnehmen. Achte auf „BPA-frei“ und „mikrowellengeeignet“.</li><li><b>Boxen mit Fächern</b> trennen Reis, Fleisch und Gemüse, dann wird nichts matschig.</li><li>Für Frühstück eignen sich <b>Schraubgläser</b>.</li></ul>
<h2>Die häufigsten Fehler</h2>
<ul><li><b>Zu viel auf einmal:</b> Für 7 Tage am Stück zu kochen ist zu lang für den Kühlschrank. Besser zweimal pro Woche.</li><li><b>Immer das Gleiche:</b> Nach zwei Wochen Hähnchen mit Reis hat jeder genug. Wechsle Gewürze und Saucen.</li><li><b>Gemüse zerkochen:</b> Gemüse lieber knackig lassen, beim Aufwärmen gart es nach.</li><li><b>Zu wenig Eiweiß:</b> Jede Hauptmahlzeit sollte mindestens 30 g Eiweiß liefern.</li></ul>
<h2>Meal-Prep-Ideen für den Anfang</h2>
<ul><li>Frühstück: <a href="overnight-oats-protein.html">Overnight Oats</a>, <a href="protein-pancakes.html">Protein-Pancakes</a>, <a href="eiermuffins.html">Eiermuffins</a></li><li>Mittag und Abend: <a href="haehnchen-reis-bowl.html">Hähnchen-Reis-Bowl</a>, <a href="chili-con-carne-meal-prep.html">Chili con Carne</a>, <a href="haehnchen-curry-meal-prep.html">Hähnchen-Curry</a>, <a href="burrito-bowl.html">Burrito Bowl</a></li><li>Vegetarisch: <a href="linsen-bolognese.html">Linsen-Bolognese</a>, <a href="couscous-salat-feta.html">Couscous-Salat</a></li><li>Snacks ohne Kochen: Skyr mit Banane, Hüttenkäse mit Obst, gekochte Eier, Nüsse</li></ul>
<p>Fertig zusammengestellt findest du alles im <a href="ernaehrungsplan-muskelaufbau.html">Ernährungsplan für Muskelaufbau</a> und im <a href="ernaehrungsplan-abnehmen.html">Ernährungsplan zum Abnehmen</a>, jeweils mit Einkaufsliste.</p>
''', faq=[('Wie lange hält Meal Prep?', 'Die meisten gekochten Gerichte mit Fleisch, Reis oder Nudeln halten im Kühlschrank 3 bis 4 Tage, Fisch 2 bis 3 Tage. Darum lohnt es sich, zweimal pro Woche vorzukochen.'),
          ('Kann man Reis vorkochen?', 'Ja. Wichtig ist, ihn nach dem Kochen schnell abzukühlen, zum Beispiel flach auf einem Blech, und innerhalb von etwa zwei Stunden in den Kühlschrank zu stellen. Dort hält er 3 bis 4 Tage.'),
          ('Was ist gut zum Einfrieren?', 'Chili, Curry, Bolognese, Suppen, Pancakes und Eiermuffins lassen sich gut einfrieren. Salate, rohes Gemüse und Avocado eignen sich nicht.')]),
 'en': dict(slug='meal-prep-for-beginners', body='''
<h2>Why meal prep helps with strength training</h2>
<p>Muscles don't just grow in the gym, they grow from what you eat afterwards. If you decide on the spot every day, you quickly end up at the bakery or ordering takeaway. With prepared containers, the good choice is the easy choice: enough protein, the right amount of calories and no more thinking about it.</p>
<ul><li><b>Save time:</b> 2 hours on Sunday instead of 45 minutes of cooking and washing up every day.</li><li><b>Save money:</b> buy bigger packs, waste less, skip pricey lunches out.</li><li><b>Hit your goals:</b> you know exactly what's in every container.</li></ul>
<h2>Your first meal prep in 5 steps</h2>
<h3>1. Set your goal</h3>
<p>Do you want to build muscle or lose weight? That decides your calories. The <a href="/en/calculators/calorie-calculator.html">calorie calculator</a> gives you a starting point and the <a href="/en/calculators/protein-calculator.html">protein calculator</a> your protein target.</p>
<h3>2. Pick a few recipes</h3>
<p>Three recipes are enough to start: one breakfast and two main meals. Choose dishes that keep well, such as chili, curry or a rice bowl. Add variety later.</p>
<h3>3. Write a shopping list</h3>
<p>Add up the ingredients for all servings. Staples like rice, oats, canned beans and spices can be bought in bulk.</p>
<h3>4. Cook smart</h3>
<p>Start with what takes longest: put on the rice or pasta and preheat the oven. While that's going, chop vegetables and brown the meat. One tray in the oven and two pots on the stove are enough for three dishes.</p>
<h3>5. Cool quickly and portion</h3>
<p>Divide everything into containers and don't leave it out for hours. Spread out flat, food cools faster. It should go into the fridge within about two hours, especially rice.</p>
<h2>How long does meal prep last in the fridge?</h2>
<table><tr><th>Food</th><th>Fridge</th><th>Freezer</th></tr>
<tr><td>Cooked chicken, turkey, ground meat</td><td>3–4 days</td><td>2–3 months</td></tr>
<tr><td>Fish (e.g. salmon)</td><td>2–3 days</td><td>up to 2 months</td></tr>
<tr><td>Cooked rice, pasta</td><td>3–4 days, cool quickly</td><td>up to 2 months</td></tr>
<tr><td>Stews, chili, curry, sauces</td><td>3–4 days</td><td>up to 3 months</td></tr>
<tr><td>Boiled eggs, egg muffins</td><td>3–4 days</td><td>up to 2 months (muffins)</td></tr>
<tr><td>Overnight oats</td><td>3–4 days</td><td>not recommended</td></tr>
<tr><td>Salad with dressing</td><td>1–2 days (dressing separate: 3 days)</td><td>not suitable</td></tr></table>
<p class="meta">Guidelines at 4 °C (40 °F) or colder. When in doubt: if it smells or looks off, throw it out. Reheated food should be piping hot throughout.</p>
<h2>The right containers</h2>
<ul><li><b>Glass</b> is ideal: it lasts, doesn't stain and goes in the microwave and oven.</li><li><b>Plastic</b> is lighter to carry. Look for "BPA-free" and "microwave safe".</li><li><b>Compartment containers</b> keep rice, meat and vegetables apart so nothing gets soggy.</li><li><b>Screw-top jars</b> work great for breakfast.</li></ul>
<h2>The most common mistakes</h2>
<ul><li><b>Too much at once:</b> cooking for 7 days straight is too long for the fridge. Prep twice a week instead.</li><li><b>Always the same:</b> after two weeks of chicken and rice, everyone has had enough. Change spices and sauces.</li><li><b>Overcooked vegetables:</b> keep them crisp; they keep cooking when reheated.</li><li><b>Too little protein:</b> every main meal should provide at least 30 g of protein.</li></ul>
<h2>Meal prep ideas to start with</h2>
<ul><li>Breakfast: <a href="protein-overnight-oats.html">overnight oats</a>, <a href="protein-pancakes.html">protein pancakes</a>, <a href="egg-muffins.html">egg muffins</a></li><li>Lunch and dinner: <a href="chicken-rice-bowl.html">chicken rice bowl</a>, <a href="chili-con-carne-meal-prep.html">chili con carne</a>, <a href="chicken-curry-meal-prep.html">chicken curry</a>, <a href="burrito-bowl.html">burrito bowl</a></li><li>Vegetarian: <a href="lentil-bolognese.html">lentil bolognese</a>, <a href="couscous-salad-chickpeas-feta.html">couscous salad</a></li><li>No-cook snacks: skyr with a banana, cottage cheese with fruit, boiled eggs, nuts</li></ul>
<p>Everything put together for you: the <a href="muscle-building-meal-plan.html">muscle building meal plan</a> and the <a href="weight-loss-meal-plan.html">weight loss meal plan</a>, each with a shopping list.</p>
''', faq=[('How long does meal prep last?', 'Most cooked dishes with meat, rice or pasta keep for 3 to 4 days in the fridge, fish for 2 to 3 days. That\'s why prepping twice a week makes sense.'),
          ('Can you meal prep rice?', 'Yes. The key is to cool it quickly after cooking, for example spread out on a tray, and refrigerate it within about two hours. It then keeps for 3 to 4 days.'),
          ('What freezes well?', 'Chili, curry, bolognese, soups, pancakes and egg muffins freeze well. Salads, raw vegetables and avocado don\'t.')]),
}

SING = {'banana': ('Banane', 'banana'), 'tortilla': ('Vollkorn-Wrap', 'whole wheat tortilla'), 'egg': ('Ei', 'egg')}
def famt(l, i, g, disp):
    nm = NUT[i][4 if l == 'de' else 5]
    if disp in ('1', '½') and i in SING: nm = SING[i][0 if l == 'de' else 1]
    if disp:
        d = disp.split('|')[0 if l == 'de' else 1] if '|' in disp else disp
        if d.endswith('ml') or d.endswith(')'): return f'{d} {nm}'
        return f'{d} {nm}' + (f' ({g} g)' if not any(u in d for u in ('EL', 'TL', 'tbsp', 'tsp')) else '')
    return f'{g} g {nm}'
def num(l, v): return f'{v:,}'.replace(',', '.') if l == 'de' else f'{v:,}'
def furl(l, slug): return f'/{FU[l]["dir"]}/{slug}.html'
def rurl(r, l): return furl(l, r[l]['slug'])
def rmeta(r, l): U = FU[l]; return f'{r["n"]["kcal"]} kcal · {r["n"]["p"]} g {U["p"]}'
def pl_url(k, l): return furl(l, PLANS[k][l]['slug'])
def plan_avg(k):
    ts = [day_totals(k, d) for d in PLANS[k]['days']]; return {x: round(sum(t[x] for t in ts) / len(ts)) for x in ('kcal', 'p', 'c', 'f')}
def fmtx(l, x): s = ('%g' % x); return s.replace('.', ',') if l == 'de' else s
exec(open(os.path.join(HERE, 'quick_text.py'), encoding='utf-8').read())

for l in ('de', 'en'):
    T = L[l]; U = FU[l]; home = (T['home_name'], '/'); hub = f'/{U["dir"]}/'; ol = other(l)
    G = GUIDE[l]
    # ----- Rezepte -----
    for r in R:
        X = r[l]; n = r['n']
        facts = '<div class="facts s">' + ''.join(f'<div><b>{a}</b>{b}</div>' for a, b in [(U['portions'], r['serv']), (U['time'], f'{r["prep"] + r["cook"]} {U["min"]}'), (U['kcal'], f'{n["kcal"]} kcal {U["per"]}'), (U['p'], f'{n["p"]} g {U["per"]}')]) + '</div>'
        tags = '<div class="chips">' + ''.join(f'<span class="tag">{U["tags"][t]}</span>' for t in r['tags']) + '</div>'
        ings = [famt(l, i, g, d) for i, g, d in r['ing']] + X['extra']
        cold = r['id'] in ('oats', 'salat')
        mp = f'<ul><li>🧊 {U["keep"].format(d=r["fridge"] if r["id"] != "lachs" else "2–3")}</li><li>❄️ {U["keep_frz"] if r["freeze"] else U["keep_nofrz"]}</li><li>🔥 {U["cold"] if cold else U["reheat"]}</li>' + ''.join(f'<li>💡 {E(t)}</li>' for t in X['tips']) + '</ul>'
        ntab = f'<div class="tw"><table><tr><th>{U["kcal"]}</th><th>{U["p"]}</th><th>{U["c"]}</th><th>{U["f"]}</th></tr><tr><td><b>{n["kcal"]} kcal</b></td><td>{n["p"]} g</td><td>{n["c"]} g</td><td>{n["f"]} g</td></tr></table></div><p class="meta">{U["nutr_note"]}</p>'
        inplans = [k for k, P in PLANS.items() if any(r['id'] in d[:3] for d in P['days'])]
        others = [q for q in R if q is not r]; i0 = R.index(r); others = [R[(i0 + k) % len(R)] for k in (1, 2, 3)]
        body = banner(r['img'], E(X['name']), E(X['short'])) + facts + tags + \
            f'<h2>{U["ing"].format(n=r["serv"])}</h2><ul class="ing">' + ''.join(f'<li>{E(s)}</li>' for s in ings) + '</ul>' + \
            f'<h2>{U["how"]}</h2><ol class="stepsl">' + ''.join(f'<li>{E(s)}</li>' for s in X['steps']) + '</ol>' + \
            f'<h2>{U["mp"]}</h2>{mp}<h2>{U["nutr"]}</h2>{ntab}' + \
            (f'<h2>{U["in_plan"]}</h2><div class="chips">' + ''.join(f'<a href="{pl_url(k, l)}">{E(PLANS[k][l]["name"])}</a>' for k in inplans) + '</div>' if inplans else '') + \
            f'<div class="cta"><h2>{U["train"]}</h2><p>{U["train_p"]}</p><a class="btn" href="/app.html">{T["cta_b"]}</a><small>{T["cta_s"]}</small></div>' + \
            f'<h2>{U["more_r"]}</h2><div class="icards">' + ''.join(icard(q['img'], rurl(q, l), E(q[l]['name']), E(q[l]['short']), rmeta(q, l), ' ar') for q in others) + '</div>' + \
            f'<p><a href="{hub}">{U["hub_h1"]} →</a><br><a href="{qhub(l)}">{QX[l]["all"]}</a></p>'
        img = ogu(r['img'])
        ld = {"@context": "https://schema.org", "@type": "Recipe", "name": X['name'], "description": X['short'], "image": [img], "inLanguage": l,
              "author": {"@type": "Person", "name": T['author']}, "datePublished": "2026-12-08", "recipeYield": f'{r["serv"]} {U["portions"]}',
              "prepTime": f'PT{r["prep"]}M', "cookTime": f'PT{r["cook"]}M', "totalTime": f'PT{r["prep"] + r["cook"]}M',
              "recipeCategory": U['tags']['breakfast'] if 'breakfast' in r['tags'] else ('Hauptgericht' if l == 'de' else 'Main course'),
              "keywords": ', '.join(['Meal Prep'] + [U['tags'][t] for t in r['tags']]),
              "recipeIngredient": ings, "recipeInstructions": [{"@type": "HowToStep", "text": s} for s in X['steps']],
              "nutrition": {"@type": "NutritionInformation", "servingSize": f'1 {U["portions"][:-2] if l == "de" else "serving"}', "calories": f'{n["kcal"]} kcal', "proteinContent": f'{n["p"]} g', "carbohydrateContent": f'{n["c"]} g', "fatContent": f'{n["f"]} g'}}
        t = f'{X["name"]}: Meal-Prep-Rezept mit {n["p"]} g Eiweiß | Trainingstagebuch' if l == 'de' else f'{X["name"]}: Meal Prep Recipe with {n["p"]} g Protein | Trainingstagebuch'
        d = (f'{X["short"]} {n["kcal"]} kcal und {n["p"]} g Eiweiß pro Portion, hält {r["fridge"]} Tage im Kühlschrank.' if l == 'de'
             else f'{X["short"]} {n["kcal"]} kcal and {n["p"]} g protein per serving, keeps {r["fridge"]} days in the fridge.')
        page(l, rurl(r, l)[1:], t, d[:160], body, ld, [home, (U['nav'], hub), (X['name'], rurl(r, l))], 'article', alt=rurl(r, ol),
             credit=[r['img']] + [q['img'] for q in others], ogimg=img)
    # ----- Wochenpläne -----
    for k, P in PLANS.items():
        X = P[l]; m = P['mult']; avg = plan_avg(k); rids = list(dict.fromkeys(i for d in P['days'] for i in d[:3]))
        facts = '<div class="facts s">' + ''.join(f'<div><b>{a}</b>{b}</div>' for a, b in zip(U['facts'], [f'{num(l, avg["kcal"])} kcal', f'{avg["p"]} g', '2', str(len(rids))])) + '</div>'
        cards = ''
        for di, dd in enumerate(P['days']):
            t = day_totals(k, dd); b, lu, dn, sn = dd
            cell = lambda rid, mm: f'<a href="{rurl(RBY[rid], l)}">{E(RBY[rid][l]["name"])}</a>' + (f' <small>({fmtx(l, mm)}×)</small>' if mm != 1 else '')
            prepday = di in (0, 3)
            cards += f'<div class="day{" prep" if prepday else ""}"><h3>{U["wdl"][di]}<small>{num(l, t["kcal"])} kcal · {t["p"]} g {U["p"]}</small></h3>' + \
                (f'<p class="pd">🍳 {U["prepday"]}</p>' if prepday else '') + \
                f'<p><span>{U["wth"][1]}</span>{cell(b, 1)}</p><p><span>{U["wth"][2]}</span>{cell(lu, m)}</p><p><span>{U["wth"][3]}</span>{cell(dn, m)}</p><p><span>{U["wth"][4]}</span>{" · ".join(E(SN[s_][l]) for s_ in sn)}</p></div>'
        week = f'<div class="days">{cards}</div><p class="meta"><b>{U["avg"]}:</b> {num(l, avg["kcal"])} kcal · {avg["p"]} g {U["p"]} · {avg["c"]} g {U["c"]} · {avg["f"]} g {U["f"]}' + (f'. {U["mult_note"].format(m=fmtx(l, m))}' if m != 1 else '') + '</p>'
        # Meal-Prep-Termine
        split = [4, 3]; start = 0; prep_html = ''
        for (d_de, d_en, recs), nd in zip(P['prep'], split):
            dname = d_de if l == 'de' else d_en; days_idx = range(start, start + nd); start += nd
            items = []; shop = {}
            for slot, rid in enumerate(recs):
                need = sum((1 if slot == 0 else m) for _ in days_idx)
                x = max(1, math.ceil(need / RBY[rid]['serv'] * 2) / 2); s = int(round(x * RBY[rid]['serv'])); lo = round(s - need, 1)
                li = U['batch'].format(r=f'<a href="{rurl(RBY[rid], l)}">{E(RBY[rid][l]["name"])}</a>', x=fmtx(l, x), s=fmtx(l, s))
                if lo > 0: li += f' <small>· {(U["left"] if lo == 1 else U["lefts"]).format(n=fmtx(l, lo))}</small>'
                items.append(li)
                for i, g, _ in RBY[rid]['ing']: shop[i] = shop.get(i, 0) + g * x
            def sh(i, g):
                pcs = {'egg': (60, 'Eier', 'eggs'), 'banana': (120, 'Bananen', 'bananas'), 'avocado': (150, 'Avocados', 'avocados')}
                if i in pcs: c = round(g / pcs[i][0] * 2) / 2; return f'{fmtx(l, c)} {pcs[i][1 if l == "de" else 2]}'
                g = int(round(g / 10) * 10) if g >= 100 else int(round(g / 5) * 5)
                return f'{num(l, g)} {"ml" if i in ("milk", "coconut") else "g"} {NUT[i][4 if l == "de" else 5]}'
            prep_html += f'<h3>{E(dname)}</h3><ul>' + ''.join(f'<li>{x}</li>' for x in items) + '</ul>' + \
                f'<details><summary>🛒 {U["shop"].format(d=dname)}</summary><ul class="ing">' + ''.join(f'<li>{E(sh(i, g))}</li>' for i, g in sorted(shop.items(), key=lambda z: NUT[z[0]][4 if l == "de" else 5])) + f'</ul><p class="meta">{U["shop_note"]}</p></details>'
        last = (P['prep'][0][0] if l == 'de' else P['prep'][0][1])
        pp = U['prep_p'].format(d1=P['prep'][0][0 if l == 'de' else 1], n1=4, e1=U['wd'][3] if l == 'de' else 'Wednesday', d2=P['prep'][1][0 if l == 'de' else 1], n2=3)
        if l == 'de': pp = pp.replace('(Sonntag bis Mi)', '(Sonntag bis Mittwoch)')
        snacks = list(dict.fromkeys(s for d in P['days'] for s in d[3]))
        sn_html = '<ul>' + ''.join(f'<li>{E(SN[s][l])} <small>· {SN[s]["n"]["kcal"]} kcal, {SN[s]["n"]["p"]} g {U["p"]}</small></li>' for s in snacks) + '</ul>'
        body = banner(P['img'], E(X['h1']), E(X['lead'])) + facts + f'<h2>{U["for_who"]}</h2><p>{X["who"]}</p><h2>{U["wk"]}</h2>{week}' + \
            f'<h2>{U["prep_h"]}</h2><p>{E(pp)}</p>{prep_html}<h2>{U["snacks_h"]}</h2>{sn_html}' + \
            f'<div class="cta"><h2>{U["train"]}</h2><p>{U["train_p"]}</p><a class="btn" href="/app.html">{T["cta_b"]}</a><small>{T["cta_s"]}</small></div>' + \
            faqhtml(l, X['faq']) + f'<h2>{U["recipes_in"]}</h2><div class="icards">' + ''.join(icard(RBY[i]['img'], rurl(RBY[i], l), E(RBY[i][l]['name']), E(RBY[i][l]['short']), rmeta(RBY[i], l), ' ar') for i in rids) + '</div>' + \
            f'<h2>{U["tools"]}</h2><div class="chips">' + ''.join(f'<a href="{u}">{E(t)}</a>' for u, t in U['tool_links']) + f'<a href="{furl(l, G["slug"])}">{E(U["g_h1"].split(":")[0])}</a><a href="{qhub(l)}">{QX[l]["link_short"]}</a></div>'
        ld = [faqld(X['faq'])]
        page(l, pl_url(k, l)[1:], X['t'], X['d'], body, ld, [home, (U['nav'], hub), (X['name'], pl_url(k, l))], 'article', alt=pl_url(k, ol),
             credit=[P['img']] + [RBY[i]['img'] for i in rids], ogimg=ogu(P['img']))
    # ----- Meal-Prep-Ratgeber -----
    body = banner('f_guide', E(U['g_h1']), E(U['g_lead'])) + G['body'] + cta(l) + faqhtml(l, G['faq']) + \
        f'<h2>{U["plans"]}</h2><div class="icards">' + ''.join(icard(PLANS[k]['img'], pl_url(k, l), E(PLANS[k][l]['name']), E(PLANS[k][l]['lead'][:110].rsplit(' ', 1)[0] + ' …'), f'{num(l, plan_avg(k)["kcal"])} kcal · {plan_avg(k)["p"]} g {U["p"]}', ' ar') for k in PLANS) + '</div>'
    ld = [faqld(G['faq']), {"@context": "https://schema.org", "@type": "Article", "headline": U['g_h1'], "description": U['g_d'], "inLanguage": l, "author": {"@type": "Person", "name": T['author']},
          "image": ogu('f_guide'), "datePublished": "2026-12-08", "dateModified": TODAY, "mainEntityOfPage": SITE + furl(l, G['slug'])}]
    page(l, furl(l, G['slug'])[1:], U['g_t'], U['g_d'], body, ld, [home, (U['nav'], hub), (U['g_h1'].split(':')[0], furl(l, G['slug']))], 'article', alt=furl(ol, GUIDE[ol]['slug']),
         credit=['f_guide'] + [PLANS[k]['img'] for k in PLANS], ogimg=ogu('f_guide'))
    # ----- Übersicht -----
    rows = ''.join(f'<tr><td><a href="{rurl(r, l)}">{E(r[l]["name"])}</a></td><td>{r["n"]["kcal"]}</td><td>{r["n"]["p"]} g</td><td>{"2–3" if r["id"] == "lachs" else r["fridge"]} {U["days"]}</td></tr>' for r in R)
    body = banner('f_hub', U['hub_h1'], U['hub_lead']) + \
        f'<h2>{U["plans"]}</h2><div class="icards">' + ''.join(icard(PLANS[k]['img'], pl_url(k, l), E(PLANS[k][l]['name']), E(PLANS[k][l]['lead'][:110].rsplit(' ', 1)[0] + ' …'), f'{num(l, plan_avg(k)["kcal"])} kcal · {plan_avg(k)["p"]} g {U["p"]}', ' ar') for k in PLANS) + \
        icard('f_guide', furl(l, G['slug']), E(U['g_h1'].split(':')[0]), E(U['g_card']), U['start'], ' ar') + '</div>' + \
        f'<h2>{QX[l]["sec"]}</h2><p>{QX[l]["sec_p"]}</p><div class="chips">' + ''.join(phchip(l, p) for p in PHASES) + '</div><div class="icards">' + ''.join(qcard(q, l) for q in Q) + f'</div><p><a href="{qhub(l)}">{QX[l]["all"]}</a></p>' + \
        f'<h2>{U["recipes"]}</h2><div class="icards">' + ''.join(icard(r['img'], rurl(r, l), E(r[l]['name']), E(r[l]['short']), rmeta(r, l), ' ar') for r in R) + '</div>' + \
        f'<h2>{U["overview"]}</h2><div class="tw"><table><tr>' + ''.join(f'<th>{h}</th>' for h in U['th']) + f'</tr>{rows}</table></div>' + \
        f'<h2>{U["tools"]}</h2><div class="chips">' + ''.join(f'<a href="{u}">{E(t)}</a>' for u, t in U['tool_links']) + '</div>' + \
        f'<div class="cta"><h2>{U["train"]}</h2><p>{U["train_p"]}</p><a class="btn" href="/app.html">{T["cta_b"]}</a><small>{T["cta_s"]}</small></div>'
    ld = {"@context": "https://schema.org", "@type": "ItemList", "name": U['recipes'], "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": SITE + rurl(r, l), "name": r[l]['name']} for i, r in enumerate(R)]}
    page(l, f'{U["dir"]}/index.html', U['hub_t'], U['hub_d'], body, ld, [home, (U['nav'], hub)], alt=f'/{FU[ol]["dir"]}/index.html',
         credit=['f_hub', 'f_guide'] + [PLANS[k]['img'] for k in PLANS] + [q['img'] for q in Q] + [r['img'] for r in R])
