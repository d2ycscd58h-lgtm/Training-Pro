# Texte und Hilfsfunktionen für die schnellen Rezepte (per exec() aus extra_food.py)
from food_data import Q, QBY, PHASES

QX = {
 'de': dict(slug='schnelle-rezepte', anchors={'pre': 'vor-dem-training', 'post': 'nach-dem-training', 'bulk': 'aufbauphase', 'cut': 'diaetphase'},
   t='Schnelle Fitness-Rezepte in 15 Minuten: vor und nach dem Training, Aufbau und Diät | Trainingstagebuch',
   d='Schnelle Rezepte für Sportler mit Nährwerten: was du vor und nach dem Training isst und was in Aufbau- und Diätphase passt. Alle in maximal 15 Minuten fertig.',
   h1='Schnelle Fitness-Rezepte für jede Trainingsphase', lead='Keine Zeit zum Kochen? Diese Rezepte sind in 2 bis 15 Minuten fertig und passen genau zu dem, was dein Training gerade braucht: Energie vorher, Eiweiß danach, mehr Kalorien im Aufbau, mehr Sättigung in der Diät.',
   card='In 2 bis 15 Minuten: vor und nach dem Training, Aufbau und Diät.', card_meta='Wenig Zeit', sec='Schnell gemacht: Rezepte für dein Training',
   sec_p='Für Tage ohne Meal Prep: einfache Gerichte in maximal 15 Minuten, sortiert nach Trainingsphase.', all='Alle schnellen Rezepte nach Trainingsphase →',
   jump='Springe zu:', th=('Rezept', 'Zeit', 'kcal', 'Eiweiß', 'Passt zu'), overview='Alle schnellen Rezepte im Überblick',
   ing1='Zutaten für 1 Portion', when='Wann passt das Rezept?', tips='Tipps und Varianten', more='Weitere schnelle Rezepte', ready='Fertig in {t} Min.',
   back='Alle schnellen Fitness-Rezepte', mp_link='Lieber vorkochen? Meal-Prep-Rezepte für die ganze Woche →', link_short='Schnelle Rezepte',
   cat={'shake': 'Getränk', 'skyrbowl': 'Frühstück', 'porridge': 'Frühstück', 'toast': 'Snack', 'quark': 'Snack', 'wrap': 'Hauptgericht', 'ruehrei': 'Hauptgericht', 'tunapasta': 'Hauptgericht', 'kakao': 'Getränk', 'smoothie': 'Frühstück', 'lachsbrot': 'Snack', 'energyballs': 'Snack', 'apfel': 'Snack', 'griess': 'Frühstück', 'erdbeer': 'Getränk', 'putenhack': 'Hauptgericht', 'mugcake': 'Snack'},
   ph={
    'pre': ('Energie ohne Völlegefühl', 'Eine Mahlzeit 1 bis 3 Stunden vor dem Training füllt deine Energiespeicher. Setze auf leicht verdauliche Kohlenhydrate wie Haferflocken, Brot oder Banane und etwas Eiweiß. Viel Fett und Ballaststoffe direkt vorher verdaut der Körper langsam, das kann beim Training schwer im Magen liegen.',
            ['2 bis 3 Stunden vorher: eine normale Mahlzeit', '60 bis 90 Minuten vorher: ein kleiner Snack mit Kohlenhydraten', 'Weniger als 30 Minuten vorher: höchstens eine Banane']),
    'post': ('Eiweiß für die Regeneration', 'Nach dem Training sollte eine Mahlzeit mit 20 bis 40 g Eiweiß folgen, dazu Kohlenhydrate, um die Speicher wieder aufzufüllen. Das sogenannte anabole Fenster ist größer als oft behauptet: Ob du nach 30 Minuten oder nach zwei Stunden isst, macht kaum einen Unterschied. Wichtiger ist, dass die Eiweißmenge über den ganzen Tag stimmt.',
            ['20 bis 40 g Eiweiß pro Mahlzeit', 'Kohlenhydrate je nach Ziel: mehr im Aufbau, weniger in der Diät', 'Innerhalb von etwa zwei Stunden essen reicht']),
    'bulk': ('Genug Kalorien ohne Vollstopfen', 'In der Aufbauphase isst du etwa 250 bis 500 kcal mehr, als du verbrauchst. Vielen fällt das schwerer als gedacht. Kalorienreiche Mahlzeiten, die nicht zu stark sättigen, helfen: Shakes, Nudeln, Haferflocken und Nussmus.',
            ['Überschuss von etwa 250 bis 500 kcal pro Tag', 'Rund 1,6 bis 2 g Eiweiß pro kg Körpergewicht', 'Flüssige Kalorien und Nussmus helfen, wenn du schnell satt bist']),
    'cut': ('Satt werden mit wenig Kalorien', 'In der Diät isst du weniger, als du verbrauchst. Damit du Fett verlierst und nicht Muskeln, brauchst du viel Eiweiß und weiterhin schweres Training. Gemüse, Skyr und Quark bringen Volumen und machen satt, ohne viele Kalorien.',
            ['Defizit von etwa 300 bis 500 kcal pro Tag', 'Eiweiß hochhalten: rund 1,8 bis 2,2 g pro kg Körpergewicht', 'Viel Volumen durch Gemüse, Obst und Milchprodukte'])},
   faq=[('Was sollte man vor dem Training essen?', 'Ideal ist eine Mahlzeit mit leicht verdaulichen Kohlenhydraten und etwas Eiweiß, 1 bis 3 Stunden vor dem Training, zum Beispiel Porridge, eine Skyr-Bowl oder Toast mit Banane. Je näher das Training rückt, desto kleiner und fettärmer sollte die Mahlzeit sein.'),
        ('Wie schnell muss man nach dem Training essen?', 'Es gibt keinen Grund zur Eile. Eine eiweißreiche Mahlzeit innerhalb von etwa zwei Stunden reicht völlig. Entscheidend für den Muskelaufbau ist die Eiweißmenge über den ganzen Tag, nicht die Minute nach dem letzten Satz.'),
        ('Brauche ich Proteinpulver?', 'Nein. Pulver ist praktisch, aber Quark, Skyr, Eier, Thunfisch und Hähnchen liefern genauso hochwertiges Eiweiß. Bis auf den Masse-Shake kommen alle Rezepte hier ohne Pulver aus, und auch für den Shake gibt es eine Variante mit Quark.'),
        ('Darf man in der Diät abends noch essen?', 'Ja. Für das Abnehmen zählt die Kalorienbilanz des ganzen Tages, nicht die Uhrzeit. Ein eiweißreicher Snack wie Quark mit Apfel kann abends sogar helfen, Heißhunger zu vermeiden und satt ins Bett zu gehen.')],
 ),
 'en': dict(slug='quick-recipes', anchors={'pre': 'before-training', 'post': 'after-training', 'bulk': 'bulking', 'cut': 'cutting'},
   t='Quick Fitness Recipes in 15 Minutes: Pre-Workout, Post-Workout, Bulking and Cutting | Trainingstagebuch',
   d='Quick recipes for lifters with nutrition facts: what to eat before and after training, and what fits a bulk or a cut. All ready in 15 minutes or less.',
   h1='Quick Fitness Recipes for Every Training Phase', lead='No time to cook? These recipes take 2 to 15 minutes and match what your training needs right now: energy before, protein after, more calories when bulking, more fullness when cutting.',
   card='2 to 15 minutes: pre- and post-workout, bulking and cutting.', card_meta='Short on time', sec='Quick and easy: recipes for your training',
   sec_p='For days without meal prep: simple dishes in 15 minutes or less, sorted by training phase.', all='All quick recipes by training phase →',
   jump='Jump to:', th=('Recipe', 'Time', 'kcal', 'Protein', 'Fits'), overview='All quick recipes at a glance',
   ing1='Ingredients for 1 serving', when='When does this recipe fit?', tips='Tips and variations', more='More quick recipes', ready='Ready in {t} min',
   back='All quick fitness recipes', mp_link='Prefer to cook ahead? Meal prep recipes for the whole week →', link_short='Quick recipes',
   cat={'shake': 'Drink', 'skyrbowl': 'Breakfast', 'porridge': 'Breakfast', 'toast': 'Snack', 'quark': 'Snack', 'wrap': 'Main course', 'ruehrei': 'Main course', 'tunapasta': 'Main course', 'kakao': 'Drink', 'smoothie': 'Breakfast', 'lachsbrot': 'Snack', 'energyballs': 'Snack', 'apfel': 'Snack', 'griess': 'Breakfast', 'erdbeer': 'Drink', 'putenhack': 'Main course', 'mugcake': 'Snack'},
   ph={
    'pre': ('Energy without feeling full', 'A meal 1 to 3 hours before training tops up your energy stores. Go for easy-to-digest carbs like oats, bread or bananas plus some protein. Lots of fat and fiber right before training digests slowly and can sit heavy in your stomach.',
            ['2 to 3 hours before: a normal meal', '60 to 90 minutes before: a small carb-based snack', 'Less than 30 minutes before: a banana at most']),
    'post': ('Protein for recovery', 'After training, have a meal with 20 to 40 g of protein plus carbs to refill your stores. The so-called anabolic window is wider than often claimed: eating after 30 minutes or after two hours makes little difference. What matters more is your total protein for the day.',
            ['20 to 40 g of protein per meal', 'Carbs depending on your goal: more when bulking, less when cutting', 'Eating within about two hours is enough']),
    'bulk': ('Enough calories without stuffing yourself', 'When bulking, you eat about 250 to 500 kcal more than you burn. Many people find that harder than expected. Calorie-dense meals that aren\'t too filling help: shakes, pasta, oats and nut butter.',
            ['Surplus of about 250 to 500 kcal a day', 'Around 1.6 to 2 g of protein per kg of body weight', 'Liquid calories and nut butter help if you fill up fast']),
    'cut': ('Staying full on fewer calories', 'When cutting, you eat less than you burn. To lose fat and not muscle, you need plenty of protein and continued heavy training. Vegetables, skyr and quark add volume and keep you full without many calories.',
            ['Deficit of about 300 to 500 kcal a day', 'Keep protein high: around 1.8 to 2.2 g per kg of body weight', 'Lots of volume from vegetables, fruit and dairy'])},
   faq=[('What should you eat before training?', 'Ideally a meal with easy-to-digest carbs and some protein, 1 to 3 hours before training, such as oatmeal, a skyr bowl or toast with banana. The closer your session, the smaller and lower in fat the meal should be.'),
        ('How soon do you need to eat after training?', 'There\'s no rush. A protein-rich meal within about two hours is plenty. For building muscle, your total protein over the day matters far more than the minute after your last set.'),
        ('Do I need protein powder?', 'No. Powder is convenient, but quark, skyr, eggs, tuna and chicken provide equally high-quality protein. Apart from the mass gainer shake, every recipe here works without powder, and even the shake has a quark version.'),
        ('Is it okay to eat in the evening when cutting?', 'Yes. Fat loss depends on your calorie balance over the whole day, not the time on the clock. A protein-rich snack like quark with apple can even help you avoid cravings and go to bed full.')],
 )}

def qurl(q, l): return furl(l, q[l]['slug'])
def qhub(l): return furl(l, QX[l]['slug'])
def qmeta(q, l): return f'{q["time"]} {FU[l]["min"]} · {q["n"]["kcal"]} kcal · {q["n"]["p"]} g {FU[l]["p"]}'
def qcard(q, l): return icard(q['img'], qurl(q, l), E(q[l]['name']), E(q[l]['short']), qmeta(q, l), ' ar')
def phchip(l, p): return f'<a href="{qhub(l)}#{QX[l]["anchors"][p]}">{PHASES[p]["icon"]} {PHASES[p][l]}</a>'

