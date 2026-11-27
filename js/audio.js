// Plays Dutch audio. Recorded files (audio/<name>.mp3, made with a natural AI
// voice and cached for offline use) are used when present. Until they exist,
// the phone's own Dutch voice reads the text so every screen still works.

let current = null;
let manifest = null;

// audio/manifest.json maps "voice|text" to an mp3 made by scripts/make-audio.mjs.
async function getManifest() {
  if (manifest) return manifest;
  try {
    const r = await fetch('audio/manifest.json', { cache: 'no-cache' });
    manifest = r.ok ? await r.json() : {};
  } catch { manifest = {}; }
  return manifest;
}

async function fileFor(item) {
  if (item.audio) return item.audio;
  return (await getManifest())[`${item.voice || 'f'}|${item.text}`] || null;
}

// Download a module's audio ahead of time, so it plays offline later.
export async function prefetch(items) {
  const files = new Set();
  for (const it of items) { const f = await fileFor(it); if (f) files.add(f); }
  await Promise.all([...files].map((f) => fetch(`audio/${f}`).catch(() => {})));
}

function pickVoice() {
  const voices = speechSynthesis.getVoices().filter((v) => v.lang?.toLowerCase().startsWith('nl'));
  const rank = (v) => (/premium|enhanced|neural|natural/i.test(v.name) ? 0 : 1) + (v.lang === 'nl-NL' ? 0 : 0.5);
  return voices.sort((a, b) => rank(a) - rank(b))[0] || null;
}

function speak(text, rate = 0.9) {
  return new Promise((resolve) => {
    if (!('speechSynthesis' in window)) return resolve();
    speechSynthesis.cancel();
    const u = new SpeechSynthesisUtterance(text);
    u.lang = 'nl-NL';
    u.rate = rate;
    const v = pickVoice();
    if (v) u.voice = v;
    u.onend = resolve;
    u.onerror = resolve;
    speechSynthesis.speak(u);
  });
}

export function stop() {
  if (current) { current.pause(); current = null; }
  if ('speechSynthesis' in window) speechSynthesis.cancel();
}

// item: { text, voice?: 'f' | 'm', audio? }  audio is a file name inside audio/
export async function play(item, { slow = false } = {}) {
  stop();
  const file = await fileFor(item);
  if (file) {
    try {
      const a = new Audio(`audio/${file}`);
      a.playbackRate = slow ? 0.8 : 1;
      current = a;
      await a.play();
      await new Promise((res) => { a.onended = res; a.onerror = res; });
      return;
    } catch { /* fall back to the phone's voice */ }
  }
  await speak(item.text, slow ? 0.7 : 0.9);
}

if ('speechSynthesis' in window) speechSynthesis.getVoices(); // warm up the voice list on iOS
