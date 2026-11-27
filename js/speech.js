// Pronunciation check using the phone's Dutch speech recognition.
// It listens once and reports whether the target word was recognised.

const Recognition = window.SpeechRecognition || window.webkitSpeechRecognition;
export const available = !!Recognition;

const norm = (s) => s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/[^a-z\s]/g, '').trim();

export function check(target, timeoutMs = 6000) {
  return new Promise((resolve) => {
    if (!Recognition) return resolve({ ok: false, heard: '', error: 'unsupported' });
    const rec = new Recognition();
    rec.lang = 'nl-NL';
    rec.interimResults = false;
    rec.maxAlternatives = 5;
    let done = false;
    const finish = (r) => { if (!done) { done = true; try { rec.stop(); } catch {} resolve(r); } };
    rec.onresult = (e) => {
      const alts = Array.from(e.results[0] || []).map((a) => a.transcript);
      const want = norm(target);
      const ok = alts.some((a) => norm(a).split(/\s+/).includes(want) || norm(a) === want);
      finish({ ok, heard: alts[0] || '' });
    };
    rec.onerror = (e) => finish({ ok: false, heard: '', error: e.error });
    rec.onend = () => finish({ ok: false, heard: '', error: 'no-speech' });
    setTimeout(() => finish({ ok: false, heard: '', error: 'timeout' }), timeoutMs);
    rec.start();
  });
}
