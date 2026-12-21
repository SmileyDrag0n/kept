// tr-NN.txt ("index|msgstr" per line) → out-NN.json ({ key: msgstr }), checked against batch-NN.json.
import { readFileSync, writeFileSync } from 'node:fs';
const nn = process.argv[2];
const { messages } = JSON.parse(readFileSync(`.tmp/ru/batch-${nn}.json`, 'utf8'));
const lines = readFileSync(`.tmp/ru/tr-${nn}.txt`, 'utf8').split(/\r?\n/).filter((l) => l.trim());
const out = {};
const seen = new Set();
for (const line of lines) {
  const at = line.indexOf('|');
  const i = Number(line.slice(0, at));
  const text = line.slice(at + 1);
  if (!Number.isInteger(i) || !messages[i]) throw new Error(`bad index: ${line}`);
  if (seen.has(i)) throw new Error(`index twice: ${i}`);
  if (!text.trim()) throw new Error(`empty: ${i}`);
  seen.add(i);
  out[messages[i].key] = text;
}
const missing = messages.map((_, i) => i).filter((i) => !seen.has(i));
if (missing.length) throw new Error(`missing indexes: ${missing.join(', ')}`);
writeFileSync(`.tmp/ru/out-${nn}.json`, `${JSON.stringify(out, null, 1)}\n`);
console.log(`out-${nn}.json: ${Object.keys(out).length} messages`);
