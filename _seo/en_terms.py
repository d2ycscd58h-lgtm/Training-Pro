T = {
'Front-Pulldown-Maschine':'front pulldown machine','Abduktoren-Maschine':'hip abduction machine','Adduktoren (Oberschenkel innen)':'adductors (inner thighs)','Adduktoren-Maschine':'hip adduction machine','Adduktoren':'adductors',
'Arme':'arms','Bank oder Box':'bench or box','Barren / Dipstation':'parallel bars / dip station','Bauchmaschine':'ab crunch machine','Bauchroller':'ab wheel',
'Beinbeuger (hintere Oberschenkel)':'hamstrings (back of the thighs)','Beinbeuger-Maschine sitzend':'seated leg curl machine','Beinbeuger-Maschine':'leg curl machine','Beinbeuger':'hamstrings',
'Beinpresse':'leg press','Beinstrecker-Maschine':'leg extension machine','Beweglichkeit':'mobility','Bizeps (langer Kopf)':'biceps (long head)','Bizepsmaschine':'biceps curl machine','Bizeps':'biceps',
'Oberarmmuskel (Brachialis)':'brachialis','Brachialis':'brachialis','Brustpresse schräg':'incline chest press machine','Brustpresse':'chest press machine','Butterfly-Maschine':'pec deck machine',
'Crosstrainer':'elliptical','Eigengewicht oder Hantelscheibe':'bodyweight or weight plate','Eigengewicht oder Langhantel':'bodyweight or barbell','Eigengewicht':'bodyweight','Ergometer':'stationary bike',
'Flachbank':'flat bench','Waden (Gastrocnemius)':'calves (gastrocnemius)','Gastrocnemius':'gastrocnemius','Gesäß (großer Gesäßmuskel)':'glutes (gluteus maximus)',
'seitliches Gesäß (mittlerer Gesäßmuskel)':'side glutes (gluteus medius)','seitliches Gesäß':'side glutes','Gesäß':'glutes','Griffkraft':'grip strength','Hackenschmidt-Maschine':'hack squat machine',
'Herz-Kreislauf':'cardiovascular system','Hyperextension-Bank':'hyperextension bench','Hüftbeuger':'hip flexors','Kabelzug mit Fußschlaufe':'cable with ankle strap','Kabelzug mit Seil':'cable with rope',
'Kurzhantel oder Kabelzug':'dumbbell or cable','Kabelzug':'cable machine','Kickback-Maschine':'glute kickback machine','Klimmzug-Maschine oder Band':'assisted pull-up machine or band','Klimmzugstange':'pull-up bar',
'Kurzhantel oder Kettlebell':'dumbbell or kettlebell','Kurzhanteln oder Eigengewicht':'dumbbells or bodyweight','Kurzhanteln oder Langhantel':'dumbbells or barbell','Langhantel oder Kurzhanteln':'barbell or dumbbells',
'Kurzhanteln':'dumbbells','Kurzhantel':'dumbbell','Langhantel':'barbell','breiter Rückenmuskel (Latissimus)':'lats (latissimus dorsi)','Latissimus':'lats','Latzug-Maschine':'lat pulldown machine','Front-Pulldown-Maschine':'front pulldown machine',
'Laufband':'treadmill','Matte':'mat','Multipresse':'Smith machine','Negativbank':'decline bench','Oberschenkel':'thighs','Quadrizeps':'quadriceps','Rack':'rack','Reverse-Butterfly-Maschine':'reverse pec deck machine',
'Rotatorenmanschette':'rotator cuff','Rudergerät':'rowing machine','Rudermaschine':'seated row machine','Rumpf (Bauch, unterer Rücken)':'core (abs, lower back)','Rumpf':'core',
'unterer Rücken (Rückenstrecker)':'lower back (erector spinae)','mittlerer Rücken':'mid back','oberer Rücken':'upper back','unterer Rücken':'lower back','Rücken':'back','SZ-Stange oder Kabel':'EZ bar or cable','SZ-Stange':'EZ bar',
'Schollenmuskel (Soleus)':'soleus','Schollenmuskel':'soleus','Schrägbank':'incline bench','Schultern (alle Anteile)':'shoulders (all heads)','Schultern (vordere und seitliche)':'shoulders (front and side delts)','Schulterpresse':'shoulder press machine',
'Schultern':'shoulders','Scottbank':'preacher bench','Seitheben-Maschine':'lateral raise machine','Springseil':'jump rope','Stepper':'stair stepper','T-Bar oder Landmine':'T-bar or landmine','oberer Trapez':'upper traps','Trapez':'traps',
'Trizeps (langer Kopf)':'triceps (long head)','Trizepsmaschine':'triceps machine','Trizeps':'triceps','Unterarmbeuger':'forearm flexors','Unterarme':'forearms','Wadenmaschine sitzend':'seated calf machine','Wadenmaschine':'calf raise machine','Waden':'calves',
'enger Griff':'close grip','ganzer Körper':'whole body','gerader Bauchmuskel':'rectus abdominis','hintere Schulter':'rear delts','obere Brust':'upper chest','untere Brust':'lower chest','Brust':'chest','schräge Bauchmuskeln':'obliques',
'seitliche Schulter':'side delts','unterer Bauch':'lower abs','vordere Schulter':'front delts','Beine':'legs','Bank':'bench',
}
import re
_K = sorted(T, key=len, reverse=True)
_R = re.compile('|'.join(re.escape(k) for k in _K))
def en(s): return _R.sub(lambda m: T[m.group(0)], s)
