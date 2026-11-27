import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from lib import tut, q_listen, q_read, write, sounds, show_items, LISTEN_INTRO, READ_INTRO

# ---------------- Reading A1-05: prices ----------------
write('reading-a1-05', 'Numbers, prices, times, dates 1', [
    tut('Prices use a comma', 'In Dutch, cents come after a **comma**, not a dot. *€ 2,50* is two euros fifty. A dash means no cents: *€ 3,-* is exactly three euros.',
        [('€ 2,50', 'two euros fifty'), ('€ 3,-', 'three euros'), ('€ 0,99', 'ninety-nine cents')]),
    tut('Words on price tags', 'Shops show what the price is for.',
        [('per stuk', 'each'), ('per kilo', 'per kilo'), ('2 halen, 1 betalen', 'buy one, get one free'), ('van … voor …', 'was … now …'), ('gratis', 'free')]),
    tut('Memory trick', '**2 halen, 1 betalen**: *halen* is to fetch, *betalen* is to pay. Fetch two, pay for one. **Van € 10 voor € 7**: *van* is the old price, *voor* is the new one.',
        [('van € 10,- voor € 7,-', 'was €10, now €7'), ('aanbieding', 'special offer')]),
], [
    {"type": "listen-choose", "title": "What does it cost?", "prompt": "Read the price tag, then tap the right amount.",
     "items": show_items([('€ 4,75', ['€4.75', '€475'], '€4.75', 'The comma separates euros and cents.'), ('€ 12,-', ['€12.00', '€1.20'], '€12.00', 'A dash means no cents.'),
                         ('Appels € 2,- per kilo', ['€2 for one kilo', '€2 for one apple'], '€2 for one kilo', ''), ('2 halen, 1 betalen', ['buy 2, pay for 1', 'buy 1, get 2 off'], 'buy 2, pay for 1', ''),
                         ('van € 20,- voor € 15,-', ['now €15', 'now €20'], 'now €15', '"voor" is the new price.')])},
], [
    q_read('A price tag at the market', 'Tomaten\n€ 1,99 per kilo', 'Hoeveel kost één kilo tomaten?', ['€ 1,99', '€ 19,90', '€ 0,99'], 'A', 'One kilo costs €1.99.'),
    q_read('An offer in a supermarket', 'Koffie 500 gram\n2 halen, 1 betalen\n€ 5,49', 'U neemt 2 pakken koffie. Hoeveel betaalt u?', ['€ 5,49', '€ 10,98', '€ 2,75'], 'A', 'Fetch 2, pay for 1: you pay €5.49.'),
    q_read('A sign in a clothes shop', 'Alle T-shirts\nvan € 15,- voor € 10,-', 'Hoeveel kost een T-shirt nu?', ['€ 15,-', '€ 10,-', '€ 5,-'], 'B', '"voor € 10" is the new price.'),
    q_read('A sign at a café', 'Koffie € 2,80\nThee € 2,50\nAppeltaart € 3,90', 'Wat is het goedkoopst?', ['koffie', 'thee', 'appeltaart'], 'B', 'Tea is €2.50, the lowest price.'),
    q_read('A sign at the swimming pool', 'Entree\nVolwassenen € 6,-\nKinderen t/m 12 jaar € 4,-\nKinderen onder 3 jaar gratis', 'Hoeveel betaalt een kind van 2 jaar?', ['niets', '€ 4,-', '€ 6,-'], 'A', 'Under 3 is gratis (free).'),
    q_read('A price tag', 'Broodjes € 0,75 per stuk', 'U koopt 4 broodjes. Hoeveel betaalt u?', ['€ 0,75', '€ 3,-', '€ 7,50'], 'B', '4 × €0.75 = €3.00.'),
    q_read('A sign at the bike shop', 'Fiets huren\n€ 12,50 per dag\n€ 50,- per week', 'Hoeveel kost een fiets voor één dag?', ['€ 12,50', '€ 50,-', '€ 125,-'], 'A', '"per dag" is per day.'),
    q_read('A sign at a cinema', 'Dinsdag: alle films € 7,50\nAndere dagen: € 11,-', 'Op welke dag is de film goedkoper?', ['op maandag', 'op dinsdag', 'op zaterdag'], 'B', 'On Tuesday every film is €7.50.'),
    q_read('A sign at the market', 'Bloemen\n1 bos € 4,-\n3 bossen € 10,-', 'U koopt 3 bossen bloemen. Hoeveel betaalt u?', ['€ 4,-', '€ 10,-', '€ 12,-'], 'B', 'Three bunches cost €10.'),
    q_read('A sign at the station', 'Fietsenstalling: eerste 24 uur gratis. Daarna € 1,35 per dag.', 'Wat kost de fietsenstalling voor de eerste 24 uur?', ['niets', '€ 1,35', '€ 24,-'], 'A', 'The first 24 hours are gratis.'),
], READ_INTRO)

# ---------------- Reading A1-06: times ----------------
write('reading-a1-06', 'Numbers, prices, times, dates 2', [
    tut('The 24-hour clock', 'Written times in the Netherlands use the 24-hour clock. A dot or colon separates hours and minutes. Take 12 off afternoon times to get the English time.',
        [('9.00 uur', '9 a.m.'), ('13.30 uur', '1:30 p.m.'), ('18.00 uur', '6 p.m.'), ('21.15 uur', '9:15 p.m.')]),
    tut('Parts of the day', 'Signs and letters often name the part of the day.',
        [("'s ochtends", 'in the morning'), ("'s middags", 'in the afternoon'), ("'s avonds", 'in the evening'), ("'s nachts", 'at night')]),
    tut('Memory trick', 'Afternoon starts at 12. Evening starts at about 18. Night starts at about midnight. *Middag* sounds like midday, and the afternoon comes after it.',
        [('van … tot …', 'from … to …'), ('vanaf', 'from (onwards)'), ('uiterlijk', 'at the latest')]),
], [
    {"type": "listen-choose", "title": "What time is it?", "prompt": "Read the time, then tap the matching time.",
     "items": show_items([('14.00 uur', ['2 p.m.', '4 p.m.'], '2 p.m.', '14 − 12 = 2'), ('19.30 uur', ['7:30 p.m.', '9:30 p.m.'], '7:30 p.m.', ''), ("'s avonds", ['in the evening', 'in the morning'], 'in the evening', ''),
                         ('vanaf 8.00 uur', ['from 8 o\'clock', 'until 8 o\'clock'], "from 8 o'clock", ''), ('uiterlijk 17.00 uur', ['at the latest 5 p.m.', 'after 5 p.m.'], 'at the latest 5 p.m.', '')])},
], [
    q_read('A sign at the doctor', 'Huisartsenpraktijk\nSpreekuur: 8.00 – 10.00 uur\nBellen voor een afspraak: 10.00 – 12.00 uur', 'Wanneer kunt u bellen voor een afspraak?', ["van 8 tot 10 uur 's ochtends", "van 10 tot 12 uur 's ochtends", "van 10 tot 12 uur 's avonds"], 'B', 'Bellen voor een afspraak: 10.00 – 12.00.'),
    q_read('A note from school', 'Woensdag zijn de kinderen om 12.15 uur vrij.', 'Hoe laat zijn de kinderen woensdag vrij?', ['kwart over twaalf', 'kwart over twee', 'half een'], 'A', '12.15 is a quarter past twelve.'),
    q_read('A sign at a museum', 'Open: di t/m zo, 10.00 – 17.00 uur\nLaatste toegang: 16.30 uur', 'Wat is de laatste tijd om naar binnen te gaan?', ['16.00 uur', '16.30 uur', '17.00 uur'], 'B', '"Laatste toegang" is the last entry.'),
    q_read('A notice in an apartment building', "Werkzaamheden aan de lift: maandag van 13.00 tot 16.00 uur.", 'Wanneer werkt de lift maandag niet?', ["'s ochtends", "'s middags", "'s avonds"], 'B', '13.00 to 16.00 is the afternoon.'),
    q_read('A letter from the gemeente', 'Zet uw container uiterlijk om 7.30 uur aan de straat.', 'Wanneer moet de container buiten staan?', ['voor 7.30 uur', 'na 7.30 uur', 'om 17.30 uur'], 'A', '"uiterlijk" means at the latest.'),
    q_read('A sign at a supermarket', 'Openingstijden\nma t/m za 8.00 – 21.00 uur\nzo 12.00 – 18.00 uur', 'Tot hoe laat is de supermarkt op zondag open?', ['tot 6 uur', 'tot 9 uur', 'tot 12 uur'], 'A', '18.00 is 6 p.m.'),
    q_read('A text message', 'Hoi! Het feest begint om 20.00 uur. Tot zaterdag!', 'Hoe laat begint het feest?', ["om 8 uur 's avonds", "om 8 uur 's ochtends", "om 10 uur 's avonds"], 'A', '20.00 is 8 in the evening.'),
    q_read('A sign at a sports hall', "Zwemles kinderen: elke woensdag 's middags", 'Wanneer is de zwemles?', ['woensdagochtend', 'woensdagmiddag', 'woensdagavond'], 'B', "'s middags is in the afternoon."),
    q_read('A ticket', 'Treinkaartje Amsterdam – Utrecht\nGeldig: 3 maart, vanaf 9.00 uur', 'Wanneer kunt u dit kaartje gebruiken?', ['op 3 maart voor 9 uur', 'op 3 maart na 9 uur', 'de hele maand maart'], 'B', '"vanaf 9.00 uur" means from 9 onwards.'),
    q_read('A sign at a restaurant', 'Keuken open van 17.00 tot 21.30 uur', 'Hoe laat kunt u nog eten bestellen?', ['tot 17.00 uur', 'tot 21.00 uur', 'tot 21.30 uur'], 'C', 'The kitchen closes at 21.30.'),
], READ_INTRO)

# ---------------- Reading A1-07: dates ----------------
write('reading-a1-07', 'Numbers, prices, times, dates 3', [
    tut('Writing dates', 'Dutch dates put the **day first**, then the month: *3-4* is 3 April, not 4 March. Months have no capital letter.',
        [('3 april', '3 April'), ('12-05-2027', '12 May 2027'), ('dinsdag 3 maart', 'Tuesday 3 March')]),
    tut('The months', 'Most months look like English. Watch out for these: **mei, juni, juli, oktober** and **maart**.',
        [('januari', 'January'), ('maart', 'March'), ('mei', 'May'), ('juni', 'June'), ('juli', 'July'), ('augustus', 'August')]),
    tut('Words around dates', 'These help you work out when something happens.',
        [('vandaag', 'today'), ('morgen', 'tomorrow'), ('volgende week', 'next week'), ('elke', 'every'), ('tot en met (t/m)', 'up to and including')]),
], [
    {"type": "listen-choose", "title": "Which date?", "prompt": "Read the date, then tap what it means.",
     "items": show_items([('5-6-2027', ['5 June', '6 May'], '5 June', 'Day first, then month.'), ('1 mei', ['1 May', '1 March'], '1 May', ''), ('juli', ['July', 'June'], 'July', ''),
                         ('ma 2 t/m vr 6 juni', ['2 to 6 June', 'only 2 and 6 June'], '2 to 6 June', 't/m = up to and including'), ('volgende week', ['next week', 'last week'], 'next week', '')])},
], [
    q_read('A letter from school', 'Studiedag: maandag 14 april. De kinderen zijn vrij.', 'Wanneer zijn de kinderen vrij?', ['op 4 april', 'op 14 april', 'op 14 augustus'], 'B', '"maandag 14 april".'),
    q_read('An appointment card', 'Afspraak tandarts\n12-06-2027 om 9.15 uur', 'Wanneer is de afspraak?', ['12 juni', '6 december', '12 juli'], 'A', 'Day first: 12-06 is 12 June.'),
    q_read('A notice at the library', 'Van 1 juli t/m 31 augustus zijn wij op zaterdag gesloten.', 'Wanneer is de bibliotheek op zaterdag dicht?', ['in juni', 'in juli en augustus', 'in september'], 'B', '1 July up to and including 31 August.'),
    q_read('A sign at a shop', 'Op 25 en 26 december zijn wij gesloten.', 'Wanneer is de winkel dicht?', ['met kerst', 'met oud en nieuw', 'met Pasen'], 'A', '25 and 26 December are Christmas (kerst).'),
    q_read('A text message', 'Ik ben er volgende week niet. Ik ben terug op maandag 10 maart.', 'Wanneer is de schrijver terug?', ['op 10 mei', 'op 10 maart', 'volgende week'], 'B', '"terug op maandag 10 maart".'),
    q_read('A letter from the gemeente', 'Uw paspoort is geldig tot 03-02-2029.', 'Tot wanneer is het paspoort geldig?', ['tot 3 februari 2029', 'tot 2 maart 2029', 'tot 3 december 2029'], 'A', 'Day first: 03-02 is 3 February.'),
    q_read('A notice in the hall', 'Elke eerste woensdag van de maand: koffieochtend voor de buren.', 'Hoe vaak is er een koffieochtend?', ['elke woensdag', 'één keer per maand', 'één keer per jaar'], 'B', 'Only the first Wednesday of each month.'),
    q_read('A poster', 'Rommelmarkt\nzaterdag 7 september\n10.00 – 15.00 uur', 'Wanneer is de rommelmarkt?', ['op 7 september', 'op 17 september', 'op 7 december'], 'A', '"zaterdag 7 september".'),
    q_read('A school calendar', 'Zomervakantie: 19 juli t/m 31 augustus', 'Wanneer begint de zomervakantie?', ['op 19 juni', 'op 19 juli', 'op 31 augustus'], 'B', 'It runs from 19 July.'),
    q_read('A sign on the swimming pool', 'Let op: van ma 3 t/m vr 7 maart gesloten wegens onderhoud.', 'Op welke dag is het zwembad open?', ['dinsdag 4 maart', 'donderdag 6 maart', 'zaterdag 8 maart'], 'C', 'It is closed 3 to 7 March, so 8 March is open.'),
], READ_INTRO)

# ---------------- Reading A1-08: mixed ----------------
write('reading-a1-08', 'Numbers, prices, times, dates 4', [
    tut('Putting it together', 'Real texts mix prices, times and dates. Read the question first, then find the one number you need.',
        [('Wanneer?', 'When? (look for a day, date or time)'), ('Hoeveel?', 'How much? (look for €)'), ('Hoe laat?', 'What time? (look for uur)')]),
    tut('Tickets and receipts', 'Receipts and tickets have their own words.',
        [('totaal', 'total'), ('btw', 'VAT'), ('kassabon', 'receipt'), ('geldig', 'valid'), ('enkele reis', 'single ticket'), ('retour', 'return ticket')]),
    tut('Exam tip', 'Wrong answers often use a number that is in the text, but for something else. Check that your number belongs to the right thing.',
        [('Kinderen € 4,-', 'Children €4'), ('Volwassenen € 8,-', 'Adults €8')]),
], [
    {"type": "listen-choose", "title": "Find the number", "prompt": "Read the text, then tap the right answer.",
     "items": show_items([('Totaal € 23,40', ['total €23.40', 'VAT €23.40'], 'total €23.40', ''), ('Enkele reis € 9,80', ['single ticket', 'return ticket'], 'single ticket', ''),
                         ('Geldig t/m 31-12', ['valid until 31 Dec', 'valid from 31 Dec'], 'valid until 31 Dec', ''), ('Retour € 19,60', ['return ticket', 'single ticket'], 'return ticket', '')])},
], [
    q_read('A receipt', 'Brood € 2,49\nMelk € 1,15\nKaas € 4,80\nTotaal € 8,44', 'Hoeveel kost de kaas?', ['€ 2,49', '€ 4,80', '€ 8,44'], 'B', 'Look for kaas, not the totaal.'),
    q_read('A ticket', 'Enkele reis Den Haag – Leiden\n€ 4,10\nGeldig op: 15-03-2027', 'Wat voor kaartje is dit?', ['een retour', 'een enkele reis', 'een weekkaart'], 'B', '"Enkele reis" is a single ticket.'),
    q_read('A poster', 'Kerstconcert\nvrijdag 20 december, 19.30 uur\nKaartjes € 12,50 (kinderen € 6,-)', 'Hoe laat begint het concert?', ["om half acht 's avonds", "om half zeven 's avonds", 'om twaalf uur'], 'A', '19.30 is half past seven in the evening.'),
    q_read('A text message', 'Hoi Ana, de les is morgen niet om 10.00 uur maar om 11.00 uur. Groetjes, Mark', 'Hoe laat is de les morgen?', ['om 10.00 uur', 'om 11.00 uur', 'om 12.00 uur'], 'B', '"niet om 10.00 uur maar om 11.00 uur".'),
    q_read('A sign at a parking garage', 'Parkeren € 2,50 per uur\nMax. € 15,- per dag', 'U parkeert 8 uur. Hoeveel betaalt u?', ['€ 2,50', '€ 15,-', '€ 20,-'], 'B', '8 × €2.50 is €20, but the most per day is €15.'),
    q_read('A gym poster', 'Sportschool FitNu\nLid worden in januari: eerste maand gratis!\nDaarna € 25,- per maand', 'Wat betaalt u voor de eerste maand als u in januari lid wordt?', ['niets', '€ 25,-', '€ 50,-'], 'A', 'The first month is gratis.'),
    q_read('A letter from the dentist', 'Uw volgende controle is op dinsdag 8 april om 14.45 uur.', 'Wanneer is de controle?', ['8 april om kwart voor drie', '8 april om kwart over twee', '4 augustus om kwart voor drie'], 'A', '14.45 is a quarter to three in the afternoon.'),
    q_read('A sign at a museum', 'Toegang\nVolwassenen € 15,-\n65+ € 12,-\nKinderen 4–17 € 7,50\nMuseumkaart gratis', 'Hoeveel betaalt een kind van 10 jaar?', ['€ 15,-', '€ 12,-', '€ 7,50'], 'C', 'Children aged 4 to 17 pay €7.50.'),
    q_read('A note from the landlord', 'De huur van € 750,- moet uiterlijk op de 1e van de maand betaald zijn.', 'Wanneer moet u de huur betalen?', ['voor de 1e van de maand', 'aan het eind van de maand', 'elke week'], 'A', '"uiterlijk op de 1e" means by the 1st at the latest.'),
    q_read('A bus timetable', 'Lijn 3 naar Centrum\n7.05 – 7.35 – 8.05 – 8.35\nDaarna elk half uur', 'U bent om 7.40 uur bij de halte. Wanneer komt de volgende bus?', ['om 7.35 uur', 'om 8.05 uur', 'om 8.35 uur'], 'B', 'After 7.40 the next bus is 8.05.'),
], READ_INTRO)

# ---------------- Listening A1-07..10: numbers and times ----------------
write('listening-a1-07', 'Numbers and times you hear 1', [
    tut('Numbers 1 to 12', 'Learn these by ear first. Many are close to English or German.',
        [('een', 'one'), ('twee', 'two'), ('drie', 'three'), ('vier', 'four'), ('vijf', 'five'), ('zes', 'six'), ('zeven', 'seven'), ('acht', 'eight'), ('negen', 'nine'), ('tien', 'ten'), ('elf', 'eleven'), ('twaalf', 'twelve')]),
    tut('13 to 19 end in -tien', 'Like English *-teen*. Careful: **veertien** (14) and **veertig** (40) sound alike. *-tien* is teen, *-tig* is ty.',
        [('dertien', '13'), ('veertien', '14'), ('vijftien', '15'), ('zestien', '16'), ('achttien', '18'), ('negentien', '19')]),
    tut('Hearing prices', 'People say prices as *euro* plus the cents number. *Twee euro vijftig* is €2.50.',
        [('twee euro vijftig', '€2.50'), ('vijf euro', '€5'), ('negen euro negentig', '€9.90')]),
], [
    {"type": "listen-choose", "title": "Which number?", "prompt": "Listen, then tap the number you heard.",
     "items": sounds([('drie', ['3', '13'], '3'), ('veertien', ['14', '40'], '14'), ('zeven', ['7', '17'], '7'), ('achttien', ['8', '18'], '18'), ('twaalf', ['2', '12'], '12'), ('negen', ['9', '19'], '9')])},
    {"type": "speak", "title": "Say it", "prompt": "Tap the microphone and say the number.", "items": [{"word": "drie"}, {"word": "zeven"}, {"word": "twaalf"}]},
], [
    q_listen('f', 'A cashier', 'Dat is dan drie euro vijftig.', 'Hoeveel moet de klant betalen?', ['€ 3,50', '€ 3,15', '€ 13,50'], 'A', '"drie euro vijftig" is €3.50.'),
    q_listen('m', 'A market seller', 'Een kilo appels kost twee euro.', 'Hoeveel kost een kilo appels?', ['€ 1,-', '€ 2,-', '€ 12,-'], 'B', '"twee euro" is €2.'),
    q_listen('f', 'A receptionist', 'U woont op nummer veertien, toch?', 'Op welk nummer woont de man?', ['4', '14', '40'], 'B', '"veertien" is 14. Forty would be veertig.'),
    q_listen('m', 'A man', 'Mijn dochter is zes en mijn zoon is negen.', 'Hoe oud is de zoon?', ['6', '9', '19'], 'B', 'The zoon (son) is negen (9).'),
    q_listen('f', 'A waitress', 'Twee koffie en één thee. Dat is zeven euro.', 'Hoeveel kost het?', ['€ 2,-', '€ 7,-', '€ 17,-'], 'B', '"zeven euro" is €7.'),
    q_listen('m', 'A bus driver', 'Neem bus elf naar het centrum.', 'Welke bus gaat naar het centrum?', ['bus 1', 'bus 11', 'bus 12'], 'B', '"elf" is eleven.'),
    q_listen('f', 'A woman at a party', 'Er komen vijftien mensen op het feest.', 'Hoeveel mensen komen er op het feest?', ['5', '15', '50'], 'B', '"vijftien" is 15.'),
    q_listen('m', 'A shop assistant', 'Deze schoenen kosten negentien euro.', 'Hoeveel kosten de schoenen?', ['€ 9,-', '€ 19,-', '€ 90,-'], 'B', '"negentien" is 19.'),
    q_listen('f', 'A teacher', 'Er zitten twaalf kinderen in de klas.', 'Hoeveel kinderen zitten er in de klas?', ['2', '12', '20'], 'B', '"twaalf" is 12.'),
    q_listen('m', 'A man at the counter', 'U staat in de rij. U bent nummer acht.', 'Welk nummer heeft de klant?', ['8', '18', '80'], 'A', '"acht" is 8.'),
], LISTEN_INTRO)

write('listening-a1-08', 'Numbers and times you hear 2', [
    tut('Tens: -tig', 'Tens end in **-tig**, like English *-ty*.',
        [('twintig', '20'), ('dertig', '30'), ('veertig', '40'), ('vijftig', '50'), ('zestig', '60'), ('zeventig', '70'), ('tachtig', '80'), ('negentig', '90'), ('honderd', '100')]),
    tut('Backwards numbers', 'Dutch says the **small number first**: *eenentwintig* is one-and-twenty, 21. Memory trick: like the old English nursery rhyme *four-and-twenty blackbirds*. Write the second number first when you hear one.',
        [('eenentwintig', '21'), ('vijfendertig', '35'), ('achtenveertig', '48'), ('zesenzeventig', '76')]),
    tut('Phone numbers', 'Phone numbers are often said in pairs: *zes – twaalf – vierendertig* is 6 12 34. Write each group down as you hear it.',
        [('nul zes', '06'), ('twaalf', '12'), ('vierendertig', '34')]),
], [
    {"type": "listen-choose", "title": "Which number?", "prompt": "Listen, then tap the number you heard.",
     "items": sounds([('eenentwintig', ['12', '21'], '21'), ('vijfendertig', ['35', '53'], '35'), ('veertig', ['14', '40'], '40'), ('achtenveertig', ['48', '84'], '48'), ('zestig', ['16', '60'], '60'), ('tweeënnegentig', ['29', '92'], '92')])},
    {"type": "speak", "title": "Say it", "prompt": "Tap the microphone and say the number.", "items": [{"word": "twintig"}, {"word": "dertig"}, {"word": "honderd"}]},
], [
    q_listen('f', 'A receptionist', 'U woont op nummer zesendertig?', 'Wat is het huisnummer?', ['36', '63', '26'], 'A', '"zes-en-dertig" is six-and-thirty: 36.'),
    q_listen('m', 'A man', 'Mijn vader is drieënzeventig jaar.', 'Hoe oud is de vader?', ['37', '73', '83'], 'B', '"drie-en-zeventig" is 73.'),
    q_listen('f', 'A shop assistant', 'Deze jas kost vijfenveertig euro.', 'Hoeveel kost de jas?', ['€ 45,-', '€ 54,-', '€ 40,-'], 'A', '"vijf-en-veertig" is 45.'),
    q_listen('m', 'A man on the phone', 'Mijn nummer is nul zes, twaalf, vierendertig, zesenvijftig.', 'Wat is het telefoonnummer?', ['06 12 34 56', '06 21 43 65', '06 12 43 56'], 'A', '12, then vier-en-dertig (34), then zes-en-vijftig (56).'),
    q_listen('f', 'A woman', 'Het huis kost tachtig euro per nacht.', 'Hoeveel kost het huis per nacht?', ['€ 18,-', '€ 80,-', '€ 88,-'], 'B', '"tachtig" is 80.'),
    q_listen('m', 'A teacher', 'Het examen duurt vijfenzestig minuten.', 'Hoe lang duurt het examen?', ['56 minuten', '65 minuten', '60 minuten'], 'B', '"vijf-en-zestig" is 65. That is the length of the real Reading exam.'),
    q_listen('f', 'A landlord', 'De huur is zevenhonderd euro per maand.', 'Hoeveel is de huur?', ['€ 70,-', '€ 700,-', '€ 7000,-'], 'B', '"zevenhonderd" is 700.'),
    q_listen('m', 'A man at the bike shop', 'De reparatie kost tweeëntwintig euro.', 'Hoeveel kost de reparatie?', ['€ 12,-', '€ 22,-', '€ 32,-'], 'B', '"twee-en-twintig" is 22.'),
    q_listen('f', 'A woman', 'In mijn straat staan negenendertig huizen.', 'Hoeveel huizen staan er in de straat?', ['39', '93', '29'], 'A', '"negen-en-dertig" is 39.'),
    q_listen('m', 'A bus driver', 'U moet bus achtenvijftig nemen.', 'Welke bus moet u nemen?', ['bus 58', 'bus 85', 'bus 48'], 'A', '"acht-en-vijftig" is 58.'),
], LISTEN_INTRO)

write('listening-a1-09', 'Numbers and times you hear 3', [
    tut('Saying the time', 'In speech, Dutch uses the 12-hour clock. **uur** means o\'clock. **kwart over** is quarter past, **kwart voor** is quarter to.',
        [('drie uur', "three o'clock"), ('kwart over drie', 'quarter past three'), ('kwart voor drie', 'quarter to three')]),
    tut('Half means half TO', 'This is the big trap. **half vier** is not half past four. It is **3:30**, half an hour *towards* four. Memory trick: half-way to four.',
        [('half vier', '3:30'), ('half negen', '8:30'), ('half een', '12:30')]),
    tut('Minutes around half', 'Around half past, Dutch counts from the half: *tien over half vier* is 3:40, *vijf voor half vier* is 3:25.',
        [('tien over half vier', '3:40'), ('vijf voor half vier', '3:25'), ('tien over drie', '3:10'), ('tien voor vier', '3:50')]),
], [
    {"type": "listen-choose", "title": "What time?", "prompt": "Listen, then tap the time you heard.",
     "items": sounds([('half vier', ['3:30', '4:30'], '3:30'), ('kwart over twee', ['2:15', '1:45'], '2:15'), ('kwart voor zes', ['5:45', '6:15'], '5:45'), ('half negen', ['8:30', '9:30'], '8:30'), ('tien over half drie', ['2:40', '3:10'], '2:40'), ('vijf voor half acht', ['7:25', '7:35'], '7:25')])},
], [
    q_listen('f', 'A doctor\'s assistant', 'U kunt komen om half drie.', 'Hoe laat is de afspraak?', ['2.30 uur', '3.30 uur', '3.00 uur'], 'A', '"half drie" is 2:30.'),
    q_listen('m', 'A colleague', 'De vergadering begint om kwart over negen.', 'Hoe laat begint de vergadering?', ['8.45 uur', '9.15 uur', '9.45 uur'], 'B', '"kwart over negen" is 9:15.'),
    q_listen('f', 'An announcement', 'De trein naar Zwolle vertrekt om kwart voor vijf.', 'Hoe laat vertrekt de trein?', ['4.45 uur', '5.15 uur', '5.45 uur'], 'A', '"kwart voor vijf" is 4:45.'),
    q_listen('m', 'A father', 'De school is om half vier uit.', 'Hoe laat is de school uit?', ['3.30 uur', '4.30 uur', '4.00 uur'], 'A', '"half vier" is 3:30.'),
    q_listen('f', 'A friend', 'De film begint om tien over half acht.', 'Hoe laat begint de film?', ['7.40 uur', '8.10 uur', '7.10 uur'], 'A', '"tien over half acht" is 7:40.'),
    q_listen('m', 'A shop assistant', 'Wij gaan vandaag om zes uur dicht.', 'Hoe laat gaat de winkel dicht?', ['5.00 uur', '6.00 uur', '6.30 uur'], 'B', '"zes uur" is six o\'clock.'),
    q_listen('f', 'A teacher', 'De les duurt van negen tot half elf.', 'Hoe laat is de les afgelopen?', ['10.30 uur', '11.30 uur', '11.00 uur'], 'A', '"half elf" is 10:30.'),
    q_listen('m', 'A man on the phone', 'Ik ben er om vijf voor half twee.', 'Hoe laat is de man er?', ['1.25 uur', '1.35 uur', '2.25 uur'], 'A', '"vijf voor half twee" is 1:25.'),
    q_listen('f', 'A woman', 'De bus komt om tien over zeven.', 'Hoe laat komt de bus?', ['6.50 uur', '7.10 uur', '7.40 uur'], 'B', '"tien over zeven" is 7:10.'),
    q_listen('m', 'A cook', 'Het eten is om half zes klaar.', 'Hoe laat is het eten klaar?', ['5.30 uur', '6.30 uur', '6.00 uur'], 'A', '"half zes" is 5:30.'),
], LISTEN_INTRO)

write('listening-a1-10', 'Numbers and times you hear 4', [
    tut('Days of the week', 'Days have no capital letter in Dutch. Most end in **-dag**.',
        [('maandag', 'Monday'), ('dinsdag', 'Tuesday'), ('woensdag', 'Wednesday'), ('donderdag', 'Thursday'), ('vrijdag', 'Friday'), ('zaterdag', 'Saturday'), ('zondag', 'Sunday')]),
    tut('Memory trick', '**Donderdag** is Thor\'s day: *donder* means thunder. **Woensdag** is Woden\'s day, like Wednesday. **Vrijdag** sounds like Friday.',
        [('het weekend', 'the weekend'), ('door de week', 'on weekdays')]),
    tut('Dates out loud', 'Dates are said with *de* and an ordinal: *de eerste* (1st), *de tweede* (2nd), *de derde* (3rd), then *-de* or *-ste*.',
        [('de eerste mei', '1 May'), ('de derde maart', '3 March'), ('de twintigste juni', '20 June'), ('de achtste april', '8 April')]),
], [
    {"type": "listen-choose", "title": "Which day?", "prompt": "Listen, then tap the day you heard.",
     "items": sounds([('dinsdag', ['Tuesday', 'Thursday'], 'Tuesday'), ('donderdag', ['Tuesday', 'Thursday'], 'Thursday'), ('woensdag', ['Wednesday', 'Monday'], 'Wednesday'), ('zaterdag', ['Saturday', 'Sunday'], 'Saturday'), ('vrijdag', ['Friday', 'Wednesday'], 'Friday')])},
    {"type": "speak", "title": "Say it", "prompt": "Tap the microphone and say the day.", "items": [{"word": "maandag"}, {"word": "woensdag"}, {"word": "zaterdag"}]},
], [
    q_listen('f', 'A receptionist', 'Uw afspraak is op donderdag om tien uur.', 'Wanneer is de afspraak?', ['dinsdag om tien uur', 'donderdag om tien uur', 'donderdag om twee uur'], 'B', '"donderdag" is Thursday.'),
    q_listen('m', 'A colleague', 'Ik werk niet op woensdag.', 'Wanneer werkt de man niet?', ['op maandag', 'op woensdag', 'op vrijdag'], 'B', '"woensdag" is Wednesday.'),
    q_listen('f', 'A woman', 'Mijn verjaardag is op de vijfde mei.', 'Wanneer is de verjaardag?', ['op 5 maart', 'op 5 mei', 'op 15 mei'], 'B', '"de vijfde mei" is 5 May.'),
    q_listen('m', 'A man', 'We gaan op de twintigste juli op vakantie.', 'Wanneer gaan ze op vakantie?', ['op 20 juni', 'op 20 juli', 'op 12 juli'], 'B', '"de twintigste juli" is 20 July.'),
    q_listen('f', 'A teacher', 'Het schoolreisje is op vrijdag de achtste juni.', 'Wanneer is het schoolreisje?', ['vrijdag 8 juni', 'vrijdag 18 juni', 'donderdag 8 juni'], 'A', '"vrijdag de achtste juni" is Friday 8 June.'),
    q_listen('m', 'A man', 'De markt is elke zaterdag op het plein.', 'Wanneer is de markt?', ['elke zondag', 'elke zaterdag', 'elke vrijdag'], 'B', '"elke zaterdag" is every Saturday.'),
    q_listen('f', 'A landlady', 'De schilder komt op dinsdag de derde.', 'Wanneer komt de schilder?', ['dinsdag de derde', 'donderdag de derde', 'dinsdag de dertiende'], 'A', '"dinsdag de derde" is Tuesday the 3rd.'),
    q_listen('m', 'A shop assistant', 'Op zondag zijn wij gesloten.', 'Wanneer is de winkel dicht?', ['op zaterdag', 'op zondag', 'op maandag'], 'B', '"zondag" is Sunday.'),
    q_listen('f', 'A woman', 'Ik begin op de eerste september met mijn nieuwe baan.', 'Wanneer begint de vrouw met haar nieuwe baan?', ['op 1 september', 'op 1 november', 'op 3 september'], 'A', '"de eerste september" is 1 September.'),
    q_listen('m', 'A man', 'We hebben les op maandag en op donderdag.', 'Op welke dagen hebben ze les?', ['maandag en dinsdag', 'maandag en donderdag', 'woensdag en donderdag'], 'B', '"maandag en donderdag".'),
], LISTEN_INTRO)
print('ok')
