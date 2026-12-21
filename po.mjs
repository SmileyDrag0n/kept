#!/usr/bin/env node
// Russian catalogue tooling (git-ignored, in .tmp/ru). Run from the repo root:
//   node .tmp/ru/po.mjs build          ru/messages.po from en/messages.po; keeps Russian already written
//   node .tmp/ru/po.mjs batches        .tmp/ru/batch-NN.json, ~280 messages each, by source directory
//   node .tmp/ru/po.mjs merge NN       .tmp/ru/out-NN.json ({ key: msgstr }) into ru/messages.po, then check-i18n
//   node .tmp/ru/po.mjs status         how many are written, per batch
// A message's key is its msgid, or `msgctxt\u0004msgid` when it has a context.
import { execFileSync } from 'node:child_process';
import { existsSync, readdirSync, readFileSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';

const LOCALES = 'apps/web/src/locales';
const EN = join(LOCALES, 'en/messages.po');
const UK = join(LOCALES, 'uk/messages.po');
const RU = join(LOCALES, 'ru/messages.po');
const TMP = '.tmp/ru';
const BATCH = 280;

const unescape = (s) =>
  s.replace(/\\(["\\nt])/g, (_, c) => ({ n: '\n', t: '\t', '"': '"', '\\': '\\' })[c]);
const escape = (s) =>
  s.replace(/\\/g, '\\\\').replace(/"/g, '\\"').replace(/\n/g, '\\n').replace(/\t/g, '\\t');

/** Entries in file order: { lines (everything but msgstr), key, msgctxt, msgid, msgstr, notes, refs }. */
function parse(path) {
  const text = readFileSync(path, 'utf8');
  const blocks = text.replace(/\n+$/, '').split(/\n\n/);
  return blocks.map((block, i) => {
    const lines = block.split('\n');
    const e = { lines, notes: [], refs: [], msgctxt: null, msgid: null, msgstr: null, header: i === 0 };
    for (const line of lines) {
      let m;
      if ((m = /^msgctxt "(.*)"$/.exec(line))) e.msgctxt = unescape(m[1]);
      else if ((m = /^msgid "(.*)"$/.exec(line))) e.msgid = unescape(m[1]);
      else if ((m = /^msgstr "(.*)"$/.exec(line))) e.msgstr = unescape(m[1]);
      else if (line.startsWith('#. ')) e.notes.push(line.slice(3));
      else if (line.startsWith('#: ')) e.refs.push(line.slice(3));
    }
    e.key = e.msgctxt === null ? e.msgid : `${e.msgctxt}\u0004${e.msgid}`;
    return e;
  });
}

function write(path, entries) {
  const out = entries.map((e) =>
    e.lines.map((l) => (l.startsWith('msgstr ') && !e.header ? `msgstr "${escape(e.msgstr)}"` : l)).join('\n'),
  );
  writeFileSync(path, `${out.join('\n\n')}\n`, { encoding: 'utf8' });
}

const ICU_BRANCHING = /\{\s*\w+\s*,\s*(plural|select|selectordinal)\s*,/;

function build() {
  const en = parse(EN);
  const have = existsSync(RU) ? new Map(parse(RU).map((e) => [e.key, e.msgstr])) : new Map();
  const ru = en.map((e) => {
    if (e.header) return { ...e, lines: e.lines.map((l) => l.replace('"Language: en\\n"', '"Language: ru\\n"')) };
    return { ...e, msgstr: have.get(e.key) ?? '' };
  });
  write(RU, ru);
  const written = ru.filter((e) => !e.header && e.msgstr).length;
  console.log(`${RU}: ${ru.length - 1} messages, ${written} written`);
}

function batches() {
  const en = parse(EN).filter((e) => !e.header);
  const uk = new Map(parse(UK).map((e) => [e.key, e.msgstr]));
  const groups = new Map();
  for (const e of en) {
    const dir = dirname(e.refs[0] ?? 'src/(none)');
    if (!groups.has(dir)) groups.set(dir, []);
    groups.get(dir).push(e);
  }
  const dirs = [...groups.keys()].sort();
  const out = [];
  let cur = [];
  for (const dir of dirs) {
    for (const e of groups.get(dir)) {
      if (cur.length >= BATCH) {
        out.push(cur);
        cur = [];
      }
      cur.push(e);
    }
    // Close a batch at a directory boundary once it is reasonably full.
    if (cur.length >= BATCH - 30) {
      out.push(cur);
      cur = [];
    }
  }
  if (cur.length) out.push(cur);
  out.forEach((list, i) => {
    const nn = String(i + 1).padStart(2, '0');
    const messages = list.map((e) => ({
      key: e.key,
      ...(e.msgctxt !== null ? { context: e.msgctxt } : {}),
      msgid: e.msgid,
      ...(e.notes.length ? { notes: e.notes } : {}),
      files: e.refs,
      ...(ICU_BRANCHING.test(e.msgid) ? { ukStructure: uk.get(e.key) } : {}),
    }));
    const areas = [...new Set(list.map((e) => dirname(e.refs[0] ?? '')))];
    writeFileSync(join(TMP, `batch-${nn}.json`), `${JSON.stringify({ batch: nn, areas, messages }, null, 1)}\n`);
  });
  console.log(`${out.length} batches: ${out.map((b) => b.length).join(', ')}`);
}

function merge(nn) {
  const path = join(TMP, `out-${nn}.json`);
  const got = JSON.parse(readFileSync(path, 'utf8'));
  const ru = parse(RU);
  const byKey = new Map(ru.map((e) => [e.key, e]));
  const unknown = Object.keys(got).filter((k) => !byKey.has(k));
  if (unknown.length) {
    console.error(`unknown keys in ${path}:\n${unknown.join('\n')}`);
    process.exit(1);
  }
  for (const [k, v] of Object.entries(got)) byKey.get(k).msgstr = v;
  write(RU, ru);
  console.log(`merged ${Object.keys(got).length} into ${RU}`);
  try {
    execFileSync('node', ['scripts/check-i18n.mjs'], { stdio: 'inherit' });
  } catch {
    process.exitCode = 1;
  }
}

function status() {
  const ru = new Map(parse(RU).map((e) => [e.key, e.msgstr]));
  for (const f of readdirSync(TMP).filter((f) => /^batch-\d+\.json$/.test(f)).sort()) {
    const { batch, areas, messages } = JSON.parse(readFileSync(join(TMP, f), 'utf8'));
    const done = messages.filter((m) => ru.get(m.key)).length;
    console.log(`batch ${batch}: ${done}/${messages.length}  ${areas[0]} … ${areas.at(-1)}`);
  }
}

const [cmd, arg] = process.argv.slice(2);
const commands = { build, batches, merge: () => merge(arg), status };
if (commands[cmd]) commands[cmd]();
else console.log('build | batches | merge NN | status');
