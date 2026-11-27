"""Helpers for writing module JSON files. Run a batch file to (re)build its modules."""
import json, os, sys
OUT = os.path.join(os.path.dirname(__file__), '..', '..', 'content', 'modules') + os.sep
ABC = 'ABC'

def tut(title, body, ex):
    return {"title": title, "body": body, "examples": [{"nl": n, "en": e} for n, e in ex]}

def q_listen(voice, who, scene, question, opts, ans, explain):
    return {"scene": scene, "voice": voice, "who": who, "question": question, "options": opts, "answer": ABC.index(ans), "explain": explain}

def q_read(where, text, question, opts, ans, explain):
    return {"text": text, "who": where, "question": question, "options": opts, "answer": ABC.index(ans), "explain": explain}

def write(mid, title, tutorial, practice, pool, intro):
    assert len(pool) >= 10, mid
    for q in pool: assert 0 <= q['answer'] < len(q['options'])
    m = {"id": mid, "title": title, "tutorial": tutorial, "practice": practice, "quiz": {"intro": intro, "pool": pool}}
    with open(OUT + mid + '.json', 'w') as f:
        json.dump(m, f, ensure_ascii=False, indent=2); f.write('\n')

LISTEN_INTRO = 'Like the Listening exam: you hear a short scene, then answer a question. Tap "Play again" if you need it.'
READ_INTRO = 'Like the Reading exam: read the short text, then answer the question. Read the question first, then look for the answer in the text.'

def sounds(say_opts):  # [(say, options, answer)]
    return [{"say": s, "options": o, "answer": a} for s, o, a in say_opts]


def show_items(rows):
    return [{"show": s, "options": o, "answer": a, "explain": e} for s, o, a, e in rows]
