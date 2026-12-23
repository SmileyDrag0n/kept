# ru web PR: progress

Branch `ru-language`, on upstream `main` bc38529f (2026-12-22, Polish included). Tools need Node
and run from the repo root.

## Step 1: wiring (done, committed on `ru-language`)

`APP_LOCALES` (`packages/shared/src/app-locales.ts`) is the app's language list, ru included. Mail,
reminders and PDFs have no Russian yet and are written in English. `builtin-names.ts` has `ru`
optional until its names are written. The server's database tests have not been run locally.

Expected red until the catalogue is translated: `ru-plurals.test.ts`, `separator.test.ts` (ru, the
label maker lines), `check-i18n-extract.test.mjs` (ru: every msgstr written), `check-i18n` in
`pnpm lint`.

**Units:** kWh is «кВт-ч», with a hyphen (decided 2026-12-22). `separator.test.ts` and
`catalogue-words.test.ts` allow no middle dot in any catalogue; Ukrainian writes «кВт-год».

## Russian text owed after the glossary (each its own commit, reviewed)

- `builtin-names.ts`: a ru name for every built-in type and field; make `ru` required; add `ru`
  to `MORE` in `builtin-names.test.ts`.
- `assistant/select.ts` (+ test): `Lang` gains ru, Russian topic keywords, ru in the
  at-word-start list.
- `catalogue-words.test.ts`: a ru row for 'Table' / 'Manual link' (glossary terms).

## Wordings the plurals test already fixes (confirm in their batch)

- `{0, plural, =0 {Not opened yet} one {Opened once} other {Opened # times}}` →
  `{0, plural, =0 {Ещё не открывали} =1 {Открыто один раз} one {Открыто # раз} few {Открыто # раза} many {Открыто # раз} other {Открыто # раза}}`
- `{0, plural, one {Every month} other {Every # months}}` →
  `{0, plural, =1 {Ежемесячно} one {Каждые # месяц} few {Каждые # месяца} many {Каждые # месяцев} other {Каждые # месяца}}`
  (uncertain: «Каждые 21 месяц» vs «Каждый 21 месяц»; chose the plural form, usual with numerals)

## Step 3 tooling (ready)

`node .tmp/ru/po.mjs build | merge NN | status`. 28 batches (`batch-01.json` … `batch-28.json`, ~280
each, by source directory). Batch 28 is the 115 messages upstream added after the first split; the
10 it removed are gone from batches 12 to 25. Don't run `batches` again: it would renumber them.

## Step 2: glossary

GLOSSARY.md APPROVED 2026-12-10 (all open choices settled). Helpers: `terms.mjs` (word counts),
`pair.mjs <word>` (en → uk for short messages).

## Batches

Per batch: `node .tmp/ru/show.mjs NN [from-to]` to read; write `tr-NN.txt` (index|Russian);
`node .tmp/ru/tr2out.mjs NN && node .tmp/ru/po.mjs merge NN`; `node .tmp/ru/shape.mjs`
(shapes, `one` keeps #, «», —, …, ё); `node .tmp/ru/review.mjs NN` → `review-NN.md` for the
reviewer. Then stop.

### Batch 01: src/assistant + src/components (top level). APPROVED 2026-12-10

Review change: Needs a connection → «Нужен интернет» (offline). Terms below now in GLOSSARY.

280/280. Shape check clean. Uncertain, for the reviewer:
- **rack → «стойка»** (19-inch equipment rack: U positions, half depth), not «стеллаж».
  Glossary change proposed: стойка = equipment rack, стеллаж = shelving unit.
- **thread → «беседа»** (assistant conversations). New term.
- **Activity → «Журнал»** (the undo/audit feed). New term.
- **Counts → «Подсчёты»**, Box checks → «Проверка коробок». New terms.
- **email → «почта»** («Изменить почту», «адрес почты»). New term.
- **Name → «Название»**: one msgid shared by 39 files, some about people (members, borrow
  sheet). «Имя» would fit those, «Название» the rest.
- **From / To → «От» / «До»**: shared by date, time and currency pickers and the assistant's
  move card.
- **Provider → «Провайдер»**: shared by the AI provider and the warranty provider.
- **Seen it → «Видели»** (assistant verb: mark a thing seen). Avoids a gendered past.
- `{width}-inch` → `{width}″` (rack width), avoiding дюйм/дюйма/дюймов after a number.
- Person placeholders kept out of gendered past tenses: «Изменено с тех пор: <0>{0}</0>»,
  «… уже перемещено (<1>{by}</1>)», «Кто одолжил», «Кому одолжено», «Включить может {who}.»
- `{days} days` with no plural → «{days} дн.».
- Mark done → «Отметить выполненным» (20 chars, longest button here).

### Batch 02: src/components (top level, cont.) + components/admin (OIDC, embeddings). APPROVED 2026-12-10

No review changes. Terms below now in GLOSSARY.

280/280. Shape check clean. Uncertain, for the reviewer:
- **Two-factor: «2FA» in buttons, headings and states** («Включить 2FA», «Выключить 2FA?»,
  «2FA выключена»), the full «двухфакторная аутентификация» in sentences. The full term is 28
  characters, and buttons would run to 38.
- **Link / Unlink a sign-in → «Привязать» / «Отвязать»**; "Not linked" → «Не привязано».
- **Leave {name} → «Покинуть локацию {name}»**: the noun keeps the name in the nominative.
- Paperwork → «Документы»; Insights → «Аналитика»; Highlights → «Новинки»; Main (sidebar
  group) → «Главное»; Tracking (sidebar group) → «Учёт»; Email-in → «Приём почты».
- Presets quoted as «Основное» (Essentials) and «Дом» (Household): the preset names themselves
  come in a later batch; keep them identical.
- "Suggest where I am" (setting name, quoted in 211) → «Подсказывать, где я»: check against the
  setting's own msgid when its batch comes.
- Theme: Light / Dark / System → «Светлая» / «Тёмная» / «Как в системе»; units Metric /
  Imperial → «Метрические» / «Имперские».
- Location position (GPS) → «координаты» («Удалить координаты»); "Use where I am now" →
  «Определить, где я».
- I've saved them (backup codes) → «Коды сохранены» (avoids «сохранил(а)»).
- Admin OIDC: Issuer → «Издатель (issuer)»; Callback URL / Redirect URI kept in English;
  embeddings → «эмбеддинги»; MCP endpoint → «Адрес MCP».
- Paths quoted in text ("Settings → AI → Advanced") written as «Настройки → ИИ → Дополнительно»:
  confirm against those tabs' msgids when their batch comes.

### Batch 03: components/admin (embeddings, end) + agenda + ai (usage, costs, keys). APPROVED 2026-12-10

Review change: Cut off → «Ответ неполный». Kept stays masculine. Terms below now in GLOSSARY.

280/280. Shape check clean. Uncertain, for the reviewer:
- **AI call → «вызов»** (# вызов ИИ / вызова / вызовов); the request it belongs to stays
  «запрос» («попытка {0} запроса»).
- **cap and limit → «лимит»** (cap on money: «лимит расходов»; on tokens: «лимит токенов»);
  budget → «бюджет»; the provider's price listing → «прайс-лист»; price table → «таблица цен».
- **AI usage → «Расход ИИ»** (tab/heading), «Мой расход ИИ».
- Reasoning effort High / Medium / Low / Minimal → «Высокий / Средний / Низкий / Минимальный».
- Warranty kinds: Maker's / Store / Extended / Card cover / Insurance cover → «Гарантия
  производителя / магазина», «Расширенная гарантия», «Защита по карте», «Страховое покрытие».
- Agenda: Due {day} → «Срок: {day}»; Ran out → «Закончилось»; Runs out soon → «Скоро
  закончится»; Low since {day} → «Мало с {day}».
- nameplate → «табличка»; aliases → «другие названия» (as "Also called" in batch 01).
- Possessive names kept nominative: «Аккаунт: {who}», «Личный ключ: <0>{payer}</0>»,
  «… с аккаунта владельца (<1>{owner}</1>)», «ИИ здесь не работает. Поможет: {who}».
- Outcome "OK" → «Успешно»; "Cut off" → «Обрезано»; "Invalid answer" → «Неверный ответ».
- `"Test connection"` (quoted button name) → «Проверить подключение»: keep the button's own
  msgid ("Test connection", a later batch) identical.

### Batch 04: components/ai (end) + boxcheck + capture (start). APPROVED 2026-12-10

No review changes; режим «Вещь» confirmed. Terms below now in GLOSSARY.

280/280. Shape check clean. Uncertain, for the reviewer:
- **Box check status "not here" → «нет на месте»**, "seen" → «на месте», "ticked" → «отмечено».
  Counts as «Нет на месте: #», «На месте: #» (no gender agreement with the count).
- **Capture counts as labels**: «Добавлено: #», «Синхронизировано: #»; "captured into {where}" →
  «Добавлено: # (место: {where})» to keep the place's name nominative.
- Capture batch → «серия» («Серия отменена»); draft → «черновик»; Discard → «Отбросить».
- One fewer / One more (stepper) → «Убавить» / «Прибавить».
- Who pays: "paid by {payer}" → «платит {payer}»; "homes" in key scope → «локации»
  («все локации владельца {ownerName}»).
- Outcomes: Rate-limited → «Ограничение частоты»; Timed out → «Время истекло»; Refused →
  «Отклонено»; the truncated reason → «ответ пришёл не полностью» (matches «Ответ неполный»).
- Reasoning effort → «Глубина рассуждений»; Re-run extraction → «Распознать заново».
- Try again → «Повторить» (shared msgid, 9 files).
- **Paths quoted in text**: "Admin → AI" / "Admin → Settings" → «Администрирование → ИИ / →
  Настройки»; the nav item "Admin" comes in a later batch: keep it identical. "Thing mode" →
  режим «Вещь»; section "Meters" → «Счётчики»; Inbox → «Входящие».

### Batch 05: capture (end) + charts + claims + codes + condition (start). APPROVED 2026-12-10

No review changes. Terms below now in GLOSSARY.

254/254 (batch ends at a directory boundary). Shape check clean. Uncertain, for the reviewer:
- **Condition report → «акт осмотра»** (the standard Russian term for a rental check-in or
  check-out record); walk-through → «обход»; Move-in / Move-out → «Заезд» / «Выезд».
- Condition grades Good / Fair / Poor / Damaged → «Хорошо / Средне / Плохо / Повреждено».
- Started by / Finished by {name} → «Кто начал: …» / «Кто завершил: …» (no gendered verb).
- **Claim status**: Open / In repair / Resolved / Rejected → «Открыто / В ремонте / Решено /
  Отклонено»; the item's whereabouts: Still here / Gone for repair → «Пока у меня» / «Отдано в
  ремонт»; the vendor row "At" → «Куда»; job card → «акт».
- "Warranty saved you {saved}" → «Гарантия сэкономила вам {saved}».
- **Try Kept** (the demo) → «демо Kept»: check against the "Try Kept" button when it comes.
- Shared files: Keep / Keep as → «Сохранить» / «Сохранить как».
- Shutter aria labels "Take photo: …" → «Снять: …».
- Codes: format rule → «правило формата»; pattern → «шаблон»; asset ID → «ID актива»; asset
  sticker → «инвентарная наклейка».
- "Capture" quoted as a section → «Добавить»: check against the nav item.

### Batch 06: connections + consumables + counts + device (app lock, offline) + documents (start). APPROVED 2026-12-10

No review changes. Terms below now in GLOSSARY.

280/280. Shape check clean. Uncertain, for the reviewer:
- **Revoke → «Отозвать»**; Revoked → «Отозван»; Connected apps → «Подключённые приложения»;
  Read only / Read and change → «Только чтение» / «Чтение и изменение».
- **iOS Shortcuts** in Russian iOS terms: Shortcuts app → «Быстрые команды», a Shortcut →
  «быстрая команда»; actions «Получить содержимое URL», «Запросить ввод», fields «Тело
  запроса», «Заголовки», «Текущая дата».
- **PIN → «PIN-код»**; app lock → «блокировка приложения»; Keep offline → «Хранить офлайн».
- Counts: «Не хватает: #», «Нашлось снова: #», «Новых пропаж: #»; planned count → «плановый
  подсчёт»; Counted by → «Кто считал:»; box check "by {name}" → «автор: {name}».
- Consumables: «Осталось: #»; Low / Enough → «Мало» / «Достаточно»; "Keep at least" →
  «Держать не меньше». The feature toggle "Things you run out of" is called «Расходники» here.
- Sections quoted in text: What to track → «Что отслеживать»; Scan → «Сканировать»; Settings →
  Connections → «Настройки → Подключения»: check against the nav items when they come.
- Document kinds: Contract / Inspection / Insurance / Lease / Licence → «Договор / Осмотр /
  Страховка / Аренда / Лицензия»; an expiring document → «документ со сроком»; term → «срок».
- "Ended: the account was reclaimed" → «Завершено: аккаунт возвращён владельцу».

### Batch 07: documents (end) + export + filters + fuel. APPROVED 2026-12-11

Review change: passphrase → «фраза-пароль». Vendors «Продавцы» and fill «заправка» kept. Terms below now in GLOSSARY.

279/279. Shape check clean. Uncertain, for the reviewer:
- **Saved view → «подборка»** (Сохранить подборку, Сохранённые подборки, Закреплённые
  подборки). «Представление» was the literal choice but ran to 25 characters on buttons.
- Display options → «Параметры вида»; Layout → «Раскладка»; Group → «Группировать».
- Filter operators: is any of / is none of / has all of → «любое из» / «ни одно из» / «содержит
  все».
- Filters: Borrowed → «Взятое»; Vendors → «Продавцы»; Not sure where → «Неясно где»; Waiting
  for a place → «Ждут места»; Not seen for a long time → «Давно не видели».
- Export: passphrase → «парольная фраза»; Include secrets → «Включить секреты»; with the
  inventory PDF → «с PDF-описью».
- **Fuel**: fill → «заправка», charge → «зарядка», station → «АЗС», consumption → «расход»,
  Full / Partial → «Полный бак» / «Неполная»; units л, гал, кВт-ч, л/100 км, миль/гал,
  миль/кВт-ч.
- "I missed a fill-up before this one" → «До этой была пропущена заправка» (no gendered «я
  пропустил»); "Shared with {name}, by {by}" → «Доступно: {name}, от {by}».

### Batch 08: hints (the tour) + history (audit rows, start). APPROVED 2026-12-11

No review changes. Terms below now in GLOSSARY.

280/280. Shape check clean. Also fixed batch 05 line 10: the quoted section is now «Добавление»,
the msgid "Capture" as already translated. Uncertain, for the reviewer:
- **The tour → «Экскурсия»**; tip → «подсказка»; Got it → «Понятно»; Show me → «Показать»;
  chapter → «глава»; Needs you (home tile group) → «Ждёт вас».
- Chapter titles: «Основы», «Добавление и входящие», «Вещи и места», «Поиск и этикетки»,
  «Сканирование», «Документы и гарантии», «Транспорт и топливо», «Графики и напоминания»,
  «Настройки и доступ», «Импорт и экспорт».
- Map: Pins → «Метки»; Arrange → «Расстановка»; Floors → «Этажи».
- Buttons named in hints (their own msgids come later): Accept → «Принять», Complete (schedule)
  → «Готово», Mark returned → «Отметить возврат», Start a session → «Начать сеанс», scan modes
  «Подсчёт», «Упаковать в», «Переместить в»; Scan → «Сканировать».
- **History rows** are passive with no subject («Бренд изменён», «Добавлен шаблон»); names after
  a colon. With a person: «Взято у: {person}», «Кто вернул: {person}», «Одолжено: {name}, кому:
  {person}»; "Can't undo: {who} changed it since" → «Нельзя отменить: с тех пор это меняли
  ({who})».
- Moved/Packed into {name} → «(место: {name})» / «(коробка: {name})», as in batch 04.
- Incident kinds: Broken / Burglary / Destroyed → «Сломано / Кража со взломом / Уничтожено»;
  Disposed of → «Утилизировано»; Appraisal → «Оценка»; Covered (amount) → «Покрыто».
- Schedule fields: Days of notice → «Предупредить за (дней)»; Counted from → «Отсчёт от».
- template → «шаблон» (the same word as a code pattern in batch 05; different screens).

### Batch 09: history (audit rows, middle). APPROVED 2026-12-22

No review changes. Terms below now in GLOSSARY.

280/280. Shape check clean. All history rows: passive, names after a colon. Uncertain, for the
reviewer:
- **Source collision, msgid "Kept"**: the timeline uses it for the Kept actor (automatic changes)
  and for a reading's review state "accepted". Translated as «Kept» (the product name), so the
  review state reads «Kept» in Russian too. Worth an upstream note: give the state its own
  msgid, like "Accepted".
- **Loan → «одалживание»** in event rows («Одалживание добавлено»), not «займ» (money, per the
  glossary); "Loan returned" → «Одолженное возвращено».
- Lent / Borrowed (direction) → «Одолжено» / «Взятое» (batch 07 filter); Lost by {person} →
  «Кто потерял: {person}».
- Warranty term "Lifetime" → «Пожизненная»; Position (of a location) → «Координаты»; meter Offset
  → «Смещение»; compartment → «отсек».
- Incident kinds: Fire / Flood / Loss / Other → «Пожар / Затопление / Утрата / Другое»; Police
  reference → «Номер дела в полиции»; Insurer reference → «Номер дела у страховщика».
- Valuation kinds: Estimate → «Примерная оценка», Insurer's value → «Оценка страховщика»
  (Appraisal → «Оценка», batch 08).
- Snooze → «отложить» («График отложен», «Отложено до»).
- "Put {name} on {host}" (rack gear on a host) → «Размещено: {name} → {host}».

### Batch 10: history (end) + home + import (start). APPROVED 2026-12-22

No review changes. Terms below now in GLOSSARY.

280/280. Shape check clean. Uncertain, for the reviewer:
- **Homebox item → «предмет»**, so it stays apart from Kept's «вещь»; a Homebox location is
  «локация Homebox».
- **Source collision, msgid "Value"**: the value of a thing (3 places) and the placeholder for a
  header's value in the label webhook settings. Translated «Стоимость»; wrong in the webhook
  form. Second upstream note, with "Kept" (batch 09).
- "Create your first home" / "Created a home" → «Создать первую локацию» / «Локация создана».
- Get started → «С чего начать»; Shortcuts (home) → «Быстрые действия»; Recent activity →
  «Недавнее»; All activity → «Весь журнал».
- Home tiles: «На подходе», «Истекает», «Одолжено», «Мало», «Просрочено», Uncertain → «Неясно
  где» (it opens the same filter), Long unseen → «Давно не видели», Borrowed in → «Взятое».
- iOS / Android names: «На экран «Домой»», «Поделиться», «Добавить», «Установить приложение»,
  «Добавить на главный экран», Safari on Mac «Файл › Добавить в Dock». From memory, not checked
  on a device.
- Import tiles have the number apart from the noun: "things to add" → «новая вещь / новые вещи /
  новых вещей»; "in it" → «внутри».
- "Quantity in Homebox: 0" stays English: the server writes it into the notes in English.
- Quoted, check when their msgids come: status "Sending" → «Отправляется», Money → «Деньги»,
  Contents tab → «Содержимое».


### Batch 11: import. APPROVED 2026-12-22

No review changes. Terms below now in GLOSSARY.

280/280. Shape check clean. Uncertain, for the reviewer:
- **notes → «заметки»**, as the glossary and the thing's own field say. Five import lines of
  batch 10 said «примечания» for the same field; changed to match (266, 267, 268, 270, 272).
  «Примечание» stays for a remark on something ("Imported, with a note").
- **mapping / Mapped / maps → «сопоставление» / «Сопоставлено»**.
- **Leave out → «Пропустить»**, the same word as Skip; on the starter places switch «Не импортировать».
- "Prices are in" (a label over a currency list) → «Валюта цен»; "Dates are written as" →
  «Формат дат»; "Sign in with" → «Способ входа».
- Manual link → «Ссылка на инструкцию»: settles the row owed in `catalogue-words.test.ts`.
- Notifiers (Homebox) → «Каналы уведомлений»; preset (Homebox) → «шаблон»; collection → «коллекция».
- Homebox's own menu names stay in English, as in Ukrainian and Polish.
- Unplaced area → «раздел «Без места»».
- Quoted, check when their msgids come: «Валюты» (Admin → Currencies).
- Length, to look at on a phone in step 4: "Keep 0 or archive" → «Оставить 0 или в архив», one of three
  segments.

### Batch 12: import (end) + inbox (start). APPROVED 2026-12-22

One review change (Mark # seen). Terms below now in GLOSSARY.

279/279. Shape check clean. Uncertain, for the reviewer:
- **{shop} receipt → «Чек: {shop}»**; "Accepted / Discarded / Moved {name}" → «Принято: …»,
  «Отброшено: …», «Перемещено: …».
- **link a receipt line → «привязать строку»**, a link → «привязка»: "2 lines to link" → «Строк к
  привязке: 2».
- **Label claims → «Привязки этикеток»**; already claimed → «уже привязана»; pending ID → «временный ID».
- **Merge → «Объединить»**, Split → «Разделить»; "Merge into {name}" → «Объединить с «{name}»».
- **doesn't fit → «не сходится»** (readings); "couldn't apply" → «не применилось».
- **Reject → «Отклонить»**, Discard → «Отбросить», Dismiss → «Скрыть».
- Everyone's / Mine → «Все» / «Мои».
- **Mark # seen → «Отметить # вещь увиденной»**, «# вещей увиденными» (review change; the noun
  makes it agree, 21 included). The state "Seen" stays «Видели», as "Seen it" in batch 01.
- number plate → «госномер»; expiry date → «дата окончания»; cover → «обложка».
- "{count} drafts" is only used inside "Move {names}" and "Set the type of {names}" → «черновики (3)».
- "Set the type of {names}" is both a sheet's title and the message when it's done → «Выбор типа:
  {names}». Third source collision, with "Kept" and "Value".
- Example amounts use a decimal comma («5800,00»), as the reader types them.
- Quoted, check when their msgids come: «Настройки → Импорт».

### Batch 13: inbox (end) + incidents + insights + kits + label webhook + labels (start). APPROVED 2026-12-22

No review changes. Terms below now in GLOSSARY.

280/280. Shape check clean. Uncertain, for the reviewer:
- **Print → «Распечатать»**, as the earlier batches already say (the glossary had «напечатать»);
  the adjective stays «напечатанная этикетка».
- **incident names**: "{kind} on {day}" → «Пожар, 6 ноября 2026 г.»; insurance report → «Отчёт для страховой».
- **kits**: part → «часть»; Complete → «Всё на месте»; Put back → «Вернуть на место»; Elsewhere →
  «В другом месте»; With someone → «У кого-то».
- **Source collision, msgid "with <0>{0}</0>"**: who has a kit's part, and what a thing was lent
  together with. Written «({name})», which reads in both. Fourth upstream note.
- **insights**: Under warranty → «На гарантии»; running cost → «затраты на содержание»; "2026 so far" →
  «2026 на сегодня»; valued → «оценено».
- **label webhook**: receiver → «получатель»; sample → «образец»; signature → «подпись».
- **labels**: roll → «рулон»; sheet template → «шаблон листа»; correction → «поправка»; batch →
  «партия»; blank label → «пустая этикетка»; Copies → «Копии».
- Quoted, check when their msgids come: «Добавить в происшествие», «Выбрать», «Деньги», «Да».

### Batch 14: labels (rest) + lending + the mailbox (start). APPROVED 2026-12-22

No review changes; the reminder keeps «вы». Terms below now in GLOSSARY.

271/271. Shape check clean; the label maker lines carry {separator}. Uncertain, for the reviewer:
- **printing**: Label maker → «Ленточный принтер»; Printed OK? → «Всё распечаталось?», Yes, printed OK →
  «Да, распечаталось»; Label stock → «Тип этикеток»; Prints → «Что печатается»; pending labels →
  «ожидающие этикетки»; unclaimed (blank labels) → «неприсвоенные».
- **printer editor**: across / down → «по горизонтали / по вертикали» (about twice as long: check at 375 px).
- **lending**: With {who} → «У кого: {who}»; From {who} → «Взято у: {who}»; due → «вернуть до»; Came back →
  «Возвращено»; Has from us → «Взято у нас»; Lent to us → «Одолжено нам»; Mark lost → «Отметить потерянным».
- **# days overdue** → «Просрочено на # дней»; Due today → «Срок сегодня» (also schedules and vehicles).
- **polite reminder** (sent to a friend): «Здравствуйте, …», with «вы», and no gendered verb.
- **mailbox**: Mailbox → «почтовый ящик»; Draft receipt → «Черновик чека»; Security → «Безопасность».
- Quoted: «Всё распечаталось?», «Распечатать ожидающие этикетки», «Входящие», «Безопасность».

### Batch 15: value and exchange rates + moving + notifications (start). APPROVED 2026-12-22

The inventory report is «инвентарь» everywhere; batch 07's «с PDF-описью» became «с PDF-инвентарём». Terms below now in GLOSSARY.

280/280. Shape check clean. Uncertain, for the reviewer:
- **value**: valuation → «оценка»; rate → «курс»; Applies from → «Действует с»; "latest of # valuations" →
  «последняя из # оценок».
- **moving**: box states «Упаковано» / «В пути» / «Распаковано» (neuter, as the dashboard line says);
  contents sheet → «опись»; Packing up / Going to → «Откуда переезжаете» / «Куда переезжаете»; room it
  goes to → «комната назначения»; Mark all in transit → «Все «В пути»».
- **notifications**: notification centre → «центр уведомлений»; digest → «сводка»; quiet hours → «тихие
  часы»; calendar feed → «подписка на календарь»; Push column → «Push», elsewhere «push-уведомления»;
  Overdue loans → «Просроченные возвраты»; ntfy topic → «тема».
- **"{who} joined {where}"** → «{who} теперь в локации «{where}»», left → «больше не в локации».
- **Inventory of {name}** → «Инвентарь: {name}»: match it to the report's own title when that comes.
- Quoted: «Упаковано», «В пути», «В Kept», «Все локации», «Да».

### Batch 16: notifications (rest) + backups and server status + Paperless. APPROVED 2026-12-23

Review: snapshot is «снапшот». Terms below now in GLOSSARY.

278/278. Shape check clean. Uncertain, for the reviewer:
- **backups**: Backups → «Резервные копии» (section, quoted), the process «резервное копирование»;
  snapshot → «снапшот» (user; «снимок» already means a small photo in batch 12); repository → «репозиторий»; restore drill → «проверка восстановления»; target →
  «место хранения»; bucket → «бакет»; endpoint → «эндпоинт»; worker → «фоновый процесс»; dump → «дамп».
- **Daily / Weekly / Monthly** (how many copies are kept, three narrow fields) → «Дневные» / «Недельные» /
  «Месячные»: check at 375 px.
- **Source collision, msgid "Set"**: the bulk edit button, and a password's state beside "Not set".
  Written «Задать», which fits the button; the state only shows when the server sets the password.
  Fifth upstream note.
- **msgid "Run now"**: the button, and the kind of a run started by hand. «Запустить сейчас» in both.
- **Settings → System → Backups** is Home Assistant's own menu: «Настройки → Система → Резервное копирование», checked against its Russian translation (demo.home-assistant.io).
- **Paperless**: link / unlink → «привязать» / «отвязать»; "My Profile" keeps the English in brackets.
- Quoted: «Резервные копии», «Проверить».

### Batch 17: Paperless (end) + document names + places, furniture and racks. APPROVED 2026-12-23

No review changes; Spot stays «Место». Terms below now in GLOSSARY.

278/278. Shape check clean. Uncertain, for the reviewer:
- **furniture**: Shelving unit → «Стеллаж»; Cube shelf → «Стеллаж с ячейками»; Cube → «Ячейка»; Chest of
  drawers → «Комод»; Bookcase → «Книжный шкаф»; Closet → «Шкаф»; compartment → «отсек».
- **Spot** (a kind of place) → «Место», the same word as "place": «Комната или место».
- **racks**: rails → «направляющие»; Front / Rear → «Спереди» / «Сзади»; Seen from → «Вид»; Faces →
  «Сторона»; free unit → «свободный юнит»; Place it / Put down → «Поставить».
- **"will lose sight of it / them"** → «больше не увидит эту вещь / эти вещи»: the two words are built in.
- **conflict buttons**: Keep mine / Keep theirs → «Оставить моё» / «Оставить чужое».
- **Sort Unplaced** → «Разобрать «Без места»».
- **Display button** (short): Last seen → «Видели».
- **Tile sizes**: «Мелкий» / «Средний» / «Крупный».
- Trash: a place is «убрать в корзину», as for things.

### Batch 18: places (end) + readings + types, fields, brands and place kinds. APPROVED 2026-12-23

"Number" is «Число» in both places (chosen in review), batch 15's file changed too. Terms below now in GLOSSARY.

280/280. Shape check clean. Uncertain, for the reviewer:
- **kind, twice**: a place's kind stays «тип места»; a field's kind (text, number, date) is written «тип
  поля» here, not «вид». msgid "New kind" is both, so «Новый тип» fits both.
- **Source collision, msgid "Number"**: a field's kind, and the box number in a move (approved in batch
  15 as «Номер»). Proposed: «Число». Sixth upstream note.
- **types**: capabilities → «свойства»; inherit → «наследовать»; Customise → «Настроить» (quoted);
  Built in → «Встроенный»; Metered → «Со счётчиком»; Serialized → «С серийным номером»; Identity →
  «Название и значок»; Make plain → «Сделать обычным»; Policy → «Правило» (as the history line).
- **readings**: Fits → «Сходится»; It's right → «Всё верно»; Kept as proof → «Сохранено как подтверждение».
- **choices** → «варианты»; vendor field kind → «Магазин или сервис»; Untitled → «Без названия», as Unnamed.
- **Things by {name}** (a brand) → «Вещи бренда: {name}».
- Quoted: «Настроить», «Добавить сюда», «Входящие».

### Batch 19: types (end) + insurance report, claim pack, inventory PDF + scanner, label claims, scan sessions. APPROVED 2026-12-23

"Target" is «Куда» in both places (chosen in review), batch 16's file changed too. Terms below now in GLOSSARY.

280/280. Shape check clean. Uncertain, for the reviewer:
- **Target**: the scan session's button and the backup form's field share one msgid, approved in batch 16
  as «Место хранения». Proposed: «Куда» for both. The hint in this batch already says «Нажмите «Куда»»,
  so if «Место хранения» stays, the hint must change. Seventh upstream note.
- **Leave**: "leave it as it is" in a count's summary, and the button under "Leave without saving?" in the
  sheet view (batch 20). «Пропустить» fits both if batch 20's title is «Пропустить сохранение и выйти?»
  with «Остаться». Not «Оставить»: under that title it would read as "keep my changes". Upstream note.
- **the tray** (things you carry): no noun. Carrying # → «В руках: #»; Pick it up → «Взять»; Take it out
  of the tray → «Отложить»; Scan destination / Scan to pick up → «Сканировать место» / «Сканировать вещи».
- **Asset {0}** (an old Homebox label) → «Актив {0}», as "asset ID" is «ID актива».
- **count summary**: Found short → «Нашлось не всё»; Mark not here → «Нет на месте» (a narrow two-way
  choice); I checked it → «Проверено» (no gender); found by → «кто нашёл: {0}».
- **Who can reveal** → «Кто может видеть»; Your own → «Собственный»; Usual warranty → «Обычная гарантия».
- **Print inventory** → «Распечатать инвентарь»; As of → «На дату»; Not downloaded yet → «Ещё не скачивали»
  (also the recovery kit).
- Quoted: «Деньги», «Пакет для страховой», «Куда», «Входящие», «Настройки → Я → Уведомления».

### Batch 20: scan sessions (end) + schedules + search + logging a service + share links + the table view. APPROVED 2026-12-23

Unsnooze is «Не откладывать» (chosen in review), not «Снять откладывание» as below. Terms now in GLOSSARY.

264/264. Shape check clean. Uncertain, for the reviewer:
- **Complete / Done (schedules)**: the button stays «Готово», so its title is «Готово: {0}»; the state and
  the message after are «Выполнено». Completes (on a service) → «Выполненные графики».
- **Skip once / Skipping once** → «Пропустить раз» / «Один раз пропускается»; Unsnooze → «Снять
  откладывание», as the history's «Откладывание снято».
- **service lines**: Line items → «Строки» (as a receipt's lines); Labour / Part / Fluid → «Работа» /
  «Запчасть» / «Жидкость»; Cost each → «Цена за единицу»; Not from stock → «Не из запасов».
- **Every month** → «Ежемесячно», "Opened once" → «Открыто один раз», as ru-plurals.test.ts expects.
- **"{who} changed this since you opened it"** → «Изменилось с тех пор, как вы это открыли ({who}).»: no gender.
- **Share a read-only link** → «Поделиться ссылкой для просмотра»; Works for → «Срок действия».
- **matched by meaning** → «найдено по смыслу»; Did you mean → «Возможно, вы искали»; Torch → «Фонарик».
- **Leave without saving?** → «Пропустить сохранение и выйти?» with «Пропустить» / «Остаться» (batch 19).
- Owed: batch 25 item 39 "This link has expired" must be «Срок действия этой ссылки истёк», quoted here.
- Quoted: «Обслуживание», «Поделиться ссылкой для просмотра», «Переместить», «Настройки → ИИ».

### Batch 21: tags + templates + the thing page (first part: purchase, links, photos, secrets, meters). APPROVED 2026-12-23

"Has accessory" and "Has spare part" are «Аксессуар» and «Запчасть» (user: shorter). Terms now in GLOSSARY.

279/279. Shape check clean. Uncertain, for the reviewer:
- **Change lifecycle** (in use, sold, lost, given away…) → «Изменить статус»; end details → «данные о
  списании»; Back in use → «Снова используется».
- **Re-type / Change type** → both «Изменить тип».
- **Convert to a room or spot** → «Преобразовать в комнату или место», though "Turn into a box" is
  «Сделать коробкой» (batch 17): this one also has a bare Convert button.
- **Links between things** → «Связи», «Связать с вещью»; «ссылка» stays for web links. Kinds: «Аксессуар
  для» / «Имеет аксессуар», «Имеет запчасть», «В комплекте с»; "…this one" → «Другая вещь», as its case
  would change with each kind.
- **Share a template with a location** → «открыть доступ»; Shared with # → «Доступен в # локациях».
- **Colours**: Cyan → «Голубой», Teal → «Бирюзовый», Amber → «Янтарный», Violet → «Фиолетовый».
- **Mark seen** → «Отметить увиденной», as batch 12; Duplicate → «Создать копию», as the history line.
- **{who}'s** (the other person's value in a conflict) → «Вариант: {who}»; "Yours" must be «Ваш вариант».
- **Fits / Fits turned** (size) → «Помещается» / «Помещается, если повернуть».
- Quoted: «Настройки → Аккаунт → Шаблоны», «Сохранить как шаблон», «Документы», «Неясно где».

### Batch 22: the thing page (end) + the carrying tray + vehicles (list, readings, costs, documents, starter schedules, LubeLogger import). APPROVED 2026-12-23

Terms now in GLOSSARY.

278/278. Shape check clean. Uncertain, for the reviewer:
- **Links between things, the rest**, on batch 21's pattern: «Запчасть для», «Расходник для» / «Расходник»
  (Used up by / Uses up), «Замена для» / «Замена» (Replaces / Replaced by), «Связано с».
- **Too wide by {by}** → «Не помещается: ширина больше на {by}», so a second side joins on: «… и высота
  больше на 2 см».
- **estimate** (from usage) → «прогноз»; estimated ~{day} → «ожидается ~{day}».
- **by {name}** → no verb: «по фото, {name}», «из заправки, {name}», «вручную, {name}».
- **Reading is # days old** → «Показанию # дней»; Over # days old → «Старше # дн.».
- **registration card** → «свидетельство о регистрации»; **licence** stays «лицензия» (batch 06).
- **Convert the readings / Relabel only** → «Преобразовать показания» / «Изменить только обозначение».
- **Cost:** on a vehicle's document → «Стоимость:», the Costs tab → «Затраты».
- **Put them back** (empties the tray) → «Вернуть на место»; Unarchive → «Вернуть из архива».
- **Starter schedules**: «Замена масла», «Перестановка шин», «Тормозная жидкость», «Воздушный фильтр».
- Quoted: «Локация», «Отменить», «Поля в архиве», «Подробности», «Графики», «Документы», режим «Этикетка».

### Batch 23: warranties + webhooks + the graph + location kinds, roles, modules and presets + the map (A to G). APPROVED 2026-12-23

Terms now in GLOSSARY.

280/280. Shape check clean. Uncertain, for the reviewer:
- **Vacation home** → «Дача»; **Storage unit** → «Склад»; Storage room → «Кладовая»; Hallway → «Коридор».
- **Presets**: «Основное» / «Дом» / «Полный» (Complete). House and Household are both «Дом», on different screens.
- **Things you run out of** (module) → «Расходники»; AI capture → «Добавление с ИИ»; AI assistant → «ИИ-ассистент».
- **A map's plan and an uploaded floor plan** are both "план": the uploaded one is always «план этажа».
- **{count} due soon / lent out / low on stock** → label first: «скоро срок: #», «одолжено: #», «мало осталось: #».
- **Go in** (graph) → «Внутрь» («Войти» reads as signing in).
- **Add on it / Put # on it** → «Поставить сюда» / «Поставить сюда: #»; title «Что поставить на «{0}»».
- **Webhook delivery** → «доставка»; Failing → «Сбой»; Gave up → «Попытки прекращены»; Failed, trying again →
  «Ошибка, будет повтор».
- **Shapes**: cube shelf «Стеллаж с ячейками», cube storage «Ячейки для хранения», Area «Зона», Basket «Корзинка»
  (not «Корзина», which is the trash), Deck (a surface) «Настил», Boombox «Магнитола», Bistro set «Столик со стульями».
- Widths to check at 375 px: the warranty segments «Срок / До даты / Пожизненная», «Действует дольше всех».

### Batch 24: the map (G to Z) + reading a floor plan + diagnostics + invites and setup + the design page. APPROVED 2026-12-23

Terms now in GLOSSARY.

280/280. Shape check clean. Uncertain, for the reviewer:
- **Things standing on things**: Put on… → «Поставить на…», title «Куда поставить «{0}»», On it → «Сверху»,
  on {host} → «на «{host}»», Take off → «Снять», Take off the map → «Убрать с плана».
- **{shape}, a guess / from its name / from its type** → «предположение» / «по названию» / «по типу».
- **<0>{room}</0> is…** (the size dialog's title) → «Размер: <0>{room}</0>».
- **Shapes**: planter «Кашпо», power strip «Удлинитель», kitchen counter «Кухонная столешница», sink counter
  «Столешница с раковиной», tall speaker «Напольная колонка», stick vacuum «Вертикальный пылесос», UPS «ИБП».
- **Throw away** (changes to the map) → «Отбросить», like Discard.
- **Join {name}** → «Присоединиться: {name}»; {inviter} invites you to → «{inviter} приглашает вас в локацию».
- **Storage kept by the phone** (a check's name, next to Works / Doesn't work) → «Постоянное хранилище».
- **Instance options** → «Настройки сервера»; tool wall in a sentence: «на стене с инструментами».
- Quoted, still to translate the same way: "Setup code" → «Код настройки» (batch 25).

### Batch 25: setup and design page (end) + the app's pages, first part: admin, help, home, labels, members, place page. APPROVED 2026-12-23

"Joining someone's Kept?" is «Вас пригласили в Kept?» (user: friendlier). Terms now in GLOSSARY.

279/279. Shape check clean. Uncertain, for the reviewer:
- **Alerts** (admin) → «Оповещения»; {alerts} open → «Открыто: {alerts}»; a job → «задание», as in batch 16.
- **{who} is signed out everywhere** and the like → «{who}: сеансы завершатся на всех устройствах», no gendered verb.
- **{name} now requires two-factor** → «{name}: 2FA теперь обязательна».
- **joined {date}** → «в Kept с {joined}»; Active {when} → «Активность: {when}»; admin in {n} → «администратор: {n}».
- **{code} is on** (a currency) → «Валюта {code} включена».
- **Kept safe / I've kept it** (the recovery kit) → «Сохранён» / «Набор сохранён».
- **In: borrowed** → «Взятое у других».
- **Goes for good on / Delete permanently** → «Удалится навсегда» / «Удалить навсегда».
- **Label everything here / unprinted** → «Этикетки для всего здесь» / «Этикетки для всего, где их нет».
- **partition** (of a database table) → «секция».
- The Get started steps follow «Затем: » (batch 26, 229) as imperatives: «добавьте 3 вещи», «подключите ИИ».
- "This link has expired" is «Срок действия этой ссылки истёк», as batch 20 quotes it.

### Batch 26: the app's pages, second part: server settings and alerts, users, invites and members, sessions, two-factor, trash, labels, help. APPROVED 2026-12-23

"Welcome, {name}" is «Добро пожаловать, {name}» (chosen in review), not «Здравствуйте» as below. Terms now in GLOSSARY.

280/280. Shape check clean. Uncertain, for the reviewer:
- **Alerts resolve** → «закроет это оповещение»; Resolved → «Закрыто» (a claim's Resolved stays «Решено»).
- **Sign {who} out everywhere** → «Завершить все сеансы: {who}?»; your own: «Выйти на всех других устройствах».
- **Make admin / Remove as admin** → «Назначить администратором» / «Снять с роли администратора».
- **Require two-factor** → «Требовать 2FA»; "two-factor required" → «нужна 2FA».
- **Out now** (a loan's state) → «Ещё не возвращено»; Out: lent → «Одолженное другим» beside «Взятое у других».
- **Did this sheet print?** buttons: «Распечатался» / «Не распечатался»; the batch's states «Распечатано» /
  «Не подтверждено» / «Отложено».
- **Trashed {when}** → «Убрано в корзину {when}»; Was in → «Раньше здесь:».
- **Set by the environment** → «Задано в окружении» (environment variables).
- **Show the recipe** (the iPhone Shortcut) → «Показать, как сделать».
- **Needs {needs}, off in this location** → «Нужно: {needs}, здесь выключено».
- **Welcome, {name}** → «Здравствуйте, {name}».

### Batch 27: a location's page (end), printing labels, sign-in, password reset, email change, connecting an app, the demo. APPROVED 2026-12-23

"It works once, for an hour" is «Ссылка одноразовая и действует 1 час» (user found the literal wording unclear); batch 02's sign-in link line changed too. Terms now in GLOSSARY.

102/102. Shape check clean. Uncertain, for the reviewer:
- **{name} wants to use your Kept** → «{name} запрашивает доступ к вашему Kept»; Deny → «Отклонить».
- **Sign in** as a page title → «Вход в Kept», as a button → «Войти».
- **That email or username and password don't match** → «Неверная почта, имя пользователя или пароль».
- **Use a … instead** buttons: «Ввести резервный код», «Ввести код из приложения», «Использовать ключ доступа».
- **A sample household** (the demo's banner) → «Пример дома в вашем браузере».
- **At least 8 characters** → «Не меньше 8 символов».
- Settings paths inside sentences are now always in quotes, as in «Настройки → Подключения»: nine lines in batches 01, 02, 04, 06 and 10 changed.

### Batch 28: new upstream messages: compartments and layouts, floors in order, Markdown fields, Discord and Slack, admin alerts, receipts. APPROVED 2026-12-23

Terms now in GLOSSARY.

115/115. Shape check clean. The catalogue is complete: 7,436 of 7,436. Uncertain, for the reviewer:
- **compartments** → «отсеки», cubes → «ячейки», layout → «раскладка», as in batches 16 and 21.
- **New ones go / Taken out** (with At the top, At the right…) → «Новые отсеки» / «Убираются» + «Сверху», «Справа».
- **{across} across, {up} up** → «{across} в ширину, {up} в высоту».
- **Write / Preview** (Markdown) → «Правка» / «Предпросмотр».
- **Wait for an answer** (AI timeout) → «Ожидание ответа».
- **It asked Kept to slow down** → «Сервис просит Kept отправлять реже».
- **Print the place** (tick box) → «Печатать место».
- **A to Z** → «От А до Я», as before.
- The one-time link wording now also in batch 02 (email change) and batch 25 (invite link).

### Russian in the code: built-in names, assistant keywords, catalogue word test. APPROVED 2026-12-23

- Battery platform → «Аккумулятор» (reviewer's wording); Storage / RAM → «Встроенная память» / «Оперативная память».
- select.test.ts was run without the server's database setup; CI runs it the normal way.

### Upstream catch-up and the screen check (2026-12-23). APPROVED 2026-12-23

- Merged upstream main (10 commits). Two new texts, translated straight in messages.po (no batch file): the address and the server changed, enter the token or password again.
- 141 screens at 375 and 1280 px, light and dark, plus 301 dialogs and menus at 375 px light, in the demo build.
- Wording changed after seeing it on screen: see fix-screens.py, and "Одометр быстрой командой на iPhone" (batch 06).
- Left as is: the page header squeezes a long title beside its buttons (Incidents; people and tags, in English too). Tag pages scroll sideways in English too (16 px; Russian 48 px).
- The extract check wants src/i18n/ru-plurals.test.ts listed beside its two messages in all eleven catalogues: added, no text changed.
- Not seen: pages the demo has no data for, dialogs behind a second step, real emails.
- Pre-PR checks: lint parts, catalogues, typecheck, mock eval, web build and bundle pass; web tests 4363/4363; other packages 2706 pass, 35 fail in scripts/ as on untouched main (Windows). Not run: database, Docker, e2e. PR text: kept/.tmp/PR-ru.md.
- PR: keptinventory/kept#793, CLA signed. First CI run: only the audit spec failed (filter strip wrapped at 375 px, ru, sort=updated). "Filters" «Фильтры» → «Фильтр» (batch 07). CI widths equal the ones measured here (strip.mjs), so measure there first. Room for the three buttons: 331 px.
