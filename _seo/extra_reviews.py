# Bewertungsseite (DE /bewertungen.html, EN /en/reviews.html).
# Ablauf: Besucher schicken eine Bewertung über das Formular in die Sammlung „feedback“ (lesen nur Inhaber).
# Oliver prüft sie im Bakeup-Dashboard; freigegebene Bewertungen werden in /reviews.json eingetragen
# (Felder: name, stars 1–5, text, date JJJJ-MM-TT, lang de|en) und erscheinen beim nächsten Erzeugen der Seiten.
REVS = json.load(open(os.path.join(ROOT, 'reviews.json'), encoding='utf-8'))
REVS = sorted(REVS, key=lambda r: r['date'], reverse=True)
RV = {
 'de': dict(path='bewertungen.html', t='Bewertungen zur App Trainingstagebuch – echte Meinungen von Nutzern',
   d='Was Nutzer über die Trainings-App Trainingstagebuch sagen. Lies Bewertungen oder schreib selbst eine – nach Prüfung erscheint sie hier.',
   h1='Bewertungen', lead='Was Nutzer über das Trainingstagebuch sagen. Du nutzt die App? Dann schreib gern selbst eine Bewertung – ehrlich, auch wenn dir etwas fehlt.',
   empty='Noch keine Bewertungen. Schreib die erste!', avg='von 5 Sternen', n1='Bewertung', nn='Bewertungen',
   form_h='Bewertung schreiben', stars='Deine Bewertung', name='Vorname oder Spitzname', name_ph='z. B. Max', text='Deine Erfahrung', text_ph='Was gefällt dir, was fehlt dir?',
   send='Bewertung absenden', ok='Danke! Deine Bewertung wird geprüft und erscheint dann hier.', err='Das hat nicht geklappt. Bitte versuch es später noch einmal.',
   miss='Bitte wähle Sterne und schreib ein paar Worte.', off='Das Formular funktioniert nur auf meintrainingstagebuch.com.',
   rules='So prüfen wir Bewertungen: Wir lesen jede Bewertung, bevor sie erscheint, und veröffentlichen positive wie negative gleichermaßen. Wir entfernen nur Beleidigungen, Werbung, Spam und Texte ohne Bezug zur App. Ob eine Person die App gekauft hat, können wir nicht bei jeder Bewertung prüfen. Bewertungen werden nicht bezahlt oder belohnt.',
   privacy='Gespeichert werden nur Sterne, Name und Text. Mit dem Absenden erlaubst du, dass wir die Bewertung mit deinem Vornamen veröffentlichen. Mehr in der <a href="/datenschutz.html">Datenschutzerklärung</a>.',
   verified='Kauf bestätigt', lang_lbl={'de':'Deutsch','en':'Englisch'}, home='Startseite', loc='de-DE'),
 'en': dict(path='en/reviews.html', t='Trainingstagebuch app reviews – real opinions from users',
   d='What users say about the Trainingstagebuch workout app. Read reviews or write your own – it appears here after a quick check.',
   h1='Reviews', lead='What users say about Trainingstagebuch. Using the app? Write your own review – honest, even if something is missing.',
   empty='No reviews yet. Write the first one!', avg='out of 5 stars', n1='review', nn='reviews',
   form_h='Write a review', stars='Your rating', name='First name or nickname', name_ph='e.g. Max', text='Your experience', text_ph='What do you like, what is missing?',
   send='Submit review', ok='Thanks! Your review will be checked and then appear here.', err='That didn\'t work. Please try again later.',
   miss='Please choose stars and write a few words.', off='The form only works on meintrainingstagebuch.com.',
   rules='How we check reviews: we read every review before it appears and publish positive and negative ones alike. We only remove insults, advertising, spam and texts unrelated to the app. We cannot check for every review whether the person bought the app. Reviews are never paid for or rewarded.',
   privacy='Only stars, name and text are stored. By submitting you allow us to publish the review with your first name. More in the <a href="/datenschutz.html">privacy policy</a> (German).',
   verified='Purchase confirmed', lang_lbl={'de':'German','en':'English'}, home='Home', loc='en-GB'),
}
REV_CSS = '''<style>.rw-sum{display:flex;align-items:center;gap:14px;margin:6px 0 18px}.rw-big{font-size:44px;font-weight:800;letter-spacing:-.02em}
.rw-st{color:#f5b301;letter-spacing:2px}.rw-list{display:grid;gap:12px}.rw{background:#17191d;border:1px solid #262a31;border-radius:16px;padding:14px 16px}
.rw-h{display:flex;justify-content:space-between;gap:10px;flex-wrap:wrap;font-size:14px;color:#9aa0a8}.rw-h b{color:#fff}.rw p{margin:8px 0 0;white-space:pre-line}
.rw-v{display:inline-block;margin-left:6px;font-size:12px;color:#4ade80}.rw-form{background:#17191d;border:1px solid #262a31;border-radius:16px;padding:16px;margin-top:10px}
.rw-form label{display:block;font-weight:600;margin:12px 0 6px}.rw-form input[type=text],.rw-form textarea{width:100%;box-sizing:border-box;background:#0f1012;color:#fff;border:1px solid #2c3139;border-radius:12px;padding:11px 12px;font:inherit}
.rw-form textarea{min-height:120px;resize:vertical}.rw-pick{display:flex;gap:6px}.rw-pick button{font-size:30px;line-height:1;background:none;border:0;color:#3a3f47;cursor:pointer;padding:2px}
.rw-pick button.on{color:#f5b301}.rw-msg{margin-top:10px;font-weight:600}.rw-note{font-size:13px;color:#8a9099;line-height:1.5;margin-top:14px}</style>'''
def stars_txt(n): return '★' * n + '☆' * (5 - n)
for l in ('de', 'en'):
    R = RV[l]; O = RV['en' if l == 'de' else 'de']
    if REVS:
        avg = sum(r['stars'] for r in REVS) / len(REVS)
        sumh = f'<div class="rw-sum"><span class="rw-big">{avg:.1f}'.replace('.', ',' if l == 'de' else '.') + f'</span><div><div class="rw-st" aria-hidden="true">{stars_txt(round(avg))}</div><div class="small">{R["avg"]} · {len(REVS)} {R["n1"] if len(REVS) == 1 else R["nn"]}</div></div></div>'
        import datetime as _dt
        items = ''.join(f'''<article class="rw"><div class="rw-h"><span><b>{E(r["name"])}</b>{f'<span class="rw-v">✓ {R["verified"]}</span>' if r.get("verified") else ''}</span><span>{_dt.date.fromisoformat(r["date"]).strftime("%d.%m.%Y" if l == "de" else "%d %b %Y")}{'' if r.get("lang", "de") == l else ' · ' + R["lang_lbl"][r.get("lang", "de")]}</span></div>
<div class="rw-st" aria-label="{r["stars"]}/5">{stars_txt(r["stars"])}</div><p>{E(r["text"])}</p></article>''' for r in REVS)
        listh = sumh + f'<div class="rw-list">{items}</div>'
    else:
        listh = f'<p class="lead" style="margin:6px 0 18px">{R["empty"]}</p>'
    body = f'''{REV_CSS}<h1>{R["h1"]}</h1><p class="lead">{R["lead"]}</p>{listh}
<h2 id="schreiben">{R["form_h"]}</h2>
<form class="rw-form" id="rvf" novalidate>
<label>{R["stars"]}</label><div class="rw-pick" id="rvs">{''.join(f'<button type="button" data-v="{i}" aria-label="{i}/5">★</button>' for i in range(1, 6))}</div>
<label for="rvn">{R["name"]}</label><input type="text" id="rvn" maxlength="40" placeholder="{R["name_ph"]}" autocomplete="given-name">
<label for="rvt">{R["text"]}</label><textarea id="rvt" maxlength="1200" placeholder="{R["text_ph"]}"></textarea>
<button class="btn" type="submit" style="margin-top:14px">{R["send"]}</button><div class="rw-msg" id="rvm" role="status"></div>
<p class="rw-note">{R["privacy"]}</p></form>
<p class="rw-note">{R["rules"]}</p>{cta(l)}'''
    js = '''<script>(()=>{const f=document.getElementById('rvf'),m=document.getElementById('rvm');let st=0;
document.querySelectorAll('#rvs button').forEach(b=>b.onclick=()=>{st=+b.dataset.v;document.querySelectorAll('#rvs button').forEach(x=>x.classList.toggle('on',+x.dataset.v<=st));});
f.onsubmit=async e=>{e.preventDefault();const n=document.getElementById('rvn').value.trim().slice(0,40),t=document.getElementById('rvt').value.trim().slice(0,1200);
if(!st||t.length<3){m.textContent=%s;return;}
if(location.hostname.replace(/^www\\./,'')!=='meintrainingstagebuch.com'){m.textContent=%s;return;}
const b=f.querySelector('button[type=submit]');b.disabled=true;
try{const r=await fetch('/_data/feedback',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({message:'Bewertung '+st+'/5: '+t,name:n||null,appVersion:'website',lang:%s})});
if(!r.ok)throw 0;f.querySelectorAll('input,textarea,.rw-pick button').forEach(x=>x.disabled=true);m.textContent=%s;}catch(_){b.disabled=false;m.textContent=%s;}};})();</script>''' % (json.dumps(R['miss']), json.dumps(R['off']), json.dumps(l), json.dumps(R['ok']), json.dumps(R['err']))
    ld = None
    page(l, R['path'], R['t'], R['d'], body, ld, [(L[l]['home_name'], '/'), (R['h1'], '/' + R['path'])], alt='/' + O['path'], script=js)
