# Russian for Kept: translation kit

Working files for the Russian web catalogue. The code and the catalogue itself are on the
`ru-language` branch. This branch is only for the work and never goes into a pull request to Kept.

| File | What it is |
|---|---|
| `GLOSSARY.md` | Agreed terms and style. **Read it first.** |
| `PROGRESS.md` | What is done, choices made in each batch, what is still open |
| `batch-NN.json` | The English messages, about 280 per batch |
| `tr-NN.txt` | The Russian, one `index\|translation` per line |
| `out-NN.json` | The same, keyed by message (made by `tr2out.mjs`) |
| `review-NN.md` | English and Russian side by side, for review |

All 28 batches are translated and reviewed: 7,438 messages. The web app's pull request is
[keptinventory/kept#793](https://github.com/keptinventory/kept/pull/793).

Still in English for a Russian reader: emails, reminders, PDF reports, the Home Assistant app and
the docs. Use the terms in `GLOSSARY.md` there too, so every part of Kept says the same.

## Set up

```sh
git clone -b ru-language https://github.com/SmileyDrag0n/kept.git
cd kept
git worktree add .tmp/ru ru-translation-kit
```

The scripts expect to be in `.tmp/ru` and to be run from the repo root. They need Node and nothing
else.

## Translate a batch

How the web batches were done, and how a later one would be:

1. Say which batch you are taking, so nobody else does it too.
2. Read it: `node .tmp/ru/show.mjs 27`, or part of it: `node .tmp/ru/show.mjs 27 0-140`.
3. Write `.tmp/ru/tr-27.txt`: every index once, for example `0|Сохранить`.
4. Check it: `node .tmp/ru/tr2out.mjs 27`, which stops at a missing or repeated index, then
   `node .tmp/ru/review.mjs 27` for the side-by-side table.
5. Send `tr-27.txt`, `out-27.json` and `review-27.md` as a pull request to `ru-translation-kit` on
   this fork, and list the terms you were unsure of.

Please don't edit `messages.po` or `GLOSSARY.md` in a batch: one person merges reviewed batches and
adds new terms, so the two never conflict.

## The rules that matter most

- Keep `{placeholders}`, `<0>tags</0>` and `select` branches exactly as they are.
- Plurals always have `one`, `few`, `many` and `other`. `one` is also 21, 31 and 101, so it keeps
  `#`; a form for exactly one, in words, goes in `=1`.
- вы in lowercase; an infinitive on buttons, an imperative inside sentences; «ёлочки»; ё wherever it
  belongs.
- `{name}` stays in the nominative. Keep it short: nothing should be cut off on a phone.
