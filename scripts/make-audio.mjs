// Turns every Dutch line in content/modules/*.json into an mp3 with an Azure
// neural voice, and writes audio/manifest.json so the app can find them.
// Only lines without an mp3 yet are sent to Azure, so re-runs are cheap.
//
// Needs AZURE_SPEECH_KEY and AZURE_SPEECH_REGION (set as GitHub secrets).
// Run: node scripts/make-audio.mjs
import { readFileSync, writeFileSync, readdirSync, existsSync, mkdirSync } from 'node:fs';
import { createHash } from 'node:crypto';

const KEY = process.env.AZURE_SPEECH_KEY;
const REGION = process.env.AZURE_SPEECH_REGION || 'westeurope';
const VOICES = { f: 'nl-NL-FennaNeural', m: 'nl-NL-MaartenNeural' };

export function lines(mod) {
  const out = [];
  const add = (text, voice = 'f', slow = false) => { if (text) out.push({ text, voice, slow }); };
  for (const t of mod.tutorial || []) for (const e of [...(t.examples || []), ...(t.watch || []).flatMap((w) => w.examples)]) add(e.nl, 'f', true);
  for (const p of mod.practice || []) for (const it of p.items || []) { add(it.say, it.voice, true); add(it.word, 'f', true); }
  for (const w of mod.words || []) add(w.nl, 'f', true);
  for (const q of mod.quiz?.pool || []) add(q.scene, q.voice);
  return out;
}

export const keyOf = (l) => `${l.voice}|${l.text}`;
const fileOf = (l) => `${createHash('sha1').update(`${VOICES[l.voice]}|${l.slow}|${l.text}`).digest('hex').slice(0, 16)}.mp3`;
const xml = (s) => s.replace(/[<>&'"]/g, (c) => ({ '<': '&lt;', '>': '&gt;', '&': '&amp;', "'": '&apos;', '"': '&quot;' })[c]);

async function synth(l) {
  const ssml = `<speak version="1.0" xml:lang="nl-NL"><voice name="${VOICES[l.voice]}"><prosody rate="${l.slow ? '-15%' : '-5%'}">${xml(l.text)}</prosody></voice></speak>`;
  for (let attempt = 1; attempt <= 4; attempt++) {
    const r = await fetch(`https://${REGION}.tts.speech.microsoft.com/cognitiveservices/v1`, {
      method: 'POST',
      headers: {
        'Ocp-Apim-Subscription-Key': KEY,
        'Content-Type': 'application/ssml+xml',
        'X-Microsoft-OutputFormat': 'audio-24khz-48kbitrate-mono-mp3',
        'User-Agent': 'dutch-a2-prep',
      },
      body: ssml,
    });
    if (r.ok) return Buffer.from(await r.arrayBuffer());
    if (r.status === 429 || r.status >= 500) { await new Promise((res) => setTimeout(res, 2000 * attempt)); continue; }
    throw new Error(`Azure TTS ${r.status}: ${await r.text()}`);
  }
  throw new Error('Azure TTS kept failing');
}

async function main() {
  if (!KEY) { console.log('AZURE_SPEECH_KEY is not set; skipping audio.'); return; }
  mkdirSync('audio', { recursive: true });
  const manifestPath = 'audio/manifest.json';
  const old = existsSync(manifestPath) ? JSON.parse(readFileSync(manifestPath, 'utf8')) : {};
  const manifest = {};
  let made = 0;
  for (const f of readdirSync('content/modules').filter((x) => x.endsWith('.json')).sort()) {
    const mod = JSON.parse(readFileSync(`content/modules/${f}`, 'utf8'));
    for (const l of lines(mod)) {
      const file = fileOf(l);
      manifest[keyOf(l)] = file;
      if (!existsSync(`audio/${file}`)) {
        writeFileSync(`audio/${file}`, await synth(l));
        made += 1;
      }
    }
  }
  writeFileSync(manifestPath, JSON.stringify(manifest, null, 0) + '\n');
  console.log(`Audio: ${made} new file(s), ${Object.keys(manifest).length} line(s) in total (was ${Object.keys(old).length}).`);
}

import { pathToFileURL } from 'node:url';
if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) main().catch((e) => { console.error(e.message); process.exit(1); });
