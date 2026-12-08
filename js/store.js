// Progress kept on the phone. Each learner's phone holds their own results,
// and a queue of results waiting to be sent to the shared board.
import { SECTIONS, MODULES, PASS_MARK } from './course.js';

const KEY = 'a2prep.v1';

function blank() {
  return { learner: null, code: '', results: {}, days: [], queue: [], plan: null, done: {}, reviewed: {}, missed: [], reviewSeen: [], notes: [] };
}

let state = load();

function load() {
  try {
    const raw = localStorage.getItem(KEY);
    return raw ? { ...blank(), ...JSON.parse(raw) } : blank();
  } catch {
    return blank();
  }
}

function save() {
  try { localStorage.setItem(KEY, JSON.stringify(state)); } catch { /* storage full or blocked */ }
}

export const today = () => new Date().toLocaleDateString('en-CA'); // YYYY-MM-DD, local time

export function get() { return state; }

export function setLearner(learner, code) {
  state.learner = learner;
  state.code = code || '';
  save();
}

// Bring back progress saved on the board (new phone or reinstall).
export function restore(results = {}, days = []) {
  for (const [id, r] of Object.entries(results)) {
    const mine = state.results[id];
    if (!mine || r.best > mine.best || (r.passed && !mine.passed)) state.results[id] = r;
  }
  state.days = [...new Set([...state.days, ...days])];
  save();
}

export function setPlan(plan) { state.plan = plan; save(); }

// Modules passed today, for the "x of y done today" count.
export const doneToday = () => state.done[today()] || 0;

export function result(moduleId) { return state.results[moduleId]; }
export const isPassed = (moduleId) => !!state.results[moduleId]?.passed;

export function isUnlocked(moduleId) {
  const m = MODULES[moduleId];
  if (!m) return false;
  if (m.index === 0) return true;
  const section = SECTIONS.find((s) => s.id === m.section);
  return isPassed(section.modules[m.index - 1].id);
}

export function nextModule(sectionId) {
  const s = SECTIONS.find((x) => x.id === sectionId);
  return s.modules.find((m) => !isPassed(m.id)) || null;
}

export function recordQuiz(moduleId, score) {
  const prev = state.results[moduleId] || { best: 0, passed: false, attempts: 0 };
  const passed = prev.passed || score >= PASS_MARK;
  state.results[moduleId] = { best: Math.max(prev.best, score), passed, attempts: prev.attempts + 1, at: new Date().toISOString() };
  const day = today();
  if (!state.days.includes(day)) state.days.push(day);
  if (score >= PASS_MARK && !prev.passed) state.done[day] = (state.done[day] || 0) + 1;
  state.queue.push({ module: moduleId, score, passed: score >= PASS_MARK, day });
  save();
  return state.results[moduleId];
}

// Daily review: questions are named "<module id>#<pool index>".
// Questions answered wrong are kept in `missed` so the review brings them back.
export function noteAnswers(right = [], wrong = []) {
  const set = new Set(state.missed);
  right.forEach((k) => set.delete(k));
  wrong.forEach((k) => set.add(k));
  state.missed = [...set].slice(-200);
  save();
}

// Modules passed before today: what the review can ask about.
export function reviewable() {
  const t = today();
  return Object.entries(state.results)
    .filter(([id, r]) => r.passed && MODULES[id] && (r.at || '').slice(0, 10) < t)
    .map(([id, r]) => ({ id, at: r.at || '' }))
    .sort((a, b) => b.at.localeCompare(a.at));
}

// Review is due at the start of each study day, once there is something learnt before today.
export const reviewDue = () => !(today() in state.reviewed) && reviewable().length > 0;
export function markReviewSeen(keys) { state.reviewSeen = [...(state.reviewSeen || []).filter((k) => !keys.includes(k)), ...keys].slice(-300); save(); }
export function recordReview(score, total) { state.reviewed[today()] = { score, total }; save(); }

// Notes the learner writes or saves from a lesson. Kept on this phone.
export function addNote(text, mid = null) {
  const t = String(text || '').trim();
  if (!t) return null;
  const n = { id: `${Date.now().toString(36)}${Math.random().toString(36).slice(2, 6)}`, text: t.slice(0, 2000), mid, at: new Date().toISOString() };
  state.notes = [n, ...(state.notes || [])];
  save();
  return n;
}
export function updateNote(id, text) { const n = state.notes.find((x) => x.id === id); if (n) { n.text = String(text).slice(0, 2000); save(); } }
export function deleteNote(id) { state.notes = state.notes.filter((x) => x.id !== id); save(); }

export function takeQueue() { return [...state.queue]; }
export function dropFromQueue(n) { state.queue.splice(0, n); save(); }

export function sectionProgress(sectionId, results = state.results) {
  const s = SECTIONS.find((x) => x.id === sectionId);
  const done = s.modules.filter((m) => !m.optional && results[m.id]?.passed).length;
  return { done, total: s.required };
}

export function streak(days = state.days) {
  const set = new Set(days);
  let n = 0;
  const d = new Date();
  if (!set.has(d.toLocaleDateString('en-CA'))) d.setDate(d.getDate() - 1); // today not done yet still counts yesterday's streak
  while (set.has(d.toLocaleDateString('en-CA'))) { n += 1; d.setDate(d.getDate() - 1); }
  return n;
}

export function resetAll() { state = blank(); save(); }
