# Trainingsplan-Seiten (wird von generate.py mit exec() eingebunden und nutzt dessen Hilfsfunktionen)
PROGS = {p['id']: p for p in D['PROGRAMS']}
COMPOUND = {'squat', 'deadlift', 'benchbb', 'ohp', 'rdl', 'legpress', 'chestpress', 'latpull', 'gobletsquat', 'inclinedb', 'machinerow',
            'hipthrust', 'pullup', 'cablerow', 'dbrow', 'ohpdb', 'tbarrow', 'bulgarian', 'walklunge'}
WD = {'de': ['Mo', 'Di', 'Mi', 'Do', 'Fr', 'Sa', 'So'], 'en': ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']}

def prescription(pid, x, i, l):
    de = l == 'de'; s = 'Sek.' if de else 's'; m = 'Min.' if de else 'min'
    if timed(x): return (f'3 × 30–60 {s}', f'60 {s}')
    if pid == '5x5': return ('1 × 5' if x['id'] == 'deadlift' else '5 × 5', f'3–5 {m}')
    if pid == 'fb2':
        if i < 2: return ('4 × 4–6', f'2–3 {m}')
        return ('3 × 6–8' if x['id'] != 'hanglegraise' else '3 × 8–12', f'2 {m}' if i < 3 else f'90 {s}')
    if pid == 'beg3': return (('3 × 10–12', f'90 {s}') if x['id'] in COMPOUND else ('2–3 × 12–15', f'60 {s}'))
    return (('3 × 8–12', f'90 {s} – 2 {m}') if x['id'] in COMPOUND else ('3 × 10–15', f'60–90 {s}'))

PLAN_TXT = {
 'de': {
  'beg3': dict(slug='anfaenger-ganzkoerper-trainingsplan', img='plans', art='trainingsplan-anfaenger-fitnessstudio',
    h1='Trainingsplan für Anfänger: Ganzkörper 3× pro Woche', t='Trainingsplan für Anfänger im Fitnessstudio (Ganzkörper, 3× pro Woche) | Trainingstagebuch',
    d='Kostenloser Trainingsplan für Anfänger im Fitnessstudio: zwei Ganzkörper-Einheiten im Wechsel, 3× pro Woche, mit Sätzen, Wiederholungen und Pausen.',
    lead='Der ideale Start im Fitnessstudio: zwei Ganzkörper-Trainings, die du abwechselnd dreimal pro Woche machst. Viele Übungen laufen an Maschinen, damit du die Bewegungen sicher lernst.',
    facts=[('Ziel', 'Muskelaufbau & Grundkraft'), ('Level', 'Einsteiger'), ('Tage', '3 pro Woche'), ('Dauer', 'ca. 45–60 Min.')],
    week=[[0, 2, 4], [0, 1, 0]], weeknote='Woche 1: A – B – A, Woche 2: B – A – B. So trainierst du jede Einheit gleich oft.',
    why='Als Anfänger reagiert dein Körper auf fast jeden Trainingsreiz. Ganzkörpertraining nutzt das am besten: Jeder Muskel wird dreimal pro Woche trainiert, und du übst die wichtigsten Bewegungen oft genug, um sie schnell sicher zu beherrschen. Maschinen wie Beinpresse und Brustpresse führen die Bewegung, freie Übungen wie Goblet Squat und Kurzhantel-Schrägbankdrücken bereiten dich auf die Langhantel vor.',
    prog='Schaffst du bei einer Übung in allen Sätzen die obere Grenze (z. B. 3 × 12), erhöhst du beim nächsten Mal das Gewicht um die kleinste Stufe und arbeitest dich wieder hoch.',
    faq=[('Wie lange sollte ich den Anfänger-Trainingsplan machen?', 'Etwa 8 bis 12 Wochen, solange du regelmäßig stärker wirst. Danach kannst du auf einen Oberkörper/Unterkörper- oder Push/Pull/Beine-Plan wechseln.'),
         ('Kann ich auch nur 2× pro Woche trainieren?', 'Ja. Mach dann Training A und B im Wechsel. Du wirst trotzdem stärker, nur etwas langsamer.'),
         ('Was mache ich, wenn eine Maschine besetzt ist?', 'Nimm eine ähnliche Übung für dieselbe Muskelgruppe, z. B. Kurzhantel-Bankdrücken statt Brustpresse. Im Übungslexikon findest du passende Alternativen.')]),
  'fb2': dict(slug='ganzkoerper-trainingsplan-2x-pro-woche', img='plans', art='ganzkoerpertraining-2x-pro-woche',
    h1='Ganzkörper-Trainingsplan: 2× pro Woche stärker werden', t='Ganzkörper-Trainingsplan 2× pro Woche (Kraft) | Trainingstagebuch',
    d='Ganzkörper-Trainingsplan für 2 Tage pro Woche: Kniebeuge, Kreuzheben, Bankdrücken, Schulterdrücken und Klimmzüge. Mit Sätzen, Wiederholungen und Steigerung.',
    lead='Wenig Zeit, aber trotzdem stärker werden? Zwei schwere Ganzkörper-Einheiten pro Woche mit den großen Grundübungen reichen dafür völlig aus.',
    facts=[('Ziel', 'Maximalkraft'), ('Level', 'Einsteiger bis Fortgeschrittene'), ('Tage', '2 pro Woche'), ('Dauer', 'ca. 50–70 Min.')],
    week=[[0, 3], [0, 1]], weeknote='Zwischen den Einheiten sollten mindestens zwei Tage Pause liegen, z. B. Montag und Donnerstag oder Dienstag und Freitag.',
    why='Jede Einheit beginnt mit einer schweren Beinübung, gefolgt von einer Drück- und einer Zugübung. So trainierst du mit nur zwei Terminen den ganzen Körper und hast genug Zeit zur Erholung. Durch die niedrigen Wiederholungszahlen steht die Kraft im Vordergrund.',
    prog='Schaffst du bei den ersten beiden Übungen 4 × 6 sauber, kommen beim nächsten Mal 2,5 kg dazu (bei Kreuzheben und Kniebeuge auch 5 kg). Hängst du drei Einheiten fest, reduziere um 10 % und steigere dich erneut.',
    faq=[('Reichen 2 Trainings pro Woche für Muskelaufbau?', 'Ja, besonders für Einsteiger und Wiedereinsteiger. Wichtig ist, dass du jede Woche ein bisschen mehr Gewicht oder Wiederholungen schaffst.'),
         ('Kann ich Klimmzüge ersetzen?', 'Wenn du noch keinen Klimmzug schaffst, nimm Klimmzüge mit Unterstützung oder Latziehen.')]),
  '5x5': dict(slug='5x5-trainingsplan', img='plans', art='progressive-ueberlastung',
    h1='5×5 Trainingsplan: Kraft mit den Langhantel-Grundübungen', t='5x5 Trainingsplan: Kraft aufbauen mit Langhantel | Trainingstagebuch',
    d='Der 5x5 Trainingsplan: zwei Einheiten A und B mit Kniebeuge, Bankdrücken, Rudern, Schulterdrücken und Kreuzheben. 3× pro Woche, mit Steigerung.',
    lead='Der Klassiker für mehr Kraft: drei Langhantel-Übungen pro Training, je fünf Sätze à fünf Wiederholungen, und jedes Mal ein bisschen mehr Gewicht.',
    facts=[('Ziel', 'Maximalkraft'), ('Level', 'Einsteiger bis Fortgeschrittene'), ('Tage', '3 pro Woche'), ('Dauer', 'ca. 45–60 Min.')],
    week=[[0, 2, 4], [0, 1, 0]], weeknote='Woche 1: A – B – A, Woche 2: B – A – B. Kniebeugen machst du in jedem Training.',
    why='Fünf Sätze à fünf Wiederholungen liegen genau zwischen Kraft- und Muskelaufbau-Training. Die Übungen sind wenige, aber sie bewegen viel Gewicht und trainieren den ganzen Körper. Da du jedes Training schwerer wirst, siehst du deinen Fortschritt schwarz auf weiß.',
    prog='Schaffst du alle 5 × 5, kommen beim nächsten Training 2,5 kg auf Kniebeuge, Bankdrücken, Rudern und Schulterdrücken, beim Kreuzheben 5 kg. Hängst du dreimal hintereinander fest, gehst du 10 % zurück und steigerst dich erneut.',
    faq=[('Mit welchem Gewicht fange ich bei 5x5 an?', 'Lieber zu leicht als zu schwer: etwa 50–60 % des Gewichts, das du fünfmal schaffen würdest. So lernst du die Technik und hast viele Wochen, in denen du steigern kannst.'),
         ('Warum Kreuzheben nur 1 × 5?', 'Kreuzheben ist sehr anstrengend für Rücken und Nervensystem und kommt nach den Kniebeugen. Ein schwerer Satz reicht als Reiz.'),
         ('Was ist das Aufwärmen bei 5x5?', 'Vor jeder Übung ein paar leichte Sätze mit steigendem Gewicht. Der Aufwärmsätze-Rechner zeigt dir die passenden Gewichte.')]),
  'ppl': dict(slug='push-pull-beine-trainingsplan', img='plans', art='push-pull-beine-split',
    h1='Push Pull Beine Trainingsplan (3 oder 6 Tage pro Woche)', t='Push Pull Beine Trainingsplan: 3 oder 6 Tage | Trainingstagebuch',
    d='Push Pull Beine Trainingsplan mit allen Übungen, Sätzen und Wiederholungen. Als 3er-Split mit 3 oder 6 Trainingstagen pro Woche, ideal für Muskelaufbau.',
    lead='Der beliebteste Split für Muskelaufbau: ein Tag für Drückübungen (Brust, Schultern, Trizeps), einer für Zugübungen (Rücken, Bizeps) und einer für die Beine.',
    facts=[('Ziel', 'Muskelaufbau'), ('Level', 'Fortgeschrittene'), ('Tage', '3 oder 6 pro Woche'), ('Dauer', 'ca. 60 Min.')],
    week=[[0, 2, 4], [0, 1, 2]], weeknote='3 Tage: Push – Pull – Beine mit je einem Ruhetag. Wer mehr trainieren möchte, macht den Durchgang zweimal pro Woche (Mo–Sa) und ruht am Sonntag.',
    why='Weil an jedem Tag nur zusammengehörige Muskeln arbeiten, kannst du pro Muskelgruppe mehr Sätze machen und dich trotzdem erholen. Mit 6 Tagen trainierst du jeden Muskel zweimal pro Woche, das ist für den Muskelaufbau besonders wirksam.',
    prog='Arbeite im Bereich von 8–12 Wiederholungen. Schaffst du in allen Sätzen 12, erhöhst du das Gewicht. Bei den Grundübungen (Bankdrücken, Kniebeuge, Rumänisches Kreuzheben) darfst du auch schwerer mit 6–8 Wiederholungen trainieren.',
    faq=[('Ist Push Pull Beine gut für Anfänger?', 'Als 3-Tage-Version ja, aber Anfänger kommen mit einem Ganzkörperplan meist schneller voran, weil sie jeden Muskel öfter trainieren.'),
         ('Kann ich Push Pull Beine 4× pro Woche machen?', 'Ja. Dann läuft der Plan einfach weiter: Push, Pull, Beine, Push, und in der nächsten Woche geht es mit Pull weiter.')]),
  'ul': dict(slug='oberkoerper-unterkoerper-trainingsplan', img='plans', art='progressive-ueberlastung',
    h1='Oberkörper/Unterkörper-Trainingsplan: 4× pro Woche', t='Oberkörper Unterkörper Trainingsplan (4er-Split) | Trainingstagebuch',
    d='Oberkörper/Unterkörper-Trainingsplan für 4 Tage pro Woche: jeder Muskel zweimal pro Woche, mit Übungen, Sätzen, Wiederholungen und Pausen.',
    lead='Ausgewogen und effektiv: Du trainierst abwechselnd Oberkörper und Unterkörper, viermal pro Woche. So kommt jeder Muskel zweimal pro Woche dran.',
    facts=[('Ziel', 'Muskelaufbau'), ('Level', 'Fortgeschrittene'), ('Tage', '4 pro Woche'), ('Dauer', 'ca. 60 Min.')],
    week=[[0, 1, 3, 4], [0, 1, 0, 1]], weeknote='Zum Beispiel Mo Oberkörper, Di Unterkörper, Do Oberkörper, Fr Unterkörper. Mittwoch und Wochenende sind frei.',
    why='Der Oberkörper/Unterkörper-Split ist der natürliche nächste Schritt nach dem Ganzkörperplan: genug Volumen pro Muskel, aber trotzdem zwei Reize pro Woche. Die Einheiten sind kürzer als bei Ganzkörper, weil sich jede nur auf eine Körperhälfte konzentriert.',
    prog='Schaffst du in allen Sätzen die obere Grenze der Wiederholungen, erhöhst du das Gewicht. Variiere gerne die zweite Woche: am ersten Oberkörpertag schwerer (6–8 Wdh.), am zweiten leichter (10–12 Wdh.).',
    faq=[('Kann ich den Plan auch 3× pro Woche machen?', 'Ja, dann wechseln Ober- und Unterkörper einfach über die Wochen hinweg: Ober – Unter – Ober, in der nächsten Woche Unter – Ober – Unter.'),
         ('Wo trainiere ich den Bauch?', 'Am Unterkörpertag sind Crunches dabei. Zusätzlich kannst du am Ende jedes Trainings eine Bauchübung ergänzen.')]),
  'glute': dict(slug='po-trainingsplan-frauen', img='women', art='po-training-beste-uebungen',
    h1='Po-Trainingsplan für Frauen: 3 Tage für Po und Beine', t='Po Trainingsplan für Frauen im Fitnessstudio (3 Tage) | Trainingstagebuch',
    d='Po-Trainingsplan fürs Fitnessstudio: 2 Po- und Beintage mit Hip Thrust, Kreuzheben und Ausfallschritten plus 1 Oberkörpertag. Mit Sätzen und Wiederholungen.',
    lead='Zwei Tage mit Fokus auf Po und Beine, ein Tag für den Oberkörper: der Plan für einen kräftigen, runden Po, ohne den Rest des Körpers zu vergessen.',
    facts=[('Ziel', 'Po- & Beinaufbau'), ('Level', 'Einsteiger bis Fortgeschrittene'), ('Tage', '3 pro Woche'), ('Dauer', 'ca. 50–60 Min.')],
    week=[[0, 2, 4], [0, 1, 2]], weeknote='Mo Po & Beine A, Mi Oberkörper, Fr Po & Beine B. Natürlich passt der Plan genauso für Männer, die ihren Po stärker trainieren wollen.',
    why='Der große Gesäßmuskel wächst am besten mit schweren Hüftstreck-Übungen wie Hip Thrust und Rumänischem Kreuzheben, der seitliche Po mit Abduktion. Beide Po-Tage decken das ab, mit unterschiedlichen Übungen, damit der Reiz abwechslungsreich bleibt. Der Oberkörpertag sorgt für eine gute Haltung und ein ausgewogenes Training.',
    prog='Beim Hip Thrust und Kreuzheben kannst du dich jede Woche steigern. Schaffst du in allen Sätzen 12 Wiederholungen, erhöhe das Gewicht. Bei Abduktoren und Kickbacks lieber die Wiederholungen steigern und die letzte Sekunde jeder Wiederholung bewusst halten.',
    faq=[('Wie schnell sieht man Ergebnisse beim Po-Training?', 'Kraftzuwächse merkst du oft schon nach wenigen Wochen. Sichtbare Veränderungen brauchen meist 2–3 Monate regelmäßiges Training mit Steigerung.'),
         ('Brauche ich zusätzlich Cardio?', 'Nicht zwingend. Für die Gesundheit sind 2–3 lockere Ausdauereinheiten pro Woche aber eine gute Ergänzung.')]),
 },
 'en': {
  'beg3': dict(slug='beginner-full-body-workout-plan', img='plans', h1='Beginner Gym Workout Plan: Full Body 3 Days a Week', t='Beginner Gym Workout Plan (Full Body, 3 Days a Week) | Trainingstagebuch',
    d='Free beginner gym workout plan: two full-body workouts alternated three times a week, with sets, reps and rest times.',
    lead='The perfect start at the gym: two full-body workouts you alternate three times a week. Many exercises use machines so you can learn the movements safely.',
    facts=[('Goal', 'Muscle & base strength'), ('Level', 'Beginner'), ('Days', '3 per week'), ('Duration', 'about 45–60 min')],
    week=[[0, 2, 4], [0, 1, 0]], weeknote='Week 1: A – B – A, week 2: B – A – B, so you do each workout equally often.',
    why='As a beginner your body responds to almost any training stimulus. Full-body training makes the most of that: every muscle is trained three times a week and you practise the key movements often enough to master them quickly. Machines like the leg press and chest press guide the movement, while free-weight exercises like goblet squats prepare you for the barbell.',
    prog='Once you hit the top of the rep range in every set (e.g. 3 × 12), add the smallest weight step next time and work your way back up.',
    faq=[('How long should I follow the beginner plan?', 'About 8 to 12 weeks, as long as you keep getting stronger. Then move on to an upper/lower or push/pull/legs plan.'),
         ('Can I train only twice a week?', 'Yes. Alternate workout A and B. You will still get stronger, just a little slower.'),
         ('What if a machine is taken?', 'Pick a similar exercise for the same muscle group, e.g. dumbbell bench press instead of the chest press. The exercise library lists alternatives.')]),
  'fb2': dict(slug='full-body-workout-2-days-a-week', img='plans', h1='Full Body Workout Plan: Get Stronger in 2 Days a Week', t='Full Body Workout Plan 2 Days a Week (Strength) | Trainingstagebuch',
    d='Full-body workout plan for 2 days a week: squats, deadlifts, bench press, overhead press and pull-ups. With sets, reps and progression.',
    lead='Short on time but want to get stronger? Two heavy full-body sessions a week built on the big compound lifts are all you need.',
    facts=[('Goal', 'Max strength'), ('Level', 'Beginner to intermediate'), ('Days', '2 per week'), ('Duration', 'about 50–70 min')],
    week=[[0, 3], [0, 1]], weeknote='Leave at least two rest days between sessions, e.g. Monday and Thursday or Tuesday and Friday.',
    why='Each workout starts with a heavy leg exercise, followed by a push and a pull. With just two sessions you train your whole body and still have plenty of time to recover. The low rep ranges put strength first.',
    prog='When you can do 4 × 6 cleanly on the first two exercises, add 2.5 kg next time (5 kg on squats and deadlifts is fine too). Stuck for three sessions? Drop 10% and build back up.',
    faq=[('Is training twice a week enough to build muscle?', 'Yes, especially for beginners and people returning to training. What matters is adding a little weight or a few reps each week.'),
         ('Can I replace pull-ups?', 'If you cannot do a pull-up yet, use assisted pull-ups or lat pulldowns.')]),
  '5x5': dict(slug='5x5-workout-plan', img='plans', h1='5×5 Workout Plan: Build Strength with the Barbell Basics', t='5x5 Workout Plan: Build Strength with the Barbell | Trainingstagebuch',
    d='The 5x5 workout plan: two workouts A and B with squats, bench press, rows, overhead press and deadlifts. 3 days a week, with progression.',
    lead='The classic for strength: three barbell lifts per workout, five sets of five reps each, and a little more weight every time.',
    facts=[('Goal', 'Max strength'), ('Level', 'Beginner to intermediate'), ('Days', '3 per week'), ('Duration', 'about 45–60 min')],
    week=[[0, 2, 4], [0, 1, 0]], weeknote='Week 1: A – B – A, week 2: B – A – B. You squat every workout.',
    why='Five sets of five sit right between strength and muscle-building work. There are only a few exercises, but they move a lot of weight and train your whole body. Because you add weight every session, you see your progress in black and white.',
    prog='When you complete all 5 × 5, add 2.5 kg next workout to squats, bench press, rows and overhead press, and 5 kg to deadlifts. Stuck three times in a row? Drop 10% and build back up.',
    faq=[('What weight should I start 5x5 with?', 'Rather too light than too heavy: about 50–60% of what you could lift five times. That way you learn the technique and have many weeks to progress.'),
         ('Why only 1 × 5 deadlifts?', 'Deadlifts are very demanding for your back and nervous system and come after squats. One heavy set is enough stimulus.'),
         ('How do I warm up for 5x5?', 'Do a few light sets with increasing weight before each exercise. The warm-up calculator shows you the right weights.')]),
  'ppl': dict(slug='push-pull-legs-workout-plan', img='plans', h1='Push Pull Legs Workout Plan (3 or 6 Days a Week)', t='Push Pull Legs Workout Plan: 3 or 6 Days | Trainingstagebuch',
    d='Push pull legs workout plan with every exercise, set and rep. As a 3-day split with 3 or 6 training days a week, ideal for muscle growth.',
    lead='The most popular split for muscle growth: one day for pushing (chest, shoulders, triceps), one for pulling (back, biceps) and one for legs.',
    facts=[('Goal', 'Muscle growth'), ('Level', 'Intermediate'), ('Days', '3 or 6 per week'), ('Duration', 'about 60 min')],
    week=[[0, 2, 4], [0, 1, 2]], weeknote='3 days: push – pull – legs with a rest day in between. Want more? Run the cycle twice a week (Mon–Sat) and rest on Sunday.',
    why='Because each day only trains muscles that work together, you can do more sets per muscle group and still recover. With 6 days you hit every muscle twice a week, which is especially effective for growth.',
    prog='Work in the 8–12 rep range. When you hit 12 in every set, add weight. On the big lifts (bench press, squats, Romanian deadlifts) you can also go heavier for 6–8 reps.',
    faq=[('Is push pull legs good for beginners?', 'The 3-day version works, but beginners usually progress faster on a full-body plan because they train each muscle more often.'),
         ('Can I do push pull legs 4 days a week?', 'Yes. The plan simply rolls on: push, pull, legs, push, and next week continues with pull.')]),
  'ul': dict(slug='upper-lower-workout-plan', img='plans', h1='Upper/Lower Workout Plan: 4 Days a Week', t='Upper Lower Workout Plan (4-Day Split) | Trainingstagebuch',
    d='Upper/lower workout plan for 4 days a week: every muscle twice a week, with exercises, sets, reps and rest times.',
    lead='Balanced and effective: alternate upper-body and lower-body workouts four times a week, so every muscle is trained twice a week.',
    facts=[('Goal', 'Muscle growth'), ('Level', 'Intermediate'), ('Days', '4 per week'), ('Duration', 'about 60 min')],
    week=[[0, 1, 3, 4], [0, 1, 0, 1]], weeknote='For example Mon upper, Tue lower, Thu upper, Fri lower. Wednesday and the weekend are off.',
    why='The upper/lower split is the natural next step after a full-body plan: enough volume per muscle and still two sessions a week for each. Workouts are shorter than full-body ones because each focuses on half of your body.',
    prog='When you hit the top of the rep range in every set, add weight. You can vary the week: heavier on the first upper day (6–8 reps), lighter on the second (10–12 reps).',
    faq=[('Can I do upper/lower 3 days a week?', 'Yes. Upper and lower then alternate across the weeks: upper – lower – upper, then lower – upper – lower.'),
         ('Where do I train abs?', 'Crunches are part of the lower day. You can also add an ab exercise at the end of every workout.')]),
  'glute': dict(slug='glute-and-leg-workout-plan', img='women', h1='Glute Workout Plan: 3 Days for Glutes and Legs', t='Glute Workout Plan for the Gym (3 Days) | Trainingstagebuch',
    d='Glute workout plan for the gym: 2 glute and leg days with hip thrusts, Romanian deadlifts and lunges plus 1 upper-body day. With sets and reps.',
    lead='Two days focused on glutes and legs, one day for the upper body: the plan for strong, round glutes without neglecting the rest of your body.',
    facts=[('Goal', 'Glutes & legs'), ('Level', 'Beginner to intermediate'), ('Days', '3 per week'), ('Duration', 'about 50–60 min')],
    week=[[0, 2, 4], [0, 1, 2]], weeknote='Mon glutes & legs A, Wed upper body, Fri glutes & legs B. Works just as well for men who want stronger glutes.',
    why='The gluteus maximus grows best with heavy hip-extension exercises like hip thrusts and Romanian deadlifts, the side glutes with abduction. Both glute days cover that with different exercises to keep the stimulus varied. The upper-body day keeps your posture and training balanced.',
    prog='You can progress on hip thrusts and deadlifts almost every week. When you hit 12 reps in every set, add weight. On abductions and kickbacks, add reps instead and hold the last second of every rep.',
    faq=[('How fast will I see glute results?', 'You often notice strength gains within a few weeks. Visible changes usually take 2–3 months of consistent training with progression.'),
         ('Do I need extra cardio?', 'Not necessarily. For your health, 2–3 easy cardio sessions a week are a good addition.')]),
 },
}
PLAN_UI = {
 'de': dict(h1='Trainingspläne fürs Fitnessstudio: 6 kostenlose Pläne', lead='Vom ersten Tag im Gym bis zum 4er-Split: fertige Pläne mit Übungen, Sätzen, Wiederholungen und Pausen. Jeder Plan lässt sich mit einem Tipp in der App starten.',
    t='Trainingspläne fürs Fitnessstudio: 6 kostenlose Pläne | Trainingstagebuch', d='Kostenlose Trainingspläne fürs Gym: Anfänger-Ganzkörper, 2× pro Woche, 5x5, Push Pull Beine, Oberkörper/Unterkörper und Po-Plan für Frauen.',
    which='Welcher Plan passt zu dir?', th=('Plan', 'Tage', 'Ziel', 'Level'), week='So sieht deine Woche aus', ex='Übung', sr='Sätze × Wdh.', rest='Pause', why='Warum der Plan funktioniert',
    prog='So steigerst du dich', start='Plan in der App starten', start_p='Ein Tipp, und die App legt alle Trainingstage als Routinen an, schaltet nach jedem Training zum nächsten Tag weiter und schlägt dir für jeden Satz das passende Gewicht vor.',
    start_s='7 Tage gratis · kein Konto · danach einmalig 4,99 €', other='Weitere Trainingspläne', more='Mehr dazu im Ratgeber', tools='Passende Rechner', all='Alle Trainingspläne',
    t_tpl='{t}', rest_day='Ruhe', wu='Vor der ersten Übung 5 Minuten locker aufwärmen und 1–2 leichte Aufwärmsätze machen. Die Gewichte dafür zeigt dir der <a href="/rechner/aufwaermsaetze-rechner.html">Aufwärmsätze-Rechner</a>.'),
 'en': dict(h1='Gym Workout Plans: 6 Free Plans', lead='From your first day at the gym to a 4-day split: ready-made plans with exercises, sets, reps and rest times. Start any plan in the app with one tap.',
    t='Gym Workout Plans: 6 Free Plans | Trainingstagebuch', d='Free gym workout plans: beginner full body, 2 days a week, 5x5, push pull legs, upper/lower and a glute plan.',
    which='Which plan suits you?', th=('Plan', 'Days', 'Goal', 'Level'), week='Your week', ex='Exercise', sr='Sets × reps', rest='Rest', why='Why this plan works',
    prog='How to progress', start='Start this plan in the app', start_p='One tap and the app creates every training day as a routine, moves on to the next day after each workout and suggests the right weight for every set.',
    start_s='7-day free trial · no account · then a one-time €4.99', other='More workout plans', more='Read more', tools='Handy calculators', all='All workout plans',
    t_tpl='{t}', rest_day='Rest', wu='Warm up for 5 minutes before the first exercise and do 1–2 light warm-up sets. The <a href="/en/calculators/warm-up-calculator.html">warm-up calculator</a> shows you the weights.'),
}
def plan_url(pid, l): return f'/{L[l]["pl"]}/{PLAN_TXT[l][pid]["slug"]}.html'
def plan_day_names(p, l): return [d[0][0 if l == 'de' else 1] for d in p['days']]

for l in ('de', 'en'):
    T = L[l]; U = PLAN_UI[l]; home = (T['home_name'], '/'); hub = f'/{T["pl"]}/'
    for pid, P in PROGS.items():
        X = PLAN_TXT[l][pid]; names = plan_day_names(P, l)
        days_on, which_day = X['week']
        wk = ''
        for i, d in enumerate(WD[l]):
            if i in days_on:
                k = days_on.index(i); wk += f'<div class="on">{d}<b>{E(names[which_day[k]] if pid != "ppl" or len(days_on) == 3 else names[k % 3])}</b></div>'
            else: wk += f'<div>{d}<b>{U["rest_day"]}</b></div>'
        tables = ''
        for di, (nm, ids) in enumerate(P['days']):
            rows = ''
            for i, eid in enumerate(ids):
                x = BYID[eid]; sr, rs = prescription(pid, x, i, l)
                rows += f'<tr><td><a href="{exurl(x, l)}">{E(exname(x, l))}</a></td><td><b>{sr}</b></td><td>{rs}</td></tr>'
            tables += f'<h3 class="pday">{E(nm[0 if l == "de" else 1])}<small>{len(ids)} {"Übungen" if l == "de" else "exercises"}</small></h3><div class="tw"><table><tr><th>{U["ex"]}</th><th>{U["sr"]}</th><th>{U["rest"]}</th></tr>{rows}</table></div>'
        start = f'<div class="cta"><h2>{U["start"]}</h2><p>{U["start_p"]}</p><a class="btn" href="/app.html?programm={pid}">▶ {E(X["h1"].split(":")[0])}</a><small>{U["start_s"]}</small></div>'
        facts = '<div class="facts s">' + ''.join(f'<div><b>{a}</b>{E(b)}</div>' for a, b in X['facts']) + '</div>'
        art = PLAN_TXT['de'][pid]['art']
        arts = [a for a in ART['de'] if a['slug'] == art] if l == 'de' else ([DE2EN[art]] if art in DE2EN else [])
        others = ''.join(f'<a href="{plan_url(q, l)}">{E(PLAN_TXT[l][q]["h1"].split(":")[0].split(" (")[0])}</a>' for q in PROGS if q != pid)
        calc_links = (f'<a href="/{T["calc"]}/1rm-rechner.html">1RM-Rechner</a><a href="/{T["calc"]}/aufwaermsaetze-rechner.html">Aufwärmsätze-Rechner</a><a href="/{T["calc"]}/scheiben-rechner.html">Scheiben-Rechner</a>' if l == 'de'
                      else f'<a href="/{T["calc"]}/one-rep-max-calculator.html">One rep max calculator</a><a href="/{T["calc"]}/warm-up-calculator.html">Warm-up calculator</a><a href="/{T["calc"]}/plate-calculator.html">Plate calculator</a>')
        body = banner(X['img'], E(X['h1']), E(X['lead'])) + facts + f'''<h2>{U["week"]}</h2><div class="week">{wk}</div><p>{E(X["weeknote"])}</p>
{tables}<p class="meta">{U["wu"]}</p>{start}
<h2>{U["why"]}</h2><p>{E(X["why"])}</p><h2>{U["prog"]}</h2><p>{E(X["prog"])}</p>{faqhtml(l, X["faq"])}''' + \
            (f'<h2>{U["more"]}</h2><div class="cards">' + ''.join(card(a, l) for a in arts) + '</div>' if arts else '') + \
            f'<h2>{U["tools"]}</h2><div class="chips">{calc_links}</div><h2>{U["other"]}</h2><div class="chips">{others}</div>'
        ld = [faqld(X['faq']), {"@context": "https://schema.org", "@type": "HowTo", "name": X['h1'], "description": X['d'], "inLanguage": l,
               "step": [{"@type": "HowToStep", "name": nm[0 if l == 'de' else 1], "text": ', '.join(exname(BYID[e], l) for e in ids)} for nm, ids in P['days']]}]
        page(l, plan_url(pid, l)[1:], X['t'], X['d'], body, ld, [home, (T['nav_pl'], hub), (X['h1'].split(':')[0], plan_url(pid, l))],
             alt=plan_url(pid, other(l)), credit=[X['img']])
    # Übersicht
    rows = ''.join(f'<tr><td><a href="{plan_url(q, l)}">{E(PLAN_TXT[l][q]["h1"].split(":")[0].split(" (")[0])}</a></td><td>{E(PLAN_TXT[l][q]["facts"][2][1])}</td><td>{E(PLAN_TXT[l][q]["facts"][0][1])}</td><td>{E(PLAN_TXT[l][q]["facts"][1][1])}</td></tr>' for q in PROGS)
    cards = ''.join(icard(PLAN_TXT[l][q]['img'] if q == 'glute' else ('plans' if i % 2 == 0 else 'lex'), plan_url(q, l), E(PLAN_TXT[l][q]['h1'].split(':')[0].split(' (')[0]),
                          E(PLAN_TXT[l][q]['lead'][:120].rsplit(' ', 1)[0] + ' …'), E(PLAN_TXT[l][q]['facts'][2][1] + ' · ' + PLAN_TXT[l][q]['facts'][0][1])) for i, q in enumerate(PROGS))
    body = banner('plans', U['h1'], U['lead']) + f'<div class="icards">{cards}</div><h2>{U["which"]}</h2><div class="tw"><table><tr>' + ''.join(f'<th>{h}</th>' for h in U['th']) + f'</tr>{rows}</table></div>' + cta(l)
    ld = {"@context": "https://schema.org", "@type": "ItemList", "name": U['h1'], "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": SITE + plan_url(q, l), "name": PLAN_TXT[l][q]['h1']} for i, q in enumerate(PROGS)]}
    page(l, f'{T["pl"]}/index.html', U['t'], U['d'], body, ld, [home, (T['nav_pl'], hub)], alt=f'/{L[other(l)]["pl"]}/index.html', credit=['plans', 'women', 'lex'])
