import { SECTIONS, MODULES, AVAILABLE, PASS_MARK, QUIZ_SIZE, sectionById, todaysFocus } from './course.js';
import * as store from './store.js';
import * as sync from './sync.js';
import * as audio from './audio.js';
import * as speech from './speech.js';
import { LEARNERS } from './config.js';

const app = document.getElementById('app');

// ---------- helpers ----------
const esc = (s) => String(s ?? '').replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c]);
const md = (s) => esc(s).replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>').replace(/\*(.+?)\*/g, '<em>$1</em>');
const shuffle = (a) => { const b = [...a]; for (let i = b.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [b[i], b[j]] = [b[j], b[i]]; } return b; };
const bar = (done, total) => `<div class="bar" role="progressbar" aria-valuenow="${done}" aria-valuemax="${total}"><span style="width:${total ? (100 * done) / total : 0}%"></span></div>`;
const daysLeft = (iso) => Math.max(0, Math.ceil((Date.parse(iso) - Date.now()) / 864e5));
function render(html) { audio.stop(); app.innerHTML = html; window.scrollTo(0, 0); }
function on(sel, ev, fn) { app.querySelectorAll(sel).forEach((el) => el.addEventListener(ev, fn)); }

async function loadModule(id) {
  const r = await fetch(`content/modules/${id}.json`);
  if (!r.ok) throw new Error('missing');
  return r.json();
}

// ---------- onboarding ----------
function viewWelcome() {
  render(`
    <section class="card hero">
      <h1>Welkom!</h1>
      <p>15 minutes a day, from A1 to the A2 inburgering exams. Who's learning on this phone?</p>
      <div class="choices">${LEARNERS.map((l) => `<button class="big" data-who="${l}">${l}</button>`).join('')}</div>
      ${sync.enabled() ? `<label class="field">Household code (shared between you two)<input id="code" autocomplete="off" autocapitalize="off" placeholder="from the setup message"></label>` : ''}
      <p class="muted" id="msg"></p>
    </section>`);
  on('[data-who]', 'click', async (e) => {
    const who = e.currentTarget.dataset.who;
    const code = document.getElementById('code')?.value.trim() || '';
    const msg = document.getElementById('msg');
    if (sync.enabled()) {
      if (!code) { msg.textContent = 'Enter the household code first.'; return; }
      try {
        if (!(await sync.checkCode(code))) { msg.textContent = 'That code is not right.'; return; }
      } catch { msg.textContent = 'Could not check the code. Are you online?'; return; }
    }
    store.setLearner(who, code);
    location.hash = '#/';
    route();
  });
}

// ---------- home ----------
function viewHome() {
  const s = store.get();
  const focus = todaysFocus();
  const doneToday = s.days.includes(store.today());
  let pick = null;
  for (const id of focus.sections) {
    const m = store.nextModule(id);
    if (m && AVAILABLE.has(m.id)) { pick = m; break; }
  }
  if (!pick) {
    // Nothing ready in today's sections yet: offer the next ready module anywhere.
    for (const sec of SECTIONS) { const m = store.nextModule(sec.id); if (m && AVAILABLE.has(m.id)) { pick = m; break; } }
  }
  const streak = store.streak();
  render(`
    <section class="card today">
      <p class="eyebrow">${esc(focus.label)}</p>
      <h1>Hoi ${esc(s.learner)}${doneToday ? ' · done for today ✓' : ''}</h1>
      ${pick ? `
        <p>Today's 15 minutes: <strong>${esc(sectionById(pick.section).name)} · ${esc(pick.title)}</strong></p>
        <a class="btn primary" href="#/module/${pick.id}">${doneToday ? 'Do another one' : 'Start'}</a>`
        : `<p>New modules are on their way. Check back soon.</p>`}
      ${focus.mock ? `<p class="muted">Mock-exam week: also try DUO's official practice exams at <a href="https://www.inburgeren.nl/examen-doen/oefenen.jsp" target="_blank" rel="noopener">inburgeren.nl</a> (on a computer, not Safari for Speaking).</p>` : ''}
      <p class="muted">Streak: ${streak} day${streak === 1 ? '' : 's'}</p>
    </section>
    <h2 class="section-title">Your exams</h2>
    <div class="grid">
      ${SECTIONS.map((sec) => {
        const p = store.sectionProgress(sec.id);
        return `<a class="card section" href="#/section/${sec.id}">
          <h3>${esc(sec.name)}</h3>
          <p class="muted small">Exam in ${daysLeft(sec.due)} days</p>
          ${bar(p.done, p.total)}
          <p class="small">${p.done} of ${p.total} modules</p>
        </a>`;
      }).join('')}
    </div>`);
}

// ---------- section ----------
function viewSection(id) {
  const sec = sectionById(id);
  if (!sec) return viewHome();
  render(`
    <a href="#/" class="back">‹ Home</a>
    <h1>${esc(sec.name)} <span class="muted">${esc(sec.nl)}</span></h1>
    <p class="muted">Exam deadline ${new Date(sec.due).toLocaleDateString('en-GB', { day: 'numeric', month: 'long' })}. Quiz style: ${esc(sec.quiz)}.</p>
    ${sec.units.map((u) => `
      <h2 class="unit">${esc(u.name)} <span class="tag">${u.level}${u.level === 'B1' ? ' · optional' : ''}</span></h2>
      <ul class="modules">
        ${u.modules.map((m) => {
          const r = store.result(m.id);
          const open = store.isUnlocked(m.id);
          const ready = AVAILABLE.has(m.id);
          const icon = r?.passed ? '✓' : open ? (ready ? '▶' : '…') : '🔒';
          const note = r?.passed ? `best ${r.best}/5` : open && !ready ? 'coming soon' : open ? 'ready' : 'locked';
          const tag = open && ready ? 'a' : 'div';
          return `<li><${tag} class="mod ${r?.passed ? 'done' : ''} ${open ? '' : 'locked'}" ${tag === 'a' ? `href="#/module/${m.id}"` : ''}>
            <span class="icon">${icon}</span><span class="t">${esc(m.title)}</span><span class="muted small">${note}</span></${tag}></li>`;
        }).join('')}
      </ul>`).join('')}`);
}

// ---------- module (tutorial → practice → quiz) ----------
async function viewModule(id) {
  const meta = MODULES[id];
  if (!meta || !store.isUnlocked(id)) { location.hash = meta ? `#/section/${meta.section}` : '#/'; return; }
  let mod;
  try { mod = await loadModule(id); } catch {
    render(`<a href="#/section/${meta.section}" class="back">‹ Back</a><p>This module isn't ready yet.</p>`);
    return;
  }

  // Fetch all of this module's audio now, so it is on the phone for offline use.
  audio.prefetch([
    ...mod.tutorial.flatMap((t) => (t.examples || []).map((e) => ({ text: e.nl }))),
    ...mod.practice.flatMap((p) => p.items.map((it) => ({ text: it.say || it.word, voice: it.voice }))).filter((x) => x.text),
    ...mod.quiz.pool.filter((q) => q.scene).map((q) => ({ text: q.scene, voice: q.voice })),
  ]).catch(() => {});

  const steps = [
    ...mod.tutorial.map((t) => ({ kind: 'tutorial', t })),
    ...mod.practice.filter((p) => p.type !== 'speak' || speech.available).map((p) => ({ kind: 'practice', p })),
    { kind: 'quiz' },
  ];
  let i = 0;

  const header = (label) => `
    <div class="flowhead">
      <a href="#/section/${meta.section}" class="back">✕</a>
      ${bar(i, steps.length)}
      <span class="muted small">${esc(label)}</span>
    </div>`;

  const next = () => { i += 1; show(); };

  function show() {
    const step = steps[i];
    if (step.kind === 'tutorial') return showTutorial(step.t);
    if (step.kind === 'practice') return step.p.type === 'speak' ? showSpeak(step.p) : showChoose(step.p);
    return showQuiz();
  }

  function showTutorial(t) {
    render(`${header('Tutorial')}
      <section class="card">
        <h2>${esc(t.title)}</h2>
        <p>${md(t.body)}</p>
        <div class="examples">${(t.examples || []).map((e, k) => `<button class="say" data-k="${k}"><span class="nl">🔊 ${esc(e.nl)}</span><span class="muted small">${esc(e.en)}</span></button>`).join('')}</div>
      </section>
      <button class="btn primary" id="next">Next</button>`);
    on('.say', 'click', (e) => { const ex = t.examples[+e.currentTarget.dataset.k]; audio.play({ text: ex.nl, audio: ex.audio }); });
    on('#next', 'click', next);
  }

  function showChoose(p) {
    let k = 0, right = 0;
    const one = () => {
      if (k >= p.items.length) {
        render(`${header('Practice')}<section class="card"><h2>${esc(p.title)}</h2><p>${right} of ${p.items.length} right. ${right === p.items.length ? 'Perfect!' : 'Good practice. The quiz is next.'}</p></section><button class="btn primary" id="next">Next</button>`);
        on('#next', 'click', next);
        return;
      }
      const it = p.items[k];
      render(`${header('Practice')}
        <section class="card">
          <h2>${esc(p.title)}</h2><p class="muted">${esc(p.prompt)} (${k + 1}/${p.items.length})</p>
          ${it.show ? `<blockquote>${md(it.show)}</blockquote>` : ''}
          ${it.say ? '<button class="btn" id="play">🔊 Play</button>' : ''}
          <div class="${it.options.some((o) => o.length > 14) ? 'answers' : 'choices'}">${it.options.map((o) => `<button class="big opt" data-o="${esc(o)}">${esc(o)}</button>`).join('')}</div>
          <p id="fb" class="fb"></p>
        </section>`);
      if (it.say) {
        const playIt = () => audio.play({ text: it.say, voice: it.voice, audio: it.audio });
        on('#play', 'click', playIt);
        playIt();
      }
      on('.opt', 'click', (e) => {
        const ok = e.currentTarget.dataset.o === it.answer;
        if (ok) right += 1;
        app.querySelectorAll('.opt').forEach((b) => { b.disabled = true; if (b.dataset.o === it.answer) b.classList.add('right'); });
        if (!ok) e.currentTarget.classList.add('wrong');
        document.getElementById('fb').innerHTML = `${ok ? 'Goed!' : 'Not quite.'} ${it.say ? `It was <strong>${esc(it.say)}</strong>.` : `The answer is <strong>${esc(it.answer)}</strong>.`} ${it.explain ? esc(it.explain) : ''} <button class="btn" id="go">Next</button>`;
        on('#go', 'click', () => { k += 1; one(); });
      });
    };
    one();
  }

  function showSpeak(p) {
    let k = 0;
    const one = () => {
      if (k >= p.items.length) { next(); return; }
      const it = p.items[k];
      render(`${header('Practice')}
        <section class="card center">
          <h2>${esc(p.title)}</h2><p class="muted">${esc(p.prompt)} (${k + 1}/${p.items.length})</p>
          <p class="word">${esc(it.word)}</p>
          <button class="btn" id="hear">🔊 Hear it first</button>
          <button class="btn primary mic" id="mic">🎤 Speak</button>
          <p id="fb" class="fb"></p>
          <button class="btn link" id="skip">Skip</button>
        </section>`);
      on('#hear', 'click', () => audio.play({ text: it.word, audio: it.audio }));
      on('#skip', 'click', () => { k += 1; one(); });
      on('#mic', 'click', async (e) => {
        const btn = e.currentTarget; const fb = document.getElementById('fb');
        btn.disabled = true; fb.textContent = 'Listening…';
        const r = await speech.check(it.word);
        btn.disabled = false;
        if (r.ok) { fb.innerHTML = `Goed! I heard “${esc(r.heard)}”. <button class="btn" id="go">Next</button>`; on('#go', 'click', () => { k += 1; one(); }); }
        else if (r.error === 'not-allowed' || r.error === 'unsupported') fb.textContent = 'The microphone or speech recognition is not available. Tap Skip.';
        else fb.textContent = r.heard ? `I heard “${r.heard}”. Listen again and try once more.` : 'I didn’t catch that. Try again a little louder.';
      });
    };
    one();
  }

  function showQuiz() {
    const qs = shuffle(mod.quiz.pool).slice(0, QUIZ_SIZE).map((q) => {
      const order = shuffle(q.options.map((_, n) => n));
      return { ...q, order, picked: null };
    });
    let k = 0;
    render(`${header('Quiz')}
      <section class="card"><h2>Quiz: ${QUIZ_SIZE} questions</h2><p>${esc(mod.quiz.intro)}</p><p class="muted">You need ${PASS_MARK} of ${QUIZ_SIZE} right to unlock the next module.</p></section>
      <button class="btn primary" id="start">Start the quiz</button>`);
    on('#start', 'click', () => one());

    function one() {
      if (k >= qs.length) return finish();
      const q = qs[k];
      render(`${header(`Question ${k + 1} of ${qs.length}`)}
        <section class="card">
          ${q.scene ? `<p class="muted small">${esc(q.who || '')}</p><button class="btn" id="play">🔊 Play again</button>` : ''}
          ${q.text ? `<blockquote>${md(q.text)}</blockquote>` : ''}
          <h2 class="q">${esc(q.question)}</h2>
          <div class="answers">${q.order.map((n, pos) => `<button class="ans" data-n="${n}"><b>${'ABC'[pos] || pos + 1}</b> ${esc(q.options[n])}</button>`).join('')}</div>
        </section>`);
      if (q.scene) { const p = () => audio.play({ text: q.scene, voice: q.voice, audio: q.audio }); on('#play', 'click', p); p(); }
      on('.ans', 'click', (e) => { q.picked = +e.currentTarget.dataset.n; k += 1; one(); });
    }

    function finish() {
      const score = qs.filter((q) => q.picked === q.answer).length;
      const passed = score >= PASS_MARK;
      store.recordQuiz(id, score);
      sync.flush().catch(() => {});
      const sec = sectionById(meta.section);
      const nextMod = sec.modules[meta.index + 1];
      const misses = qs.filter((q) => q.picked !== q.answer);
      render(`
        <section class="card center ${passed ? 'pass' : 'fail'}">
          <p class="score">${score} / ${qs.length}</p>
          <h2>${passed ? 'Geslaagd! Module passed.' : 'Not yet. You need 4 of 5.'}</h2>
          ${passed && nextMod ? `<p>Unlocked: <strong>${esc(nextMod.title)}</strong></p>` : ''}
        </section>
        ${misses.length ? `<h2 class="section-title">${passed ? 'Check what you missed' : 'What you missed'}</h2>
          ${misses.map((q) => `<section class="card review">
            ${q.scene ? `<p class="muted small">${esc(q.who || '')}</p><p class="nl">“${esc(q.scene)}”</p>` : ''}
            <p><strong>${esc(q.question)}</strong></p>
            <p>Right answer: <strong>${esc(q.options[q.answer])}</strong>${q.picked != null ? ` · you chose ${esc(q.options[q.picked])}` : ''}</p>
            <p class="muted">${esc(q.explain || '')}</p></section>`).join('')}` : ''}
        <div class="actions">
          ${passed ? `<a class="btn primary" href="#/">Done</a>` : `<button class="btn primary" id="retry">Try a new set of questions</button>`}
          <a class="btn" href="#/section/${meta.section}">Back to ${esc(sec.name)}</a>
        </div>`);
      on('#retry', 'click', () => showQuiz());
    }
  }

  show();
}

// ---------- board ----------
async function viewBoard() {
  render(`<h1>PD vs CM</h1><p class="muted" id="status">Loading…</p><div id="board"></div>`);
  const me = store.get();
  let data = null;
  if (sync.enabled()) {
    try { await sync.flush(); data = await sync.board(); } catch { /* offline */ }
  }
  const people = data || { [me.learner]: { results: me.results, days: me.days } };
  const status = document.getElementById('status');
  if (!status) return; // navigated away
  status.textContent = data ? 'Live from both phones.' : sync.enabled() ? 'Offline: showing only this phone.' : 'The shared board is not set up yet: showing only this phone.';
  const weekAgo = Date.now() - 7 * 864e5;
  const stats = LEARNERS.map((l) => {
    const p = people[l] || { results: {}, days: [] };
    const recent = Object.values(p.results).filter((r) => Date.parse(r.at) >= weekAgo);
    const avg = recent.length ? (recent.reduce((a, r) => a + r.best, 0) / recent.length).toFixed(1) : '–';
    const total = SECTIONS.reduce((a, s) => a + store.sectionProgress(s.id, p.results).done, 0);
    return { l, p, avg, total, streak: store.streak(p.days) };
  });
  document.getElementById('board').innerHTML = `
    <div class="versus">${stats.map((s) => `<div class="card center"><h2>${s.l}</h2><p class="score">${s.total}</p><p class="small muted">modules passed</p><p class="small">🔥 ${s.streak}-day streak</p><p class="small">Quiz average this week: ${s.avg}/5</p></div>`).join('')}</div>
    ${SECTIONS.map((sec) => `<section class="card"><h3>${esc(sec.name)}</h3>
      ${stats.map((s) => { const pr = store.sectionProgress(sec.id, s.p.results); return `<div class="row small"><span class="who">${s.l}</span>${bar(pr.done, pr.total)}<span>${pr.done}/${pr.total}</span></div>`; }).join('')}
    </section>`).join('')}`;
}

// ---------- settings ----------
function viewSettings() {
  const s = store.get();
  render(`
    <h1>Me</h1>
    <section class="card">
      <p>Learning as <strong>${esc(s.learner)}</strong> on this phone.</p>
      <p class="muted small">Shared board: ${sync.enabled() ? (s.code ? 'connected' : 'no household code') : 'not set up yet'}. ${s.queue.length ? `${s.queue.length} result(s) waiting to sync.` : ''}</p>
      <p class="muted small">Pronunciation check: ${speech.available ? 'available' : 'not available on this browser'}.</p>
      <button class="btn" id="switch">Switch learner</button>
    </section>
    <section class="card">
      <h3>Install on your iPhone</h3>
      <ol class="small"><li>Open this page in Safari.</li><li>Tap Share, then “Add to Home Screen”.</li><li>Open it from the home screen. It works offline after the first visit.</li></ol>
    </section>`);
  on('#switch', 'click', () => { if (confirm('Switch learner on this phone? Progress already sent to the board is kept.')) { store.resetAll(); route(); } });
}

// ---------- router ----------
function route() {
  const s = store.get();
  const [, view, arg] = (location.hash || '#/').split('/');
  document.querySelectorAll('[data-nav]').forEach((a) => a.classList.toggle('active', a.dataset.nav === view));
  if (!s.learner) return viewWelcome();
  if (view === 'section') return viewSection(arg);
  if (view === 'module') return viewModule(arg);
  if (view === 'board') return viewBoard();
  if (view === 'settings') return viewSettings();
  return viewHome();
}

window.addEventListener('hashchange', route);
window.addEventListener('online', () => sync.flush().catch(() => {}));
route();
sync.flush().catch(() => {});

if ('serviceWorker' in navigator) navigator.serviceWorker.register('sw.js').catch(() => {});
