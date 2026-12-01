// Personal study plan: exam dates, minutes per day and days per week.
// Every 15 minutes is one module, so a 30-minute day is 2 modules.
import { SECTIONS, EXAM_SECTIONS, AVAILABLE } from './course.js';

export const DEFAULT_EXAMS = { reading: '2027-03-31', listening: '2027-03-31', writing: '2027-04-30', speaking: '2027-06-30', knm: '2027-06-30' };
export const MINUTE_OPTIONS = [15, 30, 45, 60];
export const DAY_OPTIONS = [3, 4, 5, 6, 7];
export const MOCK_DAYS = 7; // keep the last week before each exam for mock exams and review

const DAY = 864e5;
const iso = (d) => d.toLocaleDateString('en-CA');
const parse = (s) => new Date(`${s}T12:00:00`);
export const todayIso = () => iso(new Date());

export function remaining(sectionId, results) {
  const s = SECTIONS.find((x) => x.id === sectionId);
  return s.modules.filter((m) => !m.optional && !results[m.id]?.passed).length;
}

// Last day to study new modules for an exam: a week before it, but never before today.
function studyUntil(examDate, from) {
  const end = new Date(parse(examDate).getTime() - MOCK_DAYS * DAY);
  return end < from ? from : end;
}

// How many 15-minute sessions fit between today and a date.
function sessionsUntil(until, minutes, days, from) {
  const calendarDays = Math.max(0, Math.round((until - from) / DAY) + 1);
  return Math.floor((calendarDays * days) / 7) * (minutes / 15);
}

// Checks a plan against the exam dates. Exams are taken in date order, and all the
// work for earlier exams has to fit before them.
// Starter Dutch has no exam: it counts towards the first exam, because it comes first.
const examFor = (exams, id) => exams[id] || EXAM_SECTIONS.map((s) => exams[s.id]).sort()[0];

export function check(exams, minutes, days, results, from = parse(todayIso())) {
  const dates = [...new Set(EXAM_SECTIONS.map((s) => exams[s.id]))].sort();
  let need = 0;
  const rows = [];
  let ok = true;
  for (const d of dates) {
    const secs = SECTIONS.filter((s) => examFor(exams, s.id) === d);
    need += secs.reduce((a, s) => a + remaining(s.id, results), 0);
    const have = sessionsUntil(studyUntil(d, from), minutes, days, from);
    const short = Math.max(0, need - have);
    if (short) ok = false;
    rows.push({ date: d, sections: secs.map((s) => s.name), need, have, short });
  }
  return { ok, rows };
}

// The lightest plan that still fits: fewest minutes a week, then shorter days.
export function recommend(exams, results) {
  const combos = [];
  for (const m of MINUTE_OPTIONS) for (const d of DAY_OPTIONS) combos.push({ minutes: m, days: d, weekly: m * d });
  combos.sort((a, b) => a.weekly - b.weekly || a.minutes - b.minutes);
  return combos.find((c) => check(exams, c.minutes, c.days, results).ok) || null;
}

// Today's modules: each 15-minute slot goes to the exam that is most behind,
// judged by modules left against the sessions left before that exam.
export function todaysSlots(plan, results, from = parse(todayIso())) {
  const slots = plan.minutes / 15;
  const left = Object.fromEntries(SECTIONS.map((s) => [s.id, remaining(s.id, results)]));
  const picks = [];
  for (let i = 0; i < slots; i++) {
    let best = null, bestScore = -1;
    for (const s of SECTIONS) {
      if (!left[s.id]) continue;
      const next = s.modules.filter((m) => !results[m.id]?.passed)[picks.filter((p) => p === s.id).length];
      if (!next || !AVAILABLE.has(next.id)) continue;
      const have = Math.max(1, sessionsUntil(studyUntil(examFor(plan.exams, s.id), from), plan.minutes, plan.days, from));
      const score = s.exam === false ? Infinity : left[s.id] / have; // Starter Dutch always goes first
      if (score > bestScore) { best = s.id; bestScore = score; }
    }
    if (!best) break;
    picks.push(best);
    left[best] -= 1;
  }
  return picks;
}

// Is today inside a mock-exam week for any exam?
export function mockWeek(plan, from = parse(todayIso())) {
  return EXAM_SECTIONS.filter((s) => {
    const exam = parse(plan.exams[s.id]);
    return from <= exam && from >= new Date(exam.getTime() - MOCK_DAYS * DAY);
  }).map((s) => s.name);
}

export function weekStart(d = new Date()) {
  const x = new Date(d);
  x.setDate(x.getDate() - ((x.getDay() + 6) % 7)); // Monday
  return iso(x);
}
