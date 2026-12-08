import { SECTIONS, EXAM_SECTIONS, MODULES, AVAILABLE, PASS_MARK, QUIZ_SIZE, sectionById } from './course.js';
import * as plan from './plan.js';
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
const longDate = (iso) => new Date(`${iso}T12:00:00`).toLocaleDateString('en-GB', { day: 'numeric', month: 'long', year: 'numeric' });
const examDate = (sectionId) => store.get().plan?.exams?.[sectionId] || plan.DEFAULT_EXAMS[sectionId];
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
    msg.textContent = 'Setting things up…';
    try {
      const [saved, everyone] = await Promise.all([sync.loadPlan(who), sync.board()]);
      if (everyone?.[who]) store.restore(everyone[who].results, everyone[who].days);
      if (saved) store.setPlan(saved);
    } catch { /* offline: start fresh */ }
    location.hash = store.get().plan ? '#/' : '#/setup/exams';
    route();
  });
}

// Step 1: exam timeline
function viewSetupExams() {
  const s = store.get();
  const draft = { ...plan.DEFAULT_EXAMS, ...(s.plan?.exams || {}), ...(window.__draftExams || {}) };
  const min = new Date(Date.now() + 14 * 864e5).toLocaleDateString('en-CA');
  render(`
    <p class="eyebrow">Step 1 of 2</p>
    <h1>When are your exams?</h1>
    <p class="muted">Pick the date for each exam. Not booked yet? Choose the date you're aiming for. You can change it later, and DUO lets you move a booking for free up to 7 days before.</p>
    <section class="card">
      ${EXAM_SECTIONS.map((sec) => `
        <label class="field daterow"><span><strong>${esc(sec.name)}</strong> <span class="muted small">${esc(sec.nl)}</span></span>
          <input type="date" data-sec="${sec.id}" value="${draft[sec.id]}" min="${min}" required></label>`).join('')}
    </section>
    <section class="card timeline" id="tl"></section>
    <button class="btn primary" id="next">Next: your study time</button>`);
  const read = () => Object.fromEntries([...app.querySelectorAll('[data-sec]')].map((i) => [i.dataset.sec, i.value]));
  const drawTimeline = () => {
    const ex = read();
    const groups = {};
    for (const sec of EXAM_SECTIONS) (groups[ex[sec.id]] ??= []).push(sec.name);
    document.getElementById('tl').innerHTML = `<h3>Your timeline</h3><ol class="tl">${Object.keys(groups).filter(Boolean).sort().map((d) =>
      `<li><span class="when">${esc(longDate(d))}</span><span>${esc(groups[d].join(' + '))}</span><span class="muted small">in ${daysLeft(d)} days</span></li>`).join('')}</ol>`;
  };
  on('[data-sec]', 'change', drawTimeline);
  drawTimeline();
  on('#next', 'click', () => {
    const ex = read();
    if (Object.values(ex).some((v) => !v)) { alert('Please pick a date for every exam.'); return; }
    window.__draftExams = ex;
    location.hash = '#/setup/plan';
  });
}

// Step 2: minutes per day and days per week, with a recommendation
function viewSetupPlan() {
  const s = store.get();
  const exams = window.__draftExams || s.plan?.exams;
  if (!exams) { location.hash = '#/setup/exams'; return; }
  const rec = plan.recommend(exams, s.results);
  let minutes = s.plan?.minutes || rec?.minutes || 30;
  let days = s.plan?.days || rec?.days || 5;
  const draw = () => {
    const c = plan.check(exams, minutes, days, s.results);
    const pill = (kind, v) => `<button class="seg ${v === (kind === 'm' ? minutes : days) ? 'on' : ''}" data-${kind}="${v}">${kind === 'm' ? `${v} min` : v}${rec && v === (kind === 'm' ? rec.minutes : rec.days) ? '<span class="rec">recommended</span>' : ''}</button>`;
    render(`
      <p class="eyebrow">Step 2 of 2</p>
      <h1>How much time can you study?</h1>
      <p class="muted">Each 15 minutes is one module. ${rec ? `For your exam dates I recommend <strong>${rec.minutes} minutes a day, ${rec.days} days a week</strong>. That's the lightest plan that still finishes every exam's modules with a week left for mock exams.` : 'Even an hour a day, every day, does not fit all the modules before your exam dates. Consider moving an exam later.'}</p>
      <section class="card">
        <h3>Minutes per day</h3><div class="segs">${plan.MINUTE_OPTIONS.map((v) => pill('m', v)).join('')}</div>
        <h3 class="gap">Days per week</h3><div class="segs">${plan.DAY_OPTIONS.map((v) => pill('d', v)).join('')}</div>
      </section>
      <section class="card ${c.ok ? 'ok' : 'warn'}">
        <h3>${c.ok ? '✓ On track' : '⚠ Not enough time'}</h3>
        <p class="small">${minutes / 15} module${minutes > 15 ? 's' : ''} a day × ${days} days = ${(minutes / 15) * days} modules a week.</p>
        <ul class="small plancheck">${c.rows.map((r) => `<li><strong>${esc(r.sections.join(' + '))}</strong> by ${esc(longDate(r.date))}: ${r.need} modules to do, room for ${r.have}${r.short ? ` <span class="bad">· ${r.short} short</span>` : ''}</li>`).join('')}</ul>
        ${c.ok ? '' : '<p class="small">Pick more time, or go back and move an exam date.</p>'}
      </section>
      <button class="btn primary" id="save">Save my plan</button>
      <a class="btn" href="#/setup/exams">‹ Back to exam dates</a>`);
    on('[data-m]', 'click', (e) => { minutes = +e.currentTarget.dataset.m; draw(); });
    on('[data-d]', 'click', (e) => { days = +e.currentTarget.dataset.d; draw(); });
    on('#save', 'click', () => {
      const p = { exams, minutes, days, updated: new Date().toISOString() };
      store.setPlan(p);
      window.__draftExams = null;
      sync.savePlan(p).catch(() => {});
      location.hash = '#/';
    });
  };
  draw();
}

// ---------- home ----------
function viewHome() {
  const s = store.get();
  const p = s.plan;
  const slots = plan.todaysSlots(p, s.results);
  const goal = p.minutes / 15;
  const done = store.doneToday();
  const mocks = plan.mockWeek(p);
  // One row per slot: the section's next module, then the one after if a section has two slots.
  const seen = {};
  const rows = slots.map((sec) => {
    const n = (seen[sec] = (seen[sec] ?? -1) + 1);
    const m = sectionById(sec).modules.filter((x) => !s.results[x.id]?.passed)[n];
    return { sec, m };
  });
  const first = rows[0]?.m;
  const review = store.reviewDue();
  const weekDays = s.days.filter((d) => d >= plan.weekStart()).length;
  const streak = store.streak();
  const next = [...EXAM_SECTIONS].sort((a, b) => examDate(a.id).localeCompare(examDate(b.id)))[0];
  render(`
    <section class="card today">
      <p class="eyebrow">Your plan: ${p.minutes} min a day, ${p.days} days a week</p>
      <h1>Hoi ${esc(s.learner)}${done >= goal ? ' · done for today ✓' : ''}</h1>
      ${rows.length ? `
        <p>Today: <strong>${Math.min(done, goal)} of ${goal}</strong> module${goal > 1 ? 's' : ''} done.</p>
        <ol class="todo">${review ? '<li>Daily review · 5 questions from earlier lessons</li>' : ''}${rows.map((r) => `<li>${esc(sectionById(r.sec).name)} · ${esc(r.m.title)}</li>`).join('')}</ol>
        <a class="btn primary" href="${review ? '#/review' : `#/module/${first.id}`}">${review ? 'Start with the review' : done >= goal ? 'Do an extra one' : done ? 'Continue' : 'Start'}</a>`
        : `<p>New modules are on their way. Check back soon.</p>`}
      ${mocks.length ? `<p class="muted">Mock-exam week for ${esc(mocks.join(' and '))}: try DUO's official practice exams at <a href="https://www.inburgeren.nl/examen-doen/oefenen.jsp" target="_blank" rel="noopener">inburgeren.nl</a> (on a computer, not Safari for Speaking).</p>` : ''}
      <p class="muted small">This week: ${weekDays} of ${p.days} days · Streak: ${streak} day${streak === 1 ? '' : 's'} · Next exam: ${esc(next.name)} in ${daysLeft(examDate(next.id))} days</p>
    </section>
    <h2 class="section-title">Your course</h2>
    <div class="grid">
      ${SECTIONS.map((sec) => {
        const pr = store.sectionProgress(sec.id);
        return `<a class="card section" href="#/section/${sec.id}">
          <h3>${esc(sec.name)}</h3>
          <p class="muted small">${sec.exam === false ? (pr.done >= pr.total ? 'Done ✓' : 'Start here') : `Exam in ${daysLeft(examDate(sec.id))} days`}</p>
          ${bar(pr.done, pr.total)}
          <p class="small">${pr.done} of ${pr.total} modules</p>
        </a>`;
      }).join('')}
    </div>
    <a class="btn" href="#/setup/exams">Change exam dates or study time</a>`);
}

// ---------- section ----------
function viewSection(id) {
  const sec = sectionById(id);
  if (!sec) return viewHome();
  render(`
    <a href="#/" class="back">‹ Home</a>
    <h1>${esc(sec.name)} <span class="muted">${esc(sec.nl)}</span></h1>
    <p class="muted">${sec.exam === false ? 'Do this first: the words and grammar that every exam question uses.' : `Your exam: ${esc(longDate(examDate(sec.id)))}.`} Quiz style: ${esc(sec.quiz)}.</p>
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
    ...mod.tutorial.flatMap((t) => [...(t.examples || []), ...(t.watch || []).flatMap((w) => w.examples)].map((e) => ({ text: e.nl }))),
    ...mod.practice.flatMap((p) => p.items.map((it) => ({ text: it.say || it.word, voice: it.voice }))).filter((x) => x.text),
    ...(mod.words || []).map((w) => ({ text: w.nl })),
    ...mod.quiz.pool.filter((q) => q.scene).map((q) => ({ text: q.scene, voice: q.voice })),
  ]).catch(() => {});

  const steps = [
    ...mod.tutorial.map((t) => ({ kind: 'tutorial', t })),
    ...mod.practice.filter((p) => p.type !== 'speak' || speech.available).map((p) => ({ kind: 'practice', p })),
    ...(mod.words?.length ? [{ kind: 'words' }] : []),
    { kind: 'quiz' },
  ];
  let i = 0;

  const header = (label) => `
    <div class="flowhead">
      <a href="#/section/${meta.section}" class="back">✕</a>
      ${bar(i, steps.length)}
      <span class="muted small">${esc(label)}</span>
      <button class="notebtn" data-notes="${id}" aria-label="Notes">📝</button>
    </div>`;

  const next = () => { i += 1; show(); };
  const prev = () => { if (i > 0) { i -= 1; show(); } };
  // A "Back" button next to Next on every step before the quiz.
  const backBtn = () => (i > 0 ? '<button class="btn" id="prev">‹ Back</button>' : '');
  const wireBack = () => on('#prev', 'click', prev);

  function show() {
    const step = steps[i];
    if (step.kind === 'tutorial') return showTutorial(step.t);
    if (step.kind === 'practice') return step.p.type === 'speak' ? showSpeak(step.p) : showChoose(step.p);
    if (step.kind === 'words') return showWords();
    return showQuiz();
  }

  // Every word the quiz uses that this module didn't teach, with English and audio.
  function showWords() {
    render(`${header('Words')}
      <section class="card">
        <h2>Words in this quiz</h2>
        <p class="muted">The quiz uses these words too. Read them through and tap any word to hear it. You don't need to learn them all today: they come back again and again.</p>
        <ul class="wordlist">${mod.words.map((w, k) => `<li><button class="wl" data-k="${k}"><span class="nl">🔊 ${esc(w.nl)}</span><span class="muted">${esc(w.en)}</span></button></li>`).join('')}</ul>
      </section>
      <div class="actions">${backBtn()}<button class="btn primary" id="next">I'm ready for the quiz</button></div>`);
    on('.wl', 'click', (e) => audio.play({ text: mod.words[+e.currentTarget.dataset.k].nl }));
    on('#next', 'click', next);
    wireBack();
  }

  function showTutorial(t) {
    render(`${header('Tutorial')}
      <section class="card">
        <h2>${esc(t.title)}</h2>
        <p>${md(t.body)}</p>
        <div class="examples">${(t.examples || []).map((e, k) => `<button class="say" data-k="${k}"><span class="nl">🔊 ${esc(e.nl)}</span><span class="muted small">${esc(e.en)}</span></button>`).join('')}</div>
        ${(t.watch || []).map((w, wi) => `<div class="watch">
          <p class="watch-h">⚠️ ${esc(w.title)}</p>
          <p>${md(w.body)}</p>
          <div class="examples">${w.examples.map((e, k) => `<button class="say" data-w="${wi}" data-k="${k}"><span class="nl">🔊 ${esc(e.nl)}</span><span class="muted small">${esc(e.en)}</span></button>`).join('')}</div>
        </div>`).join('')}
      </section>
      <div class="actions">${backBtn()}<button class="btn primary" id="next">Next</button></div>`);
    on('.say', 'click', (e) => { const d = e.currentTarget.dataset; const ex = (d.w != null ? t.watch[+d.w].examples : t.examples)[+d.k]; audio.play({ text: ex.nl, audio: ex.audio }); });
    on('#next', 'click', next);
    wireBack();
  }

  function showChoose(p) {
    let k = 0;
    const got = [];
    const orders = p.items.map((it) => shuffle(it.options)); // so the right answer isn't always first
    const one = () => {
      if (k >= p.items.length) {
        render(`${header('Practice')}<section class="card"><h2>${esc(p.title)}</h2><p>${got.filter(Boolean).length} of ${p.items.length} right. ${got.filter(Boolean).length === p.items.length ? 'Perfect!' : 'Good practice. The quiz is next.'}</p></section><div class="actions"><button class="btn" id="back1">‹ Back</button><button class="btn primary" id="next">Next</button></div>`);
        on('#next', 'click', next);
        on('#back1', 'click', () => { k -= 1; one(); });
        return;
      }
      const it = p.items[k];
      render(`${header('Practice')}
        <section class="card">
          <h2>${esc(p.title)}</h2><p class="muted">${esc(p.prompt)} (${k + 1}/${p.items.length})</p>
          ${it.show ? `<blockquote>${md(it.show)}</blockquote>` : ''}
          ${it.say ? '<button class="btn" id="play">🔊 Play</button>' : ''}
          <div class="${it.options.some((o) => o.length > 14) ? 'answers' : 'choices'}">${orders[k].map((o) => `<button class="big opt" data-o="${esc(o)}">${esc(o)}</button>`).join('')}</div>
          <p id="fb" class="fb"></p>
        </section>
        <div class="actions">${k > 0 || i > 0 ? '<button class="btn" id="back1">‹ Back</button>' : ''}</div>`);
      on('#back1', 'click', () => { if (k > 0) { k -= 1; one(); } else prev(); });
      if (it.say) {
        const playIt = () => audio.play({ text: it.say, voice: it.voice, audio: it.audio });
        on('#play', 'click', playIt);
        playIt();
      }
      on('.opt', 'click', (e) => {
        const ok = e.currentTarget.dataset.o === it.answer;
        got[k] = ok;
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
        </section>
        <div class="actions">${k > 0 || i > 0 ? '<button class="btn" id="back1">‹ Back</button>' : ''}</div>`);
      on('#back1', 'click', () => { if (k > 0) { k -= 1; one(); } else prev(); });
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
    const qs = shuffle(mod.quiz.pool.map((q, idx) => ({ ...q, key: `${id}#${idx}` }))).slice(0, QUIZ_SIZE).map((q) => {
      const order = shuffle(q.options.map((_, n) => n));
      return { ...q, order, picked: null };
    });
    let k = 0;
    render(`${header('Quiz')}
      <section class="card"><h2>Quiz: ${QUIZ_SIZE} questions</h2><p>${esc(mod.quiz.intro)}</p><p class="muted">You need ${PASS_MARK} of ${QUIZ_SIZE} right to unlock the next module.</p></section>
      <div class="actions">${backBtn()}<button class="btn primary" id="start">Start the quiz</button></div>`);
    on('#start', 'click', () => one());
    wireBack();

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
      on('.ans', 'click', (e) => {
        q.picked = +e.currentTarget.dataset.n;
        const ok = q.picked === q.answer;
        app.querySelectorAll('.ans').forEach((b) => { b.disabled = true; if (+b.dataset.n === q.answer) b.classList.add('right'); });
        if (!ok) e.currentTarget.classList.add('wrong');
        const fb = document.createElement('section');
        fb.className = 'card review';
        fb.innerHTML = `<p><strong>${ok ? 'Goed!' : 'Not quite.'}</strong> ${esc(q.explain || '')}</p>
          ${q.en ? `<p class="small"><span class="muted">In English:</span> ${q.scene || q.text ? `“${esc(q.en.text)}”<br>` : ''}<em>${esc(q.en.q)}</em></p>` : ''}
          <button class="btn primary" id="go">${k + 1 < qs.length ? 'Next question' : 'See my score'}</button>`;
        app.appendChild(fb);
        fb.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
        on('#go', 'click', () => { k += 1; one(); });
      });
    }

    function finish() {
      const score = qs.filter((q) => q.picked === q.answer).length;
      const passed = score >= PASS_MARK;
      store.recordQuiz(id, score);
      store.noteAnswers(qs.filter((q) => q.picked === q.answer).map((q) => q.key), qs.filter((q) => q.picked !== q.answer).map((q) => q.key));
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
            <p class="muted">${esc(q.explain || '')}</p>
            ${q.en ? `<p class="small muted">In English: “${esc(q.en.text)}” ${esc(q.en.q)}</p>` : ''}</section>`).join('')}` : ''}
        <div class="actions">
          ${passed ? `<a class="btn primary" href="#/">${store.doneToday() < store.get().plan.minutes / 15 ? 'Next module for today' : 'Done'}</a>` : `<button class="btn primary" id="retry">Try a new set of questions</button>`}
          <a class="btn" href="#/section/${meta.section}">Back to ${esc(sec.name)}</a>
        </div>`);
      on('#retry', 'click', () => showQuiz());
    }
  }

  show();
}

// ---------- daily review ----------
// Five questions from lessons passed before today. They are made from what the lessons
// teach (tutorial words, practice items), not the lesson quizzes, so they differ from
// what you already answered. Wrong answers come back first; recently asked ones wait.
const REVIEW_SIZE = 5;

// Turn a module's tutorial examples and practice items into review questions.
function reviewItems(id, mod) {
  const ex = mod.tutorial.flatMap((t) => [...(t.examples || []), ...(t.watch || []).flatMap((w) => w.examples)])
    .filter((e) => e.nl.length <= 32 && e.en.length <= 40 && e.nl.toLowerCase() !== e.en.toLowerCase() && !e.nl.includes('→') && !e.nl.includes(':'));
  const uniq = (arr, f) => { const seen = new Set(); return arr.filter((x) => { const k = f(x); if (seen.has(k)) return false; seen.add(k); return true; }); };
  const pool = uniq(ex, (e) => e.en);
  const out = [];
  const pick3 = (right, all, f) => {
    const wrong = shuffle(all.filter((x) => f(x) !== f(right))).slice(0, 2).map(f);
    return wrong.length < 2 ? null : [f(right), ...wrong];
  };
  for (const e of pool) {
    const enOpts = pick3(e, pool, (x) => x.en);
    const nlOpts = pick3(e, pool, (x) => x.nl);
    if (!enOpts || !nlOpts) continue;
    const base = { mid: id, explain: `${e.nl} = ${e.en}.` };
    out.push({ ...base, key: `${id}~m~${e.nl}`, text: `**${e.nl}**`, question: 'What does this mean?', options: enOpts, answer: 0 });
    out.push({ ...base, key: `${id}~r~${e.nl}`, text: e.en, question: 'How do you say this in Dutch?', options: nlOpts, answer: 0 });
    out.push({ ...base, key: `${id}~l~${e.nl}`, scene: e.nl, voice: 'f', who: 'Listen', question: 'What did you hear? Pick the meaning.', options: enOpts, answer: 0 });
  }
  for (const p of mod.practice || []) {
    if (p.type !== 'listen-choose') continue;
    p.items.forEach((it, n) => out.push({
      mid: id, key: `${id}~p~${p.title}~${n}`, text: it.show, scene: it.say, voice: it.voice || 'f', who: it.say ? 'Listen' : '',
      question: p.prompt, options: it.options, answer: it.options.indexOf(it.answer), explain: it.explain || `The answer is ${it.answer}.`,
    }));
  }
  return out.filter((q) => q.answer >= 0);
}

async function viewReview() {
  const s = store.get();
  const mods = store.reviewable();
  if (!mods.length) { location.hash = '#/'; return; }
  render('<p class="muted">Getting your review ready…</p>');
  const loaded = {};
  await Promise.all(mods.map(async (m) => { try { loaded[m.id] = await loadModule(m.id); } catch { /* offline and not cached */ } }));
  const made = Object.entries(loaded).flatMap(([id, mod]) => reviewItems(id, mod));
  const quizQs = Object.entries(loaded).flatMap(([id, mod]) => mod.quiz.pool.map((q, idx) => ({ ...q, key: `${id}#${idx}`, mid: id })));
  if (!made.length && !quizQs.length) { store.recordReview(0, 0); location.hash = '#/'; return; }
  const byKey = Object.fromEntries([...made, ...quizQs].map((q) => [q.key, q]));
  const seen = new Set(s.reviewSeen || []);
  const fresh = (list) => { const f = list.filter((q) => !seen.has(q.key)); return f.length ? f : list; };
  const lastDay = mods[0].at.slice(0, 10);
  const recent = new Set(mods.filter((m) => m.at.slice(0, 10) === lastDay).map((m) => m.id));
  const picked = new Set();
  const usedWord = new Set(); // don't ask the same word twice in one review
  const take = (list, n) => {
    for (const q of shuffle(list)) {
      if (picked.size >= REVIEW_SIZE || n <= 0) break;
      const w = q.key.split('~')[2] ? `${q.mid}~${q.key.split('~')[2]}` : q.key;
      if (picked.has(q.key) || usedWord.has(w)) continue;
      picked.add(q.key); usedWord.add(w); n -= 1;
    }
  };
  take(s.missed.map((k) => byKey[k]).filter(Boolean), 2);
  take(fresh(made.filter((q) => recent.has(q.mid))), 2);
  take(fresh(made.filter((q) => !recent.has(q.mid))), REVIEW_SIZE);
  take(fresh(made), REVIEW_SIZE);
  take(quizQs, REVIEW_SIZE);
  store.markReviewSeen([...picked]);
  const qs = shuffle([...picked].map((k) => byKey[k])).map((q) => ({ ...q, order: shuffle(q.options.map((_, n) => n)), picked: null }));
  audio.prefetch(qs.filter((q) => q.scene).map((q) => ({ text: q.scene, voice: q.voice }))).catch(() => {});
  let k = 0;
  const head = (label) => `<div class="flowhead"><a href="#/" class="back">✕</a>${bar(k, qs.length)}<span class="muted small">${esc(label)}</span><button class="notebtn" data-notes="" aria-label="Notes">📝</button></div>`;
  render(`${head('Daily review')}
    <section class="card"><p class="eyebrow">Daily review</p><h2>Warm up with ${qs.length} questions</h2>
      <p>Before today's new lesson, a quick check on what you learnt before. ${s.missed.length ? 'Questions you got wrong earlier come back here until you get them right.' : ''}</p>
      <p class="muted">This doesn't lock anything. It just helps the words stick.</p></section>
    <button class="btn primary" id="start">Start the review</button>`);
  on('#start', 'click', () => one());

  function one() {
    if (k >= qs.length) return finish();
    const q = qs[k];
    render(`${head(`Review ${k + 1} of ${qs.length}`)}
      <section class="card">
        <p class="muted small">From: ${esc(MODULES[q.mid].title)}${q.who ? ` · ${esc(q.who)}` : ''}</p>
        ${q.scene ? '<button class="btn" id="play">🔊 Play again</button>' : ''}
        ${q.text ? `<blockquote>${md(q.text)}</blockquote>` : ''}
        <h2 class="q">${esc(q.question)}</h2>
        <div class="answers">${q.order.map((n, pos) => `<button class="ans" data-n="${n}"><b>${'ABC'[pos] || pos + 1}</b> ${esc(q.options[n])}</button>`).join('')}</div>
      </section>`);
    if (q.scene) { const p = () => audio.play({ text: q.scene, voice: q.voice, audio: q.audio }); on('#play', 'click', p); p(); }
    on('.ans', 'click', (e) => {
      q.picked = +e.currentTarget.dataset.n;
      const ok = q.picked === q.answer;
      app.querySelectorAll('.ans').forEach((b) => { b.disabled = true; if (+b.dataset.n === q.answer) b.classList.add('right'); });
      if (!ok) e.currentTarget.classList.add('wrong');
      const fb = document.createElement('section');
      fb.className = 'card review';
      fb.innerHTML = `<p><strong>${ok ? 'Goed!' : 'Not quite.'}</strong> ${esc(q.explain || '')}</p>
        ${q.en ? `<p class="small"><span class="muted">In English:</span> “${esc(q.en.text)}”<br><em>${esc(q.en.q)}</em></p>` : ''}
        <button class="btn primary" id="go">${k + 1 < qs.length ? 'Next question' : 'See my score'}</button>`;
      app.appendChild(fb);
      fb.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
      on('#go', 'click', () => { k += 1; one(); });
    });
  }

  function finish() {
    const right = qs.filter((q) => q.picked === q.answer);
    const wrong = qs.filter((q) => q.picked !== q.answer);
    store.noteAnswers(right.map((q) => q.key), wrong.map((q) => q.key));
    store.recordReview(right.length, qs.length);
    const st = store.get();
    const next = plan.todaysSlots(st.plan, st.results)[0];
    const nextMod = next && sectionById(next).modules.find((m) => !st.results[m.id]?.passed);
    render(`
      <section class="card center ${right.length >= PASS_MARK ? 'pass' : 'fail'}">
        <p class="score">${right.length} / ${qs.length}</p>
        <h2>${right.length === qs.length ? 'Perfect review!' : right.length >= PASS_MARK ? 'Good memory!' : 'Worth another look.'}</h2>
        ${wrong.length ? `<p class="muted">The ${wrong.length === 1 ? 'one you missed comes' : `${wrong.length} you missed come`} back in a later review.</p>` : ''}
      </section>
      <div class="actions">
        ${nextMod ? `<a class="btn primary" href="#/module/${nextMod.id}">Start today's lesson: ${esc(nextMod.title)}</a>` : '<a class="btn primary" href="#/">Home</a>'}
      </div>`);
  }
}

// ---------- notes ----------
// A pop-up note pad on every lesson screen, and an "Add to notes" button that appears
// when you select text in a lesson. All notes are listed on the Notes page.
const noteSource = (mid) => (mid && MODULES[mid] ? `${sectionById(MODULES[mid].section).name} · ${MODULES[mid].title}` : 'General');
const currentModule = () => { const [, v, a] = (location.hash || '').split('/'); return v === 'module' ? a : null; };

function toast(msg) {
  const t = document.createElement('div');
  t.className = 'toast'; t.textContent = msg;
  document.body.appendChild(t);
  setTimeout(() => t.remove(), 1800);
}

function openNotes(mid) {
  document.querySelector('.sheet-wrap')?.remove();
  const wrap = document.createElement('div');
  wrap.className = 'sheet-wrap';
  const draw = () => {
    const mine = (store.get().notes || []).filter((n) => n.mid === (mid || null));
    wrap.innerHTML = `<div class="sheet" role="dialog" aria-label="Notes">
      <div class="row"><h2>Notes</h2><button class="btn link" id="nclose">Close</button></div>
      <p class="muted small">${esc(noteSource(mid))}</p>
      <textarea id="ntext" rows="4" placeholder="Write a note: a rule, a word, a memory trick…"></textarea>
      <div class="row"><a class="btn link" href="#/notes" id="nall">All my notes</a><button class="btn primary" id="nsave">Save note</button></div>
      ${mine.length ? `<h3 class="gap">Saved from this lesson</h3><ul class="notes">${mine.map((n) => `<li><p>${esc(n.text)}</p><button class="btn link small" data-del="${n.id}">Delete</button></li>`).join('')}</ul>` : ''}
    </div>`;
    wrap.querySelector('#nclose').onclick = () => wrap.remove();
    wrap.querySelector('#nall').onclick = () => wrap.remove();
    wrap.querySelector('#nsave').onclick = () => { if (store.addNote(wrap.querySelector('#ntext').value, mid || null)) { toast('Saved to notes'); draw(); } };
    wrap.querySelectorAll('[data-del]').forEach((b) => { b.onclick = () => { store.deleteNote(b.dataset.del); draw(); }; });
  };
  wrap.addEventListener('click', (e) => { if (e.target === wrap) wrap.remove(); });
  draw();
  document.body.appendChild(wrap);
  wrap.querySelector('#ntext').focus();
}

app.addEventListener('click', (e) => { const b = e.target.closest('[data-notes]'); if (b) openNotes(b.dataset.notes || currentModule()); });

// "Add to notes" for selected text.
const addSel = document.createElement('button');
addSel.className = 'addsel'; addSel.textContent = '＋ Add to notes'; addSel.hidden = true;
document.body.appendChild(addSel);
let selText = '';
document.addEventListener('selectionchange', () => {
  const sel = document.getSelection();
  const t = sel && !sel.isCollapsed ? sel.toString().trim() : '';
  const inside = t && sel.anchorNode && app.contains(sel.anchorNode);
  selText = inside ? t : '';
  addSel.hidden = !selText || !store.get().learner;
});
addSel.addEventListener('pointerdown', (e) => e.preventDefault()); // keep the selection
addSel.addEventListener('click', () => {
  if (!selText) return;
  store.addNote(selText, currentModule());
  document.getSelection()?.removeAllRanges();
  addSel.hidden = true;
  toast('Added to notes');
});

function viewNotes() {
  const notes = store.get().notes || [];
  const groups = {};
  for (const n of notes) (groups[n.mid || ''] ??= []).push(n);
  render(`
    <a href="#/" class="back">‹ Home</a>
    <div class="row"><h1>My notes</h1><button class="btn" data-notes="">＋ New note</button></div>
    <p class="muted small">Tip: in a lesson, select any text and tap “Add to notes”, or tap 📝 at the top. Notes stay on this phone.</p>
    ${notes.length ? Object.entries(groups).map(([mid, list]) => `<section class="card"><h3>${mid ? `<a href="#/module/${mid}">${esc(noteSource(mid))}</a>` : 'General'}</h3>
      <ul class="notes">${list.map((n) => `<li><p contenteditable="true" data-edit="${n.id}">${esc(n.text)}</p><span class="muted small">${esc(new Date(n.at).toLocaleDateString('en-GB', { day: 'numeric', month: 'short' }))}</span> <button class="btn link small" data-del="${n.id}">Delete</button></li>`).join('')}</ul></section>`).join('')
      : '<section class="card"><p>No notes yet.</p></section>'}`);
  on('[data-del]', 'click', (e) => { if (confirm('Delete this note?')) { store.deleteNote(e.currentTarget.dataset.del); viewNotes(); } });
  on('[data-edit]', 'blur', (e) => store.updateNote(e.currentTarget.dataset.edit, e.currentTarget.innerText));
}

// ---------- board ----------
async function viewBoard() {
  render(`<h1>PD vs CM</h1><p class="muted" id="status">Loading…</p><div id="board"></div>`);
  const me = store.get();
  let data = null;
  if (sync.enabled()) {
    try { await sync.flush(); data = await sync.board(); } catch { /* offline */ }
  }
  const people = data || { [me.learner]: { results: me.results, days: me.days, plan: me.plan } };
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
    <div class="versus">${stats.map((s) => `<div class="card center"><h2>${s.l}</h2><p class="score">${s.total}</p><p class="small muted">modules passed</p><p class="small">🔥 ${s.streak}-day streak</p><p class="small">Quiz average this week: ${s.avg}/5</p>${s.p.plan ? `<p class="small muted">${s.p.plan.minutes} min × ${s.p.plan.days} days a week</p>` : ''}</div>`).join('')}</div>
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
      <a class="btn" href="#/setup/exams">Change exam dates or study time</a>
      <a class="btn" href="#/notes">My notes (${(s.notes || []).length})</a>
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
  if (view === 'setup') return arg === 'plan' ? viewSetupPlan() : viewSetupExams();
  if (!s.plan) { location.hash = '#/setup/exams'; return; }
  if (view === 'section') return viewSection(arg);
  if (view === 'module') return viewModule(arg);
  if (view === 'review') return viewReview();
  if (view === 'notes') return viewNotes();
  if (view === 'board') return viewBoard();
  if (view === 'settings') return viewSettings();
  return viewHome();
}

window.addEventListener('hashchange', route);
window.addEventListener('online', () => sync.flush().catch(() => {}));
route();
sync.flush().catch(() => {});

if ('serviceWorker' in navigator) {
  // Check for a new version on every open, and reload once when it takes over.
  const hadController = !!navigator.serviceWorker.controller;
  let reloaded = false;
  navigator.serviceWorker.addEventListener('controllerchange', () => { if (hadController && !reloaded) { reloaded = true; location.reload(); } });
  navigator.serviceWorker.register('sw.js', { updateViaCache: 'none' }).then((r) => r.update()).catch(() => {});
}
