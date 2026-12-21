// Show en msgid → uk msgstr for short messages matching a word (glossary reference).
import { readFileSync } from 'node:fs';
const read = (l) => {
  const po = readFileSync(`apps/web/src/locales/${l}/messages.po`, 'utf8');
  return [...po.matchAll(/(?:^msgctxt "(.*)"\n)?^msgid "(.*)"\nmsgstr "(.*)"$/gm)].map((m) => ({ ctx: m[1], id: m[2], str: m[3] }));
};
const uk = read('uk');
const max = Number(process.env.MAX ?? 40);
for (const word of process.argv.slice(2)) {
  const re = new RegExp(`\\b${word}`, 'i');
  const hits = uk.filter((e) => re.test(e.id)).sort((a, b) => a.id.length - b.id.length).slice(0, Number(process.env.N ?? 6));
  console.log(`## ${word}`);
  for (const h of hits) console.log(`  ${h.ctx ? `[${h.ctx}] ` : ''}${h.id.slice(0, max)}  →  ${h.str.slice(0, max + 20)}`);
}
