# Schnelle Rezepte für die Trainingsphasen: Seiten (per exec() aus generate.py, nach extra_food.py; Texte in quick_text.py)
for l in ('de', 'en'):
    T = L[l]; U = FU[l]; X0 = QX[l]; home = (T['home_name'], '/'); hub = f'/{U["dir"]}/'; ol = other(l)
    # ----- Rezeptseiten -----
    for qi, q in enumerate(Q):
        X = q[l]; n = q['n']
        facts = '<div class="facts s">' + ''.join(f'<div><b>{a}</b>{b}</div>' for a, b in [(U['portions'], 1), (U['time'], f'{q["time"]} {U["min"]}'), (U['kcal'], f'{n["kcal"]} kcal'), (U['p'], f'{n["p"]} g')]) + '</div>'
        chips = '<div class="chips">' + f'<span class="tag">⏱ {X0["ready"].format(t=q["time"])}</span>' + ''.join(phchip(l, p) for p in q['phases']) + '</div>'
        ings = [famt(l, i, g, d) for i, g, d in q['ing']] + X['extra']
        ntab = f'<div class="tw"><table><tr><th>{U["kcal"]}</th><th>{U["p"]}</th><th>{U["c"]}</th><th>{U["f"]}</th></tr><tr><td><b>{n["kcal"]} kcal</b></td><td>{n["p"]} g</td><td>{n["c"]} g</td><td>{n["f"]} g</td></tr></table></div><p class="meta">{U["nutr_note"]}</p>'
        same = [o for o in Q if o is not q and set(o['phases']) & set(q['phases'])]
        rest = [o for o in Q if o is not q and o not in same]
        others = (same + rest)[:3]
        body = banner(q['img'], E(X['name']), E(X['short'])) + facts + chips + \
            f'<h2>{X0["ing1"]}</h2><ul class="ing">' + ''.join(f'<li>{E(s)}</li>' for s in ings) + '</ul>' + \
            f'<h2>{U["how"]}</h2><ol class="stepsl">' + ''.join(f'<li>{E(s)}</li>' for s in X['steps']) + '</ol>' + \
            f'<h2>{X0["when"]}</h2><p>{E(X["when"])}</p>' + \
            f'<h2>{X0["tips"]}</h2><ul>' + ''.join(f'<li>💡 {E(t)}</li>' for t in X['tips']) + '</ul>' + \
            f'<h2>{U["nutr"]}</h2>{ntab}' + \
            f'<div class="cta"><h2>{U["train"]}</h2><p>{U["train_p"]}</p><a class="btn" href="/app.html">{T["cta_b"]}</a><small>{T["cta_s"]}</small></div>' + \
            f'<h2>{X0["more"]}</h2><div class="icards">' + ''.join(qcard(o, l) for o in others) + '</div>' + \
            f'<p><a href="{qhub(l)}">{X0["back"]} →</a><br><a href="{hub}">{X0["mp_link"]}</a></p>'
        img = ogu(q['img'])
        ld = {"@context": "https://schema.org", "@type": "Recipe", "name": X['name'], "description": X['short'], "image": [img], "inLanguage": l,
              "author": {"@type": "Person", "name": T['author']}, "datePublished": "2026-12-08", "recipeYield": f'1 {U["portions"][:-2] if l == "de" else "serving"}',
              "prepTime": f'PT{q["time"]}M', "totalTime": f'PT{q["time"]}M', "recipeCategory": X0['cat'].get(q['id'], 'Hauptgericht' if l == 'de' else 'Main course'),
              "keywords": ', '.join([X0['link_short'], 'Fitness'] + [PHASES[p][l] for p in q['phases']]),
              "recipeIngredient": ings, "recipeInstructions": [{"@type": "HowToStep", "text": s} for s in X['steps']],
              "nutrition": {"@type": "NutritionInformation", "servingSize": f'1 {U["portions"][:-2] if l == "de" else "serving"}', "calories": f'{n["kcal"]} kcal', "proteinContent": f'{n["p"]} g', "carbohydrateContent": f'{n["c"]} g', "fatContent": f'{n["f"]} g'}}
        t = (f'{X["name"]}: in {q["time"]} Minuten, {n["p"]} g Eiweiß | Trainingstagebuch' if l == 'de'
             else f'{X["name"]}: {q["time"]} Minutes, {n["p"]} g Protein | Trainingstagebuch')
        d = (f'{X["short"]} {n["kcal"]} kcal und {n["p"]} g Eiweiß, fertig in {q["time"]} Minuten.' if l == 'de'
             else f'{X["short"]} {n["kcal"]} kcal and {n["p"]} g protein, ready in {q["time"]} minutes.')
        page(l, qurl(q, l)[1:], t, d[:160], body, ld, [home, (U['nav'], hub), (X0['link_short'], qhub(l)), (X['name'], qurl(q, l))], 'article', alt=qurl(q, ol),
             credit=[q['img']] + [o['img'] for o in others], ogimg=img)
    # ----- Übersicht schnelle Rezepte -----
    jump = '<p class="meta">' + X0['jump'] + '</p><div class="chips">' + ''.join(f'<a href="#{X0["anchors"][p]}">{PHASES[p]["icon"]} {PHASES[p][l]}</a>' for p in PHASES) + '</div>'
    secs = ''
    for p in PHASES:
        h, txt, bl = X0['ph'][p]
        secs += f'<h2 id="{X0["anchors"][p]}">{PHASES[p]["icon"]} {PHASES[p][l]}: {E(h)}</h2><p>{E(txt)}</p><ul>' + ''.join(f'<li>{E(b)}</li>' for b in bl) + '</ul>' + \
            '<div class="icards">' + ''.join(qcard(q, l) for q in Q if p in q['phases']) + '</div>'
    rows = ''.join(f'<tr><td><a href="{qurl(q, l)}">{E(q[l]["name"])}</a></td><td>{q["time"]} {U["min"]}</td><td>{q["n"]["kcal"]}</td><td>{q["n"]["p"]} g</td><td>{", ".join(PHASES[p][l] for p in q["phases"])}</td></tr>' for q in Q)
    body = banner('q_hub', E(X0['h1']), E(X0['lead'])) + jump + secs + \
        f'<h2>{X0["overview"]}</h2><div class="tw"><table><tr>' + ''.join(f'<th>{h}</th>' for h in X0['th']) + f'</tr>{rows}</table></div>' + \
        f'<div class="cta"><h2>{U["train"]}</h2><p>{U["train_p"]}</p><a class="btn" href="/app.html">{T["cta_b"]}</a><small>{T["cta_s"]}</small></div>' + \
        faqhtml(l, X0['faq']) + \
        f'<h2>{U["plans"]}</h2><div class="icards">' + ''.join(icard(PLANS[k]['img'], pl_url(k, l), E(PLANS[k][l]['name']), E(PLANS[k][l]['lead'][:110].rsplit(' ', 1)[0] + ' …'), f'{num(l, plan_avg(k)["kcal"])} kcal · {plan_avg(k)["p"]} g {U["p"]}', ' ar') for k in PLANS) + \
        icard('f_hub', hub, E(U['hub_h1']), E(U['hub_lead'][:110].rsplit(' ', 1)[0] + ' …'), U['recipes'], ' ar') + '</div>' + \
        f'<h2>{U["tools"]}</h2><div class="chips">' + ''.join(f'<a href="{u}">{E(t)}</a>' for u, t in U['tool_links']) + '</div>'
    ld = [faqld(X0['faq']), {"@context": "https://schema.org", "@type": "ItemList", "name": X0['h1'], "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": SITE + qurl(q, l), "name": q[l]['name']} for i, q in enumerate(Q)]}]
    page(l, qhub(l)[1:], X0['t'], X0['d'], body, ld, [home, (U['nav'], hub), (X0['link_short'], qhub(l))], 'article', alt=qhub(ol),
         credit=['q_hub'] + [q['img'] for q in Q] + [PLANS[k]['img'] for k in PLANS] + ['f_hub'], ogimg=ogu('q_hub'))
