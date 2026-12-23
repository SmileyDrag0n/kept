# Batch 14 review (src/components/labels … src/components/mailin)

Edit `tr-14.txt` (index|Russian), then `node .tmp/ru/tr2out.mjs 14 && node .tmp/ru/po.mjs merge 14`.

| # | English | Russian | File |
|---|---|---|---|
| 0 | Gap across | Промежуток по горизонтали | components/labels/sheet-editor.tsx |
| 1 | Gap down | Промежуток по вертикали | components/labels/sheet-editor.tsx |
| 2 | Give it a name. | Введите название. | components/labels/printer-editor.tsx |
| 3 | in | дюйм | components/labels/label-setup.tsx |
| 4 | Label {at}, row {rn}, column {cn2} | Этикетка {at}, ряд {rn}, столбец {cn2} | components/labels/start-cell.tsx |
| 5 | Label {at}, row {rn}, column {cn2}: {cd} | Этикетка {at}, ряд {rn}, столбец {cn2}: {cd} | components/labels/start-cell.tsx |
| 6 | Label {at}, row {rn}, column {cn2}: {nm}, {cd} | Этикетка {at}, ряд {rn}, столбец {cn2}: {nm}, {cd} | components/labels/start-cell.tsx |
| 7 | Label height | Высота этикетки | components/labels/sheet-editor.tsx |
| 8 | Label maker{separator}QR code, short ID and name | Ленточный принтер{separator}QR-код, короткий ID и название | components/labels/stock-picker.tsx |
| 9 | Label maker{separator}short ID large, and the name | Ленточный принтер{separator}крупный короткий ID и название | components/labels/stock-picker.tsx |
| 10 | Label preview | Предпросмотр этикетки | components/labels/batch-builder.tsx |
| 11 | Label printer, one label per thing | Принтер этикеток, по одной этикетке на вещь | components/labels/stock-picker.tsx |
| 12 | Label stock | Тип этикеток | components/labels/stock-picker.tsx |
| 13 | Label width | Ширина этикетки | components/labels/sheet-editor.tsx |
| 14 | Labels this size print the QR code and the short ID. | На этикетках такого размера печатаются QR-код и короткий ID. | components/labels/sheet-editor.tsx |
| 15 | Labels this size print the QR code, the short ID, the name and the place. | На этикетках такого размера печатаются QR-код, короткий ID, название и место. | components/labels/sheet-editor.tsx |
| 16 | Labels this small print the short ID only: a QR code wouldn't scan. | На таких маленьких этикетках печатается только короткий ID: QR-код не отсканируется. | components/labels/sheet-editor.tsx |
| 17 | Leave the scale at 100 % unless the test page's 100 mm ruler measures otherwise: if it measures 99 mm, enter 101 %. | Оставьте масштаб 100 %, если линейка на 100 мм с тестовой страницы не показывает другое: если на деле она 99 мм, введите 101 %. | components/labels/printer-editor.tsx |
| 18 | Left and right are the paper's own sides, whatever the language: hold the sheet as it goes into the printer. | Лево и право — это стороны самой бумаги, независимо от языка: держите лист так, как он входит в принтер. | components/labels/sheet-editor.tsx |
| 19 | Left margin | Левое поле | components/labels/sheet-editor.tsx |
| 20 | Letter | Letter | components/labels/label-setup.tsx |
| 21 | Made {made} | Создано {made} | components/labels/printed-ok.tsx |
| 22 | Made {when} on {stock}. Open it to print it or confirm it printed, or print a new sheet below. | Создано {when}, этикетки: {stock}. Откройте лист, чтобы распечатать его или подтвердить печать, или распечатайте новый ниже. | components/labels/batch-builder.tsx |
| 23 | Margins | Поля | components/labels/sheet-editor.tsx |
| 24 | Marked as printed | Отмечено как распечатанное | components/labels/printed-ok.tsx |
| 25 | mm | мм | components/labels/label-setup.tsx |
| 26 | More moves it down. | Чем больше, тем ниже. | components/labels/printer-editor.tsx |
| 27 | More moves it right. | Чем больше, тем правее. | components/labels/printer-editor.tsx |
| 28 | Move across | Сдвиг по горизонтали | components/labels/printer-editor.tsx |
| 29 | Move down | Сдвиг по вертикали | components/labels/printer-editor.tsx |
| 30 | Moved {x} across, {y} down | Сдвиг: {x} по горизонтали, {y} по вертикали | components/labels/label-setup.tsx |
| 31 | New printer | Новый принтер | components/labels/label-setup.tsx |
| 32 | New sheet template | Новый шаблон листа | components/labels/label-setup.tsx |
| 33 | No correction | Без поправки | components/labels/label-setup.tsx |
| 34 | No printers yet | Принтеров пока нет | components/labels/label-setup.tsx |
| 35 | No sheet templates yet | Шаблонов листов пока нет | components/labels/label-setup.tsx |
| 36 | No, print again | Нет, распечатать снова | components/labels/printed-ok.tsx |
| 37 | None of these has an ID yet. | Ни у одной из них пока нет ID. | components/labels/batch-builder.tsx |
| 38 | Not confirmed as printed | Печать не подтверждена | components/labels/printed-ok.tsx |
| 39 | Nothing here can be labelled now | Сейчас здесь нечего маркировать | components/labels/batch-builder.tsx |
| 40 | Nothing to print | Печатать нечего | components/labels/batch-builder.tsx |
| 41 | Once these labels have printed, confirm it here, so Kept stops counting them as unprinted. | Когда эти этикетки распечатаются, подтвердите это здесь, чтобы Kept перестал считать их ненапечатанными. | components/labels/printed-ok.tsx |
| 42 | Open that sheet | Открыть этот лист | components/labels/batch-builder.tsx |
| 43 | Opens the print dialog at {stockTitle}, scale 100%. Afterwards Kept asks "Printed OK?" and records the print date. | Откроется диалог печати: {stockTitle}, масштаб 100 %. Затем Kept спросит «Всё распечаталось?» и запишет дату печати. | components/labels/batch-builder.tsx |
| 44 | Opens the print dialog: choose your label printer and this label size. Afterwards Kept asks "Printed OK?" and records the print date. | Откроется диалог печати: выберите принтер этикеток и этот размер этикетки. Затем Kept спросит «Всё распечаталось?» и запишет дату печати. | components/labels/batch-builder.tsx |
| 45 | Other size | Другой размер | components/labels/label-setup.tsx |
| 46 | Page | Страница | components/labels/sheet-editor.tsx |
| 47 | Page {page} | Страница {page} | components/labels/label-setup.tsx |
| 48 | Page height | Высота страницы | components/labels/sheet-editor.tsx |
| 49 | Page width | Ширина страницы | components/labels/sheet-editor.tsx |
| 50 | Paper | Бумага | components/labels/label-setup.tsx |
| 51 | Preview | Предпросмотр | components/labels/sheet-editor.tsx |
| 52 | Print a test page | Распечатать тестовую страницу | components/labels/label-setup.tsx |
| 53 | Print pending labels ({n}) | Распечатать ожидающие этикетки ({n}) | components/labels/pending-prompt.tsx |
| 54 | Print the test page on plain paper, hold it against a label sheet in front of a light, and see how far the crosshairs sit from the middle of the labels. If they print 1 mm too far right, move the print −1 mm across. | Распечатайте тестовую страницу на обычной бумаге, приложите её к листу этикеток на просвет и посмотрите, насколько перекрестия смещены от середины этикеток. Если они на 1 мм правее, задайте сдвиг по горизонтали −1 мм. | components/labels/printer-editor.tsx |
| 55 | Print these | Распечатать их | components/labels/pending-prompt.tsx |
| 56 | Printed OK? | Всё распечаталось? | components/labels/printed-ok.tsx |
| 57 | Printer saved | Принтер сохранён | components/labels/label-setup.tsx |
| 58 | Printers | Принтеры | components/labels/label-setup.tsx |
| 59 | Printing {countText} | Печать: {countText} | components/labels/batch-builder.tsx |
| 60 | Prints | Что печатается | components/labels/label-setup.tsx |
| 61 | QR code and short ID | QR-код и короткий ID | components/labels/label-setup.tsx |
| 62 | QR code, short ID, name and place | QR-код, короткий ID, название и место | components/labels/label-setup.tsx |
| 63 | Rename | Переименовать | components/labels/batch-builder.tsx |
| 64 | Rename {0} | Переименовать: {0} | components/labels/batch-builder.tsx |
| 65 | Right margin | Правое поле | components/labels/sheet-editor.tsx |
| 66 | Scale across | Масштаб по горизонтали | components/labels/printer-editor.tsx |
| 67 | Scale down | Масштаб по вертикали | components/labels/printer-editor.tsx |
| 68 | Scaled {x} % across, {y} % down | Масштаб: {x} % по горизонтали, {y} % по вертикали | components/labels/label-setup.tsx |
| 69 | Search printers | Поиск принтеров | components/labels/label-setup.tsx |
| 70 | Search sheet templates | Поиск шаблонов листов | components/labels/label-setup.tsx |
| 71 | Sheet {n} of {total} | Лист {n} из {total} | components/labels/sheet.tsx |
| 72 | Sheet preview | Предпросмотр листа | components/labels/sheet-editor.tsx |
| 73 | Sheet template saved | Шаблон листа сохранён | components/labels/label-setup.tsx |
| 74 | Sheet templates | Шаблоны листов | components/labels/label-setup.tsx |
| 75 | Short ID only | Только короткий ID | components/labels/label-setup.tsx |
| 76 | Shorten them, or pick a bigger label. Printed as they are, they won't fit. | Сократите их или выберите этикетку побольше. В таком виде они не поместятся. | components/labels/batch-builder.tsx |
| 77 | Start at label | Начать с этикетки | components/labels/start-cell.tsx |
| 78 | Start at label {start} (row {r}, column {c}). Tap any cell to start there. | Начать с этикетки {start} (ряд {r}, столбец {c}). Нажмите на любую ячейку, чтобы начать с неё. | components/labels/start-cell.tsx |
| 79 | Start from | Взять за основу | components/labels/sheet-editor.tsx |
| 80 | Stick them on boxes now and name them later: the first scan asks what each one is. This location has {left} unclaimed of at most {cap}. | Наклейте их на коробки сейчас, а назовёте потом: при первом сканировании Kept спросит, что это. В этой локации сейчас неприсвоенных: {left}, не больше {cap}. | components/labels/batch-builder.tsx |
| 81 | Test page | Тестовая страница | components/labels/label-setup.tsx |
| 82 | The code only | Только код | components/labels/stock-picker.tsx |
| 83 | The figures add up to the page. | Вместе размеры дают страницу. | components/labels/sheet-editor.tsx |
| 84 | The figures come within {half} of the page: a maker's rounding. | Размеры сходятся со страницей с точностью до {half}: это округление производителя. | components/labels/sheet-editor.tsx |
| 85 | The figures don't add up | Размеры не сходятся | components/labels/sheet-editor.tsx |
| 86 | The figures don't add up to the page. Check the one that is off. | Вместе размеры не дают страницу. Проверьте неверное значение. | components/labels/label-setup.tsx |
| 87 | The link | Ссылка | components/labels/stock-picker.tsx |
| 88 | The printer, as the household knows it. | Принтер, как его называют у вас дома. | components/labels/printer-editor.tsx |
| 89 | The QR code holds | Что в QR-коде | components/labels/stock-picker.tsx |
| 90 | the short ID only | только короткий ID | components/labels/stock-picker.tsx |
| 91 | These labels are already on a sheet that isn’t confirmed printed | Эти этикетки уже есть на листе, печать которого не подтверждена | components/labels/batch-builder.tsx |
| 92 | These labels take {n} sheets; the next ones start at label 1. | Для этих этикеток нужно листов: {n}; следующие начинаются с этикетки 1. | components/labels/start-cell.tsx |
| 93 | They get their IDs when the phone that captured them syncs. Print them then, from "Print pending labels" on that phone. | ID появятся, когда синхронизируется телефон, на котором их добавили. Тогда распечатайте их на том телефоне кнопкой «Распечатать ожидающие этикетки». | components/labels/batch-builder.tsx |
| 94 | Things captured on this phone got their IDs when it synced. Print their labels now. | Вещи, добавленные на этом телефоне, получили ID при синхронизации. Распечатайте их этикетки сейчас. | components/labels/pending-prompt.tsx |
| 95 | Top margin | Верхнее поле | components/labels/sheet-editor.tsx |
| 96 | Viewers see the sheets and printers; members, admins and owners change them. | Наблюдатели видят листы и принтеры; меняют их участники, администраторы и владельцы. | components/labels/label-setup.tsx |
| 97 | What to label | Что маркировать | components/labels/batch-builder.tsx |
| 98 | Yes, printed OK | Да, распечаталось | components/labels/printed-ok.tsx |
| 99 | Your own label sheets, beside the built-in ones when printing in every location of this account. Enter the figures from the sheet's packet or the maker's template. | Ваши листы этикеток, рядом со встроенными, при печати во всех локациях этого аккаунта. Введите размеры с упаковки листов или из шаблона производителя. | components/labels/label-setup.tsx |
| 100 | Your own sheets and printers | Свои листы и принтеры | components/labels/stock-picker.tsx |
| 101 | Old Homebox label | Старая этикетка Homebox | components/legacy/legacy-resolve.tsx |
| 102 | {0, plural, one {# day overdue} other {# days overdue}} | {0, plural, one {Просрочено на # день} few {Просрочено на # дня} many {Просрочено на # дней} other {Просрочено на # дня}} | components/lending/loan-text.tsx |
| 103 | {0, plural, one {# lost} other {# lost}} | {0, plural, one {потеряно: #} few {потеряно: #} many {потеряно: #} other {потеряно: #}} | components/lending/thing-loans.tsx |
| 104 | {0} is back | Возвращено: {0} | components/lending/loan-row.tsx |
| 105 | {0} is lent out. Mark it returned first, or go ahead anyway? | Вещь «{0}» одолжена. Сначала отметить возврат или всё равно продолжить? | components/lending/on-loan.ts |
| 106 | {0} went back to {1} | Возвращено: {0}, кому: {1} | components/lending/loan-row.tsx |
| 107 | {back} of {all} came back | Возвращено: {back} из {all} | components/lending/handover-return.tsx |
| 108 | {late, plural, one {# day overdue} other {# days overdue}} | {late, plural, one {Просрочено на # день} few {Просрочено на # дня} many {Просрочено на # дней} other {Просрочено на # дня}} | components/lending/loan-row.tsx |
| 109 | {lines, plural, one {Lent to {0}} other {Lent to {1}: # things}} | {lines, plural, =1 {Кому одолжено: {0}} one {Кому одолжено: {1}, # вещь} few {Кому одолжено: {1}, # вещи} many {Кому одолжено: {1}, # вещей} other {Кому одолжено: {1}, # вещи}} | components/lending/lend-sheet.tsx |
| 110 | {n, plural, one {Due in # day} other {Due in # days}} | {n, plural, one {Срок через # день} few {Срок через # дня} many {Срок через # дней} other {Срок через # дня}} | components/lending/loan-text.tsx |
| 111 | {since} to {back}, returned | {since} – {back}, возвращено | components/lending/loan-row.tsx |
| 112 | + New person: {typed} | + Новый человек: {typed} | components/lending/person-picker.tsx |
| 113 | <0>{0}</0>, where it was | <0>{0}</0>, прежнее место | components/lending/thing-loans.tsx |
| 114 | A borrowed thing | Взятая на время вещь | components/lending/borrow-sheet.tsx |
| 115 | A new person: added to your people when you save. Kept never contacts them. | Новый человек: появится среди ваших людей, когда вы сохраните. Kept никогда ему не пишет. | components/lending/person-picker.tsx |
| 116 | Add a photo | Добавить фото | components/lending/thing-loans.tsx |
| 117 | and what is inside it | и всё, что внутри | components/lending/lend-sheet.tsx |
| 118 | Back from {0} | Возврат от: {0} | components/lending/handover-return.tsx |
| 119 | Borrowed from {0} | Взято у: {0} | components/lending/borrow-sheet.tsx |
| 120 | Borrowed from {personLink} | Взято у: {personLink} | components/lending/loan-row.tsx |
| 121 | Came back | Возвращено | components/lending/handover-return.tsx |
| 122 | came back {0} | состояние при возврате: {0} | components/lending/thing-loans.tsx |
| 123 | Change the due date | Изменить срок возврата | components/lending/thing-loans.tsx |
| 124 | Choose where it goes. | Выберите, куда это попадёт. | components/lending/return-sheet.tsx |
| 125 | Choose where it is. | Выберите, где это лежит. | components/lending/borrow-sheet.tsx |
| 126 | Clear it for no due date. | Очистите поле, если срока нет. | components/lending/thing-loans.tsx |
| 127 | Condition at lending | Состояние при передаче | components/lending/thing-loans.tsx |
| 128 | Condition going out | Состояние при передаче | components/lending/lend-sheet.tsx |
| 129 | Condition it came back in | Состояние при возврате | components/lending/handover-return.tsx |
| 130 | Condition photos | Фото состояния | components/lending/lend-sheet.tsx |
| 131 | Contact | Контакт | components/lending/person-picker.tsx |
| 132 | contact, no account | контакт, без аккаунта | components/lending/thing-loans.tsx |
| 133 | Copy a polite reminder | Скопировать напоминание | components/lending/loan-row.tsx |
| 134 | Couldn't copy it. Here it is to copy by hand: | Не удалось скопировать. Вот текст, скопируйте его вручную: | components/lending/loan-row.tsx |
| 135 | Couldn't mark it returned | Не удалось отметить возврат | components/lending/loan-row.tsx |
| 136 | Due date changed | Срок возврата изменён | components/lending/thing-loans.tsx |
| 137 | Due today | Срок сегодня | components/lending/loan-text.tsx |
| 138 | Each keeps its own record. Something already lent or in repair stays here. | У каждой вещи будет своя запись. То, что уже одолжено или в ремонте, останется здесь. | components/lending/lend-sheet.tsx |
| 139 | Everything inside goes too | Всё, что внутри, тоже передаётся | components/lending/lend-sheet.tsx |
| 140 | For a loan recorded by mistake: it's as if it never happened. You can undo this for 7 days. | Для записи, сделанной по ошибке: её как будто и не было. Отменить это можно в течение 7 дней. | components/lending/thing-loans.tsx |
| 141 | From {who} since {since} | Взято у: {who}, с {since} | components/lending/loan-text.tsx |
| 142 | From {who} since {since}, due back {due} | Взято у: {who}, с {since}, вернуть до {due} | components/lending/loan-text.tsx |
| 143 | Give it back to {0} | Вернуть владельцу: {0} | components/lending/return-sheet.tsx |
| 144 | Given back by | Кто вернул | components/lending/taken-back-by.tsx |
| 145 | given back by <0>{taker}</0> | кто вернул: <0>{taker}</0> | components/lending/thing-loans.tsx |
| 146 | Given back to {0} | Возвращено владельцу: {0} | components/lending/return-sheet.tsx |
| 147 | Has from us | Взято у нас | components/lending/person-loans.tsx |
| 148 | Hi {person}, a friendly reminder about the {thing} I lent you on {since}. Could you bring it back when you're done with it? Thank you! | Здравствуйте, {person}! Дружеское напоминание: с {since} у вас {thing}. Сможете вернуть, когда закончите пользоваться? Спасибо! | components/lending/polite-reminder.ts |
| 149 | Hi {person}, a friendly reminder about the {thing} I lent you on {since}. It was due back on {due}. Could you bring it back when you can? Thank you! | Здравствуйте, {person}! Дружеское напоминание: с {since} у вас {thing}, а вернуть договаривались до {due}. Сможете отдать, когда будет удобно? Спасибо! | components/lending/polite-reminder.ts |
| 150 | How many came back | Сколько вернулось | components/lending/handover-return.tsx |
| 151 | How many came back: 1 to {0}. | Сколько вернулось: от 1 до {0}. | components/lending/handover-return.tsx |
| 152 | It belongs to {0}: it leaves your counts and totals, and stays in its history. | Владелец — {0}: вещь исчезнет из ваших подсчётов и итогов, но её история останется. | components/lending/return-sheet.tsx |
| 153 | It is marked lost, never deleted: its history stays. | Вещь будет отмечена потерянной, но не удалена: её история останется. | components/lending/handover-return.tsx |
| 154 | It stays with them; reminders go on. | Остаётся у этого человека; напоминания продолжатся. | components/lending/handover-return.tsx |
| 155 | It's in repair: lend it once it's back. | Вещь в ремонте: одолжить её можно будет, когда она вернётся. | components/lending/thing-loans.tsx |
| 156 | Kept never contacts them. | Kept никогда не пишет этим людям. | components/lending/person-picker.tsx |
| 157 | Kept never messages {0}; the reminder text is yours to send. | Kept никогда не пишет этому человеку ({0}): напоминание отправляете вы сами. | components/lending/thing-loans.tsx |
| 158 | Kept reminds you on {0}. It never messages {1}; the reminder text is yours to send. | {0} Kept напомнит вам. Этому человеку ({1}) он никогда не пишет: напоминание отправляете вы сами. | components/lending/thing-loans.tsx |
| 159 | Lend {0} | Одолжить: {0} | components/lending/lend-sheet.tsx |
| 160 | Lend <0>{0}</0> too | Одолжить также: <0>{0}</0> | components/lending/lend-sheet.tsx |
| 161 | Lend <0>{0}</0> too (in <1>{1}</1>) | Одолжить также: <0>{0}</0> (место: <1>{1}</1>) | components/lending/lend-sheet.tsx |
| 162 | Lend it to a member or a contact, with a due date if you like. | Одолжите вещь участнику или контакту и при желании укажите срок возврата. | components/lending/thing-loans.tsx |
| 163 | Lend to | Кому одолжить | components/lending/lend-sheet.tsx |
| 164 | Lent by | Кто одолжил | components/lending/thing-loans.tsx |
| 165 | Lent to {0} | Кому одолжено: {0} | components/lending/lend-sheet.tsx |
| 166 | Lent to {personLink} | Кому одолжено: {personLink} | components/lending/loan-row.tsx |
| 167 | Lent to us | Одолжено нам | components/lending/person-loans.tsx |
| 168 | Lent with what is inside | Одолжено вместе с содержимым | components/lending/thing-loans.tsx |
| 169 | Loading loans | Загрузка одалживаний | components/lending/person-loans.tsx |
| 170 | Loading the loans | Загрузка одалживаний | components/lending/thing-loans.tsx |
| 171 | Loan | Одалживание | components/lending/thing-loans.tsx |
| 172 | Loan removed | Одалживание удалено | components/lending/thing-loans.tsx |
| 173 | Loans with {name} that ended | Завершённые одалживания: {name} | components/lending/person-loans.tsx |
| 174 | Mark {0} returned | Отметить возврат: {0} | components/lending/loan-row.tsx |
| 175 | Mark everything returned | Отметить возврат всего | components/lending/thing-loans.tsx |
| 176 | Mark it returned first, or go ahead anyway? | Сначала отметить возврат или всё равно продолжить? | components/lending/on-loan.ts |
| 177 | Mark lost | Отметить потерянным | components/lending/return-sheet.tsx |
| 178 | Member of this location | Участник этой локации | components/lending/person-picker.tsx |
| 179 | No photos. | Фото нет. | components/lending/thing-loans.tsx |
| 180 | Not back yet | Ещё не возвращено | components/lending/thing-loans.tsx |
| 181 | Not lent out | Не одолжено | components/lending/thing-loans.tsx |
| 182 | Not returned | Не возвращено | components/lending/handover-return.tsx |
| 183 | Of {0}. Lending some splits them off; they merge back when returned. | Из {0}. Если одолжить часть, она отделится, а при возврате объединится с остальными. | components/lending/lend-sheet.tsx |
| 184 | Of {0}. The rest stays out. | Из {0}. Остальное пока не вернулось. | components/lending/handover-return.tsx |
| 185 | On loan | Одолжено | components/lending/thing-loans.tsx |
| 186 | Optional. Kept reminds you when it's due back. | Необязательно. Kept напомнит, когда пора возвращать. | components/lending/borrow-sheet.tsx |
| 187 | Optional. Kept reminds you, never them, two days before and when it's overdue. | Необязательно. Kept напомнит вам, а не этому человеку: за два дня до срока и при просрочке. | components/lending/lend-sheet.tsx |
| 188 | Parts kept elsewhere | Части, которые лежат в другом месте | components/lending/lend-sheet.tsx |
| 189 | Parts not in the kit | Части не в наборе | components/lending/lend-sheet.tsx |
| 190 | Put them back with the rest | Объединить с остальными | components/lending/return-sheet.tsx |
| 191 | Reminder copied | Напоминание скопировано | components/lending/loan-row.tsx |
| 192 | Remove this loan | Удалить это одалживание | components/lending/thing-loans.tsx |
| 193 | Remove this loan? | Удалить это одалживание? | components/lending/thing-loans.tsx |
| 194 | [loan] Returned | Возвращено | components/lending/thing-loans.tsx |
| 195 | Returned late | Возвращено с опозданием | components/lending/thing-loans.tsx |
| 196 | Returns to | Куда вернётся | components/lending/thing-loans.tsx |
| 197 | Search people | Поиск людей | components/lending/person-picker.tsx |
| 198 | Send it however you like. Kept never sends it. | Отправьте его любым удобным способом. Kept его не отправляет. | components/lending/loan-row.tsx |
| 199 | since {from} | с {from} | components/lending/thing-loans.tsx |
| 200 | Since {since}, due {due} | С {since}, вернуть до {due} | components/lending/loan-row.tsx |
| 201 | Since {since}, no due date | С {since}, без срока | components/lending/loan-row.tsx |
| 202 | Somewhere else | Другое место | components/lending/return-sheet.tsx |
| 203 | Stayed here: {0} | Осталось здесь: {0} | components/lending/lend-sheet.tsx |
| 204 | taken back by <0>{taker}</0> | кто забрал: <0>{taker}</0> | components/lending/thing-loans.tsx |
| 205 | the thing | вещь | components/lending/polite-reminder.ts |
| 206 | This is with {0} | Сейчас у кого: {0} | components/lending/on-loan.ts |
| 207 | Type (optional) | Тип (необязательно) | components/lending/borrow-sheet.tsx |
| 208 | Update its condition | Обновить состояние вещи | components/lending/handover-return.tsx |
| 209 | uses Kept | пользуется Kept | components/lending/thing-loans.tsx |
| 210 | Uses Kept | Пользуется Kept | components/lending/person-picker.tsx |
| 211 | Went with | Вместе с чем | components/lending/thing-loans.tsx |
| 212 | What {name} has from us | Взято у нас: {name} | components/lending/person-loans.tsx |
| 213 | What {name} lent us | Одолжено нам: {name} | components/lending/person-loans.tsx |
| 214 | What goes with it | Что передаётся вместе | components/lending/lend-sheet.tsx |
| 215 | What is it called? | Как называется вещь? | components/lending/borrow-sheet.tsx |
| 216 | Where it was | Прежнее место | components/lending/return-sheet.tsx |
| 217 | Who had it | У кого была вещь | components/lending/thing-loans.tsx |
| 218 | Who is it going to? | Кому вы её отдаёте? | components/lending/lend-sheet.tsx |
| 219 | Who lent it to you? | Кто вам её одолжил? | components/lending/borrow-sheet.tsx |
| 220 | With {who} (in {box}) since {since} | У кого: {who} ({box}), с {since} | components/lending/loan-text.tsx |
| 221 | With {who} (in {box}) since {since}, due {due} | У кого: {who} ({box}), с {since}, вернуть до {due} | components/lending/loan-text.tsx |
| 222 | With {who} since {since} | У кого: {who}, с {since} | components/lending/loan-text.tsx |
| 223 | With {who} since {since}, due {due} | У кого: {who}, с {since}, вернуть до {due} | components/lending/loan-text.tsx |
| 224 | <0>{0}</0>, folder <1>{1}</1> | <0>{0}</0>, папка <1>{1}</1> | components/mailin/mailbox-settings.tsx |
| 225 | An app password, if your provider has them. | Пароль приложения, если ваш провайдер их поддерживает. | components/mailin/mailbox-settings.tsx |
| 226 | Change the mailbox | Изменить почтовый ящик | components/mailin/mailbox-settings.tsx |
| 227 | Check now | Проверить сейчас | components/mailin/mailbox-settings.tsx |
| 228 | Checked {0} | Проверено {0} | components/mailin/mailbox-settings.tsx |
| 229 | Connect a mailbox | Подключить почтовый ящик | components/mailin/mailbox-settings.tsx |
| 230 | Connected by {0} | Кто подключил: {0} | components/mailin/mailbox-settings.tsx |
| 231 | Couldn't be read | Не удалось прочитать | components/mailin/mailbox-settings.tsx |
| 232 | Draft receipt | Черновик чека | components/mailin/mailbox-settings.tsx |
| 233 | Enter a whole number. | Введите целое число. | components/mailin/mailbox-settings.tsx |
| 234 | Folder | Папка | components/mailin/mailbox-settings.tsx |
| 235 | For example imap.gmail.com or imap.fastmail.com. | Например, imap.gmail.com или imap.fastmail.com. | components/mailin/mailbox-settings.tsx |
| 236 | IMAP server | Сервер IMAP | components/mailin/mailbox-settings.tsx |
| 237 | Kept checks a folder in a mailbox you already have, every 10 minutes. Each message's photos and PDFs, or its text when it has none, become a draft receipt in the Inbox. Only mail that arrives after you connect is read, and nothing in the mailbox is changed. | Kept проверяет папку в вашем почтовом ящике каждые 10 минут. Фото и PDF из каждого письма, а если их нет, то его текст, становятся черновиком чека во «Входящих». Читаются только письма, пришедшие после подключения, и в ящике ничего не меняется. | components/mailin/mailbox-settings.tsx |
| 238 | Kept couldn't connect | Kept не смог подключиться | components/mailin/mailbox-settings.tsx |
| 239 | Kept couldn't reach that server. Check the host and port. | Kept не смог связаться с этим сервером. Проверьте хост и порт. | components/mailin/mailbox-settings.tsx |
| 240 | Kept couldn't sign in to the mailbox. | Kept не смог войти в почтовый ящик. | components/mailin/mailbox-settings.tsx |
| 241 | Kept stopped checking this mailbox | Kept перестал проверять этот ящик | components/mailin/mailbox-settings.tsx |
| 242 | Kept stops checking it. The receipts it already made stay. | Kept перестанет его проверять. Уже созданные чеки останутся. | components/mailin/mailbox-settings.tsx |
| 243 | Mailbox | Почтовый ящик | components/mailin/mailbox-settings.tsx |
| 244 | Mailbox connected | Почтовый ящик подключён | components/mailin/mailbox-settings.tsx |
| 245 | Mailbox removed | Почтовый ящик удалён | components/mailin/mailbox-settings.tsx |
| 246 | Mailbox saved | Почтовый ящик сохранён | components/mailin/mailbox-settings.tsx |
| 247 | Make a folder for receipts and send them there with a filter. | Создайте папку для чеков и направляйте их туда фильтром. | components/mailin/mailbox-settings.tsx |
| 248 | Messages that arrive in the folder show here once Kept has read them. | Письма из этой папки появятся здесь, когда Kept их прочитает. | components/mailin/mailbox-settings.tsx |
| 249 | No mail read yet | Писем пока не прочитано | components/mailin/mailbox-settings.tsx |
| 250 | No receipt in it | Чека нет | components/mailin/mailbox-settings.tsx |
| 251 | Not checked yet. Kept checks every 10 minutes. | Ещё не проверялся. Kept проверяет каждые 10 минут. | components/mailin/mailbox-settings.tsx |
| 252 | Only from these senders | Только от этих отправителей | components/mailin/mailbox-settings.tsx |
| 253 | Open the Inbox | Открыть «Входящие» | components/mailin/mailbox-settings.tsx |
| 254 | Optional, comma-separated. A filter against noise, not a security check: a From address can be forged. | Необязательно, через запятую. Это фильтр от лишнего, а не защита: адрес отправителя можно подделать. | components/mailin/mailbox-settings.tsx |
| 255 | Port | Порт | components/mailin/mailbox-settings.tsx |
| 256 | Recent mail | Недавние письма | components/mailin/mailbox-settings.tsx |
| 257 | Remove this mailbox? | Убрать этот почтовый ящик? | components/mailin/mailbox-settings.tsx |
| 258 | Save it again to turn it back on. | Сохраните его снова, чтобы включить. | components/mailin/mailbox-settings.tsx |
| 259 | Saved. Leave it empty to keep it. | Сохранён. Оставьте поле пустым, чтобы не менять. | components/mailin/mailbox-settings.tsx |
| 260 | Security | Безопасность | components/mailin/mailbox-settings.tsx |
| 261 | Sender not allowed | Отправитель не разрешён | components/mailin/mailbox-settings.tsx |
| 262 | That folder doesn't exist in the mailbox. | Такой папки в почтовом ящике нет. | components/mailin/mailbox-settings.tsx |
| 263 | The last check failed | Последняя проверка не удалась | components/mailin/mailbox-settings.tsx |
| 264 | The mailbox refused the user name or password. | Почтовый ящик не принял имя пользователя или пароль. | components/mailin/mailbox-settings.tsx |
| 265 | The mailbox works | Почтовый ящик работает | components/mailin/mailbox-settings.tsx |
| 266 | The person who connected it no longer administers this location. | Человек, который его подключил, больше не администратор этой локации. | components/mailin/mailbox-settings.tsx |
| 267 | The server took too long to answer. | Сервер отвечал слишком долго. | components/mailin/mailbox-settings.tsx |
| 268 | The server's encryption didn't check out. Check the host and the security. | Не удалось проверить шифрование сервера. Проверьте хост и параметр «Безопасность». | components/mailin/mailbox-settings.tsx |
| 269 | Too large | Слишком большое | components/mailin/mailbox-settings.tsx |
| 270 | User name | Имя пользователя | components/mailin/mailbox-settings.tsx |
