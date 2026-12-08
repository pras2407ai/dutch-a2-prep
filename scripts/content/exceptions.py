"""'Watch out' boxes: the exceptions and confusing cases, each shown on the tutorial page it belongs to.
Each entry: (page title, box title, text, examples). enrich.py attaches them as `watch` on that page."""

WATCH = {
    'basics-a1-02': [
        ('People words', 'Watch out: ze can be "she" or "they"', 'The little word **ze** means *she* and also *they*. The **verb** tells you which. At the doctor: *Ze is ziek* (she is ill). About your neighbours: *Ze zijn op vakantie* (they are on holiday). One person: is, heeft, werkt. More people: zijn, hebben, werken.',
         [('Ze werkt in een winkel.', 'She works in a shop.'), ('Ze werken in een winkel.', 'They work in a shop.'), ('Ze heeft een kind.', 'She has a child.'), ('Ze hebben een kind.', 'They have a child.')]),
    ],
    'basics-a1-03': [
        ('hebben: to have', 'Watch out: two uses of heeft', '**heeft** shows up in two situations. 1) Talking **about** someone: *Mijn vrouw heeft een afspraak* (my wife has an appointment), *Hij heeft geen tijd*. 2) Talking politely **to** someone with **u**: the doctor\'s assistant asks *Heeft u een afspraak?* (Do you have an appointment?). With u, both *u heeft* and *u hebt* are right; you will hear *heeft* most, especially at counters and on forms.',
         [('Mijn vrouw heeft een afspraak.', 'My wife has an appointment.'), ('Heeft u een afspraak?', 'Do you have an appointment?'), ('Ja, ik heb een afspraak.', 'Yes, I have an appointment.'), ('Heb je tijd?', 'Do you have time? (friend)')]),
        ('Memory tricks', 'Watch out: how to answer', 'The question uses **u** or **je**, but your answer uses **ik**. So the verb changes: *Heeft u een afspraak?* → *Ja, ik heb een afspraak.* *Bent u mevrouw Jansen?* → *Ja, ik ben mevrouw Jansen.* Never answer with *ik heeft* or *ik bent*.',
         [('Bent u mevrouw Jansen?', 'Are you Mrs Jansen?'), ('Ja, dat ben ik.', 'Yes, that\'s me.'), ('Heeft u een pinpas?', 'Do you have a bank card?'), ('Nee, ik heb geen pinpas.', 'No, I don\'t have a bank card.')]),
        ('zijn: to be', 'Watch out: questions with je', 'When **je** or **jij** comes *after* the verb, the verb loses its **t**: *je bent* but *ben je?*, *je hebt* but *heb je?* This only happens with je/jij, never with u or hij.',
         [('Je bent moe.', 'You are tired.'), ('Ben je moe?', 'Are you tired?'), ('Heb je tijd?', 'Do you have time?'), ('Heeft u tijd?', 'Do you have time? (polite)')]),
    ],
    'basics-a1-04': [
        ('Can, must, want, may', 'Watch out: u kunt or u kan', 'With **u**, some verbs have two correct forms, like *heeft/hebt*. At the station you hear *U kunt hier een kaartje kopen*; a friendly shop assistant may say *U kan ook pinnen*. Both mean the same. In your own writing, use **u kunt** and **u heeft**: they are the safe, polite forms.',
         [('U kunt hier betalen.', 'You can pay here.'), ('U kan ook pinnen.', 'You can also pay by card.'), ('Wilt u een tas?', 'Would you like a bag?')]),
        ('The stem rule', 'Watch out: spelling the stem', 'The stem keeps the **sound** of the verb, so the spelling can change. A long vowel gets doubled: *maken* → *ik maak*. A **v** becomes **f** and a **z** becomes **s**: *leven* → *ik leef*, *lezen* → *ik lees*. A double consonant drops one: *bellen* → *ik bel*.',
         [('maken: ik maak', 'to make: I make'), ('lezen: ik lees', 'to read: I read'), ('leven: ik leef', 'to live: I live'), ('bellen: ik bel', 'to call: I call')]),
        ('Memory trick: the t-sandwich', 'Watch out: stems ending in t or d', 'If the stem already ends in **t**, do not add another: *zitten* → *hij zit*. If it ends in **d**, you still add t: *vinden* → *hij vindt*. It sounds the same; only the spelling changes. And a few common verbs are simply irregular: *gaan, staan, doen, zien, slaan*.',
         [('zitten: hij zit', 'to sit: he sits'), ('vinden: hij vindt', 'to find: he finds'), ('doen: ik doe, hij doet', 'to do'), ('zien: ik zie, hij ziet', 'to see'), ('kunnen: ik kan, u kunt', 'can (irregular)')]),
    ],
    'basics-a1-05': [
        ('The verb is number 2', 'Watch out: omdat, dat, als', 'After **omdat** (because), **dat** (that), **als** (if, when) and **wanneer** inside a sentence, the verb jumps to the **end**. This is common in letters and in the exam texts.',
         [('Ik kom niet, omdat ik ziek ben.', 'I\'m not coming because I am ill.'), ('Ik denk dat hij morgen komt.', 'I think that he\'s coming tomorrow.'), ('Als het regent, blijf ik thuis.', 'If it rains, I stay at home.')]),
        ('The verb is number 2', 'Watch out: en, maar, of', 'After **en** (and), **maar** (but), **of** (or) and **want** (because), nothing changes: the normal order stays.',
         [('Ik ben moe, maar ik ga werken.', 'I\'m tired, but I\'m going to work.'), ('Ik blijf thuis, want ik ben ziek.', 'I\'m staying home, because I\'m ill.')]),
    ],
    'basics-a1-06': [
        ('Two ways to say no', 'Watch out: geen or niet with "the"', 'With **de**, **het**, **mijn**, **deze** and names, use **niet**, not geen: *Ik heb de sleutel niet.* **geen** only replaces *een* or no article at all. Also: *geen* with uncountable things like *water*, *tijd*, *geld*.',
         [('Ik heb geen sleutel.', 'I have no key.'), ('Ik heb de sleutel niet.', 'I don\'t have the key.'), ('Ik heb geen geld.', 'I have no money.'), ('Dat is niet mijn fiets.', 'That isn\'t my bike.')]),
        ('Memory trick', 'Watch out: where niet goes', '**niet** usually goes at the end, but **before** a place, an adjective or the second verb.',
         [('Ik werk niet.', 'I don\'t work.'), ('Ik werk vandaag niet.', 'I\'m not working today.'), ('Ik ga niet naar school.', 'I\'m not going to school.'), ('Ik kan niet komen.', 'I can\'t come.')]),
    ],
    'basics-a1-07': [
        ('Two words for "the"', 'Watch out: de/het has no full rule', 'Most words are **de**, but many everyday words are **het** and there is no sure way to tell. Always learn the article with the word. Safe rules: words ending in **-je** are het, plurals are de, people are usually de.',
         [('het huis', 'the house'), ('het boek', 'the book'), ('het water', 'the water'), ('het meisje', 'the girl'), ('de meisjes', 'the girls')]),
        ('Making plurals', 'Watch out: irregular plurals', 'A few common words change more than the ending. Learn these as pairs.',
         [('het kind → de kinderen', 'child → children'), ('de stad → de steden', 'city → cities'), ('het schip → de schepen', 'ship → ships'), ('de dag → de dagen', 'day → days (the a stays long)')]),
    ],
    'basics-a1-08': [
        ('Where to, with what?', 'Watch out: thuis or naar huis', '**thuis** means *at home*. **naar huis** means *(going) home*. You never say *naar thuis*.',
         [('Ik ben thuis.', 'I\'m at home.'), ('Ik ga naar huis.', 'I\'m going home.')]),
        ('Where?', 'Watch out: in or op', 'Cities and countries take **in**: *in Utrecht*. Streets, floors and some places take **op**: *op de Kerkstraat*, *op de eerste verdieping*, *op school*, *op het werk*, *op het station*.',
         [('in Utrecht', 'in Utrecht'), ('op de Kerkstraat', 'on Kerkstraat'), ('op school', 'at school'), ('op het werk', 'at work'), ('op het station', 'at the station')]),
    ],
    'listening-a1-01': [
        ('The spelling tells you', 'Watch out: one vowel can still be long', 'A single vowel at the **end of a word** is long too: *ja*, *nu*, *zo*. So is one at the end of a syllable: *ma-ken*, *le-zen*. That\'s why *maan* loses an a in the plural: *ma-nen*.',
         [('ja', 'yes'), ('zo', 'so'), ('nu', 'now'), ('maken', 'to make'), ('lezen', 'to read')]),
        ('Two versions of each vowel', 'Watch out: the lazy e', 'An **e** in an unstressed syllable, especially in **-en** and **de**, is a short "uh" sound. At the end of many words the **n** of -en is barely said: *lopen* sounds like *lope*.',
         [('de', 'the'), ('lopen', 'to walk'), ('maken', 'to make'), ('een', 'a ("un")')]),
    ],
    'listening-a1-02': [
        ('ie and oe', 'Watch out: ie in loanwords', 'In words borrowed from other languages, the letters can keep their own sound: **i** in *taxi* and *politie* sounds like *ie*.',
         [('taxi', 'taxi'), ('politie', 'police'), ('familie', 'family')]),
        ('ui: smile, then pout', 'Watch out: eu or ui?', 'These are easy to mix up, and so is **uu**. **eu** stays still with rounded lips: *deur*. **uu** is a tight, pointed *ee* with round lips: *duur*. **ui** moves from open to round: *huis*.',
         [('deur', 'door'), ('duur', 'expensive'), ('huis', 'house'), ('neus', 'nose'), ('uit', 'out')]),
    ],
    'listening-a1-03': [
        ('ij and ei sound the same', 'Watch out: -lijk sounds like "luk"', 'In the ending **-lijk** the ij is lazy and sounds like *uh*: *eigenlijk* sounds like *eigenluk*. The same for **-ig**: *veertig* sounds like *veertuch*.',
         [('eigenlijk', 'actually'), ('vriendelijk', 'friendly'), ('mogelijk', 'possible'), ('veertig', 'forty')]),
    ],
    'listening-a1-04': [
        ('One throaty sound', 'Watch out: g in loanwords', 'In French and English loanwords, **g** keeps its foreign sound: *garage* and *bagage* have a soft *zh*, *goal* has a hard *g*. **ch** in French words sounds like *sh*: *chef*, *douche*.',
         [('garage', 'garage'), ('bagage', 'luggage'), ('chef', 'boss'), ('douche', 'shower')]),
    ],
    'listening-a1-05': [
        ('sch is s + ch', 'Watch out: schr and -sch', '**schr** at the start is *s + ch + r*: *schrijven*. At the **end** of a word, **sch** is just *s*: *praktisch*, *logisch* and the town *Den Bosch* end in a plain *s* sound.',
         [('schrijven', 'to write'), ('logisch', 'logical'), ('Den Bosch', 'Den Bosch')]),
    ],
    'listening-a1-07': [
        ('13 to 19 end in -tien', 'Watch out: -tien or -tig', 'Listen to the **end** of the number. *-tien* has a long ie and stress at the end: veer**tien** (14). *-tig* is short and the stress is at the start: **veer**tig (40). Also: **acht** (8), **tachtig** (80) starts with a t.',
         [('veertien', '14'), ('veertig', '40'), ('vijftien', '15'), ('vijftig', '50'), ('tachtig', '80')]),
        ('Numbers 1 to 12', 'Watch out: een or één', '**een** (said "un") means *a*. **één** (said "ayn") means *one*. On paper the accents show the number; in speech, listen for the long sound.',
         [('een kopje koffie', 'a cup of coffee'), ('één kopje koffie', 'one cup of coffee')]),
    ],
    'listening-a1-08': [
        ('Backwards numbers', 'Watch out: the dots on ë', 'When two vowels would run together, Dutch puts dots on the second: *tweeëntwintig*, *drieënzeventig*. The dots mean: start a new sound here. *twee-en-twintig*.',
         [('tweeëntwintig', '22'), ('drieëndertig', '33'), ('tweeënnegentig', '92')]),
        ('Tens: -tig', 'Watch out: hundreds and thousands', 'Above 100, the order is normal again: hundreds first. *honderdvijfentwintig* is 125. Written prices use a dot for thousands: *€ 1.250* is one thousand two hundred and fifty.',
         [('honderdvijfentwintig', '125'), ('tweehonderd', '200'), ('duizend', '1,000'), ('€ 1.250', '€1,250')]),
    ],
    'listening-a1-09': [
        ('Saying the time', 'Watch out: 24-hour times in announcements', 'Announcements at stations, and many official calls, use the **24-hour** clock and say "uur" plus minutes: *veertien uur twaalf* is 14:12. People talking to each other use the 12-hour clock with *half* and *kwart*.',
         [('veertien uur twaalf', '14:12'), ('negen uur vijftien', '9:15'), ('kwart over negen', '9:15 (in conversation)')]),
        ('Minutes around half', 'Watch out: no "kwart over half"', 'Between quarter past and quarter to, Dutch counts from **half**: 20 past is *tien voor half*, 35 past is *vijf over half*. You will not hear *twintig over*.',
         [('tien voor half vier', '3:20'), ('vijf over half vier', '3:35'), ('tien over half vier', '3:40')]),
    ],
    'listening-a1-10': [
        ('Dates out loud', 'Watch out: eerste, derde, achtste', 'Most ordinals add **-de** (tweede, vierde) and from 20 add **-ste** (twintigste). But these change shape: **eerste** (1st), **derde** (3rd), **achtste** (8th). And *de 1e* is the written short form of *de eerste*.',
         [('de eerste', 'the first'), ('de derde', 'the third'), ('de achtste', 'the eighth'), ('de twintigste', 'the twentieth'), ('de 1e', 'the 1st')]),
    ],
    'reading-a1-05': [
        ('Prices use a comma', 'Watch out: dot for thousands', 'In Dutch the **comma** is for cents and the **dot** is for thousands, the other way round from English. *€ 1.500* is fifteen hundred euros, not one and a half.',
         [('€ 1.500', '€1,500'), ('€ 1,50', '€1.50'), ('€ 12.000,-', '€12,000')]),
    ],
    'reading-a1-06': [
        ('Memory trick', 'Watch out: tot or t/m', '**tot** means *until* (not including). **t/m** (tot en met) means *up to and including*. With days, *t/m* makes it clear the last day counts. With times, *9.00 tot 17.00* means closed from 17.00.',
         [('tot 17.00 uur', 'until 17:00'), ('ma t/m vr', 'Mon to Fri, Friday included'), ('vanaf 1 mei', 'from 1 May')]),
    ],
    'reading-a1-07': [
        ('Writing dates', 'Watch out: short dates and day names', 'Short dates are **day-month**: *1-2* is 1 February. Days and months have **no capital letter** in Dutch, unless they start a sentence. Abbreviations: *jan, feb, mrt, apr, mei, jun, jul, aug, sep, okt, nov, dec*.',
         [('1-2-2027', '1 February 2027'), ('mrt', 'March'), ('okt', 'October'), ('maandag 3 maart', 'Monday 3 March')]),
    ],
}

# More boxes for pages with an easy mix-up.
MORE = {
    'basics-a1-01': [
        ('Time, amount and choice', 'Watch out: welke or welk', 'Use **welke** with de-words and plurals: *welke bus*, *welke dagen*. Use **welk** with het-words: *welk nummer*, *welk huis*. In the exam you only need to understand both; they mean the same: *which*.',
         [('Welke bus?', 'Which bus?'), ('Welke dagen?', 'Which days?'), ('Welk nummer?', 'Which number?')]),
    ],
    'basics-a1-02': [
        ('Whose is it?', 'Watch out: zijn means "his" and "are"', '**zijn** is two different words. Before a thing it means *his*: a man at the counter says *Dit is zijn paspoort* (this is his passport). After ze, we or jullie it means *are*: *Ze zijn thuis* (they are at home). The same with **je**: *Je bent laat* (you are late) but *Is dit je jas?* (is this your coat?).',
         [('Dit is zijn paspoort.', 'This is his passport.'), ('Ze zijn thuis.', 'They are at home.'), ('Is dit je jas?', 'Is this your coat?')]),
        ('The family', 'Watch out: man and vrouw', '**man** and **vrouw** also mean *husband* and *wife*. At the GP, *Mijn man is ziek* means *My husband is ill*, not just "a man". With **mijn, zijn, haar** before it, think husband or wife.',
         [('mijn man', 'my husband'), ('zijn vrouw', 'his wife'), ('een man', 'a man')]),
    ],
    'basics-a1-03': [
        ('hebben: to have', 'Watch out: have, not be', 'Some things are *have* in Dutch but *be* in English: **honger hebben** (to be hungry), **dorst hebben** (to be thirsty), **tijd hebben** (to have time).',
         [('Ik heb dorst.', 'I\'m thirsty.'), ('Ik heb honger.', 'I\'m hungry.'), ('Ik heb geen tijd.', 'I don\'t have time.')]),
        ('zijn: to be', 'Watch out: u is or u bent', 'With **u**, always use **bent**: *Bent u mevrouw Jansen?* You may read *u is* in old letters, but say and write **u bent**.',
         [('U bent welkom.', 'You are welcome.'), ('Bent u klaar?', 'Are you ready?')]),
    ],
    'basics-a1-08': [
        ('Time words', 'Watch out: over means "in" for time', 'With time, **over** means *in* (from now), not *over*. The doctor\'s assistant says *De dokter komt over tien minuten*: the doctor comes in ten minutes. And **op tijd** means *on time*.',
         [('over tien minuten', 'in ten minutes'), ('over een week', 'in a week'), ('op tijd', 'on time'), ('kwart over drie', 'quarter past three')]),
        ('Today, tomorrow and more', 'Watch out: morgen is tomorrow and morning', '**morgen** on its own is *tomorrow*. Inside other words it is *morning*: *Goedemorgen* (good morning), *morgenochtend* (tomorrow morning). A colleague saying *Tot morgen!* means see you tomorrow.',
         [('Tot morgen!', 'See you tomorrow!'), ('Goedemorgen!', 'Good morning!'), ('morgenochtend', 'tomorrow morning'), ('vanochtend', 'this morning')]),
    ],
    'listening-a1-06': [
        ('Words run together', 'Watch out: het sounds like \'t', 'In speech **het** shrinks to *\'t* or *ut*, and joins the word before it: *Hoe gaat het?* sounds like *hoe gaat ut*. *Is het open?* sounds like *iset open*. Don\'t wait to hear a clear "het".',
         [('Hoe gaat het?', 'How are you?'), ('Is het open?', 'Is it open?'), ('Het is koud.', 'It is cold.')]),
    ],
    'listening-a1-07': [
        ('Hearing prices', 'Watch out: euro then cents', 'The number after **euro** is the cents: *een euro vijftig* is €1.50. Cents on their own get **cent**: *vijftig cent* is €0.50. At the market: *Twee vijftig* (without euro) also means €2.50.',
         [('een euro vijftig', '€1.50'), ('vijftig cent', '€0.50'), ('twee vijftig', '€2.50')]),
    ],
    'reading-a1-01': [
        ('Days on opening hours', 'Watch out: za and zo', '**za** is Saturday (*zaterdag*) and **zo** is Sunday (*zondag*). They look alike: on a bakery sign *zo gesloten* means closed on **Sunday**. Memory trick: z**a** comes first, like the a in the alphabet.',
         [('za', 'Saturday'), ('zo', 'Sunday'), ('zo gesloten', 'closed on Sunday')]),
    ],
    'reading-a1-03': [
        ('At the station', 'Watch out: spoor 5a and 5b', 'Long platforms are split into **a** and **b** parts. *Spoor 5b* is the same platform as 5a, but the other end. Check the letter, or you may wait at the wrong end of the train.',
         [('spoor 5a', 'platform 5, part a'), ('spoor 5b', 'platform 5, part b'), ('ander spoor', 'different platform')]),
    ],
    'reading-a1-08': [
        ('Tickets and receipts', 'Watch out: two kinds of retour', 'On a train ticket **retour** means a *return ticket* (there and back). In a shop, *ruilen of retour* means *exchange or bring back*. Look at where you read it.',
         [('een retourtje Utrecht', 'a return ticket to Utrecht'), ('ruilen of retour', 'exchange or return (an item)')]),
    ],
}
for mid, boxes in MORE.items():
    WATCH.setdefault(mid, []).extend(boxes)
