// Compact view of a batch: index, context, msgid, placeholder notes, first file, uk structure.
import { readFileSync } from 'node:fs';
const { messages } = JSON.parse(readFileSync(`.tmp/ru/batch-${process.argv[2]}.json`, 'utf8'));
const [from, to] = (process.argv[3] ?? `0-${messages.length}`).split('-').map(Number);
messages.slice(from, to).forEach((m, i) => {
  const n = from + i;
  const f = m.files[0].replace(/^src\//, '');
  const notes = (m.notes ?? []).map((x) => x.replace(/^placeholder /, '')).join('; ');
  console.log(`${n}|${m.context ? `[${m.context}] ` : ''}${m.msgid}  ‹${f}${m.files.length > 1 ? ` +${m.files.length - 1}` : ''}${notes ? `; ${notes}` : ''}›${m.ukStructure ? `\n   uk: ${m.ukStructure}` : ''}`);
});
