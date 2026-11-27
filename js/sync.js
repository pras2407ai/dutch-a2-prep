// Talks to Supabase over its REST API (no library needed).
import { SUPABASE_URL, SUPABASE_KEY } from './config.js';
import * as store from './store.js';

export const enabled = () => !!(SUPABASE_URL && SUPABASE_KEY);

function headers() {
  return { apikey: SUPABASE_KEY, Authorization: `Bearer ${SUPABASE_KEY}`, 'Content-Type': 'application/json' };
}

async function rpc(fn, body) {
  const r = await fetch(`${SUPABASE_URL}/rest/v1/rpc/${fn}`, { method: 'POST', headers: headers(), body: JSON.stringify(body) });
  if (!r.ok) throw new Error(`${fn} failed: ${r.status}`);
  return r.json();
}

export async function checkCode(code) {
  if (!enabled()) return true;
  return rpc('check_code', { p_code: code });
}

// Send queued quiz results. Safe to call often; does nothing offline.
export async function flush() {
  const { learner, code } = store.get();
  if (!enabled() || !learner || !code || !navigator.onLine) return;
  const queue = store.takeQueue();
  let sent = 0;
  try {
    for (const q of queue) {
      await rpc('record_result', { p_code: code, p_learner: learner, p_module: q.module, p_score: q.score, p_passed: q.passed, p_day: q.day });
      sent += 1;
    }
  } finally {
    if (sent) store.dropFromQueue(sent);
  }
}

// Everyone's results, shaped like the local store: { PD: { results, days }, CM: {...} }
export async function board() {
  if (!enabled()) return null;
  const get = (path) => fetch(`${SUPABASE_URL}/rest/v1/${path}`, { headers: headers() }).then((r) => {
    if (!r.ok) throw new Error(`board failed: ${r.status}`);
    return r.json();
  });
  const [results, days] = await Promise.all([
    get('results?select=learner,module_id,best_score,passed,attempts,updated_at'),
    get('study_days?select=learner,day'),
  ]);
  const out = {};
  for (const r of results) {
    out[r.learner] ??= { results: {}, days: [] };
    out[r.learner].results[r.module_id] = { best: r.best_score, passed: r.passed, attempts: r.attempts, at: r.updated_at };
  }
  for (const d of days) {
    out[d.learner] ??= { results: {}, days: [] };
    out[d.learner].days.push(d.day);
  }
  return out;
}
