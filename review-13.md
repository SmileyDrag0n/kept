# Batch 13 review (src/components/inbox … src/components/labels)

Edit `tr-13.txt` (index|Russian), then `node .tmp/ru/tr2out.mjs 13 && node .tmp/ru/po.mjs merge 13`.

| # | English | Russian | File |
|---|---|---|---|
| 0 | Waiting for the AI budget until {0}. | Ждём бюджета ИИ до {0}. | components/inbox/room-review.tsx |
| 1 | warranty end | окончание гарантии | components/inbox/labels.ts |
| 2 | What {0} is | Что такое {0} | components/inbox/receipt-review.tsx |
| 3 | What it changed no longer exists. | То, что оно меняло, больше не существует. | components/inbox/labels.ts |
| 4 | Where it was going was trashed in the meantime. | Место, куда это направлялось, тем временем попало в корзину. | components/inbox/labels.ts |
| 5 | Which one stays | Какая останется | components/inbox/duplicate-review.tsx |
| 6 | Which one stays? | Какая останется? | components/inbox/duplicate-review.tsx |
| 7 | Whose | Чьи | components/inbox/inbox-list.tsx |
| 8 | Will be confirmed when you accept | Будет подтверждено, когда вы примете | components/inbox/suggested-field.tsx |
| 9 | Will be left out when you accept | Будет пропущено, когда вы примете | components/inbox/suggested-field.tsx |
| 10 | Yesterday | Вчера | components/inbox/inbox-list.tsx |
| 11 | You already have <0>{0}</0>. | У вас уже есть <0>{0}</0>. | components/inbox/receipt-review.tsx |
| 12 | You can no longer change things there. | Вы больше не можете там ничего менять. | components/inbox/labels.ts |
| 13 | You can view your locations but not change them, so there is nothing here for you to review. | Вы можете просматривать свои локации, но не менять их, поэтому проверять здесь вам нечего. | components/inbox/inbox-list.tsx |
| 14 | You were removed from that location. | Вас убрали из этой локации. | components/inbox/labels.ts |
| 15 | {0, plural, one {# claim} other {# claims}} | {0, plural, one {# обращение} few {# обращения} many {# обращений} other {# обращения}} | components/incidents/incidents-screen.tsx |
| 16 | {0, plural, one {Added # thing to {name}} other {Added # things to {name}}} | {0, plural, one {В «{name}» добавлена # вещь} few {В «{name}» добавлены # вещи} many {В «{name}» добавлено # вещей} other {В «{name}» добавлено # вещи}} | components/incidents/incident-sheet.tsx |
| 17 | {0, plural, one {Ended # thing} other {Ended # things}} | {0, plural, one {Списана # вещь} few {Списаны # вещи} many {Списано # вещей} other {Списано # вещи}} | components/incidents/incident-screen.tsx |
| 18 | {0, plural, one {The thing still in use ends on the day of the incident. It leaves your counts and totals, and stays in the history.} other {The # things still in use end on the day of the incident. They leave your counts and totals, and stay in the history.}} | {0, plural, =1 {Вещь, которой ещё пользуются, будет списана датой происшествия. Она исчезнет из подсчётов и итогов, но останется в истории.} one {# вещь, которой ещё пользуются, будет списана датой происшествия. Она исчезнет из подсчётов и итогов, но останется в истории.} few {# вещи, которыми ещё пользуются, будут списаны датой происшествия. Они исчезнут из подсчётов и итогов, но останутся в истории.} many {# вещей, которыми ещё пользуются, будут списаны датой происшествия. Они исчезнут из подсчётов и итогов, но останутся в истории.} other {# вещи, которыми ещё пользуются, будут списаны датой происшествия. Они исчезнут из подсчётов и итогов, но останутся в истории.}} | components/incidents/incident-screen.tsx |
| 19 | {0, plural, one {The thing you chose leaves your counts and totals, and stays in the history.} other {The # things you chose leave your counts and totals, and stay in the history.}} | {0, plural, =1 {Выбранная вещь исчезнет из подсчётов и итогов, но останется в истории.} one {# выбранная вещь исчезнет из подсчётов и итогов, но останется в истории.} few {# выбранные вещи исчезнут из подсчётов и итогов, но останутся в истории.} many {# выбранных вещей исчезнут из подсчётов и итогов, но останутся в истории.} other {# выбранной вещи исчезнут из подсчётов и итогов, но останутся в истории.}} | components/incidents/incident-sheet.tsx |
| 20 | {kind} on {day} | {kind}, {day} | components/incidents/labels.ts |
| 21 | {n, plural, one {Add # thing to an incident} other {Add # things to an incident}} | {n, plural, one {Добавить # вещь в происшествие} few {Добавить # вещи в происшествие} many {Добавить # вещей в происшествие} other {Добавить # вещи в происшествие}} | components/incidents/incident-sheet.tsx |
| 22 | A new incident | Новое происшествие | components/incidents/incident-sheet.tsx |
| 23 | A thing | Вещь | components/incidents/incident-screen.tsx |
| 24 | Add a document | Добавить документ | components/incidents/incident-screen.tsx |
| 25 | Add them to | Куда добавить | components/incidents/incident-sheet.tsx |
| 26 | An owner or admin records a burglary, fire, flood or loss here. | Кражу со взломом, пожар, затопление или утрату записывает здесь владелец или администратор. | components/incidents/incidents-screen.tsx |
| 27 | Back to this location's incidents | Назад к происшествиям этой локации | components/incidents/incident-sheet.tsx |
| 28 | Choose a location. | Выберите локацию. | components/incidents/incident-sheet.tsx |
| 29 | Claim pack | Пакет для страховой | components/incidents/incident-screen.tsx |
| 30 | Claims under {name} | Обращения: {name} | components/incidents/incident-screen.tsx |
| 31 | Delete {name}? | Удалить {name}? | components/incidents/incident-screen.tsx |
| 32 | Documents | Документы | components/incidents/incident-screen.tsx |
| 33 | Documents for {name} | Документы: {name} | components/incidents/incident-screen.tsx |
| 34 | Edit the incident | Изменить происшествие | components/incidents/incident-sheet.tsx |
| 35 | For the insurer | Для страховой | components/incidents/incident-screen.tsx |
| 36 | If something is stolen, burnt, flooded or lost, record it here, or select the things in a location's list and choose Add to incident. | Если что-то украли, оно сгорело, затоплено или потеряно, запишите это здесь или выберите вещи в списке локации и нажмите «Добавить в происшествие». | components/incidents/incidents-screen.tsx |
| 37 | Incident | Происшествие | components/incidents/incident-screen.tsx |
| 38 | Incidents | Происшествия | components/incidents/incidents-screen.tsx |
| 39 | Insurance report | Отчёт для страховой | components/incidents/incident-screen.tsx |
| 40 | Insurer: <0>{0}</0> | Страховщик: <0>{0}</0> | components/incidents/incidents-screen.tsx |
| 41 | Insurer's reference | Номер дела у страховщика | components/incidents/incident-screen.tsx |
| 42 | Insurer's reference (optional) | Номер дела у страховщика (необязательно) | components/incidents/incident-sheet.tsx |
| 43 | It can't be in the future. | Дата не может быть в будущем. | components/incidents/incident-sheet.tsx |
| 44 | Keep the notes under {NOTES_MAX} characters. | Заметки должны быть короче {NOTES_MAX} символов. | components/incidents/incident-sheet.tsx |
| 45 | Kind or reference | Вид или номер дела | components/incidents/incidents-screen.tsx |
| 46 | Mark these destroyed | Отметить уничтоженными | components/incidents/labels.ts |
| 47 | Mark these lost | Отметить потерянными | components/incidents/labels.ts |
| 48 | Mark these stolen | Отметить украденными | components/incidents/labels.ts |
| 49 | Needs a connection: recording an incident waits until you're back online. | Нужен интернет: записать происшествие можно будет, когда вы снова будете онлайн. | components/incidents/incidents-screen.tsx |
| 50 | New incident | Новое происшествие | components/incidents/incident-sheet.tsx |
| 51 | No incidents | Происшествий нет | components/incidents/incidents-screen.tsx |
| 52 | Nothing yet. In the location's list, choose Select, pick the things, then Add to incident. | Пока ничего. В списке локации нажмите «Выбрать», отметьте вещи, затем нажмите «Добавить в происшествие». | components/incidents/incident-screen.tsx |
| 53 | Pick the day it happened. | Выберите день, когда это случилось. | components/incidents/incident-sheet.tsx |
| 54 | Police reference (optional) | Номер дела в полиции (необязательно) | components/incidents/incident-sheet.tsx |
| 55 | Police: <0>{0}</0> | Полиция: <0>{0}</0> | components/incidents/incidents-screen.tsx |
| 56 | Record | Записать | components/incidents/incident-sheet.tsx |
| 57 | Recorded {name} | Записано: {name} | components/incidents/incident-sheet.tsx |
| 58 | Recorded by | Кто записал | components/incidents/incident-screen.tsx |
| 59 | Report | Отчёт | components/incidents/route-error.tsx |
| 60 | Search incidents | Поиск происшествий | components/incidents/incidents-screen.tsx |
| 61 | Take {0} out of the incident | Убрать {0} из происшествия | components/incidents/incident-screen.tsx |
| 62 | Take out | Убрать | components/incidents/incident-screen.tsx |
| 63 | The things stay as they are; only the incident and its references go. You can undo this for 7 days from the history. | Вещи остаются как есть; удаляются только происшествие и его номера дел. Отменить это можно в истории в течение 7 дней. | components/incidents/incident-screen.tsx |
| 64 | Things in {name} | Вещи: {name} | components/incidents/incident-screen.tsx |
| 65 | Took {what} out of {name} | Убрано: {what} ({name}) | components/incidents/incident-screen.tsx |
| 66 | What happened | Что случилось | components/incidents/incident-sheet.tsx |
| 67 | What it affected | Что пострадало | components/incidents/incident-screen.tsx |
| 68 | (no longer in use) | (больше не используется) | components/insights/insights-screen.tsx |
| 69 | {0, plural, one {# purchase} other {# purchases}} | {0, plural, one {# покупка} few {# покупки} many {# покупок} other {# покупки}} | components/insights/insights-screen.tsx |
| 70 | {0} of {1} valued | оценено {0} из {1} | components/insights/insights-screen.tsx |
| 71 | {0} so far | {0} на сегодня | components/insights/insights-screen.tsx |
| 72 | {unpriced, plural, one {# purchase has no amount and isn't in the totals.} other {# purchases have no amount and aren't in the totals.}} | {unpriced, plural, one {У # покупки нет суммы, и она не входит в итоги.} few {У # покупок нет суммы, и они не входят в итоги.} many {У # покупок нет суммы, и они не входят в итоги.} other {У # покупки нет суммы, и они не входят в итоги.}} | components/insights/insights-screen.tsx |
| 73 | Capture a receipt | Добавить чек | components/insights/insights-screen.tsx |
| 74 | cost {0}, covered {1} | затраты {0}, покрыто {1} | components/insights/insights-screen.tsx |
| 75 | Cover ended | Гарантия истекла | components/insights/insights-screen.tsx |
| 76 | Covered now: {0} of {1} things | Сейчас на гарантии вещей: {0} из {1} | components/insights/insights-screen.tsx |
| 77 | Each thing in use at its latest valuation. Things without one count, but add nothing. | Каждая используемая вещь по её последней оценке. Вещи без оценки считаются, но ничего не добавляют к сумме. | components/insights/insights-screen.tsx |
| 78 | Each vehicle per year | Транспорт по годам | components/insights/insights-screen.tsx |
| 79 | Each vehicle per year, {currency} | Транспорт по годам, {currency} | components/insights/insights-screen.tsx |
| 80 | Ending soon | Скоро истекает | components/insights/insights-screen.tsx |
| 81 | Ends {0} | Истекает {0} | components/insights/insights-screen.tsx |
| 82 | Fees & insurance | Сборы и страховка | components/insights/insights-screen.tsx |
| 83 | Fills: {0}, services: {1} | Заправок: {0}, обслуживаний: {1} | components/insights/insights-screen.tsx |
| 84 | Insights is off in your locations | Аналитика в ваших локациях выключена | components/insights/insights-screen.tsx |
| 85 | Insights is part of Money. An owner or admin turns Money on in the location's settings, under What to track. | Аналитика — часть раздела «Деньги». Его включает владелец или администратор в настройках локации, в «Что отслеживать». | components/insights/insights-screen.tsx |
| 86 | Insights shows the locations where Money is on. Pick another location. | Аналитика показывает локации, где включены «Деньги». Выберите другую локацию. | components/insights/insights-screen.tsx |
| 87 | Loading insights | Загрузка аналитики | components/insights/insights-screen.tsx |
| 88 | Money is off here | «Деньги» здесь выключены | components/insights/insights-screen.tsx |
| 89 | No full years yet. | Полных лет пока нет. | components/insights/insights-screen.tsx |
| 90 | No purchases yet | Покупок пока нет | components/insights/insights-screen.tsx |
| 91 | No things yet. | Вещей пока нет. | components/insights/insights-screen.tsx |
| 92 | No vehicles yet. | Транспорта пока нет. | components/insights/insights-screen.tsx |
| 93 | not compared with full years | не сравнивается с полными годами | components/insights/insights-screen.tsx |
| 94 | Other places ({0}) | Другие места ({0}) | components/insights/insights-screen.tsx |
| 95 | purchases | покупки | components/insights/insights-screen.tsx |
| 96 | Purchases | Покупки | components/insights/insights-screen.tsx |
| 97 | Purchases per year | Покупки по годам | components/insights/insights-screen.tsx |
| 98 | Purchases per year. Arrow keys move between years. | Покупки по годам. Стрелки переключают годы. | components/insights/insights-screen.tsx |
| 99 | Receipts you capture or add to things show up here, by the year you bought. | Чеки, которые вы добавляете сами или к вещам, появятся здесь по году покупки. | components/insights/insights-screen.tsx |
| 100 | Repairs resolved, {year}: {0} | Завершено ремонтов, {year}: {0} | components/insights/insights-screen.tsx |
| 101 | Running cost per month, {currency} | Затраты на содержание по месяцам, {currency} | components/insights/insights-screen.tsx |
| 102 | Running cost per month. Arrow keys move between months and categories. | Затраты на содержание по месяцам. Стрелки переключают месяцы и категории. | components/insights/insights-screen.tsx |
| 103 | See all on Expiring | Открыть «Истекающее» | components/insights/insights-screen.tsx |
| 104 | See all vehicles ({0} more) | Показать весь транспорт (ещё {0}) | components/insights/insights-screen.tsx |
| 105 | Service & parts | Обслуживание и запчасти | components/insights/insights-screen.tsx |
| 106 | Spending on things | Траты на вещи | components/insights/insights-screen.tsx |
| 107 | Spent | Потрачено | components/insights/insights-screen.tsx |
| 108 | Spent per year, {currency} | Потрачено по годам, {currency} | components/insights/insights-screen.tsx |
| 109 | Spent per year. Arrow keys move between years. | Потрачено по годам. Стрелки переключают годы. | components/insights/insights-screen.tsx |
| 110 | Total, {period} | Всего, {period} | components/insights/insights-screen.tsx |
| 111 | Under warranty | На гарантии | components/insights/insights-screen.tsx |
| 112 | Value by place | Стоимость по местам | components/insights/insights-screen.tsx |
| 113 | Valued: {0} of {1} things | Оценено вещей: {0} из {1} | components/insights/insights-screen.tsx |
| 114 | Vehicle | Транспорт | components/insights/insights-screen.tsx |
| 115 | Vehicle costs | Затраты на транспорт | components/insights/insights-screen.tsx |
| 116 | Warranty coverage | Гарантийное покрытие | components/insights/insights-screen.tsx |
| 117 | Year | Год | components/insights/insights-screen.tsx |
| 118 | {0, plural, one {# part not in the kit} other {# parts not in the kit}} | {0, plural, one {# часть не в наборе} few {# части не в наборе} many {# частей не в наборе} other {# части не в наборе}} | components/kits/kit-section.tsx |
| 119 | A kit remembers what should be in it: move a part out or lend it, and the kit still knows. | Набор помнит, что в нём должно быть: переложите часть в другое место или одолжите её — набор всё равно это знает. | components/kits/kit-section.tsx |
| 120 | Add a part | Добавить часть | components/kits/kit-section.tsx |
| 121 | Check this kit | Проверить набор | components/kits/kit-section.tsx |
| 122 | Complete | Всё на месте | components/kits/kit-section.tsx |
| 123 | Couldn't change it | Не удалось изменить | components/kits/kit-section.tsx |
| 124 | Couldn't put it back | Не удалось вернуть на место | components/kits/kit-section.tsx |
| 125 | Edit parts | Изменить части | components/kits/kit-section.tsx |
| 126 | Elsewhere | В другом месте | components/kits/kit-section.tsx |
| 127 | in <0>{0}</0> | место: <0>{0}</0> | components/kits/kit-section.tsx |
| 128 | In the kit | В наборе | components/kits/kit-section.tsx |
| 129 | Its parts stay where they are; only the list goes. You can undo this for 7 days. | Части остаются на своих местах; удаляется только список. Отменить это можно в течение 7 дней. | components/kits/kit-section.tsx |
| 130 | Loading the kit | Загрузка набора | components/kits/kit-section.tsx |
| 131 | Made a kit | Стало набором | components/kits/kit-section.tsx |
| 132 | Make {0} a kit | Сделать набором: {0} | components/kits/kit-section.tsx |
| 133 | Make this a kit | Сделать набором | components/kits/kit-section.tsx |
| 134 | No longer a kit | Больше не набор | components/kits/kit-section.tsx |
| 135 | No longer a kit? | Больше не набор? | components/kits/kit-section.tsx |
| 136 | Not a kit | Не набор | components/kits/kit-section.tsx |
| 137 | Nothing in it yet: add its parts below. | Пока пусто: добавьте части ниже. | components/kits/kit-section.tsx |
| 138 | Parts | Части | components/kits/kit-section.tsx |
| 139 | Parts changed | Части изменены | components/kits/kit-section.tsx |
| 140 | Parts of {0} | Части: {0} | components/kits/kit-section.tsx |
| 141 | Put back | Вернуть на место | components/kits/kit-section.tsx |
| 142 | Put back in {0} | Возвращено на место: {0} | components/kits/kit-section.tsx |
| 143 | Put it back anyway | Всё равно вернуть | components/kits/kit-section.tsx |
| 144 | Search things here | Поиск вещей здесь | components/kits/kit-section.tsx |
| 145 | with <0>{0}</0> | (<0>{0}</0>) | components/kits/kit-section.tsx |
| 146 | With <0>{0}</0> since {1} | Одолжено: <0>{0}</0>, с {1} | components/kits/kit-section.tsx |
| 147 | With someone | У кого-то | components/kits/kit-section.tsx |
| 148 | {0, plural, one {# label sent to the printer} other {# labels sent to the printer}} | {0, plural, one {# этикетка отправлена на принтер} few {# этикетки отправлены на принтер} many {# этикеток отправлено на принтер} other {# этикетки отправлено на принтер}} | components/label-webhook/print-dialog.tsx |
| 149 | Add a parameter | Добавить параметр | components/label-webhook/connection-settings.tsx |
| 150 | At most 200 characters. | Не больше 200 символов. | components/label-webhook/connection-settings.tsx |
| 151 | At most 500 characters. | Не больше 500 символов. | components/label-webhook/connection-settings.tsx |
| 152 | Change the webhook | Изменить вебхук | components/label-webhook/connection-settings.tsx |
| 153 | Changed {0} | Изменено {0} | components/label-webhook/connection-settings.tsx |
| 154 | Changing the URL or header removes the saved secret — enter it again to keep signing. | При смене URL или заголовка сохранённый секрет удаляется — введите его снова, чтобы запросы и дальше подписывались. | components/label-webhook/connection-settings.tsx |
| 155 | Copies | Копии | components/label-webhook/print-dialog.tsx |
| 156 | Fewer | Меньше | components/label-webhook/print-dialog.tsx |
| 157 | Give the name and its value, or remove the row. | Укажите имя и значение или уберите строку. | components/label-webhook/connection-settings.tsx |
| 158 | Header name | Имя заголовка | components/label-webhook/connection-settings.tsx |
| 159 | Its ID is still being made. Try again in a moment. | ID ещё создаётся. Повторите через минуту. | components/label-webhook/print-dialog.tsx |
| 160 | Kept couldn't reach the receiver. | Kept не смог связаться с получателем. | components/label-webhook/words.ts |
| 161 | Kept couldn't save the webhook | Kept не смог сохранить вебхук | components/label-webhook/connection-settings.tsx |
| 162 | Kept couldn't send the sample | Kept не смог отправить образец | components/label-webhook/connection-settings.tsx |
| 163 | Label webhook | Вебхук этикеток | components/label-webhook/connection-settings.tsx |
| 164 | Label webhook removed | Вебхук этикеток убран | components/label-webhook/connection-settings.tsx |
| 165 | Label webhook saved | Вебхук этикеток сохранён | components/label-webhook/connection-settings.tsx |
| 166 | Label webhook set up | Вебхук этикеток настроен | components/label-webhook/connection-settings.tsx |
| 167 | Letters, digits and _ . - only, up to 64 characters. | Только буквы, цифры и _ . -, до 64 символов. | components/label-webhook/connection-settings.tsx |
| 168 | Letters, digits and hyphens, starting with a letter. Not a name HTTP or Kept uses itself, such as Host, Cookie, Content-* or Kept-*. | Буквы, цифры и дефисы, первой идёт буква. Нельзя имена, которые использует HTTP или сам Kept: Host, Cookie, Content-* или Kept-*. | components/label-webhook/connection-settings.tsx |
| 169 | No #fragment in the address. | В адресе не должно быть #фрагмента. | components/label-webhook/connection-settings.tsx |
| 170 | No authentication | Без аутентификации | components/label-webhook/connection-settings.tsx |
| 171 | No header | Без заголовка | components/label-webhook/connection-settings.tsx |
| 172 | No secret | Без секрета | components/label-webhook/connection-settings.tsx |
| 173 | Optional name and value pairs, sent in every request. For example a printer name or a label size. | Необязательные пары «имя и значение», которые отправляются в каждом запросе. Например, имя принтера или размер этикетки. | components/label-webhook/connection-settings.tsx |
| 174 | Optional. Sent in the header above, and used to sign every request. For Authorization, enter the whole value, for example Bearer abc123. | Необязательно. Отправляется в заголовке, указанном выше, и подписывает каждый запрос. Для Authorization введите значение целиком, например Bearer abc123. | components/label-webhook/connection-settings.tsx |
| 175 | Optional. The header the secret travels in, for example Authorization. | Необязательно. Заголовок, в котором передаётся секрет, например Authorization. | components/label-webhook/connection-settings.tsx |
| 176 | Parameter name {0} | Имя параметра {0} | components/label-webhook/connection-settings.tsx |
| 177 | Parameter value {0} | Значение параметра {0} | components/label-webhook/connection-settings.tsx |
| 178 | Parameters | Параметры | components/label-webhook/connection-settings.tsx |
| 179 | Print goes back to the browser's print dialog for everyone here. The saved secret is deleted. | Печать у всех здесь снова пойдёт через диалог печати браузера. Сохранённый секрет удаляется. | components/label-webhook/connection-settings.tsx |
| 180 | Print in browser instead | Распечатать в браузере | components/label-webhook/print-dialog.tsx |
| 181 | Print label | Распечатать этикетку | components/label-webhook/print-dialog.tsx |
| 182 | Print then sends the label's data (name, short code, place) to an address you run, such as a print bridge or n8n. Kept doesn't talk to the printer itself. | Тогда печать отправляет данные этикетки (название, короткий код, место) на ваш адрес, например в мост печати или n8n. С самим принтером Kept не общается. | components/label-webhook/connection-settings.tsx |
| 183 | Printable characters, no space at the start or end, at most 512. | Печатные символы, без пробела в начале и в конце, не больше 512. | components/label-webhook/connection-settings.tsx |
| 184 | Remove parameter {0} | Убрать параметр {0} | components/label-webhook/connection-settings.tsx |
| 185 | Remove secret | Убрать секрет | components/label-webhook/connection-settings.tsx |
| 186 | Remove the label webhook? | Убрать вебхук этикеток? | components/label-webhook/connection-settings.tsx |
| 187 | Remove webhook | Убрать вебхук | components/label-webhook/connection-settings.tsx |
| 188 | Requests are sent unsigned and without authentication. | Запросы отправляются без подписи и без аутентификации. | components/label-webhook/connection-settings.tsx |
| 189 | Save the webhook again | Сохраните вебхук снова | components/label-webhook/connection-settings.tsx |
| 190 | Saved – leave empty to keep it. | Сохранён — оставьте поле пустым, чтобы не менять. | components/label-webhook/connection-settings.tsx |
| 191 | Saved settings need to be saved again | Сохранённые настройки нужно сохранить снова | components/label-webhook/connection-settings.tsx |
| 192 | [webhook secret] Secret | Секрет | components/label-webhook/connection-settings.tsx |
| 193 | Secret saved | Секрет сохранён | components/label-webhook/connection-settings.tsx |
| 194 | Sending… | Отправка… | components/label-webhook/print-dialog.tsx |
| 195 | Set up a webhook | Настроить вебхук | components/label-webhook/connection-settings.tsx |
| 196 | Signature only | Только подпись | components/label-webhook/connection-settings.tsx |
| 197 | Test webhook | Проверить вебхук | components/label-webhook/connection-settings.tsx |
| 198 | That address is on a private network. An instance admin can allow it in Admin → Settings. | Этот адрес в частной сети. Администратор сервера может разрешить его в «Администрирование → Настройки». | components/label-webhook/words.ts |
| 199 | That name is used twice. | Это имя использовано дважды. | components/label-webhook/connection-settings.tsx |
| 200 | The label wasn't sent | Этикетка не отправлена | components/label-webhook/print-dialog.tsx |
| 201 | The printer didn't take the label | Принтер не принял этикетку | components/label-webhook/print-dialog.tsx |
| 202 | The receiver answered {0}. | Получатель ответил {0}. | components/label-webhook/connection-settings.tsx |
| 203 | The receiver answered {status} and refused the label. | Получатель ответил {status} и отклонил этикетку. | components/label-webhook/words.ts |
| 204 | The receiver answered with a redirect, which Kept doesn't follow. Use the address it leads to. | Получатель ответил перенаправлением, а Kept по ним не переходит. Укажите адрес, на который оно ведёт. | components/label-webhook/words.ts |
| 205 | The receiver didn't answer in time. | Получатель не ответил вовремя. | components/label-webhook/words.ts |
| 206 | The receiver didn't take the label. | Получатель не принял этикетку. | components/label-webhook/words.ts |
| 207 | The receiver didn't take the sample | Получатель не принял образец | components/label-webhook/connection-settings.tsx |
| 208 | The receiver took the sample | Получатель принял образец | components/label-webhook/connection-settings.tsx |
| 209 | The saved secret is removed | Сохранённый секрет удалён | components/label-webhook/connection-settings.tsx |
| 210 | The saved webhook can't be read, either because it no longer matches its sealed copy or because this server's secret key changed, so Print can't send. Fill it in again and save to repair it, or remove it. The saved secret and parameters are not kept: enter them again. | Сохранённый вебхук не читается: он больше не совпадает со своей запечатанной копией или сменился секретный ключ этого сервера, поэтому печать не может ничего отправить. Заполните его заново и сохраните, чтобы исправить, или уберите. Сохранённые секрет и параметры не остаются: введите их снова. | components/label-webhook/connection-settings.tsx |
| 211 | The secret field was emptied: enter the secret again. | Поле секрета очищено: введите секрет снова. | components/label-webhook/connection-settings.tsx |
| 212 | The secret is removed when you save. | Секрет удалится, когда вы сохраните. | components/label-webhook/connection-settings.tsx |
| 213 | The secret is sent in clear text | Секрет передаётся открытым текстом | components/label-webhook/connection-settings.tsx |
| 214 | The test sends a real sample label to the saved address. The receiver may really print a label. | Проверка отправляет на сохранённый адрес настоящий образец этикетки. Получатель может действительно её распечатать. | components/label-webhook/connection-settings.tsx |
| 215 | This address starts with http://, so anyone on the network path can read the secret and the label data. Use an https:// address if the receiver offers one. | Этот адрес начинается с http://, поэтому секрет и данные этикетки может прочитать любой на пути в сети. Используйте адрес https://, если он есть у получателя. | components/label-webhook/connection-settings.tsx |
| 216 | To the printer | На принтер | components/label-webhook/print-dialog.tsx |
| 217 | Webhook address | Адрес вебхука | components/label-webhook/connection-settings.tsx |
| 218 | Where Kept sends the label. For example https://labels.example.com/print. | Куда Kept отправляет этикетку. Например, https://labels.example.com/print. | components/label-webhook/connection-settings.tsx |
| 219 | Without a header name, the secret only signs the request (Kept-Signature). It is not sent as a header. | Без имени заголовка секрет только подписывает запрос (Kept-Signature). В заголовке он не отправляется. | components/label-webhook/connection-settings.tsx |
| 220 | {0, plural, one {# name is too long for this label} other {# names are too long for this label}} | {0, plural, one {# название слишком длинное для этой этикетки} few {# названия слишком длинные для этой этикетки} many {# названий слишком длинные для этой этикетки} other {# названия слишком длинные для этой этикетки}} | components/labels/batch-builder.tsx |
| 221 | {0} (copy) | {0} (копия) | components/labels/label-setup.tsx |
| 222 | {0} mm | {0} мм | components/labels/sheet.tsx |
| 223 | {a} × {b} in | {a}″ × {b}″ | components/labels/stock-picker.tsx |
| 224 | {a} × {b} mm | {a} × {b} мм | components/labels/stock-picker.tsx |
| 225 | {cell} roll | Рулон {cell} | components/labels/stock-picker.tsx |
| 226 | {cols} × {rows} labels, each {cell} | Этикеток: {cols} × {rows}, каждая {cell} | components/labels/label-setup.tsx |
| 227 | {cols} × {rows}, each {cell} | {cols} × {rows}, каждая {cell} | components/labels/stock-picker.tsx |
| 228 | {cols} × {rows}, each {cell}, any office printer | {cols} × {rows}, каждая {cell}, любой офисный принтер | components/labels/stock-picker.tsx |
| 229 | {cols} × {rows}, each {cell}, QR and code only | {cols} × {rows}, каждая {cell}, только QR и код | components/labels/stock-picker.tsx |
| 230 | {count, plural, one {Print # label} other {Print # labels}} | {count, plural, one {Распечатать # этикетку} few {Распечатать # этикетки} many {Распечатать # этикеток} other {Распечатать # этикетки}} | components/labels/batch-builder.tsx |
| 231 | {count}: {list} | {count}: {list} | components/labels/batch-summary.ts |
| 232 | {more, plural, one {# more} other {# more}} | {more, plural, one {ещё #} few {ещё #} many {ещё #} other {ещё #}} | components/labels/batch-summary.ts |
| 233 | {n, plural, one {# blank label} other {# blank labels}} | {n, plural, one {# пустая этикетка} few {# пустые этикетки} many {# пустых этикеток} other {# пустой этикетки}} | components/labels/batch-summary.ts |
| 234 | {n, plural, one {# label} other {# labels}} | {n, plural, one {# этикетка} few {# этикетки} many {# этикеток} other {# этикетки}} | components/labels/batch-summary.ts |
| 235 | {other, plural, one {# can't be labelled here: it is in the trash or in another location.} other {# can't be labelled here: they are in the trash or in another location.}} | {other, plural, one {Без этикетки останется #: в корзине или в другой локации.} few {Без этикетки останутся #: в корзине или в другой локации.} many {Без этикетки останутся #: в корзине или в другой локации.} other {Без этикетки останутся #: в корзине или в другой локации.}} | components/labels/batch-builder.tsx |
| 236 | {paper} sheet, {count} | Лист {paper}, {count} | components/labels/stock-picker.tsx |
| 237 | {pending, plural, one {# is waiting to sync: its ID is still pending.} other {# are waiting to sync: their IDs are still pending.}} | {pending, plural, one {# ждёт синхронизации: ID ещё не готов.} few {# ждут синхронизации: их ID ещё не готовы.} many {# ждут синхронизации: их ID ещё не готовы.} other {# ждут синхронизации: их ID ещё не готовы.}} | components/labels/batch-builder.tsx |
| 238 | {pending, plural, one {# thing was left out: its ID is still pending.} other {# things were left out: their IDs are still pending.}} | {pending, plural, one {# вещь пропущена: её ID ещё не готов.} few {# вещи пропущены: их ID ещё не готовы.} many {# вещей пропущено: их ID ещё не готовы.} other {# вещи пропущено: их ID ещё не готовы.}} | components/labels/batch-builder.tsx |
| 239 | {usedN} already used | Уже использовано: {usedN} | components/labels/start-cell.tsx |
| 240 | {width} in tape | Лента {width}″ | components/labels/stock-picker.tsx |
| 241 | {width} mm tape | Лента {width} мм | components/labels/stock-picker.tsx |
| 242 | <0>{name}</0> and its calibration go for everyone who prints with it. | <0>{name}</0> и калибровка исчезнут у всех, кто печатает на этом принтере. | components/labels/label-setup.tsx |
| 243 | <0>{name}</0> goes from the stock picker in every location of this account. Batches printed on it reprint on the default sheet. | <0>{name}</0> исчезнет из выбора листов во всех локациях этого аккаунта. Партии, напечатанные на нём, при повторной печати пойдут на лист по умолчанию. | components/labels/label-setup.tsx |
| 244 | A built-in sheet's figures, to adjust to yours. | Размеры встроенного листа, которые можно подогнать под ваш. | components/labels/sheet-editor.tsx |
| 245 | A figure is out of range. | Значение вне допустимых пределов. | components/labels/sheet-editor.tsx |
| 246 | A printer's correction, for when its labels land a little off. Choose it when printing; it moves every sheet printed with it. | Поправка для принтера, у которого этикетки немного смещаются. Выберите её при печати: она сдвигает каждый лист, напечатанный с ней. | components/labels/label-setup.tsx |
| 247 | A sheet holds at most 200 labels. | На листе помещается не больше 200 этикеток. | components/labels/sheet-editor.tsx |
| 248 | A smaller QR code. Scan it with Kept's scanner. | QR-код поменьше. Сканируйте его сканером Kept. | components/labels/stock-picker.tsx |
| 249 | A4 | A4 | components/labels/label-setup.tsx |
| 250 | Across, the margins, labels and gaps come to {sum}; the page is {size} wide. | По ширине поля, этикетки и промежутки дают {sum}; ширина страницы — {size}. | components/labels/sheet-editor.tsx |
| 251 | Add one for a sheet the built-in stocks don't cover. | Добавьте шаблон для листа, которого нет среди встроенных. | components/labels/label-setup.tsx |
| 252 | Add your printer, print the test page, then enter how far off it is. | Добавьте принтер, распечатайте тестовую страницу и введите, насколько она смещена. | components/labels/label-setup.tsx |
| 253 | An empty A4 sheet | Пустой лист A4 | components/labels/sheet-editor.tsx |
| 254 | Any phone camera opens it. | Откроет камера любого телефона. | components/labels/stock-picker.tsx |
| 255 | Between a label and the one below. | Между этикеткой и той, что ниже. | components/labels/sheet-editor.tsx |
| 256 | Between two labels side by side. | Между двумя соседними этикетками. | components/labels/sheet-editor.tsx |
| 257 | Blank labels | Пустые этикетки | components/labels/batch-builder.tsx |
| 258 | Bottom margin | Нижнее поле | components/labels/sheet-editor.tsx |
| 259 | Change printer | Изменить принтер | components/labels/label-setup.tsx |
| 260 | Change sheet template | Изменить шаблон листа | components/labels/label-setup.tsx |
| 261 | Check that the labels sit inside their cells and that one scans. Yes records today as their print date. | Проверьте, что этикетки не выходят за свои ячейки и что одна из них сканируется. Ответ «Да» запишет сегодня как дату печати. | components/labels/printed-ok.tsx |
| 262 | Check the figure that is off; Kept won't change one to make them fit. | Проверьте неверное значение; Kept не будет менять их, чтобы всё сошлось. | components/labels/sheet-editor.tsx |
| 263 | Corrected | С поправкой | components/labels/label-setup.tsx |
| 264 | Correction | Поправка | components/labels/label-setup.tsx |
| 265 | Delete this printer? | Удалить этот принтер? | components/labels/label-setup.tsx |
| 266 | Delete this sheet template? | Удалить этот шаблон листа? | components/labels/label-setup.tsx |
| 267 | Down, the margins, labels and gaps come to {sum}; the page is {size} high. | По высоте поля, этикетки и промежутки дают {sum}; высота страницы — {size}. | components/labels/sheet-editor.tsx |
| 268 | Each blank label gets its own code when you print. | Каждая пустая этикетка получит свой код при печати. | components/labels/batch-builder.tsx |
| 269 | Each label: QR code and short ID | На каждой этикетке: QR-код и короткий ID | components/labels/start-cell.tsx |
| 270 | Each label: QR code and short ID. The codes are made when you print. | На каждой этикетке: QR-код и короткий ID. Коды создаются при печати. | components/labels/start-cell.tsx |
| 271 | Each label: QR code, name, where it is and short ID | На каждой этикетке: QR-код, название, где лежит и короткий ID | components/labels/start-cell.tsx |
| 272 | Enter a figure. | Введите число. | components/labels/sheet-editor.tsx |
| 273 | Every place in here with no printed label, the ones never labelled too: each gets its ID now. | Все места внутри без напечатанной этикетки, включая те, у которых её никогда не было: каждое сразу получит свой ID. | components/labels/batch-builder.tsx |
| 274 | Every thing in here with no printed label. | Все вещи внутри без напечатанной этикетки. | components/labels/batch-builder.tsx |
| 275 | Everything here already has a printed label. | Здесь у всего уже есть напечатанные этикетки. | components/labels/batch-builder.tsx |
| 276 | Everything listed has been printed since. | Всё из списка с тех пор уже распечатано. | components/labels/batch-builder.tsx |
| 277 | Fill in every figure to check that they add up to the page. | Заполните все размеры, чтобы проверить, что вместе они дают страницу. | components/labels/sheet-editor.tsx |
| 278 | From {low} to {high} %. | От {low} до {high} %. | components/labels/printer-editor.tsx |
| 279 | From −{most} to {most}. | От −{most} до {most}. | components/labels/printer-editor.tsx |
