// Word frequencies across the English msgids (placeholders and tags stripped), for the glossary.
import { readFileSync } from 'node:fs';
const po = readFileSync('apps/web/src/locales/en/messages.po', 'utf8');
const ids = [...po.matchAll(/^msgid "(.*)"$/gm)].map((m) => m[1]).filter(Boolean);
const stop = new Set('the a an and or of to in on for is it this that with be are was you your as at by from not no can it’s its if we our they them their there has have had will one all any more when what which who how than then so but do does into out up off only also each every other some new isn’t don’t can’t won’t here these those still just about after before over again once yet both may might should would could been being his her he she i me my us'.split(' '));
const count = new Map();
for (const id of ids) {
  const text = id.replace(/\{[^{}]*\}/g, ' ').replace(/<\/?\d+\/?>/g, ' ').toLowerCase();
  for (const w of text.match(/[a-z][a-z’'-]+/g) ?? []) {
    if (stop.has(w) || w.length < 3) continue;
    count.set(w, (count.get(w) ?? 0) + 1);
  }
}
const top = [...count].sort((a, b) => b[1] - a[1]).slice(0, Number(process.argv[2] ?? 300));
console.log(top.map(([w, n]) => `${w} ${n}`).join('\n'));
