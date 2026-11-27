import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from lib import tut, q_listen, q_read, write, sounds, show_items, LISTEN_INTRO, READ_INTRO

# ---------------- Listening A1-02: ie, oe, eu, ui ----------------
write('listening-a1-02', 'ie, oe, eu and ui', [
    tut('ie and oe', '**ie** sounds like the *ee* in English *see*. **oe** sounds like the *oo* in *food*. Never say them as two separate letters.',
        [('niet', 'not'), ('fiets', 'bike'), ('bier', 'beer'), ('boek', 'book'), ('goed', 'good'), ('voet', 'foot')]),
    tut('eu: the kiss sound', '**eu** has no English twin. Say *ee*, then round your lips as if you are about to kiss. Keep your tongue where it was. That is **eu**.',
        [('leuk', 'nice, fun'), ('deur', 'door'), ('keuken', 'kitchen'), ('neus', 'nose')]),
    tut('ui: smile, then pout', '**ui** is the hardest Dutch sound. Start with the *ow* of *house*, but with your mouth more open and your lips rounding at the end. Memory trick: smile, then pout.',
        [('huis', 'house'), ('uit', 'out'), ('buiten', 'outside'), ('ui', 'onion')]),
    tut('Spelling helps', 'Two letters, one sound. When you see **ie, oe, eu** or **ui**, read them as one sound, never letter by letter.',
        [('Ik ben moe.', "I'm tired."), ('Het huis is leuk.', 'The house is nice.'), ('De fiets staat buiten.', 'The bike is outside.')]),
], [
    {"type": "listen-choose", "title": "Which sound?", "prompt": "Listen, then tap the sound you heard.",
     "items": sounds([(w, ['ie', 'oe', 'eu', 'ui'], s) for w, s in [('niet', 'ie'), ('boek', 'oe'), ('leuk', 'eu'), ('huis', 'ui'), ('fiets', 'ie'), ('voet', 'oe'), ('deur', 'eu'), ('uit', 'ui')]])},
    {"type": "speak", "title": "Say it", "prompt": "Tap the microphone and say the word.", "items": [{"word": "huis"}, {"word": "leuk"}, {"word": "boek"}]},
], [
    q_listen('f', 'A woman', 'Mijn fiets staat bij de deur.', 'Waar staat de fiets?', ['bij de deur', 'in de keuken', 'bij het huis van de buren'], 'A', '"bij de deur" means by the door. Listen for eu in deur.'),
    q_listen('m', 'A man at work', 'Ik ben moe. Ik ga vroeg naar huis.', 'Wat gaat de man doen?', ['naar zijn werk gaan', 'naar huis gaan', 'een boek lezen'], 'B', '"naar huis" means home. He is moe (tired).'),
    q_listen('f', 'A shop assistant', 'Het boek kost negen euro.', 'Hoeveel kost het boek?', ['negen euro', 'tien euro', 'vijf euro'], 'A', '"negen euro" is nine euros. Note the eu in euro.'),
    q_listen('m', 'A father', 'Doe de deur dicht, het is koud buiten.', 'Wat moet je doen?', ['het raam openmaken', 'de deur dichtdoen', 'naar buiten gaan'], 'B', '"Doe de deur dicht" means close the door.'),
    q_listen('f', 'A woman showing her house', 'De keuken is groot en heel leuk.', 'Wat zegt de vrouw over de keuken?', ['De keuken is klein.', 'De keuken is groot.', 'De keuken is vies.'], 'B', '"groot" means big, and "leuk" means nice.'),
    q_listen('m', 'A man at the doctor', 'Ik heb pijn aan mijn voet.', 'Waar heeft de man pijn?', ['aan zijn voet', 'aan zijn hoofd', 'aan zijn buik'], 'A', '"voet" (oe) is foot.'),
    q_listen('f', 'A friend', 'We eten vanavond buiten in de tuin.', 'Waar eten ze vanavond?', ['in de keuken', 'in de tuin', 'in een restaurant'], 'B', '"buiten in de tuin" means outside in the garden.'),
    q_listen('m', 'A man at a party', 'Het bier is op. Wil je thee of melk?', 'Wat is er op?', ['de thee', 'de melk', 'het bier'], 'C', '"Het bier is op" means the beer is finished.'),
    q_listen('f', 'A woman', 'Mijn huis is vlak bij het station.', 'Waar is het huis?', ['bij het station', 'bij de school', 'bij de winkel'], 'A', '"vlak bij het station" means close to the station.'),
    q_listen('m', 'A man leaving', 'Ik ga uit. Ik ben om tien uur thuis.', 'Wanneer is de man thuis?', ['om negen uur', 'om tien uur', 'om elf uur'], 'B', '"om tien uur thuis" means home at ten.'),
], LISTEN_INTRO)

# ---------------- Listening A1-03: ij/ei and ou/au ----------------
write('listening-a1-03', 'ij/ei and ou/au', [
    tut('ij and ei sound the same', '**ij** and **ei** are one sound, a bit like *ay* in *day* but more open. Dutch people call them *lange ij* (long ij) and *korte ei* (short ei), but the sound is the same. You just learn the spelling with the word.',
        [('mijn', 'my'), ('tijd', 'time'), ('ijs', 'ice cream'), ('klein', 'small'), ('trein', 'train'), ('reis', 'trip')]),
    tut('ou and au sound the same', '**ou** and **au** are also one sound, like *ow* in *how*, with rounded lips at the end.',
        [('oud', 'old'), ('koud', 'cold'), ('vrouw', 'woman, wife'), ('blauw', 'blue'), ('auto', 'car'), ('pauze', 'break')]),
    tut('Memory sentences', 'Learn one sentence for each pair and the spellings come with it.',
        [('Wij reizen met de trein.', 'We travel by train.'), ('De oude vrouw heeft een blauwe auto.', 'The old woman has a blue car.')]),
], [
    {"type": "listen-choose", "title": "Which sound?", "prompt": "Listen, then tap the sound you heard.",
     "items": sounds([(w, ['ij / ei', 'ou / au'], s) for w, s in [('mijn', 'ij / ei'), ('trein', 'ij / ei'), ('koud', 'ou / au'), ('auto', 'ou / au'), ('tijd', 'ij / ei'), ('vrouw', 'ou / au'), ('klein', 'ij / ei'), ('blauw', 'ou / au')]])},
    {"type": "speak", "title": "Say it", "prompt": "Tap the microphone and say the word.", "items": [{"word": "mijn"}, {"word": "trein"}, {"word": "vrouw"}]},
], [
    q_listen('f', 'An announcement', 'De trein naar Utrecht vertrekt om twaalf uur.', 'Hoe laat vertrekt de trein?', ['om tien uur', 'om twaalf uur', 'om twee uur'], 'B', '"twaalf" is twelve.'),
    q_listen('m', 'A man', 'Het is koud vandaag. Neem je jas mee.', 'Hoe is het weer?', ['warm', 'koud', 'nat'], 'B', '"koud" (ou) is cold.'),
    q_listen('f', 'A woman', 'Mijn auto is blauw en klein.', 'Welke auto is van de vrouw?', ['een grote rode auto', 'een kleine blauwe auto', 'een kleine witte auto'], 'B', '"blauw en klein" is blue and small.'),
    q_listen('m', 'A man on the phone', 'Ik heb nu geen tijd. Ik bel je morgen.', 'Wanneer belt de man?', ['vandaag', 'morgen', 'volgende week'], 'B', '"Ik bel je morgen" means I will call you tomorrow.'),
    q_listen('f', 'A woman', 'Wij gaan in mei op reis naar Spanje.', 'Wanneer gaan ze op reis?', ['in maart', 'in mei', 'in juni'], 'B', '"mei" (ei) is May.'),
    q_listen('m', 'A man', 'Mijn vrouw werkt in een winkel.', 'Waar werkt de vrouw van de man?', ['in een winkel', 'in een school', 'in een ziekenhuis'], 'A', '"in een winkel" means in a shop.'),
    q_listen('f', 'An ice cream seller', 'Het ijs kost twee euro vijftig.', 'Hoeveel kost het ijs?', ['twee euro', 'twee euro vijftig', 'vijf euro'], 'B', '"twee euro vijftig" is €2.50.'),
    q_listen('m', 'A manager', 'De pauze is om half elf.', 'Hoe laat is de pauze?', ['om 10.30', 'om 11.30', 'om 11.00'], 'A', '"half elf" is 10:30, half an hour before eleven.'),
    q_listen('f', 'A woman', 'Mijn opa is heel oud. Hij is negentig.', 'Hoe oud is de opa?', ['zeventig', 'tachtig', 'negentig'], 'C', '"negentig" is ninety.'),
    q_listen('m', 'A man', 'Ik rijd elke dag met de fiets naar mijn werk.', 'Hoe gaat de man naar zijn werk?', ['met de auto', 'met de fiets', 'met de trein'], 'B', '"met de fiets" means by bike.'),
], LISTEN_INTRO)

# ---------------- Listening A1-04: g and ch ----------------
write('listening-a1-04', 'g and ch', [
    tut('One throaty sound', '**g** and **ch** sound the same: a soft scrape at the back of the throat, like the *ch* in Scottish *loch*. It is never the hard *g* of English *go*.',
        [('goed', 'good'), ('gaan', 'to go'), ('groot', 'big'), ('acht', 'eight'), ('nacht', 'night'), ('lachen', 'to laugh')]),
    tut('Memory trick', 'Imagine fogging up a mirror, but from the back of your throat. Keep it soft: in the south of the country it is even softer.',
        [('morgen', 'tomorrow, morning'), ('dag', 'day, bye'), ('Goedemorgen!', 'Good morning!')]),
    tut('Listen for it everywhere', 'This sound is in many everyday words: days, numbers and greetings. Hearing it clearly helps with times and dates in the exam.',
        [('zaterdag', 'Saturday'), ('achttien', 'eighteen'), ('vandaag', 'today'), ('graag', 'please, gladly')]),
], [
    {"type": "listen-choose", "title": "Where is the sound?", "prompt": "Listen. Is the g/ch sound at the start, in the middle or at the end?",
     "items": sounds([(w, ['start', 'middle', 'end'], s) for w, s in [('goed', 'start'), ('morgen', 'middle'), ('dag', 'end'), ('acht', 'end'), ('gaan', 'start'), ('lachen', 'middle'), ('groot', 'start'), ('vandaag', 'end')]])},
    {"type": "speak", "title": "Say it", "prompt": "Tap the microphone and say the word.", "items": [{"word": "goed"}, {"word": "acht"}, {"word": "morgen"}]},
], [
    q_listen('f', 'A woman on the phone', 'Ik kom morgen om acht uur.', 'Wanneer komt de vrouw?', ['vandaag om acht uur', 'morgen om acht uur', 'morgen om negen uur'], 'B', '"morgen om acht uur" is tomorrow at eight.'),
    q_listen('m', 'A man in a restaurant', 'Goedenavond. Een tafel voor twee, graag.', 'Wat wil de man?', ['een tafel voor twee', 'een tafel voor drie', 'de rekening'], 'A', '"een tafel voor twee" is a table for two.'),
    q_listen('f', 'A shop assistant', 'De winkel gaat om zes uur dicht.', 'Hoe laat gaat de winkel dicht?', ['om vijf uur', 'om zes uur', 'om zeven uur'], 'B', '"om zes uur dicht" means closed at six.'),
    q_listen('m', 'A father', 'Mijn dochter zit in groep acht.', 'In welke groep zit de dochter?', ['groep zes', 'groep zeven', 'groep acht'], 'C', '"groep acht" is year 8, the last year of primary school.'),
    q_listen('f', 'A friend', 'Het is mooi weer vandaag. Zullen we gaan wandelen?', 'Wat wil de vrouw doen?', ['wandelen', 'fietsen', 'zwemmen'], 'A', '"wandelen" means to go for a walk.'),
    q_listen('m', 'A nurse', 'Ik werk vaak in de nacht in het ziekenhuis.', 'Wanneer werkt de man vaak?', ['in de ochtend', 'in de middag', 'in de nacht'], 'C', '"in de nacht" is at night.'),
    q_listen('f', 'A market seller', 'De groente is goedkoop vandaag.', 'Wat is goedkoop?', ['het vlees', 'de groente', 'het brood'], 'B', '"goedkoop" means cheap.'),
    q_listen('m', 'A father', 'Mijn zoon is acht jaar en mijn dochter is tien.', 'Hoe oud is de zoon?', ['acht', 'tien', 'achttien'], 'A', 'The zoon (son) is acht (8). The dochter (daughter) is ten.'),
    q_listen('f', 'A woman', 'Op zaterdag ga ik altijd naar de markt.', 'Wanneer gaat de vrouw naar de markt?', ['op vrijdag', 'op zaterdag', 'op zondag'], 'B', '"zaterdag" is Saturday.'),
    q_listen('m', 'A man', 'Ik reis graag met de trein, niet met het vliegtuig.', 'Hoe reist de man graag?', ['met de trein', 'met het vliegtuig', 'met de auto'], 'A', '"graag met de trein" means he likes going by train.'),
], LISTEN_INTRO)

# ---------------- Listening A1-05: r and sch ----------------
write('listening-a1-05', 'r and sch', [
    tut('The Dutch r', 'You can say **r** with the tip of your tongue (rolled) or at the back of your throat. Both are fine. At the end of a word it is often soft, but do not drop it.',
        [('rood', 'red'), ('drie', 'three'), ('Rotterdam', 'Rotterdam'), ('maar', 'but'), ('deur', 'door')]),
    tut('sch is s + ch', '**sch** is *s* followed by the throaty *ch*. It is never the *sh* of English *ship*. Memory trick: s-kh-ool, not shool.',
        [('school', 'school'), ('schoon', 'clean'), ('schrijven', 'to write'), ('Scheveningen', 'Scheveningen')]),
    tut('Except at the end', 'At the end of a word, **-isch** sounds like *ies*. So *praktisch* sounds like prak-ties.',
        [('praktisch', 'practical'), ('logisch', 'logical')]),
], [
    {"type": "listen-choose", "title": "Which word did you hear?", "prompt": "Listen, then tap the word you heard.",
     "items": sounds([('schoon', ['schoon', 'zoon'], 'schoon'), ('drie', ['drie', 'die'], 'drie'), ('rijst', ['rijst', 'ijs'], 'rijst'), ('maar', ['maar', 'maan'], 'maar'), ('schrijven', ['schrijven', 'blijven'], 'schrijven'), ('rood', ['rood', 'oud'], 'rood')])},
    {"type": "speak", "title": "Say it", "prompt": "Tap the microphone and say the word.", "items": [{"word": "school"}, {"word": "drie"}, {"word": "schrijven"}]},
], [
    q_listen('f', 'A teacher', 'De school begint om half negen.', 'Hoe laat begint de school?', ['om 8.30', 'om 9.30', 'om 9.00'], 'A', '"half negen" is 8:30.'),
    q_listen('m', 'A man', 'Ik woon in Rotterdam, in een rood huis.', 'Waar woont de man?', ['in Amsterdam', 'in Rotterdam', 'in Utrecht'], 'B', 'He says "in Rotterdam".'),
    q_listen('f', 'A woman at the bakery', 'Mag ik drie broodjes kaas?', 'Wat koopt de vrouw?', ['twee broodjes', 'drie broodjes', 'drie stukken kaas'], 'B', '"drie broodjes" is three rolls.'),
    q_listen('m', 'A man at a counter', 'U moet uw naam hier schrijven.', 'Wat moet u doen?', ['uw naam schrijven', 'uw naam zeggen', 'een foto maken'], 'A', '"schrijven" means to write.'),
    q_listen('f', 'A waitress', 'Het restaurant is op maandag dicht.', 'Wanneer is het restaurant dicht?', ['op maandag', 'op dinsdag', 'op zondag'], 'A', '"op maandag dicht" means closed on Monday.'),
    q_listen('m', 'A man in a restaurant', 'Ik wil graag rijst met kip.', 'Wat wil de man eten?', ['rijst met vis', 'aardappels met kip', 'rijst met kip'], 'C', '"rijst met kip" is rice with chicken.'),
    q_listen('f', 'A woman', 'Mijn broer werkt in Scheveningen, bij de zee.', 'Waar werkt de broer?', ['bij de zee', 'in een school', 'in een winkel'], 'A', '"bij de zee" means by the sea.'),
    q_listen('m', 'A hotel worker', 'De kamer is schoon. U kunt naar binnen.', 'Hoe is de kamer?', ['vies', 'schoon', 'klein'], 'B', '"schoon" (sch) means clean.'),
    q_listen('f', 'A cashier', 'Vier euro, alstublieft. Wilt u een bonnetje?', 'Hoeveel moet de klant betalen?', ['drie euro', 'vier euro', 'veertien euro'], 'B', '"vier euro" is four euros.'),
    q_listen('m', 'A man', 'Ik reis morgen naar Groningen.', 'Waar reist de man morgen naartoe?', ['naar Groningen', 'naar Rotterdam', 'naar Den Haag'], 'A', 'He says "naar Groningen".'),
], LISTEN_INTRO)

# ---------------- Listening A1-06: putting it together ----------------
write('listening-a1-06', 'Putting the sounds together', [
    tut('All the sounds so far', 'Tap each word. Each one has one of the sounds from this unit: short and long vowels, ie, oe, eu, ui, ij/ei, ou/au, g/ch, r and sch.',
        [('maan', 'moon'), ('fiets', 'bike'), ('goed', 'good'), ('leuk', 'nice'), ('huis', 'house'), ('trein', 'train'), ('koud', 'cold'), ('school', 'school')]),
    tut('Words run together', 'In normal speech, Dutch words join up. *Hoe gaat het?* sounds like *hoegaatet*. Do not try to hear every word. Listen for the important ones.',
        [('Hoe gaat het?', 'How are you?'), ('Dank je wel.', 'Thank you.'), ('Ik weet het niet.', "I don't know."), ('Tot morgen!', 'See you tomorrow!')]),
    tut('Exam tip: question first', 'In the Listening exam, read the question before the scene plays. Then you know what to listen for: a time, a day, a place or a thing.',
        [('Wanneer?', 'When?'), ('Waar?', 'Where?'), ('Hoeveel?', 'How much, how many?'), ('Wat?', 'What?'), ('Wie?', 'Who?')]),
], [
    {"type": "listen-choose", "title": "Find the word", "prompt": "Listen to the sentence, then tap the word you heard in it.",
     "items": sounds([('De bus komt om tien uur.', ['tien', 'twee'], 'tien'), ('Mijn zus woont in Utrecht.', ['zus', 'zoon'], 'zus'), ('Het huis is erg mooi.', ['huis', 'haas'], 'huis'), ('Wij eten vandaag vis.', ['vis', 'vies'], 'vis'), ('Ik heb een rode fiets.', ['rode', 'oude'], 'rode'), ('Hij werkt op maandag.', ['maandag', 'dinsdag'], 'maandag')])},
    {"type": "speak", "title": "Say it", "prompt": "Tap the microphone and say the word.", "items": [{"word": "huis"}, {"word": "trein"}, {"word": "acht"}]},
], [
    q_listen('f', 'A woman calling work', 'Hallo, met Sara. Ik ben ziek. Ik kom vandaag niet werken.', 'Waarom belt Sara?', ['Ze is ziek.', 'Ze is te laat.', 'Ze heeft vakantie.'], 'A', '"Ik ben ziek" means I am ill.'),
    q_listen('m', 'A bus driver', 'De bus naar het ziekenhuis komt om kwart over drie.', 'Hoe laat komt de bus?', ['om 3.15', 'om 3.45', 'om 2.45'], 'A', '"kwart over drie" is a quarter past three.'),
    q_listen('f', 'A woman', 'Ik woon op de tweede verdieping, op nummer achttien.', 'Wat is het huisnummer?', ['acht', 'achttien', 'tachtig'], 'B', '"achttien" is eighteen.'),
    q_listen('m', 'A man', 'Wij eten vanavond vis met rijst.', 'Wat eten ze vanavond?', ['vlees met rijst', 'vis met aardappels', 'vis met rijst'], 'C', '"vis met rijst" is fish with rice.'),
    q_listen('f', 'A shop assistant', 'Op zondag zijn we open van twaalf tot vijf.', 'Wanneer is de winkel open op zondag?', ['van 10 tot 5', 'van 12 tot 5', 'van 12 tot 6'], 'B', '"van twaalf tot vijf" is from 12 to 5.'),
    q_listen('m', 'A man', 'Mijn vrouw komt uit Polen. Ik kom uit India.', 'Waar komt de man vandaan?', ['uit Polen', 'uit India', 'uit Nederland'], 'B', 'He says "Ik kom uit India".'),
    q_listen('f', 'A woman giving directions', 'Neem de tweede straat links. De apotheek is naast de bakker.', 'Waar is de apotheek?', ['naast de bakker', 'tegenover de bakker', 'naast de school'], 'A', '"naast de bakker" means next to the baker.'),
    q_listen('m', 'A man at a museum', 'Het kost zeven euro per persoon. Kinderen zijn gratis.', 'Hoeveel betalen kinderen?', ['niets', 'zeven euro', 'drie euro'], 'A', '"gratis" means free.'),
    q_listen('f', 'A woman', 'Ik ga woensdag naar de dokter, om half elf.', 'Wanneer gaat de vrouw naar de dokter?', ['woensdag om 10.30', 'woensdag om 11.30', 'dinsdag om 10.30'], 'A', '"woensdag" is Wednesday and "half elf" is 10:30.'),
    q_listen('m', 'A man at an estate agent', 'Ik zoek een huis met een tuin, voor mij en mijn twee kinderen.', 'Wat zoekt de man?', ['een huis met een tuin', 'een huis met een garage', 'een appartement in de stad'], 'A', '"een huis met een tuin" is a house with a garden.'),
], LISTEN_INTRO)


# ---------------- Reading A1-01: signs 1 (open, closed, in, out) ----------------
write('reading-a1-01', 'Signs and notices 1', [
    tut('Words on every door', 'These words are on shops, offices and stations. Learn them and most signs make sense.',
        [('open', 'open'), ('gesloten', 'closed'), ('dicht', 'closed, shut'), ('ingang', 'entrance'), ('uitgang', 'exit'), ('duwen', 'push'), ('trekken', 'pull')]),
    tut('Memory tricks', '**Uitgang**: *uit* means out, so it is the way out. **Trekken**: think of trekking, pulling a heavy bag behind you. **Duwen**: push the door *down the way*.',
        [('in', 'in'), ('uit', 'out'), ('gang', 'corridor, way')]),
    tut('Days on opening hours', 'Opening hours use short forms of the days. *t/m* means up to and including.',
        [('ma, di, wo', 'Mon, Tue, Wed'), ('do, vr', 'Thu, Fri'), ('za, zo', 'Sat, Sun'), ('t/m', 'up to and including'), ('van 9.00 tot 17.00', 'from 9:00 to 17:00')]),
    tut('Exam tip', 'In the Reading exam, read the question first. Then look in the text for the words you need. You do not have to understand every word.',
        [('Wanneer?', 'When?'), ('Waar?', 'Where?')]),
], [
    {"type": "listen-choose", "title": "What does it mean?", "prompt": "Read the sign, then tap what it means.",
     "items": show_items([('DUWEN', ['push', 'pull'], 'push', ''), ('TREKKEN', ['push', 'pull'], 'pull', ''), ('UITGANG', ['entrance', 'exit'], 'exit', 'uit = out'),
                         ('GESLOTEN', ['open', 'closed'], 'closed', ''), ('za 9.00 – 17.00', ['Saturday', 'Sunday'], 'Saturday', 'za = zaterdag'), ('ma t/m vr', ['Mon to Fri', 'Mon and Fri only'], 'Mon to Fri', 't/m = up to and including')])},
], [
    q_read('A sign on a bakery', '**Bakkerij Jansen**\nma t/m vr 7.00 – 18.00\nza 7.00 – 17.00\nzo gesloten', 'Wanneer is de bakkerij dicht?', ['op zaterdag', 'op zondag', 'op maandag'], 'B', '"zo gesloten": closed on Sunday.'),
    q_read('A sign by a building', 'Ingang aan de achterkant →', 'Waar is de ingang?', ['aan de voorkant', 'aan de achterkant', 'naast de lift'], 'B', '"achterkant" is the back.'),
    q_read('A sign on a door', 'Let op! Deze deur moet altijd dicht blijven.', 'Wat moet u doen?', ['de deur open laten', 'de deur dicht houden', 'de deur op slot doen'], 'B', '"dicht blijven" means stay closed.'),
    q_read('A notice at the library', 'De bibliotheek is van 22 tot en met 29 december gesloten.', 'Wanneer kunt u niet naar de bibliotheek?', ['op 20 december', 'op 25 december', 'op 30 december'], 'B', '25 December is between the 22nd and the 29th.'),
    q_read('A sign on a door', 'Uitgang. Geen ingang.', 'Wat betekent dit bord?', ['Hier kunt u naar buiten.', 'Hier kunt u naar binnen.', 'Deze deur is kapot.'], 'A', '"Uitgang" is a way out, "geen ingang" means no way in.'),
    q_read('A sign at a pharmacy', 'Apotheek De Linde\nVandaag open tot 21.00 uur', 'Tot hoe laat is de apotheek vandaag open?', ["tot 9 uur 's ochtends", "tot 9 uur 's avonds", "tot 12 uur 's nachts"], 'B', '21.00 is 9 in the evening.'),
    q_read('A sign in a shop', 'Toiletten: 1e verdieping. Lift links.', 'Waar zijn de toiletten?', ['op de begane grond', 'op de eerste verdieping', 'op de tweede verdieping'], 'B', '"1e verdieping" is the first floor.'),
    q_read('A sticker on a door', 'TREKKEN', 'Wat moet u doen met de deur?', ['duwen', 'trekken', 'op de knop drukken'], 'B', '"trekken" means pull.'),
    q_read('A sign at the town hall', 'Gemeentehuis\nma t/m do open\nvr alleen op afspraak', 'Wanneer heeft u een afspraak nodig?', ['op maandag', 'op donderdag', 'op vrijdag'], 'C', '"vr alleen op afspraak": on Friday only with an appointment.'),
    q_read('A poster on a shop window', 'Nu ook open op zondag!\nzo 12.00 – 17.00', 'Wat is waar?', ['De winkel is op zondag dicht.', "De winkel is op zondag 's middags open.", 'De winkel is op zondag de hele dag open.'], 'B', 'From 12 to 5 is the afternoon (de middag).'),
], READ_INTRO)

# ---------------- Reading A1-02: signs 2 (rules) ----------------
write('reading-a1-02', 'Signs and notices 2', [
    tut('Rules on signs', 'Many signs tell you what you may not do. Look for these words.',
        [('verboden', 'forbidden'), ('niet', 'not'), ('geen', 'no'), ('alleen', 'only'), ('toegang', 'access, entry')]),
    tut('Memory tricks', '**Verboden** sounds like *forbidden*. **Geen** goes before a thing: *geen toegang* (no entry). **Niet** goes with an action: *niet roken* (do not smoke).',
        [('Verboden te roken', 'No smoking'), ('Niet parkeren', 'No parking'), ('Geen toegang', 'No entry')]),
    tut('Signs you will see', 'These come up in buildings, parks and waiting rooms.',
        [('Alleen voor personeel', 'Staff only'), ('Honden aan de lijn', 'Dogs on a lead'), ('a.u.b.', 'please')]),
], [
    {"type": "listen-choose", "title": "What does it mean?", "prompt": "Read the sign, then tap what it means.",
     "items": show_items([('Verboden te fietsen', ['No cycling', 'Bikes for sale'], 'No cycling', ''), ('Niet roken', ['No smoking', 'Smoking area'], 'No smoking', ''),
                         ('Alleen voor personeel', ['Staff only', 'Ask staff'], 'Staff only', ''), ('Geen toegang', ['No entry', 'Free entry'], 'No entry', ''),
                         ('Honden aan de lijn', ['Dogs on a lead', 'No dogs'], 'Dogs on a lead', '')])},
], [
    q_read('A sign in a building', 'Verboden te roken in het hele gebouw.', 'Wat mag niet?', ['eten', 'roken', 'bellen'], 'B', '"Verboden te roken" means no smoking.'),
    q_read('A sign on a door', 'Alleen voor personeel', 'Wie mag hier naar binnen?', ['iedereen', 'alleen klanten', 'alleen mensen die hier werken'], 'C', '"personeel" means staff.'),
    q_read('A sign in a park', 'Honden aan de lijn', 'Wat moet u doen met uw hond?', ['thuis laten', 'aan de lijn houden', 'los laten lopen'], 'B', '"aan de lijn" means on a lead.'),
    q_read('A sign on a garage', 'Niet parkeren voor deze uitrit. Ook niet even!', 'Wat mag hier niet?', ['de auto neerzetten', 'fietsen', 'lopen'], 'A', '"Niet parkeren" means do not park.'),
    q_read('A sign on a shop window', 'Fietsen niet tegen de ruit zetten a.u.b.', 'Waar mogen de fietsen niet staan?', ['in de fietsenstalling', 'tegen het raam', 'op straat'], 'B', '"de ruit" is the window.'),
    q_read('A sign on a gate', 'Geen toegang voor onbevoegden', 'Wie mag hier niet komen?', ['mensen zonder toestemming', 'kinderen', 'personeel'], 'A', '"onbevoegden" are people without permission.'),
    q_read("A sign at the doctor's", 'Mobiele telefoon uit in de wachtkamer', 'Wat moet u doen in de wachtkamer?', ['bellen', 'uw telefoon uitzetten', 'buiten wachten'], 'B', '"uit" here means switched off.'),
    q_read('A sign at a swimming pool', 'Kinderen onder 8 jaar alleen met een volwassene.', 'Wie mag zonder volwassene zwemmen?', ['een kind van 6', 'een kind van 7', 'een kind van 10'], 'C', 'Only children under 8 need an adult.'),
    q_read('A sign on a street', 'Hier geen afval neerzetten. Boete: €95', 'Wat gebeurt er als u hier afval neerzet?', ['U moet €95 betalen.', 'U krijgt €95.', 'Er gebeurt niets.'], 'A', '"boete" is a fine.'),
    q_read('A sign at a school', 'Stilte a.u.b. Examen bezig.', 'Waarom moet u stil zijn?', ['Er is een examen.', 'Er slaapt een baby.', 'De bibliotheek is dicht.'], 'A', '"Examen bezig" means an exam is in progress.'),
], READ_INTRO)

# ---------------- Reading A1-03: signs 3 (shops, transport) ----------------
write('reading-a1-03', 'Signs and notices 3', [
    tut('At the station', 'Station screens and signs use the same few words.',
        [('spoor', 'platform'), ('vertrek', 'departure'), ('aankomst', 'arrival'), ('vertraging', 'delay'), ('rijdt niet', 'is not running')]),
    tut('In the shop', 'Sale signs and payment signs.',
        [('kassa', 'checkout'), ('korting', 'discount'), ('uitverkoop', 'sale'), ('pinnen', 'pay by card'), ('contant', 'cash')]),
    tut('Memory trick', '**Vertrek**: the train *treks* away. **Aankomst**: *aan* + *komst*, the coming-in. **Korting**: makes the price *kort* (short).',
        [('Vertrek 14.12', 'Departs 14:12'), ('50% korting', '50% off')]),
], [
    {"type": "listen-choose", "title": "What does it mean?", "prompt": "Read the sign, then tap what it means.",
     "items": show_items([('Vertraging +5 min', ['5 minutes late', 'leaves in 5 minutes'], '5 minutes late', ''), ('Spoor 3', ['platform 3', 'track closed'], 'platform 3', ''),
                         ('Alleen pinnen', ['card only', 'cash only'], 'card only', ''), ('Korting', ['discount', 'sold out'], 'discount', ''), ('Aankomst', ['arrival', 'departure'], 'arrival', '')])},
], [
    q_read('A screen at the station', 'Spoor 5 | Intercity Amsterdam | vertrek 14.12', 'Van welk spoor vertrekt de trein naar Amsterdam?', ['spoor 4', 'spoor 5', 'spoor 14'], 'B', 'The platform (spoor) is 5. 14.12 is the time.'),
    q_read('A screen at the station', 'Sprinter Leiden — rijdt niet', 'Wat betekent dit?', ['De trein is te laat.', 'De trein gaat niet.', 'De trein is vol.'], 'B', '"rijdt niet" means is not running.'),
    q_read('A screen at the station', 'Intercity Utrecht 10.05 — vertraging +10 min', 'Wat is er met de trein?', ['Hij komt 10 minuten later.', 'Hij komt 10 minuten eerder.', 'Hij vertrekt over 10 minuten.'], 'A', '"vertraging" is delay.'),
    q_read('A sign in a supermarket', 'Kassa 3 gesloten. Gebruik kassa 4.', 'Waar kunt u betalen?', ['bij kassa 3', 'bij kassa 4', 'bij de ingang'], 'B', 'Checkout 3 is closed, so use 4.'),
    q_read('A poster in a shop', 'Uitverkoop! Alle jassen 50% korting', 'Wat is er goedkoper?', ['alle schoenen', 'alle jassen', 'alles in de winkel'], 'B', '"jassen" are coats.'),
    q_read('A sign at the checkout', 'Alleen pinnen. Geen contant geld.', 'Hoe kunt u betalen?', ['met contant geld', 'met uw pinpas', 'met een cadeaubon'], 'B', '"pinnen" means pay by debit card.'),
    q_read('A notice at a bus stop', 'Bus 12 rijdt vandaag niet. Neem bus 14.', 'Welke bus moet u vandaag nemen?', ['bus 12', 'bus 14', 'bus 4'], 'B', 'Bus 12 is not running, so take 14.'),
    q_read('A bus timetable', 'Lijn 8 — aankomst 10.45, vertrek 11.00', 'Hoe laat vertrekt de bus?', ['om 10.45', 'om 11.00', 'om 11.45'], 'B', '"vertrek" is departure.'),
    q_read('A sign at the till', 'Ruilen of retour: binnen 30 dagen, met kassabon.', 'Wat heeft u nodig om iets terug te brengen?', ['de kassabon', 'uw paspoort', 'de doos'], 'A', '"kassabon" is the receipt.'),
    q_read('A sign in a bus', 'Kaartjes koopt u bij de automaat. Niet bij de chauffeur.', 'Waar koopt u een kaartje?', ['in de bus bij de chauffeur', 'bij de automaat', 'in de winkel'], 'B', '"automaat" is the ticket machine.'),
], READ_INTRO)

# ---------------- Reading A1-04: signs 4 (home, neighbourhood) ----------------
write('reading-a1-04', 'Signs and notices 4', [
    tut('Notices at home', 'Notes in your building or street often use these words.',
        [('let op', 'attention'), ('buiten gebruik', 'out of order'), ('werkzaamheden', 'works, roadworks'), ('afval', 'rubbish'), ('de buren', 'the neighbours')]),
    tut('Rubbish and recycling', 'Waste is sorted in the Netherlands. You will see these words on bins and letters from the gemeente.',
        [('oud papier', 'paper for recycling'), ('glas', 'glass'), ('plastic', 'plastic'), ('groente-, fruit- en tuinafval', 'food and garden waste'), ('de bak', 'the bin')]),
    tut('Memory trick', '**Buiten gebruik**: *buiten* is outside, so the lift is outside of use. **Werkzaamheden**: from *werk*, work is happening here.',
        [('Lift buiten gebruik', 'Lift out of order'), ('Let op: nat!', 'Careful: wet!')]),
], [
    {"type": "listen-choose", "title": "What does it mean?", "prompt": "Read the notice, then tap what it means.",
     "items": show_items([('Buiten gebruik', ['out of order', 'outside only'], 'out of order', ''), ('Werkzaamheden', ['works going on', 'jobs available'], 'works going on', ''),
                         ('Let op', ['attention', 'let go'], 'attention', ''), ('Oud papier', ['paper recycling', 'old newspaper for sale'], 'paper recycling', '')])},
], [
    q_read('A note on the lift', 'Lift buiten gebruik. Neem de trap.', 'Wat moet u doen?', ['de lift nemen', 'de trap nemen', 'wachten'], 'B', '"de trap" is the stairs.'),
    q_read('A letter in the hall', 'Woensdag 10 januari: geen water van 9.00 tot 12.00 uur.', 'Wanneer is er geen water?', ["woensdag 's ochtends", "woensdag 's middags", 'de hele woensdag'], 'A', '9 to 12 is the morning.'),
    q_read('A calendar from the gemeente', 'Oud papier: elke eerste maandag van de maand.', 'Hoe vaak wordt het oud papier opgehaald?', ['elke maandag', 'één keer per maand', 'elke dag'], 'B', 'Only the first Monday of the month.'),
    q_read('A card from the postman', 'Uw pakket ligt bij de buren, huisnummer 12.', 'Waar is het pakket?', ['bij het postkantoor', 'bij de buren op nummer 12', 'voor de deur'], 'B', '"bij de buren" means at the neighbours.'),
    q_read('A sign in the hall', 'Let op: nat! Niet over de vloer lopen.', 'Waarom mag u niet over de vloer lopen?', ['De vloer is nat.', 'De vloer is kapot.', 'De vloer is nieuw.'], 'A', '"nat" means wet.'),
    q_read('A sign on the street', 'Werkzaamheden: de Kerkstraat is dicht tot 1 maart.', 'Wat is er met de Kerkstraat?', ['Er is een feest.', 'U kunt er tot 1 maart niet door.', 'De straat is nieuw.'], 'B', '"dicht tot 1 maart" means closed until 1 March.'),
    q_read('A note in the building', 'Fietsen in de fietsenkelder zetten, niet in de gang.', 'Waar moet u uw fiets zetten?', ['in de gang', 'in de fietsenkelder', 'voor de deur'], 'B', '"fietsenkelder" is the bike cellar.'),
    q_read('A sticker on a bin', 'Groene bak: groente, fruit en tuinafval. Geen plastic!', 'Wat mag niet in de groene bak?', ['appels', 'gras', 'plastic'], 'C', '"Geen plastic" means no plastic.'),
    q_read('A poster in the street', 'Buurtfeest zaterdag 15 juni vanaf 14.00 uur. Iedereen is welkom!', 'Wie mag naar het buurtfeest komen?', ['alleen kinderen', 'iedereen', 'alleen mensen uit de straat'], 'B', '"Iedereen is welkom" means everyone is welcome.'),
    q_read('A sign on a bottle bank', 'Na 22.00 uur geen glas in de glasbak gooien.', 'Wanneer mag u geen glas weggooien?', ["'s ochtends", "'s middags", "'s avonds na tien uur"], 'C', '22.00 is ten in the evening.'),
], READ_INTRO)

print('ok')
