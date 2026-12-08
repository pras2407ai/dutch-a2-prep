"""Adds a word list and English translations to every module, and writes content/glossary.json.

- glossary_words.txt: one "dutch|english" line per word that quizzes use.
- translations.txt: "<key>|<English text>|<English question>" per quiz question,
  where key is the section letter + module number + "." + pool index (l01.3, r08.9, b02.0).
Words a module already teaches, and the core words from Starter Dutch, are left out of its list.
Run after any batch script: python3 scripts/content/enrich.py
"""
import json, os, re, glob, sys
sys.path.insert(0, os.path.dirname(__file__))

HERE = os.path.dirname(__file__)
ROOT = os.path.join(HERE, '..', '..')
MODS = os.path.join(ROOT, 'content', 'modules')
TOKEN = re.compile(r"[a-zà-ÿ]+(?:'[a-z]+)?|'s", re.I)
NAMES = ('(not a Dutch word)', '(1e', '(t/m', '(m =', '(city)', '(name)', '(surname)', '(a name)', '(a gym name)')


def toks(s):
    return [t.lower() for t in TOKEN.findall(s or '')]


def load_pairs(path):
    out = {}
    for line in open(path, encoding='utf-8'):
        line = line.rstrip('\n')
        if line and '|' in line:
            k, v = line.split('|', 1)
            out[k.strip()] = v.strip()
    return out


def taught(mod):
    words = set()
    for t in mod['tutorial']:
        for e in t.get('examples', []) + [x for w in t.get('watch', []) for x in w['examples']]:
            words.update(toks(e['nl']))
    for p in mod.get('practice', []):
        for it in p['items']:
            for k in ('say', 'show', 'word'):
                words.update(toks(it.get(k)))
    return words


def main():
    gloss = load_pairs(os.path.join(HERE, 'glossary_words.txt'))
    trans = {}
    for line in open(os.path.join(HERE, 'translations.txt'), encoding='utf-8'):
        parts = line.rstrip('\n').split('|')
        if len(parts) >= 3:
            trans[parts[0]] = {'text': '|'.join(parts[1:-1]), 'q': parts[-1]}

    files = sorted(glob.glob(os.path.join(MODS, '*.json')))
    mods = {os.path.basename(f)[:-5]: json.load(open(f, encoding='utf-8')) for f in files}

    # Single words taught in tutorials also go into the glossary, so they can be looked up anywhere.
    for m in mods.values():
        for t in m['tutorial']:
            for e in t.get('examples', []):
                w = e['nl'].strip().rstrip('?!.').lower()
                if TOKEN.fullmatch(w) and w not in gloss:
                    gloss[w] = e['en']

    from exceptions import WATCH
    titles = {c[1] for cards in WATCH.values() for c in cards}
    for mid, m in mods.items():
        # Old versions added these as separate pages at the end: take those out.
        m['tutorial'] = [t for t in m['tutorial'] if t['title'] not in titles]
        for t in m['tutorial']:
            t.pop('watch', None)
        for page, title, body, ex in WATCH.get(mid, []):
            t = next((t for t in m['tutorial'] if t['title'] == page), None)
            if t is None:
                sys.exit(f'{mid}: no tutorial page called {page!r}')
            t.setdefault('watch', []).append({'title': title, 'body': body, 'examples': [{'nl': n, 'en': e} for n, e in ex]})

    core = set()
    for mid, m in mods.items():
        if mid.startswith('basics-'):
            core |= taught(m)

    missing = set()
    for mid, m in mods.items():
        known = taught(m) | (set() if mid.startswith('basics-') else core)
        seen, words = set(), []
        for q in m['quiz']['pool']:
            for w in toks(' '.join([q.get('text') or q.get('scene') or '', q['question'], *q['options']])):
                if w in known or w in seen:
                    continue
                seen.add(w)
                if w not in gloss:
                    missing.add(w)
                    continue
                if any(n in gloss[w] for n in NAMES):
                    continue
                words.append({'nl': w, 'en': gloss[w]})
        m['words'] = words
        sec = mid.split('-')[0][0]
        num = mid[-2:]
        for i, q in enumerate(m['quiz']['pool']):
            t = trans.get(f'{sec}{num}.{i}')
            if t:
                q['en'] = t
            else:
                q.pop('en', None)
        with open(os.path.join(MODS, mid + '.json'), 'w', encoding='utf-8') as f:
            json.dump(m, f, ensure_ascii=False, indent=2)
            f.write('\n')

    with open(os.path.join(ROOT, 'content', 'glossary.json'), 'w', encoding='utf-8') as f:
        json.dump(dict(sorted(gloss.items())), f, ensure_ascii=False, indent=0)
        f.write('\n')
    for mid, m in mods.items():
        print(mid, len(m['words']), 'words,', sum('en' in q for q in m['quiz']['pool']), 'translations')
    if missing:
        print('MISSING GLOSSARY:', ' '.join(sorted(missing)))
        sys.exit(1)


if __name__ == '__main__':
    main()
