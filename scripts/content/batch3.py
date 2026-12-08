"""Starter Dutch: the words and grammar that every exam question uses."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from lib import tut, q_listen, q_read, write, show_items

GRAM_INTRO = 'Pick the word that fits, or answer the short question. These are the building blocks you will meet in every exam.'
FIT = 'Welk woord past?'

def fit(hint, text, opts, ans, explain):
    return q_read(hint, text, FIT, opts, ans, explain)

def say(words):
    return {"type": "speak", "title": "Say it", "prompt": "Tap the microphone and say the word.", "items": [{"word": w} for w in words]}

def choose(title, prompt, rows):
    return {"type": "listen-choose", "title": title, "prompt": prompt, "items": show_items(rows)}

# ---------------- 01: question words ----------------
write('basics-a1-01', 'Question words', [
    tut('Every exam question starts here', 'Almost every question in the Reading, Listening and KNM exams starts with one of these words. Learn them first, and you know what to look or listen for.',
        [('Wie?', 'Who?'), ('Wat?', 'What?'), ('Waar?', 'Where?'), ('Wanneer?', 'When?'), ('Waarom?', 'Why?'), ('Hoe?', 'How?')]),
    tut('Time, amount and choice', '**Hoe laat** asks for a clock time. **Hoeveel** asks for a number or a price. **Welke** or **welk** asks you to pick one.',
        [('Hoe laat?', 'What time?'), ('Hoeveel?', 'How much? How many?'), ('Welke bus?', 'Which bus?'), ('Welk nummer?', 'Which number?'), ('Hoe lang?', 'How long?'), ('Hoe vaak?', 'How often?')]),
    tut('Memory tricks', '**Wie** sounds like *wee*: who is the wee one? **Waar** looks like *where*. **Wanneer**: *wan* + *neer*, when. **Waarom**: *waar* + *om*, what for, why.',
        [('Waar woont u?', 'Where do you live?'), ('Wanneer komt de bus?', 'When does the bus come?'), ('Wie is dat?', 'Who is that?')]),
    tut('Answer words', 'The answer usually has one of these words in it. Spot them in the text or the audio.',
        [('om tien uur', 'at ten o\'clock'), ('op maandag', 'on Monday'), ('in de keuken', 'in the kitchen'), ('omdat', 'because'), ('met de bus', 'by bus')]),
], [
    choose('What does it ask?', 'Read the question word, then tap what it asks for.', [
        ('Wie?', ['a person', 'a place'], 'a person', ''), ('Waar?', ['a place', 'a time'], 'a place', ''),
        ('Wanneer?', ['a day or time', 'a price'], 'a day or time', ''), ('Hoeveel?', ['a number or price', 'a reason'], 'a number or price', ''),
        ('Waarom?', ['a reason', 'a person'], 'a reason', ''), ('Hoe laat?', ['a clock time', 'a place'], 'a clock time', ''),
        ('Welke?', ['which one', 'how long'], 'which one', '')]),
    say(['wanneer', 'waarom', 'hoeveel']),
], [
    q_read('A question about a sign', 'Wanneer is de winkel open?', 'Wat wil de vraag weten?', ['een dag of tijd', 'een plaats', 'een prijs'], 'A', '"Wanneer" asks when.'),
    q_read('A question about a text', 'Waar is de ingang?', 'Wat wil de vraag weten?', ['een persoon', 'een plaats', 'een tijd'], 'B', '"Waar" asks where.'),
    q_read('A question about a text', 'Hoeveel kost de jas?', 'Wat wil de vraag weten?', ['een prijs', 'een reden', 'een dag'], 'A', '"Hoeveel" asks how much.'),
    q_read('A question about a text', 'Wie mag hier parkeren?', 'Wat wil de vraag weten?', ['een tijd', 'een persoon', 'een plaats'], 'B', '"Wie" asks who.'),
    q_read('A question about a text', 'Waarom belt de vrouw?', 'Wat wil de vraag weten?', ['een reden', 'een prijs', 'een plaats'], 'A', '"Waarom" asks why.'),
    q_read('A question about a text', 'Hoe laat vertrekt de trein?', 'Welk antwoord past?', ['om 14.12 uur', 'op spoor 5', 'naar Utrecht'], 'A', '"Hoe laat" asks for a clock time.'),
    q_read('A question about a text', 'Waar woont u?', 'Welk antwoord past?', ['in Utrecht', 'om acht uur', 'drie euro'], 'A', '"Waar" asks for a place.'),
    q_read('A question about a text', 'Wanneer is de afspraak?', 'Welk antwoord past?', ['bij de dokter', 'op dinsdag', 'met de bus'], 'B', '"Wanneer" asks for a day or time.'),
    q_read('A question about a text', 'Welke bus gaat naar het station?', 'Welk antwoord past?', ['bus 12', 'om 9 uur', 'twee euro'], 'A', '"Welke bus" asks which bus.'),
    q_read('A question about a text', 'Hoe gaat de man naar zijn werk?', 'Welk antwoord past?', ['met de fiets', 'om acht uur', 'in Den Haag'], 'A', '"Hoe" asks how: by bike.'),
], GRAM_INTRO)

# ---------------- 02: people ----------------
write('basics-a1-02', 'Me, you and the family', [
    tut('People words', 'These little words say who does something. Use **u** with people you do not know, at the doctor or the gemeente. Use **je** or **jij** with friends.',
        [('ik', 'I'), ('je / jij', 'you (friend)'), ('u', 'you (polite)'), ('hij', 'he'), ('ze / zij', 'she'), ('we / wij', 'we'), ('jullie', 'you (group)'), ('ze / zij', 'they')]),
    tut('Whose is it?', 'These words say who something belongs to. Exam questions often use **zijn** (his) and **haar** (her).',
        [('mijn', 'my'), ('je / jouw', 'your (friend)'), ('uw', 'your (polite)'), ('zijn', 'his'), ('haar', 'her'), ('ons / onze', 'our'), ('hun', 'their')]),
    tut('The family', 'Listening scenes often talk about family. Memory trick: **zus** and **zoon** both start with z, like *sister* and *son* both start with s.',
        [('de man', 'the man, husband'), ('de vrouw', 'the woman, wife'), ('de vader', 'the father'), ('de moeder', 'the mother'), ('de zoon', 'the son'), ('de dochter', 'the daughter'), ('de broer', 'the brother'), ('de zus', 'the sister'), ('de kinderen', 'the children')]),
    tut('Exam tip', 'Questions say **de man** or **de vrouw** for the speaker. *Waar werkt de vrouw van de man?* means where does the man\'s wife work.',
        [('de vrouw van de man', 'the man\'s wife'), ('zijn dochter', 'his daughter'), ('haar broer', 'her brother')]),
], [
    choose('Who is it?', 'Tap the English.', [
        ('hij', ['he', 'she'], 'he', ''), ('ze', ['she / they', 'we'], 'she / they', ''), ('u', ['you (polite)', 'I'], 'you (polite)', ''),
        ('haar', ['her', 'his'], 'her', ''), ('zijn', ['his', 'her'], 'his', ''), ('de zus', ['sister', 'son'], 'sister', ''), ('de broer', ['brother', 'father'], 'brother', '')]),
    say(['dochter', 'broer', 'jullie']),
], [
    q_listen('f', 'A woman', 'Mijn zus woont in Utrecht.', 'Wie woont in Utrecht?', ['haar zus', 'haar zoon', 'haar broer'], 'A', '"zus" is sister.'),
    q_listen('m', 'A man', 'Mijn zoon is zeven jaar.', 'Over wie praat de man?', ['zijn vader', 'zijn zoon', 'zijn vrouw'], 'B', '"zoon" is son.'),
    q_listen('f', 'A woman', 'Mijn man werkt in een ziekenhuis.', 'Wie werkt in een ziekenhuis?', ['haar man', 'haar vader', 'haar dochter'], 'A', '"mijn man" is my husband.'),
    q_listen('m', 'A man', 'Mijn dochter en mijn zoon gaan naar school.', 'Wie gaan naar school?', ['zijn kinderen', 'zijn ouders', 'zijn broers'], 'A', 'Daughter and son: his children.'),
    fit('Pick the word that fits', 'Goedemorgen, mevrouw. Wat is ___ naam?', ['uw', 'jullie', 'hij'], 'A', 'Polite: "uw naam", your name.'),
    fit('Pick the word that fits', 'Dit is Ahmed. ___ komt uit Syrië.', ['Hij', 'Zij', 'Wij'], 'A', 'Ahmed is a man: hij.'),
    fit('Pick the word that fits', 'Dit is Maria. ___ werkt in een winkel.', ['Hij', 'Ze', 'Ik'], 'B', 'Maria is a woman: ze (she).'),
    fit('Pick the word that fits', 'Peter woont in Delft. ___ huis is klein.', ['Zijn', 'Haar', 'Mijn'], 'A', 'Peter\'s house: zijn huis (his).'),
    fit('Pick the word that fits', 'Anna heeft een kat. ___ kat is zwart.', ['Zijn', 'Haar', 'Hun'], 'B', 'Anna\'s cat: haar kat (her).'),
    q_listen('f', 'A teacher', 'Jullie zijn morgen vrij.', 'Tegen wie praat de juf?', ['tegen één kind', 'tegen een groep', 'tegen een collega'], 'B', '"jullie" is you, more than one person.'),
], GRAM_INTRO)

# ---------------- 03: zijn and hebben ----------------
write('basics-a1-03', 'zijn and hebben', [
    tut('zijn: to be', '**zijn** is the most used verb. It changes with the person. Learn it as a little song.',
        [('ik ben', 'I am'), ('je bent / u bent', 'you are'), ('hij is / ze is', 'he is / she is'), ('we zijn', 'we are'), ('jullie zijn', 'you (group) are'), ('ze zijn', 'they are')]),
    tut('hebben: to have', '**hebben** is the second most used verb. *Heb je?* and *Heeft u?* start many questions in shops.',
        [('ik heb', 'I have'), ('je hebt', 'you have (friend)'), ('u heeft / u hebt', 'you have (polite, both are right)'), ('hij heeft / ze heeft', 'he has / she has'), ('we hebben', 'we have'), ('ze hebben', 'they have'), ('Heeft u een afspraak?', 'Do you have an appointment?')]),
    tut('Memory tricks', '**ben, bent, is**: just like English *am, are, is*. **heeft** is the odd one: think *he has* = *hij heeft*, both start with h.',
        [('Ik ben moe.', 'I\'m tired.'), ('Ik heb pijn.', 'I\'m in pain.'), ('Ik heb honger.', 'I\'m hungry.'), ('Hoe oud ben je?', 'How old are you?')]),
    tut('Watch out: have, not be', 'Some things are *have* in Dutch but *be* in English: **honger hebben** (to be hungry), **dorst hebben** (to be thirsty), **tijd hebben** (to have time).',
        [('Ik heb dorst.', 'I\'m thirsty.'), ('Ik heb geen tijd.', 'I don\'t have time.'), ('Ze is ziek.', 'She is ill.')]),
], [
    choose('Which form?', 'Tap the right form.', [
        ('ik ___ (zijn)', ['ben', 'is'], 'ben', ''), ('hij ___ (zijn)', ['is', 'bent'], 'is', ''), ('u ___ (zijn)', ['bent', 'ben'], 'bent', ''),
        ('ik ___ (hebben)', ['heb', 'heeft'], 'heb', ''), ('ze ___ (hebben, she)', ['heeft', 'hebben'], 'heeft', ''), ('wij ___ (hebben)', ['hebben', 'heeft'], 'hebben', '')]),
    say(['ik ben', 'hij heeft', 'wij hebben']),
], [
    fit('Pick the word that fits', 'Ik ___ uit India.', ['ben', 'bent', 'is'], 'A', 'ik ben.'),
    fit('Pick the word that fits', '___ u een afspraak?', ['Heb', 'Heeft', 'Hebben'], 'B', 'u heeft (or u hebt). Heeft u…?'),
    fit('Pick the word that fits', 'Mijn vrouw ___ ziek.', ['ben', 'is', 'zijn'], 'B', 'she: is.'),
    fit('Pick the word that fits', 'Wij ___ twee kinderen.', ['heeft', 'heb', 'hebben'], 'C', 'wij hebben.'),
    fit('Pick the word that fits', 'De kinderen ___ morgen vrij.', ['zijn', 'is', 'ben'], 'A', 'they: zijn.'),
    fit('Pick the word that fits', 'Hij ___ geen tijd.', ['heb', 'heeft', 'hebben'], 'B', 'hij heeft.'),
    fit('Pick the word that fits', 'Hoe oud ___ je?', ['ben', 'bent', 'zijn'], 'A', 'When je comes after the verb, drop the t: ben je? (but: je bent).'),
    q_listen('f', 'A woman at the doctor', 'Ik heb pijn aan mijn hoofd.', 'Wat heeft de vrouw?', ['hoofdpijn', 'honger', 'dorst'], 'A', '"pijn aan mijn hoofd" is a headache.'),
    q_listen('m', 'A man', 'Ik ben moe en ik heb honger.', 'Hoe is de man?', ['moe en hongerig', 'ziek', 'blij'], 'A', '"moe" is tired, "honger" is hunger.'),
    fit('Pick the word that fits', 'Jullie ___ een mooi huis.', ['hebben', 'heeft', 'heb'], 'A', 'jullie hebben.'),
], GRAM_INTRO)

# ---------------- 04: verbs in the present ----------------
write('basics-a1-04', 'Verbs in the present', [
    tut('The stem rule', 'Take the verb, drop **-en**: that is the stem. **ik** + stem. **je, u, hij, ze** + stem + **t**. **we, jullie, ze (they)** + the full verb.',
        [('werken', 'to work'), ('ik werk', 'I work'), ('hij werkt', 'he works'), ('we werken', 'we work'), ('wonen: ik woon', 'to live: I live'), ('ze woont', 'she lives')]),
    tut('Memory trick: the t-sandwich', 'Picture **je, u, hij, ze** as one sandwich: they all get a **t** on the end. **ik** never gets a t. Groups never do either, they keep **-en**.',
        [('ik kom', 'I come'), ('u komt', 'you come'), ('ze komt', 'she comes'), ('ze komen', 'they come')]),
    tut('Everyday verbs', 'These verbs come up in almost every exam scene.',
        [('gaan: ik ga, hij gaat', 'to go'), ('komen: ik kom, hij komt', 'to come'), ('kopen: ik koop, hij koopt', 'to buy'), ('betalen: ik betaal', 'to pay'), ('eten: ik eet', 'to eat'), ('bellen: ik bel', 'to call'), ('wachten: ik wacht', 'to wait')]),
    tut('Can, must, want, may', 'These helper verbs go with a second verb at the **end** of the sentence: *Ik wil koffie drinken.*',
        [('ik kan / u kunt', 'I can / you can'), ('ik moet / hij moet', 'I must / he must'), ('ik wil / u wilt', 'I want / you want'), ('ik mag / hij mag', 'I may / he may'), ('U moet hier betalen.', 'You must pay here.'), ('Mag ik binnenkomen?', 'May I come in?')]),
], [
    choose('Which form?', 'Tap the right form.', [
        ('ik ___ (werken)', ['werk', 'werkt'], 'werk', ''), ('hij ___ (werken)', ['werkt', 'werken'], 'werkt', ''),
        ('wij ___ (wonen)', ['wonen', 'woont'], 'wonen', ''), ('u ___ (kopen)', ['koopt', 'koop'], 'koopt', ''),
        ('ik ___ (gaan)', ['ga', 'gaat'], 'ga', ''), ('ze ___ (she, komen)', ['komt', 'komen'], 'komt', '')]),
    say(['ik werk', 'hij woont', 'wij betalen']),
], [
    fit('Pick the word that fits', 'Ik ___ in Rotterdam.', ['woon', 'woont', 'wonen'], 'A', 'ik + stem: ik woon.'),
    fit('Pick the word that fits', 'Mijn man ___ in een fabriek.', ['werk', 'werkt', 'werken'], 'B', 'hij + stem + t: werkt.'),
    fit('Pick the word that fits', 'Wij ___ elke dag Nederlands.', ['leer', 'leert', 'leren'], 'C', 'wij + full verb: leren.'),
    fit('Pick the word that fits', 'U ___ hier betalen.', ['moet', 'moeten', 'moest'], 'A', 'u moet.'),
    fit('Pick the word that fits', '___ ik hier parkeren?', ['Mag', 'Magt', 'Mogen'], 'A', 'ik mag. Mag ik…? = May I…?'),
    fit('Pick the word that fits', 'De kinderen ___ om acht uur naar school.', ['gaat', 'gaan', 'ga'], 'B', 'they: gaan.'),
    fit('Pick the word that fits', 'Ik wil een kaartje ___.', ['kopen', 'koop', 'koopt'], 'A', 'With wil, the second verb goes to the end, full form: kopen.'),
    q_listen('m', 'A man', 'Ik kan vandaag niet komen. Ik moet werken.', 'Waarom komt de man niet?', ['Hij moet werken.', 'Hij is ziek.', 'Hij heeft geen auto.'], 'A', '"Ik moet werken": I have to work.'),
    q_listen('f', 'A woman in a shop', 'Kunt u mij helpen? Ik zoek een jas.', 'Wat wil de vrouw?', ['een jas kopen', 'een jas ruilen', 'betalen'], 'A', '"Ik zoek een jas": she is looking for a coat.'),
    q_listen('m', 'A colleague', 'Wil je koffie of thee?', 'Wat vraagt de man?', ['wat je wilt drinken', 'hoe laat het is', 'waar je woont'], 'A', 'He offers coffee or tea.'),
], GRAM_INTRO)

# ---------------- 05: word order ----------------
write('basics-a1-05', 'Word order', [
    tut('The verb is number 2', 'In a normal Dutch sentence the verb is always in **second place**. If you start with a time or a place, the person moves behind the verb.',
        [('Ik werk morgen.', 'I work tomorrow.'), ('Morgen werk ik.', 'Tomorrow I work.'), ('Op maandag gaan we naar de markt.', 'On Monday we go to the market.')]),
    tut('Questions: verb first', 'A yes/no question starts with the verb. A question word goes first, then the verb. With **je** after the verb, drop the t: *Werk je?* not *Werkt je?*',
        [('Werk je morgen?', 'Do you work tomorrow?'), ('Komt u ook?', 'Are you coming too?'), ('Waar woon je?', 'Where do you live?'), ('Hoe laat begint de les?', 'What time does the lesson start?')]),
    tut('Second verb at the end', 'With *kan, moet, wil, mag, ga*, the second verb goes to the **very end**. Memory trick: the main action waits at the back of the queue.',
        [('Ik ga morgen boodschappen doen.', 'I\'m going shopping tomorrow.'), ('U moet dit formulier invullen.', 'You must fill in this form.'), ('Ik wil een afspraak maken.', 'I want to make an appointment.')]),
    tut('Time, manner, place', 'When you add extra details, the usual order is **when, how, where**: *Ik ga morgen met de bus naar Utrecht.*',
        [('Ik ga morgen met de bus naar Utrecht.', 'I\'m going to Utrecht by bus tomorrow.'), ('Hij werkt elke dag thuis.', 'He works at home every day.')]),
], [
    choose('Which is right?', 'Tap the correct sentence.', [
        ('Tomorrow I work.', ['Morgen werk ik.', 'Morgen ik werk.'], 'Morgen werk ik.', 'Verb second.'),
        ('Do you live here?', ['Woon je hier?', 'Je woont hier?'], 'Woon je hier?', 'Verb first, and drop the t.'),
        ('I want to pay.', ['Ik wil betalen.', 'Ik betalen wil.'], 'Ik wil betalen.', ''),
        ('Where do you work?', ['Waar werk je?', 'Waar je werkt?'], 'Waar werk je?', ''),
        ('On Monday we go swimming.', ['Op maandag gaan we zwemmen.', 'Op maandag we gaan zwemmen.'], 'Op maandag gaan we zwemmen.', '')]),
    say(['Waar woon je?', 'Morgen werk ik.']),
], [
    fit('Pick the word that fits', 'Morgen ___ ik naar de dokter.', ['ga', 'gaat', 'gaan'], 'A', 'Verb second, then ik: ga ik.'),
    fit('Pick the word that fits', 'Waar ___ je?', ['woon', 'woont', 'wonen'], 'A', 'With je after the verb, no t: woon je.'),
    fit('Pick the word that fits', 'Ik wil een afspraak ___.', ['maken', 'maak', 'maakt'], 'A', 'Second verb at the end: maken.'),
    q_read('Pick the correct sentence', 'Kies de goede zin: vandaag + werken + ik + thuis', 'Welke zin is goed?', ['Vandaag ik werk thuis.', 'Vandaag werk ik thuis.', 'Vandaag thuis ik werk.'], 'B', 'Verb in second place: Vandaag werk ik.'),
    q_read('Pick the correct sentence', 'Kies de goede vraag: komen + u + morgen', 'Welke vraag is goed?', ['Komt u morgen?', 'U morgen komt?', 'Morgen u komt?'], 'A', 'Yes/no question: verb first.'),
    q_read('Pick the correct sentence', 'Kies de goede zin: u + moeten + hier + wachten', 'Welke zin is goed?', ['U moet hier wachten.', 'U wachten moet hier.', 'U moet wachten hier.'], 'A', 'The second verb goes to the end.'),
    fit('Pick the word that fits', 'Op zaterdag ___ wij naar de markt.', ['gaan', 'gaat', 'ga'], 'A', 'Verb second, wij: gaan wij.'),
    fit('Pick the word that fits', 'Hoe laat ___ de winkel open?', ['gaat', 'gaan', 'ga'], 'A', 'Question word, then verb: gaat de winkel.'),
    q_listen('f', 'A colleague', 'Morgen werk ik thuis.', 'Waar werkt de vrouw morgen?', ['thuis', 'op kantoor', 'in de winkel'], 'A', '"thuis" is at home.'),
    q_listen('m', 'A man at the counter', 'U moet dit formulier invullen.', 'Wat moet u doen?', ['een formulier invullen', 'betalen', 'wachten'], 'A', '"formulier invullen" is fill in a form.'),
], GRAM_INTRO)

# ---------------- 06: niet and geen ----------------
write('basics-a1-06', 'niet and geen', [
    tut('Two ways to say no', '**geen** goes in front of a thing (a noun) that would have *een* or no article. **niet** is for everything else: verbs, adjectives, names, times.',
        [('Ik heb geen auto.', 'I don\'t have a car.'), ('Er is geen water.', 'There is no water.'), ('Ik werk niet.', 'I don\'t work.'), ('Het is niet duur.', 'It is not expensive.')]),
    tut('Memory trick', '**geen = niet + een**. If you could say *een* (a), say **geen** instead. *Ik heb een fiets* becomes *Ik heb geen fiets*.',
        [('een kind → geen kind', 'a child → no child'), ('een afspraak → geen afspraak', 'an appointment → no appointment'), ('Ik ben niet ziek.', 'I\'m not ill.')]),
    tut('Why it matters in the exam', 'One small *niet* or *geen* flips the answer. Signs love them: *geen toegang*, *niet roken*. Always look for them before you answer.',
        [('Geen toegang', 'No entry'), ('Niet parkeren', 'No parking'), ('Vandaag niet open', 'Not open today'), ('Ja', 'Yes'), ('Nee', 'No')]),
], [
    choose('niet or geen?', 'Tap the word that fits.', [
        ('Ik heb ___ tijd.', ['geen', 'niet'], 'geen', 'A thing: tijd.'), ('Ik kom ___.', ['niet', 'geen'], 'niet', 'A verb: komen.'),
        ('Er is ___ bus.', ['geen', 'niet'], 'geen', ''), ('De winkel is ___ open.', ['niet', 'geen'], 'niet', ''),
        ('Hij heeft ___ kinderen.', ['geen', 'niet'], 'geen', '')]),
    say(['geen', 'niet', 'nee']),
], [
    fit('Pick the word that fits', 'Ik heb ___ auto.', ['geen', 'niet', 'nee'], 'A', 'A thing with een → geen.'),
    fit('Pick the word that fits', 'Ik kan morgen ___ komen.', ['geen', 'niet', 'nee'], 'B', 'With a verb: niet.'),
    fit('Pick the word that fits', 'Er is vandaag ___ les.', ['geen', 'niet', 'nee'], 'A', 'les is a thing: geen les.'),
    fit('Pick the word that fits', 'De soep is ___ warm.', ['geen', 'niet', 'nee'], 'B', 'warm is an adjective: niet.'),
    q_read('A sign at a shop', 'Vandaag niet open.', 'Is de winkel vandaag open?', ['ja', 'nee', 'alleen \'s middags'], 'B', '"niet open" means closed.'),
    q_read('A sign on a gate', 'Geen toegang', 'Mag u hier naar binnen?', ['ja', 'nee', 'alleen met een kaartje'], 'B', '"Geen toegang" means no entry.'),
    q_listen('f', 'A woman on the phone', 'Ik heb morgen geen tijd. Kan het op vrijdag?', 'Wat is het probleem?', ['Ze heeft morgen geen tijd.', 'Ze is ziek.', 'Ze heeft geen auto.'], 'A', '"geen tijd" is no time.'),
    q_listen('m', 'A man', 'Ik rook niet en ik drink geen alcohol.', 'Wat is waar?', ['De man rookt niet.', 'De man drinkt veel.', 'De man rookt elke dag.'], 'A', '"Ik rook niet": he does not smoke.'),
    q_listen('f', 'A shop assistant', 'Nee, sorry, we hebben geen brood meer.', 'Wat is er niet meer?', ['brood', 'melk', 'kaas'], 'A', '"geen brood meer" is no more bread.'),
    fit('Pick the word that fits', 'Mijn zoon is ___ ziek. Hij gaat naar school.', ['geen', 'niet', 'nee'], 'B', 'ziek is an adjective: niet ziek.'),
], GRAM_INTRO)

# ---------------- 07: de, het and plurals ----------------
write('basics-a1-07', 'de, het and plurals', [
    tut('Two words for "the"', 'Dutch has **de** and **het**. Most words take **de**. Small words (diminutives, ending in -je) and most verbs-as-nouns take **het**. Learn each word with its de or het.',
        [('de man', 'the man'), ('de straat', 'the street'), ('het huis', 'the house'), ('het kind', 'the child'), ('het meisje', 'the girl'), ('het eten', 'the food')]),
    tut('One rule that always works', 'In the plural, it is **always de**: *het huis* becomes *de huizen*. And **een** (a) works for both de and het words.',
        [('het kind → de kinderen', 'the child → the children'), ('een huis', 'a house'), ('een man', 'a man')]),
    tut('Making plurals', 'Most words add **-en**. Words ending in **-el, -er, -em, -je** and many English-looking words add **-s**. Memory trick: if the word already sounds soft at the end, add s.',
        [('de fiets → fietsen', 'bike → bikes'), ('de appel → appels', 'apple → apples'), ('de kamer → kamers', 'room → rooms'), ('het broodje → broodjes', 'roll → rolls'), ('de auto → auto\'s', 'car → cars')]),
    tut('this, that', '**deze** and **die** go with de-words and all plurals. **dit** and **dat** go with het-words.',
        [('deze jas', 'this coat'), ('die schoenen', 'those shoes'), ('dit huis', 'this house'), ('dat boek', 'that book')]),
], [
    choose('de or het?', 'Tap the right word.', [
        ('___ huis', ['het', 'de'], 'het', ''), ('___ straat', ['de', 'het'], 'de', ''), ('___ kinderen', ['de', 'het'], 'de', 'Plurals are always de.'),
        ('___ broodje', ['het', 'de'], 'het', 'Words ending in -je are het.'), ('___ huizen', ['de', 'het'], 'de', '')]),
    say(['het huis', 'de huizen', 'de kinderen']),
], [
    fit('Pick the word that fits', '___ kinderen spelen buiten.', ['De', 'Het', 'Een'], 'A', 'Plural: always de.'),
    fit('Pick the word that fits', 'Ik woon in ___ groot huis.', ['een', 'de', 'deze'], 'A', 'een works with het-words too.'),
    fit('Pick the word that fits', '___ meisje heet Lisa.', ['De', 'Het', 'Die'], 'B', 'Words ending in -je take het.'),
    fit('Pick the word that fits', 'Hoeveel kost ___ jas?', ['deze', 'dit', 'het'], 'A', 'jas is a de-word: deze jas.'),
    fit('Pick the word that fits', 'Ik koop twee ___.', ['broodjes', 'broodje', 'broodjen'], 'A', '-je words add -s.'),
    fit('Pick the word that fits', 'In mijn straat staan veel ___.', ['huizen', 'huis', 'huizes'], 'A', 'het huis → de huizen.'),
    fit('Pick the word that fits', 'Ik heb drie ___.', ['kinderen', 'kinds', 'kind'], 'A', 'kind → kinderen (an irregular one).'),
    q_listen('f', 'A woman in a shop', 'Hoeveel kosten die schoenen?', 'Waar vraagt de vrouw naar?', ['de prijs van schoenen', 'de maat van een jas', 'de weg naar de winkel'], 'A', '"Hoeveel kosten" asks the price.'),
    q_listen('m', 'A man at the market', 'Twee kilo appels, alstublieft.', 'Wat koopt de man?', ['appels', 'een appel', 'peren'], 'A', '"appels" is apples, more than one.'),
    fit('Pick the word that fits', '___ boek is van mij.', ['Dit', 'Deze', 'De'], 'A', 'het boek → dit boek.'),
], GRAM_INTRO)

# ---------------- 08: little words ----------------
write('basics-a1-08', 'Little words: in, op, naar, met', [
    tut('Where?', 'These small words say where something is. They are in almost every Reading and Listening answer.',
        [('in de keuken', 'in the kitchen'), ('op de tafel', 'on the table'), ('bij de deur', 'by the door'), ('naast de bakker', 'next to the baker'), ('tegenover het station', 'opposite the station'), ('achter het huis', 'behind the house')]),
    tut('Where to, with what?', '**naar** is *to* (a place). **met** is *with* or *by* (transport). **van** is *of* or *from*. **uit** is *from* (a country).',
        [('naar huis', 'home (to home)'), ('naar de dokter', 'to the doctor'), ('met de bus', 'by bus'), ('met mijn vrouw', 'with my wife'), ('van mij', 'mine (of me)'), ('Ik kom uit India.', 'I\'m from India.')]),
    tut('Time words', '**om** + clock time, **op** + day or date, **in** + month or season. Memory trick: *om* is the shortest, for the shortest thing, a moment.',
        [('om acht uur', 'at eight o\'clock'), ('op maandag', 'on Monday'), ('op 3 mei', 'on 3 May'), ('in juni', 'in June'), ('van 9 tot 5', 'from 9 to 5'), ('na de les', 'after the lesson')]),
    tut('Today, tomorrow and more', 'These time words decide many exam answers. Listen for them first.',
        [('vandaag', 'today'), ('morgen', 'tomorrow'), ('gisteren', 'yesterday'), ('nu', 'now'), ('straks', 'later'), ('altijd', 'always'), ('vaak', 'often'), ('nooit', 'never')]),
], [
    choose('Which word?', 'Tap the word that fits.', [
        ('___ acht uur', ['om', 'op'], 'om', 'Clock time: om.'), ('___ maandag', ['op', 'om'], 'op', 'Day: op.'),
        ('___ juni', ['in', 'op'], 'in', 'Month: in.'), ('___ de bus', ['met', 'naar'], 'met', 'Transport: met.'),
        ('___ de dokter gaan', ['naar', 'met'], 'naar', 'Going to a place: naar.'), ('gisteren', ['yesterday', 'tomorrow'], 'yesterday', '')]),
    say(['vandaag', 'morgen', 'gisteren']),
], [
    fit('Pick the word that fits', 'De les begint ___ negen uur.', ['om', 'op', 'in'], 'A', 'Clock time: om.'),
    fit('Pick the word that fits', 'Ik heb ___ dinsdag een afspraak.', ['op', 'om', 'in'], 'A', 'Day: op dinsdag.'),
    fit('Pick the word that fits', 'We gaan ___ juli op vakantie.', ['in', 'op', 'om'], 'A', 'Month: in juli.'),
    fit('Pick the word that fits', 'Ik ga ___ de trein naar Amsterdam.', ['met', 'naar', 'op'], 'A', 'Transport: met de trein.'),
    fit('Pick the word that fits', 'Morgen ga ik ___ de tandarts.', ['naar', 'met', 'om'], 'A', 'Going to: naar.'),
    q_listen('f', 'A woman giving directions', 'De apotheek is naast de supermarkt.', 'Waar is de apotheek?', ['naast de supermarkt', 'in de supermarkt', 'tegenover de supermarkt'], 'A', '"naast" is next to.'),
    q_listen('m', 'A man', 'Gisteren was ik ziek, maar vandaag gaat het goed.', 'Wanneer was de man ziek?', ['gisteren', 'vandaag', 'morgen'], 'A', '"gisteren" is yesterday.'),
    q_listen('f', 'A neighbour', 'Mijn fiets staat achter het huis.', 'Waar staat de fiets?', ['achter het huis', 'voor het huis', 'in het huis'], 'A', '"achter" is behind.'),
    q_listen('m', 'A colleague', 'Ik kom nooit met de auto. Ik kom altijd met de fiets.', 'Hoe komt de man naar zijn werk?', ['met de fiets', 'met de auto', 'met de bus'], 'A', '"altijd met de fiets": always by bike.'),
    q_read('A note on a door', 'Wij zijn er van 9.00 tot 17.00 uur.', 'Wanneer zijn ze er?', ['van 9 tot 5', 'na 5 uur', 'voor 9 uur'], 'A', '"van … tot …" is from … to ….'),
], GRAM_INTRO)
