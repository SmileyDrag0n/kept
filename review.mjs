// review-NN.md: English → Russian side by side, with the source file, for reviewing a batch.
import { readFileSync, writeFileSync } from 'node:fs';
const nn = process.argv[2];
const { areas, messages } = JSON.parse(readFileSync(`.tmp/ru/batch-${nn}.json`, 'utf8'));
const out = JSON.parse(readFileSync(`.tmp/ru/out-${nn}.json`, 'utf8'));
const cell = (s) => s.replace(/\|/g, '\\|');
const rows = messages.map((m, i) => `| ${i} | ${cell(m.context ? `[${m.context}] ${m.msgid}` : m.msgid)} | ${cell(out[m.key] ?? '')} | ${m.files[0].replace('src/', '')} |`);
writeFileSync(`.tmp/ru/review-${nn}.md`, `# Batch ${nn} review (${areas[0]} … ${areas.at(-1)})\n\nEdit \`tr-${nn}.txt\` (index|Russian), then \`node .tmp/ru/tr2out.mjs ${nn} && node .tmp/ru/po.mjs merge ${nn}\`.\n\n| # | English | Russian | File |\n|---|---|---|---|\n${rows.join('\n')}\n`);
console.log(`review-${nn}.md`);
