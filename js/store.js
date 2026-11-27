// Progress kept on the phone. Each learner's phone holds their own results,
// and a queue of results waiting to be sent to the shared board.
import { SECTIONS, MODULES, PASS_MARK } from './course.js';

const KEY = 'a2prep.v1';

function blank() {
  return { learner: null, code: '', results: {}, days: [], queue: [] };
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
  state.queue.push({ module: moduleId, score, passed: score >= PASS_MARK, day });
  save();
  return state.results[moduleId];
}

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
