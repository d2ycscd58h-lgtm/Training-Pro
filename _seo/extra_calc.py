# Weitere Rechner + neue Rechner-Übersicht (per exec() aus generate.py)
X_JS = r'''<script>
(function(){
var de=document.documentElement.lang==='de';
function $(i){return document.getElementById(i)}
function n(i){var e=$(i);return e?parseFloat(String(e.value).replace(',','.')):NaN}
function f(x,d){var r=x.toFixed(d===undefined?0:d);return de?r.replace('.',','):r}
function t(a,b){return de?a:b}
function res(big,unit,small){return '<div class="big">'+big+(unit?' <span style="font-size:22px">'+unit+'</span>':'')+'</div><small>'+small+'</small>'}
function bind(root,fn){var r=$(root);if(!r)return;[].forEach.call(r.querySelectorAll('input,select'),function(e){e.oninput=e.onchange=fn});fn()}
function sexF(){var s=$('sex');return s&&s.value==='f'}
var bad=function(o){$(o).innerHTML='<small>'+t('Bitte alle Felder ausfüllen.','Please fill in all fields.')+'</small>'};
// Kalorienbedarf (Mifflin-St Jeor)
bind('kc',function(){var a=n('age'),h=n('h'),w=n('w'),p=n('pal');if(!(a>0&&h>0&&w>0)){bad('kout');$('ktb').innerHTML='';return}
 var bmr=10*w+6.25*h-5*a+(sexF()?-161:5),tdee=bmr*p,r=function(x){return Math.round(x/10)*10};
 $('kout').innerHTML=res(f(r(tdee)),'kcal',t('Gesamtumsatz pro Tag (Kalorienbedarf)','total daily energy expenditure'));
 $('ktb').innerHTML='<tr><th>'+t('Ziel','Goal')+'</th><th>'+t('kcal pro Tag','kcal per day')+'</th></tr>'+
 [[t('Grundumsatz (in Ruhe)','Basal metabolic rate (at rest)'),bmr],[t('Abnehmen (ca. 0,5 kg pro Woche)','Lose weight (about 0.5 kg a week)'),tdee-500],[t('Langsam abnehmen','Lose weight slowly'),tdee-250],[t('Gewicht halten','Maintain weight'),tdee],[t('Muskelaufbau (sauberer Aufbau)','Build muscle (lean bulk)'),tdee+250]]
 .map(function(x){return '<tr><td>'+x[0]+'</td><td><b>'+f(r(x[1]))+'</b></td></tr>'}).join('')});
// Protein
bind('pr',function(){var w=n('w'),g=$('goal').value.split('-'),lo=+g[0],hi=+g[1],m=n('meals');if(!(w>0)){bad('pout');return}
 $('pout').innerHTML=res(f(w*lo)+(hi>lo?'–'+f(w*hi):''),'g',t('Protein pro Tag','protein per day')+' · '+f(lo,1)+(hi>lo?'–'+f(hi,1):'')+' g/kg · '+t('ca. ','about ')+f(w*(lo+hi)/2/(m||4))+' g '+t('pro Mahlzeit bei ','per meal with ')+(m||4)+t(' Mahlzeiten',' meals'))});
// BMI
bind('bmi',function(){var h=n('h')/100,w=n('w');if(!(h>0&&w>0)){bad('bout');return}
 var b=w/(h*h),c=b<18.5?t('Untergewicht','Underweight'):b<25?t('Normalgewicht','Normal weight'):b<30?t('Übergewicht','Overweight'):t('Adipositas','Obesity');
 $('bout').innerHTML=res(f(b,1),'',c+' · '+t('Normalgewicht für deine Größe: ','Normal weight for your height: ')+f(18.5*h*h)+'–'+f(24.9*h*h)+' kg')});
// Körperfett (US Navy)
bind('bf',function(){var h=n('h'),ne=n('neck'),wa=n('waist'),hi=n('hip'),w=n('w'),F=sexF(),hp=$('hipw');if(hp)hp.style.display=F?'':'none';
 if(!(h>0&&ne>0&&wa>0)||(F&&!(hi>0))){bad('fout');return}
 var L=Math.log10,bf=F?495/(1.29579-0.35004*L(wa+hi-ne)+0.22100*L(h))-450:495/(1.0324-0.19077*L(wa-ne)+0.15456*L(h))-450;
 if(!(bf>2&&bf<60)){$('fout').innerHTML='<small>'+t('Bitte die Maße prüfen (Taille größer als Hals?).','Please check your measurements (waist larger than neck?).')+'</small>';return}
 var cat=F?(bf<14?t('sehr niedrig','very low'):bf<21?t('sportlich','athletic'):bf<25?t('fit','fit'):bf<32?t('durchschnittlich','average'):t('erhöht','high')):(bf<6?t('sehr niedrig','very low'):bf<14?t('sportlich','athletic'):bf<18?t('fit','fit'):bf<25?t('durchschnittlich','average'):t('erhöht','high'));
 $('fout').innerHTML=res(f(bf,1),'%',t('geschätzter Körperfettanteil · ','estimated body fat · ')+cat+(w>0?' · '+t('Fettmasse ','fat mass ')+f(w*bf/100,1)+' kg · '+t('fettfreie Masse ','lean mass ')+f(w*(1-bf/100),1)+' kg':''))});
// FFMI
bind('ff',function(){var h=n('h')/100,w=n('w'),bf=n('bfp');if(!(h>0&&w>0&&bf>=0&&bf<70)){bad('ffout');return}
 var lean=w*(1-bf/100),ff=lean/(h*h),adj=ff+6.1*(1.8-h),F=sexF(),c;
 if(F)c=adj<15?t('unter dem Durchschnitt','below average'):adj<17?t('durchschnittlich','average'):adj<18.5?t('überdurchschnittlich','above average'):adj<20?t('sehr gut trainiert','very muscular'):t('außergewöhnlich hoch','exceptionally high');
 else c=adj<18?t('unter dem Durchschnitt','below average'):adj<20?t('durchschnittlich','average'):adj<22?t('überdurchschnittlich','above average'):adj<23.5?t('sehr gut trainiert','very muscular'):adj<25?t('außergewöhnlich','exceptional'):t('über der natürlichen Grenze von ca. 25','above the natural limit of about 25');
 $('ffout').innerHTML=res(f(adj,1),'',t('FFMI (auf 1,80 m normiert) · ','FFMI (normalized to 1.80 m) · ')+c+' · '+t('ungenormt ','raw ')+f(ff,1)+' · '+t('fettfreie Masse ','lean mass ')+f(lean,1)+' kg')});
// Aufwärmsätze
bind('wu',function(){var W=n('ww'),B=+$('bar').value,o=$('wtb');if(!(W>0)){bad('wout');o.innerHTML='';return}
 var r=function(x){return Math.max(B,Math.round(x/2.5)*2.5)},S=[],last=-1;
 if(B>0&&W>B*1.5){S.push([B,10]);last=B}
 [[.4,5],[.6,3],[.8,2]].forEach(function(p){var x=r(W*p[0]);if(x>last&&x<W){S.push([x,p[1]]);last=x}});
 if(!S.length)S.push([r(W*.5),8]);
 $('wout').innerHTML=res(f(W,W%1?1:0),'kg',t('Arbeitsgewicht · ','working weight · ')+S.length+t(' Aufwärmsätze davor',' warm-up sets first'));
 o.innerHTML='<tr><th>'+t('Satz','Set')+'</th><th>'+t('Gewicht','Weight')+'</th><th>'+t('Wiederholungen','Reps')+'</th></tr>'+S.map(function(s,i){return '<tr><td>'+t('Aufwärmen ','Warm-up ')+(i+1)+'</td><td><b>'+f(s[0],s[0]%1?1:0)+' kg</b>'+(s[0]===B&&B>0?' '+t('(leere Stange)','(empty bar)'):'')+'</td><td>'+s[1]+'</td></tr>'}).join('')+'<tr><td><b>'+t('Arbeitssätze','Working sets')+'</b></td><td><b>'+f(W,W%1?1:0)+' kg</b></td><td>'+t('laut Plan','as planned')+'</td></tr>'});
// Wilks & DOTS
bind('wd',function(){var bw=n('bw'),tot=n('tot'),F=sexF();if(!(bw>0&&tot>0)){bad('dout');return}
 var b=Math.min(Math.max(bw,40),F?150:210),dc=F?[-0.0000010706,0.0005158568,-0.1126655495,13.6175032,-57.96288]:[-0.000001093,0.0007391293,-0.1918759221,24.0900756,-307.75076];
 var dots=tot*500/(dc[0]*Math.pow(b,4)+dc[1]*Math.pow(b,3)+dc[2]*b*b+dc[3]*b+dc[4]);
 var wc=F?[594.31747775582,-27.23842536447,0.82112226871,-0.00930733913,4.731582e-05,-9.054e-08]:[-216.0475144,16.2606339,-0.002388645,-0.00113732,7.01863e-06,-1.291e-08],x=Math.min(Math.max(bw,F?26.51:40),F?154.53:201.9),den=0;
 wc.forEach(function(c,i){den+=c*Math.pow(x,i)});var wil=tot*500/den;
 $('dout').innerHTML=res(f(dots,1),'',t('DOTS-Punkte','DOTS points')+' · Wilks: <b style="color:#fff">'+f(wil,1)+'</b> · '+t('relativ: ','relative: ')+f(tot/bw,2)+' × '+t('Körpergewicht','bodyweight'))});
})();
</script>'''

def inp(i, lab, val, step='1', mode='decimal', extra=''):
    return f'<div{extra}><label for="{i}">{lab}</label><input id="{i}" type="number" inputmode="{mode}" min="0" step="{step}" value="{val}"></div>'
def sel(i, lab, opts):
    return f'<div><label for="{i}">{lab}</label><select id="{i}">' + ''.join(f'<option value="{v}">{E(n)}</option>' for v, n in opts) + '</select></div>'

XC = {
 'de': dict(
  sex=('Geschlecht', [('m', 'Mann'), ('f', 'Frau')]), age='Alter (Jahre)', h='Größe (cm)', w='Gewicht (kg)',
  calcs=[
   dict(id='kc', slug='kalorienbedarf-rechner', img='food', name='Kalorienbedarf-Rechner', card='Grundumsatz, Gesamtumsatz und Kalorien zum Abnehmen oder für Muskelaufbau.',
     t='Kalorienbedarf-Rechner: Grundumsatz & Gesamtumsatz berechnen | Trainingstagebuch',
     d='Kostenloser Kalorienbedarf-Rechner: Berechne Grundumsatz und Gesamtumsatz und sieh, wie viele Kalorien du zum Abnehmen, Halten oder für Muskelaufbau brauchst.',
     h1='Kalorienbedarf-Rechner: Wie viele Kalorien brauchst du?', lead='Berechne deinen Grundumsatz und Gesamtumsatz und sieh sofort, wie viel du essen solltest, um abzunehmen, dein Gewicht zu halten oder Muskeln aufzubauen.',
     form='row:sex,age|row:h,w|pal', out='kout', table='ktb',
     text='''<h2>Wie wird der Kalorienbedarf berechnet?</h2><p>Der Rechner nutzt die Mifflin-St-Jeor-Formel, die in Studien als eine der genauesten Schätzungen für den Grundumsatz gilt. Der Grundumsatz ist die Energie, die dein Körper in völliger Ruhe verbraucht. Multipliziert mit deinem Aktivitätsfaktor (PAL-Wert) ergibt sich dein Gesamtumsatz, also das, was du an einem normalen Tag verbrauchst.</p>
<h2>Kalorien für Muskelaufbau und Abnehmen</h2><p>Zum Abnehmen reicht ein Defizit von etwa 300–500 kcal pro Tag. So verlierst du Fett, ohne dass Kraft und Muskeln stark leiden, besonders wenn du weiter Krafttraining machst und genug Protein isst. Für Muskelaufbau ist ein kleiner Überschuss von etwa 200–300 kcal sinnvoll, mehr landet meist als Fett auf den Hüften.</p>
<p>Wichtig: Jede Formel ist eine Schätzung. Beobachte dein Gewicht 2–3 Wochen lang und passe die Kalorien dann um 100–200 kcal an.</p>''',
     faq=[('Was ist der Unterschied zwischen Grundumsatz und Gesamtumsatz?', 'Der Grundumsatz ist der Energieverbrauch in Ruhe. Der Gesamtumsatz enthält zusätzlich Alltag, Arbeit und Sport und ist damit die Zahl, an der du dich beim Essen orientierst.'),
          ('Welchen Aktivitätsfaktor soll ich wählen?', 'Im Zweifel den niedrigeren. Die meisten Menschen überschätzen ihre Aktivität. Bei einem Bürojob und 3–4 Trainings pro Woche passt meist „leicht aktiv“ oder „mäßig aktiv“.')]),
   dict(id='pr', slug='protein-rechner', img='c_pr', name='Protein-Rechner', card='Wie viel Eiweiß pro Tag für Muskelaufbau, Diät oder Gesundheit?',
     t='Protein-Rechner: Wie viel Eiweiß pro Tag für Muskelaufbau? | Trainingstagebuch',
     d='Kostenloser Protein-Rechner: Wie viel Eiweiß brauchst du pro Tag für Muskelaufbau, in der Diät oder für die Gesundheit? Mit Menge pro Mahlzeit.',
     h1='Protein-Rechner: Wie viel Eiweiß brauchst du am Tag?', lead='Gib dein Gewicht und dein Ziel ein und sieh, wie viel Protein du pro Tag und pro Mahlzeit essen solltest.',
     form='row:w,meals|goal', out='pout',
     text='''<h2>Wie viel Protein für Muskelaufbau?</h2><p>Für Erwachsene ohne Sport empfiehlt die Deutsche Gesellschaft für Ernährung 0,8 g Protein pro Kilogramm Körpergewicht. Wer Krafttraining macht, profitiert von mehr: Eine große Auswertung vieler Studien (Morton und Kollegen, 2018) fand, dass der Muskelaufbau bis etwa 1,6 g/kg deutlich zunimmt, darüber flacht der Effekt ab. 2,2 g/kg gelten als sinnvolle Obergrenze.</p>
<h2>Protein in der Diät</h2><p>Isst du weniger Kalorien, als du verbrauchst, hilft eine höhere Proteinmenge, die Muskeln zu erhalten. Hier sind 2,0–2,4 g/kg Körpergewicht üblich.</p>
<p>Verteile das Protein auf 3–5 Mahlzeiten mit jeweils etwa 20–40 g. Gute Quellen sind Magerquark, Skyr, Eier, Hähnchen, Fisch, Hülsenfrüchte und Tofu. Bei Nierenerkrankungen sprich bitte vorher mit deiner Ärztin oder deinem Arzt.</p>''',
     faq=[('Ist zu viel Protein schädlich?', 'Für gesunde Menschen gelten Mengen bis etwa 2 g/kg als unbedenklich. Bei Nierenerkrankungen sollte die Proteinmenge ärztlich abgesprochen werden.'),
          ('Brauche ich Proteinpulver?', 'Nein. Es ist nur eine bequeme Ergänzung, wenn du deinen Bedarf mit normalem Essen schwer erreichst.')]),
   dict(id='bmi', slug='bmi-rechner', img='c_bmi', name='BMI-Rechner', card='Body-Mass-Index berechnen und Normalgewicht für deine Größe sehen.',
     t='BMI-Rechner: Body-Mass-Index berechnen | Trainingstagebuch', d='Kostenloser BMI-Rechner: Berechne deinen Body-Mass-Index und sieh, welches Gewicht für deine Größe als Normalgewicht gilt, mit Hinweisen für Sportler.',
     h1='BMI-Rechner: Body-Mass-Index berechnen', lead='Größe und Gewicht eingeben: Der Rechner zeigt deinen BMI, die Einordnung nach der WHO und dein Normalgewicht.',
     form='row:h,w', out='bout',
     text='''<h2>So wird der BMI berechnet</h2><p>BMI = Gewicht in kg ÷ (Größe in m)². Die Weltgesundheitsorganisation teilt ein in Untergewicht (unter 18,5), Normalgewicht (18,5–24,9), Übergewicht (25–29,9) und Adipositas (ab 30).</p>
<table><tr><th>BMI</th><th>Einordnung (WHO)</th></tr><tr><td>unter 18,5</td><td>Untergewicht</td></tr><tr><td>18,5 – 24,9</td><td>Normalgewicht</td></tr><tr><td>25 – 29,9</td><td>Übergewicht</td></tr><tr><td>ab 30</td><td>Adipositas</td></tr></table>
<h2>Warum der BMI bei Kraftsportlern täuscht</h2><p>Der BMI unterscheidet nicht zwischen Fett und Muskeln. Wer viel Muskelmasse hat, landet schnell im Bereich „Übergewicht“, obwohl er schlank ist. Aussagekräftiger sind dann der <a href="/rechner/koerperfett-rechner.html">Körperfettanteil</a> und der <a href="/rechner/ffmi-rechner.html">FFMI</a>.</p>''',
     faq=[('Gilt der BMI auch für Kinder?', 'Nein. Für Kinder und Jugendliche werden altersabhängige Perzentilen verwendet, die der Rechner nicht abbildet.'),
          ('Ist ein BMI von 26 bei Sportlern schlimm?', 'Nicht unbedingt. Bei viel Muskelmasse ist der BMI wenig aussagekräftig. Miss lieber deinen Taillenumfang oder Körperfettanteil.')]),
   dict(id='bf', slug='koerperfett-rechner', img='c_bf', name='Körperfett-Rechner', card='Körperfettanteil mit dem Maßband schätzen (US-Navy-Methode).',
     t='Körperfett-Rechner: Körperfettanteil mit Maßband berechnen | Trainingstagebuch', d='Kostenloser Körperfett-Rechner nach der US-Navy-Methode: Körperfettanteil mit Maßband aus Hals-, Taillen- und Hüftumfang schätzen.',
     h1='Körperfett-Rechner: Körperfettanteil mit dem Maßband', lead='Alles, was du brauchst, ist ein Maßband. Aus Größe, Hals- und Taillenumfang (bei Frauen zusätzlich Hüfte) schätzt der Rechner deinen Körperfettanteil.',
     form='row:sex,h|row:neck,waist|row:hip,w', out='fout',
     text='''<h2>So misst du richtig</h2><div class="steps"><div class="step"><b>Hals:</b> direkt unter dem Kehlkopf, Maßband leicht schräg nach unten.</div><div class="step"><b>Taille:</b> Männer auf Höhe des Bauchnabels, Frauen an der schmalsten Stelle. Entspannt ausatmen, nicht einziehen.</div><div class="step"><b>Hüfte (Frauen):</b> an der breitesten Stelle des Pos.</div><div class="step">Morgens vor dem Frühstück messen und jeden Wert zweimal nehmen.</div></div>
<h2>Wie genau ist die US-Navy-Methode?</h2><p>Die Formel wurde vom US-Militär entwickelt und liegt bei den meisten Menschen wenige Prozentpunkte neben aufwendigen Messungen. Für den Verlauf ist sie sehr gut geeignet: Miss alle paar Wochen unter gleichen Bedingungen und achte auf den Trend.</p>
<table><tr><th>Einordnung</th><th>Männer</th><th>Frauen</th></tr><tr><td>sportlich</td><td>6–13 %</td><td>14–20 %</td></tr><tr><td>fit</td><td>14–17 %</td><td>21–24 %</td></tr><tr><td>durchschnittlich</td><td>18–24 %</td><td>25–31 %</td></tr><tr><td>erhöht</td><td>ab 25 %</td><td>ab 32 %</td></tr></table>''',
     faq=[('Warum brauche ich bei Frauen den Hüftumfang?', 'Frauen speichern mehr Fett an Hüfte und Oberschenkeln. Die Formel für Frauen bezieht deshalb den Hüftumfang mit ein.'),
          ('Wofür brauche ich das Gewicht?', 'Nur, um Fettmasse und fettfreie Masse in Kilogramm anzuzeigen. Den Körperfettanteil berechnet der Rechner auch ohne.')]),
   dict(id='ff', slug='ffmi-rechner', img='c_ff', name='FFMI-Rechner', card='Fettfreie-Masse-Index: Wie muskulös bist du im Vergleich?',
     t='FFMI-Rechner: Fettfreie-Masse-Index berechnen | Trainingstagebuch', d='Kostenloser FFMI-Rechner: Berechne deinen Fettfreie-Masse-Index aus Größe, Gewicht und Körperfett und sieh, wie muskulös du im Vergleich bist.',
     h1='FFMI-Rechner: Wie muskulös bist du?', lead='Der FFMI zeigt, wie viel fettfreie Masse du im Verhältnis zu deiner Größe hast. Anders als der BMI misst er also Muskeln statt Gewicht.',
     form='row:sex,h|row:w,bfp', out='ffout',
     text='''<h2>Was ist der FFMI?</h2><p>FFMI steht für Fat-Free Mass Index: fettfreie Masse in kg ÷ (Größe in m)². Damit größere Menschen nicht automatisch höhere Werte haben, wird der Wert auf eine Größe von 1,80 m normiert. Deinen Körperfettanteil kannst du mit dem <a href="/rechner/koerperfett-rechner.html">Körperfett-Rechner</a> schätzen.</p>
<table><tr><th>FFMI (normiert)</th><th>Männer</th><th>Frauen</th></tr><tr><td>unter dem Durchschnitt</td><td>unter 18</td><td>unter 15</td></tr><tr><td>durchschnittlich</td><td>18–20</td><td>15–17</td></tr><tr><td>überdurchschnittlich</td><td>20–22</td><td>17–18,5</td></tr><tr><td>sehr gut trainiert</td><td>22–23,5</td><td>18,5–20</td></tr><tr><td>außergewöhnlich</td><td>ab 23,5</td><td>ab 20</td></tr></table>
<p>Die Werte sind grobe Orientierungswerte. Eine bekannte Studie an Bodybuildern (Kouri und Kollegen, 1995) fand bei Sportlern ohne Doping Werte bis etwa 25.</p>''',
     faq=[('Wie genau ist der FFMI?', 'Er ist nur so genau wie der eingegebene Körperfettanteil. Für den Verlauf über Monate ist er trotzdem ein guter Maßstab.'),
          ('Was ist ein guter FFMI?', 'Bei Männern sind Werte über 20, bei Frauen über 17 überdurchschnittlich. Wer mehrere Jahre gezielt trainiert, kommt oft auf 22–24 (Männer).')]),
   dict(id='wu', slug='aufwaermsaetze-rechner', img='c_wu', name='Aufwärmsätze-Rechner', card='Die richtigen Aufwärmgewichte vor deinem ersten schweren Satz.',
     t='Aufwärmsätze-Rechner: Richtig aufwärmen beim Krafttraining | Trainingstagebuch', d='Kostenloser Aufwärmsätze-Rechner: Gib dein Arbeitsgewicht ein und erhalte die passenden Aufwärmsätze mit Gewicht und Wiederholungen.',
     h1='Aufwärmsätze-Rechner: Richtig aufwärmen vor schweren Sätzen', lead='Gib das Gewicht deiner Arbeitssätze ein. Der Rechner zeigt dir, mit welchen Gewichten und Wiederholungen du dich davor aufwärmst.',
     form='row:ww,bar', out='wout', table='wtb',
     text='''<h2>Warum Aufwärmsätze?</h2><p>Aufwärmsätze bereiten Muskeln, Gelenke und Nervensystem auf das schwere Gewicht vor und sind eine gute Gelegenheit, die Technik noch einmal zu üben. Sie sollen dich aber nicht ermüden: Deshalb steigt das Gewicht, während die Wiederholungen sinken.</p>
<p>Das Schema: leere Stange × 10, dann 40 % × 5, 60 % × 3 und 80 % × 2 des Arbeitsgewichts, gerundet auf 2,5 kg. Bei leichten Gewichten fallen einzelne Stufen weg. In der Trainingstagebuch-App kannst du Aufwärmsätze markieren, dann zählen sie nicht für Ziele und Rekorde.</p>''',
     faq=[('Brauche ich bei jeder Übung Aufwärmsätze?', 'Vor allem bei der ersten schweren Übung und bei großen Grundübungen. Bei späteren Übungen für dieselben Muskeln reicht oft ein leichter Satz.'),
          ('Wie lange Pause zwischen den Aufwärmsätzen?', 'Kurz, etwa 30–60 Sekunden. Vor dem ersten Arbeitssatz ruhig 1–2 Minuten.')]),
   dict(id='wd', slug='wilks-dots-rechner', img='c_wd', name='Wilks- & DOTS-Rechner', card='Wie stark bist du im Verhältnis zu deinem Körpergewicht?',
     t='Wilks- und DOTS-Rechner: Kraft im Verhältnis zum Körpergewicht | Trainingstagebuch', d='Kostenloser Wilks- und DOTS-Rechner: Vergleiche deine Kraft unabhängig vom Körpergewicht, für Kniebeuge, Bankdrücken, Kreuzheben oder das Total.',
     h1='Wilks- und DOTS-Rechner: Wie stark bist du wirklich?', lead='Wer ist stärker: 60 kg Körpergewicht mit 120 kg Kreuzheben oder 100 kg mit 180 kg? DOTS- und Wilks-Punkte machen Kraft über alle Gewichtsklassen vergleichbar.',
     form='row:sex,bw|tot', out='dout',
     text='''<h2>Was sind DOTS und Wilks?</h2><p>Beide Formeln rechnen dein gehobenes Gewicht so um, dass Athleten unterschiedlicher Gewichtsklassen vergleichbar werden. Wilks wurde jahrzehntelang im Kraftdreikampf verwendet. DOTS ist eine neuere Formel, die viele Verbände heute nutzen, weil sie bei sehr leichten und sehr schweren Athleten fairer ist.</p>
<p>Klassisch gibst du dein Total aus Kniebeuge, Bankdrücken und Kreuzheben ein. Du kannst aber auch eine einzelne Übung eingeben, um z. B. deine Fortschritte beim Bankdrücken über Monate zu vergleichen, auch wenn sich dein Körpergewicht ändert.</p>''',
     faq=[('Welche Formel ist besser, Wilks oder DOTS?', 'DOTS gilt als die modernere und fairere Formel. Wilks ist bekannter und wird für ältere Rekorde noch oft angegeben. Der Rechner zeigt beide.'),
          ('Kann ich mein 1RM schätzen statt es zu testen?', 'Ja, mit dem 1RM-Rechner aus einem Satz mit mehreren Wiederholungen.')]),
  ],
  fields=dict(pal=('Aktivität', [('1.2', 'kaum Bewegung (Bürojob, kein Sport)'), ('1.375', 'leicht aktiv (1–3× Sport pro Woche)'), ('1.55', 'mäßig aktiv (3–5× Sport pro Woche)'), ('1.725', 'sehr aktiv (6–7× Sport pro Woche)'), ('1.9', 'extrem aktiv (körperliche Arbeit + Sport)')]),
    goal=('Dein Ziel', [('1.6-2.2', 'Muskelaufbau mit Krafttraining'), ('2-2.4', 'Abnehmen und Muskeln erhalten'), ('1.2-1.6', 'Ausdauersport'), ('0.8-0.8', 'kein Sport (Grundbedarf)')]),
    meals='Mahlzeiten pro Tag', neck='Halsumfang (cm)', waist='Taillenumfang (cm)', hip='Hüftumfang (cm)', bfp='Körperfett (%)', ww='Arbeitsgewicht (kg)',
    bar=('Stange', [('20', 'Langhantel 20 kg'), ('15', 'Frauenstange 15 kg'), ('10', 'SZ-Stange 10 kg'), ('0', 'Kurzhantel / Maschine')]), bw='Körpergewicht (kg)', tot='Gehobenes Gewicht (kg) – Total oder eine Übung'),
  hub_t='Kostenlose Fitness-Rechner: Kalorien, Protein, 1RM & mehr | Trainingstagebuch', hub_d='9 kostenlose Fitness-Rechner: Kalorienbedarf, Protein, BMI, Körperfett, FFMI, 1RM, Aufwärmsätze, Hantelscheiben und Wilks/DOTS.',
  hub_h1='Kostenlose Fitness-Rechner', hub_lead='Kalorien, Protein, Maximalkraft und mehr: schnelle Helfer fürs Training, kostenlos und ohne Anmeldung. Alle Eingaben bleiben in deinem Browser.',
  g_train='Rechner fürs Training', g_body='Rechner für Ernährung und Körper', more='Weitere Rechner', privacy='Deine Eingaben werden nur in deinem Browser berechnet und nicht gespeichert oder gesendet.'),
 'en': dict(
  sex=('Sex', [('m', 'Male'), ('f', 'Female')]), age='Age (years)', h='Height (cm)', w='Weight (kg)',
  calcs=[
   dict(id='kc', slug='calorie-calculator', img='food', name='Calorie calculator', card='BMR, TDEE and calories to lose weight or build muscle.',
     t='Calorie Calculator: BMR & TDEE (Free) | Trainingstagebuch', d='Free calorie calculator: work out your BMR and TDEE and see how many calories you need to lose weight, maintain or build muscle.',
     h1='Calorie Calculator: How Many Calories Do You Need?', lead='Work out your basal metabolic rate and total daily energy expenditure and instantly see how much to eat to lose weight, maintain or build muscle.',
     form='row:sex,age|row:h,w|pal', out='kout', table='ktb',
     text='''<h2>How is calorie need calculated?</h2><p>The calculator uses the Mifflin-St Jeor equation, which studies rate as one of the most accurate estimates of basal metabolic rate (BMR). BMR is the energy your body uses at complete rest. Multiplied by your activity factor, it gives your total daily energy expenditure (TDEE): what you burn on a normal day.</p>
<h2>Calories for building muscle and losing fat</h2><p>A deficit of about 300–500 kcal a day is enough to lose fat without losing much strength or muscle, especially if you keep lifting and eat enough protein. For building muscle a small surplus of about 200–300 kcal works best; more usually ends up as fat.</p>
<p>Every formula is an estimate. Track your weight for 2–3 weeks and then adjust by 100–200 kcal.</p>''',
     faq=[('What is the difference between BMR and TDEE?', 'BMR is your energy use at rest. TDEE adds daily life, work and exercise, so it is the number to base your eating on.'),
          ('Which activity level should I pick?', 'If in doubt, the lower one. Most people overestimate their activity. With a desk job and 3–4 workouts a week, “lightly active” or “moderately active” usually fits.')]),
   dict(id='pr', slug='protein-calculator', img='c_pr', name='Protein calculator', card='How much protein per day for muscle, fat loss or health?',
     t='Protein Calculator: How Much Protein to Build Muscle? | Trainingstagebuch', d='Free protein calculator: how much protein do you need per day to build muscle, during a diet or for health? Including amount per meal.',
     h1='Protein Calculator: How Much Protein Do You Need a Day?', lead='Enter your weight and goal and see how much protein to eat per day and per meal.',
     form='row:w,meals|goal', out='pout',
     text='''<h2>How much protein to build muscle?</h2><p>For sedentary adults the general recommendation is 0.8 g of protein per kilogram of bodyweight. If you lift, you benefit from more: a large meta-analysis (Morton and colleagues, 2018) found that muscle gains increase up to about 1.6 g/kg and level off above that. 2.2 g/kg is a sensible upper limit.</p>
<h2>Protein while dieting</h2><p>When you eat fewer calories than you burn, more protein helps preserve muscle. 2.0–2.4 g/kg of bodyweight is common here.</p>
<p>Spread your protein over 3–5 meals of about 20–40 g each. Good sources are Greek yogurt, skyr, eggs, chicken, fish, legumes and tofu. If you have kidney disease, talk to your doctor first.</p>''',
     faq=[('Is too much protein harmful?', 'For healthy people, intakes up to about 2 g/kg are considered safe. With kidney disease, protein intake should be agreed with a doctor.'),
          ('Do I need protein powder?', 'No. It is just a convenient addition if you struggle to reach your target with normal food.')]),
   dict(id='bmi', slug='bmi-calculator', img='c_bmi', name='BMI calculator', card='Calculate your body mass index and healthy weight range.',
     t='BMI Calculator: Body Mass Index (Free) | Trainingstagebuch', d='Free BMI calculator: calculate your body mass index and see the healthy weight range for your height, with notes for people who lift.',
     h1='BMI Calculator: Calculate Your Body Mass Index', lead='Enter your height and weight: the calculator shows your BMI, the WHO category and your healthy weight range.',
     form='row:h,w', out='bout',
     text='''<h2>How BMI is calculated</h2><p>BMI = weight in kg ÷ (height in m)². The World Health Organization classifies underweight (below 18.5), normal weight (18.5–24.9), overweight (25–29.9) and obesity (30 and above).</p>
<table><tr><th>BMI</th><th>Category (WHO)</th></tr><tr><td>below 18.5</td><td>Underweight</td></tr><tr><td>18.5 – 24.9</td><td>Normal weight</td></tr><tr><td>25 – 29.9</td><td>Overweight</td></tr><tr><td>30 and above</td><td>Obesity</td></tr></table>
<h2>Why BMI misleads people who lift</h2><p>BMI does not distinguish fat from muscle. With a lot of muscle you quickly land in “overweight” even if you are lean. Your <a href="/en/calculators/body-fat-calculator.html">body fat percentage</a> and <a href="/en/calculators/ffmi-calculator.html">FFMI</a> tell you more.</p>''',
     faq=[('Does BMI apply to children?', 'No. Children and teenagers use age-based percentiles, which this calculator does not cover.'),
          ('Is a BMI of 26 bad if I lift?', 'Not necessarily. With a lot of muscle mass BMI says little. Measure your waist or body fat instead.')]),
   dict(id='bf', slug='body-fat-calculator', img='c_bf', name='Body fat calculator', card='Estimate your body fat with a tape measure (US Navy method).',
     t='Body Fat Calculator: US Navy Method (Tape Measure) | Trainingstagebuch', d='Free body fat calculator using the US Navy method: estimate your body fat percentage from neck, waist and hip measurements.',
     h1='Body Fat Calculator: Measure Body Fat with a Tape', lead='All you need is a tape measure. From your height, neck and waist (plus hips for women) the calculator estimates your body fat percentage.',
     form='row:sex,h|row:neck,waist|row:hip,w', out='fout',
     text='''<h2>How to measure</h2><div class="steps"><div class="step"><b>Neck:</b> just below the larynx, tape sloping slightly down.</div><div class="step"><b>Waist:</b> men at the navel, women at the narrowest point. Breathe out normally, don't suck in.</div><div class="step"><b>Hips (women):</b> at the widest point of the glutes.</div><div class="step">Measure in the morning before breakfast and take every measurement twice.</div></div>
<h2>How accurate is the US Navy method?</h2><p>The formula was developed by the US military and for most people lands within a few percentage points of lab methods. It is great for tracking: measure every few weeks under the same conditions and watch the trend.</p>
<table><tr><th>Category</th><th>Men</th><th>Women</th></tr><tr><td>athletic</td><td>6–13%</td><td>14–20%</td></tr><tr><td>fit</td><td>14–17%</td><td>21–24%</td></tr><tr><td>average</td><td>18–24%</td><td>25–31%</td></tr><tr><td>high</td><td>25% +</td><td>32% +</td></tr></table>''',
     faq=[('Why do women need a hip measurement?', 'Women store more fat on hips and thighs, so the formula for women includes the hip circumference.'),
          ('Why enter my weight?', 'Only to show fat mass and lean mass in kilograms. The body fat percentage works without it.')]),
   dict(id='ff', slug='ffmi-calculator', img='c_ff', name='FFMI calculator', card='Fat-free mass index: how muscular are you?',
     t='FFMI Calculator: Fat-Free Mass Index | Trainingstagebuch', d='Free FFMI calculator: work out your fat-free mass index from height, weight and body fat and see how muscular you are in comparison.',
     h1='FFMI Calculator: How Muscular Are You?', lead='FFMI shows how much lean mass you carry relative to your height. Unlike BMI it measures muscle rather than weight.',
     form='row:sex,h|row:w,bfp', out='ffout',
     text='''<h2>What is FFMI?</h2><p>FFMI stands for fat-free mass index: lean mass in kg ÷ (height in m)². So that taller people don't automatically score higher, the value is normalized to a height of 1.80 m. Estimate your body fat with the <a href="/en/calculators/body-fat-calculator.html">body fat calculator</a>.</p>
<table><tr><th>FFMI (normalized)</th><th>Men</th><th>Women</th></tr><tr><td>below average</td><td>below 18</td><td>below 15</td></tr><tr><td>average</td><td>18–20</td><td>15–17</td></tr><tr><td>above average</td><td>20–22</td><td>17–18.5</td></tr><tr><td>very muscular</td><td>22–23.5</td><td>18.5–20</td></tr><tr><td>exceptional</td><td>23.5 +</td><td>20 +</td></tr></table>
<p>These are rough guide values. A well-known study of bodybuilders (Kouri and colleagues, 1995) found values up to about 25 in drug-free athletes.</p>''',
     faq=[('How accurate is FFMI?', 'Only as accurate as the body fat percentage you enter. For tracking over months it is still a good measure.'),
          ('What is a good FFMI?', 'Above 20 for men and above 17 for women is above average. Many men who train consistently for years reach 22–24.')]),
   dict(id='wu', slug='warm-up-calculator', img='c_wu', name='Warm-up calculator', card='The right warm-up weights before your first heavy set.',
     t='Warm-Up Set Calculator for Lifting | Trainingstagebuch', d='Free warm-up calculator: enter your working weight and get the right warm-up sets with weight and reps.',
     h1='Warm-Up Calculator: Warm Up Right Before Heavy Sets', lead='Enter the weight of your working sets. The calculator shows which weights and reps to warm up with.',
     form='row:ww,bar', out='wout', table='wtb',
     text='''<h2>Why warm-up sets?</h2><p>Warm-up sets prepare muscles, joints and nervous system for the heavy weight and let you rehearse the technique. They should not tire you, which is why the weight goes up while the reps go down.</p>
<p>The scheme: empty bar × 10, then 40% × 5, 60% × 3 and 80% × 2 of your working weight, rounded to 2.5 kg. With light weights some steps are skipped. In the Trainingstagebuch app you can mark warm-up sets so they don't count toward targets and records.</p>''',
     faq=[('Do I need warm-up sets for every exercise?', 'Mainly for the first heavy exercise and for big compound lifts. For later exercises hitting the same muscles, one light set is usually enough.'),
          ('How long to rest between warm-up sets?', 'Short, about 30–60 seconds. Before the first working set take 1–2 minutes.')]),
   dict(id='wd', slug='wilks-dots-calculator', img='c_wd', name='Wilks & DOTS calculator', card='How strong are you relative to your bodyweight?',
     t='Wilks & DOTS Calculator: Strength Relative to Bodyweight | Trainingstagebuch', d='Free Wilks and DOTS calculator: compare your strength regardless of bodyweight, for squat, bench press, deadlift or your total.',
     h1='Wilks & DOTS Calculator: How Strong Are You Really?', lead='Who is stronger: 60 kg bodyweight with a 120 kg deadlift or 100 kg with 180 kg? DOTS and Wilks points make strength comparable across weight classes.',
     form='row:sex,bw|tot', out='dout',
     text='''<h2>What are DOTS and Wilks?</h2><p>Both formulas convert the weight you lift so that athletes of different weight classes can be compared. Wilks was used in powerlifting for decades. DOTS is a newer formula many federations now use because it is fairer to very light and very heavy lifters.</p>
<p>Classically you enter your total of squat, bench press and deadlift. You can also enter a single lift, e.g. to compare your bench press progress over months even as your bodyweight changes.</p>''',
     faq=[('Which is better, Wilks or DOTS?', 'DOTS is considered the more modern and fairer formula. Wilks is better known and still quoted for older records. The calculator shows both.'),
          ('Can I estimate my 1RM instead of testing it?', 'Yes, with the one rep max calculator from a set of several reps.')]),
  ],
  fields=dict(pal=('Activity', [('1.2', 'sedentary (desk job, no exercise)'), ('1.375', 'lightly active (exercise 1–3× a week)'), ('1.55', 'moderately active (exercise 3–5× a week)'), ('1.725', 'very active (exercise 6–7× a week)'), ('1.9', 'extremely active (physical job + exercise)')]),
    goal=('Your goal', [('1.6-2.2', 'Build muscle with strength training'), ('2-2.4', 'Lose fat and keep muscle'), ('1.2-1.6', 'Endurance sports'), ('0.8-0.8', 'No exercise (baseline)')]),
    meals='Meals per day', neck='Neck (cm)', waist='Waist (cm)', hip='Hips (cm)', bfp='Body fat (%)', ww='Working weight (kg)',
    bar=('Bar', [('20', 'Olympic bar 20 kg'), ('15', "Women's bar 15 kg"), ('10', 'EZ bar 10 kg'), ('0', 'Dumbbell / machine')]), bw='Bodyweight (kg)', tot='Weight lifted (kg) – total or one lift'),
  hub_t='Free Fitness Calculators: Calories, Protein, 1RM & More | Trainingstagebuch', hub_d='9 free fitness calculators: calories, protein, BMI, body fat, FFMI, one rep max, warm-up sets, barbell plates and Wilks/DOTS.',
  hub_h1='Free fitness calculators', hub_lead='Calories, protein, max strength and more: quick training helpers, free and without sign-up. Everything you enter stays in your browser.',
  g_train='Training calculators', g_body='Nutrition & body calculators', more='More calculators', privacy='Your inputs are calculated only in your browser and are never stored or sent.'),
}
DEFAULTS = dict(age='30', h='178', w='80', meals='4', neck='38', waist='85', hip='98', bfp='15', ww='100', bw='80', tot='400')
STEP = dict(age='1', h='1', w='0.5', meals='1', neck='0.5', waist='0.5', hip='0.5', bfp='0.5', ww='2.5', bw='0.5', tot='2.5')

def calc_form(c, l):
    X = XC[l]; F = X['fields']
    def one(k):
        if k == 'sex': return sel('sex', *X['sex'])
        if k in ('pal', 'goal', 'bar'): return sel(k, *F[k])
        lab = X[k] if k in ('age', 'h', 'w') else F[k]
        return inp(k, lab, DEFAULTS[k], STEP[k], 'numeric' if k in ('age', 'meals') else 'decimal', ' id="hipw"' if k == 'hip' else '')
    out = ''
    for part in c['form'].split('|'):
        if part.startswith('row:'): out += '<div class="row">' + ''.join(one(k) for k in part[4:].split(',')) + '</div>'
        else: out += '<div style="margin-bottom:12px">' + one(part) + '</div>'
    return f'<div class="calc" id="{c["id"]}">{out}<div class="res" id="{c["out"]}"></div></div>' + (f'<div class="tw"><table id="{c["table"]}"></table></div>' if c.get('table') else '')

OLD = {'de': [('1rm-rechner', '1RM-Rechner', CALC['de']['orm_card'], 'calc'), ('scheiben-rechner', 'Scheiben-Rechner', CALC['de']['pl_card'], 'c_pl')],
       'en': [('one-rep-max-calculator', 'One rep max calculator', CALC['en']['orm_card'], 'calc'), ('plate-calculator', 'Plate calculator', CALC['en']['pl_card'], 'c_pl')]}
for l in ('de', 'en'):
    T = L[l]; X = XC[l]; home = (T['home_name'], '/'); hubu = f'/{T["calc"]}/'; tools = CALC[l]['tools']
    cs = X['calcs']; ocs = {c['id']: c for c in XC[other(l)]['calcs']}
    allc = [(f'{hubu}{c["slug"]}.html', c['name']) for c in cs] + [(f'{hubu}{s}.html', n) for s, n, _, _ in OLD[l]]
    for c in cs:
        url = f'{hubu}{c["slug"]}.html'
        chips = ''.join(f'<a href="{u}">{E(n)}</a>' for u, n in allc if u != url)
        body = banner(c['img'], E(c['h1']), E(c['lead'])) + calc_form(c, l) + f'<p class="meta">🔒 {X["privacy"]}</p>' + cta(l) + c['text'] + faqhtml(l, c['faq']) + \
            f'<h2>{X["more"]}</h2><div class="chips">{chips}<a href="/{T["pl"]}/">{T["nav_pl"]} →</a></div>'
        page(l, url[1:], c['t'], c['d'], body, [faqld(c['faq']), app_ld(c['name'], SITE + url, c['d'])], [home, (tools, hubu), (c['name'], url)],
             alt=f'/{L[other(l)]["calc"]}/{ocs[c["id"]]["slug"]}.html', script=X_JS, credit=[c['img']])
    train = [(s, n, d, k) for s, n, d, k in OLD[l]] + [(c['slug'], c['name'], c['card'], c['img']) for c in cs if c['id'] in ('wu', 'wd')]
    bodyc = [(c['slug'], c['name'], c['card'], c['img']) for c in cs if c['id'] not in ('wu', 'wd')]
    grid = lambda xs: '<div class="icards">' + ''.join(icard(k, f'{hubu}{s}.html', E(n), E(d)) for s, n, d, k in xs) + '</div>'
    body = banner('c_hub', X['hub_h1'], X['hub_lead']) + f'<h2>{X["g_train"]}</h2>' + grid(train) + f'<h2>{X["g_body"]}</h2>' + grid(bodyc) + cta(l)
    ld = {"@context": "https://schema.org", "@type": "ItemList", "name": X['hub_h1'], "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": SITE + u, "name": n} for i, (u, n) in enumerate(allc)]}
    page(l, f'{T["calc"]}/index.html', X['hub_t'], X['hub_d'], body, ld, [home, (tools, hubu)], alt=f'/{L[other(l)]["calc"]}/index.html', credit=['c_hub', 'calc', 'c_pl'] + [c['img'] for c in cs])
