// Shape check of the ru catalogue alone: placeholders, tags, plural counts, `one` keeps `#`.
import { readFileSync } from 'node:fs';
import { pathToFileURL } from 'node:url';
const { shapeProblems } = await import(pathToFileURL('scripts/check-i18n.mjs').href);
const parse = (l) => {
  const po = readFileSync(`apps/web/src/locales/${l}/messages.po`, 'utf8');
  const out = new Map();
  for (const m of po.matchAll(/(?:^msgctxt "(.*)"\n)?^msgid "(.*)"\nmsgstr "(.*)"$/gm)) {
    const un = (s) => s.replace(/\\(["\\nt])/g, (_, c) => ({ n: '\n', t: '\t', '"': '"', '\\': '\\' })[c]);
    out.set(m[1] ? `${un(m[1])}\u0004${un(m[2])}` : un(m[2]), un(m[3]));
  }
  return out;
};
const en = parse('en');
const ru = parse('ru');
const extracted = new Map([...en].filter(([k]) => k).map(([k]) => [k, { message: k.split('\u0004').at(-1) }]));
const p = shapeProblems(extracted, { en: {}, ru: Object.fromEntries([...ru].filter(([, v]) => v)) }).ru;
console.log(p.length ? p : 'ru: no shape problems');
// Typography the house style asks for.
for (const [k, v] of ru) {
  if (!v) continue;
  const id = k.split('\u0004').at(-1);
  const why = [];
  if (/[“”]/.test(v)) why.push('curly quotes, want «»');
  if (/ - /.test(v)) why.push('hyphen as dash');
  if (/\.\.\./.test(v) && !/\.\.\./.test(id)) why.push('three dots, want …');
  if (/(^|[^а-яё])(еще|все равно|ее)([^а-яё]|$)/i.test(v)) why.push('missing ё?');
  if (why.length) console.log(`${why.join(', ')}: ${id} → ${v}`);
}
