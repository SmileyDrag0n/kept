# Batch 20 review (src/components/scan/session … src/components/sheet)

Edit `tr-20.txt` (index|Russian), then `node .tmp/ru/tr2out.mjs 20 && node .tmp/ru/po.mjs merge 20`.

| # | English | Russian | File |
|---|---|---|---|
| 0 | Stop the walk | Остановить обход | components/scan/session/camera.tsx |
| 1 | Summary | Сводка | components/scan/session/session-screen.tsx |
| 2 | That's a place's label. Count it from its own page. | Это этикетка места. Пересчитайте его с его собственной страницы. | components/scan/session/session-screen.tsx |
| 3 | The camera is off in this demo. Play a recorded walk past the sample labels. | В этом демо камера выключена. Включите запись обхода с примерами этикеток. | components/scan/session/camera.tsx |
| 4 | The camera isn't available | Камера недоступна | components/scan/session/camera.tsx |
| 5 | This phone couldn't keep the session. Keep the screen open. | Этот телефон не смог сохранить сеанс. Не закрывайте экран. | components/scan/session/session-screen.tsx |
| 6 | This session is full: finish it, then start another. | Этот сеанс заполнен: завершите его и начните новый. | components/scan/session/session-screen.tsx |
| 7 | Torch | Фонарик | components/scan/session/camera.tsx |
| 8 | Torch off | Выключить фонарик | components/scan/session/camera.tsx |
| 9 | Type codes, or use a USB or Bluetooth barcode scanner. | Вводите коды или подключите сканер штрихкодов по USB или Bluetooth. | components/scan/session/camera.tsx |
| 10 | Undo last read | Отменить последнее сканирование | components/scan/session/session-screen.tsx |
| 11 | Undo the whole session | Отменить весь сеанс | components/scan/session/summary.tsx |
| 12 | Undone. | Отменено. | components/scan/session/summary.tsx |
| 13 | Unmatched ({0}) | Не опознано ({0}) | components/scan/session/summary.tsx |
| 14 | View only ({0}) | Только просмотр ({0}) | components/scan/session/summary.tsx |
| 15 | View only here | Здесь только просмотр | components/scan/session/session-screen.tsx |
| 16 | Waiting to save. It will save when you're online. | Ожидает сохранения. Сохранится, когда появится интернет. | components/scan/session/summary.tsx |
| 17 | Walk a place or a box: what you scan is seen; the summary shows what's missing. | Обойдите место или проверьте коробку: отсканированное отмечается на месте, а сводка покажет, чего не хватает. | components/scan/session/session-screen.tsx |
| 18 | What it read is not saved. | Прочитанное не сохранится. | components/scan/session/session-screen.tsx |
| 19 | What to count | Что пересчитать | components/scan/session/session-screen.tsx |
| 20 | What to do | Что сделать | components/scan/session/session-screen.tsx |
| 21 | Where things go | Куда складывать | components/scan/session/session-screen.tsx |
| 22 | With {0} ({1}) | У кого: {0} ({1}) | components/scan/session/summary.tsx |
| 23 | You're a viewer: nothing is saved | Вы наблюдатель: ничего не сохраняется | components/scan/session/session-screen.tsx |
| 24 | {0, plural, one {Every month} other {Every # months}} | {0, plural, =1 {Ежемесячно} one {Каждые # месяц} few {Каждые # месяца} many {Каждые # месяцев} other {Каждые # месяца}} | components/schedules/labels.tsx |
| 25 | {0}, {1} | {0}, {1} | components/schedules/complete-sheet.tsx |
| 26 | {days} or at {at} | {days} или на {at} | components/schedules/labels.tsx |
| 27 | {months, plural, one {Every {every} or # month} other {Every {every} or # months}} | {months, plural, one {Каждые {every} или # месяц} few {Каждые {every} или # месяца} many {Каждые {every} или # месяцев} other {Каждые {every} или # месяца}} | components/schedules/labels.tsx |
| 28 | {n, plural, one {In # day} other {In # days}} | {n, plural, one {Через # день} few {Через # дня} many {Через # дней} other {Через # дня}} | components/schedules/labels.tsx |
| 29 | 10% of the interval past the due reading, unless you change it. | На 10% интервала позже срока по счётчику, если не изменить. | components/schedules/snooze-sheet.tsx |
| 30 | A date | Дата | components/schedules/snooze-sheet.tsx |
| 31 | A reading | Показание | components/schedules/snooze-sheet.tsx |
| 32 | A room or spot, like the kitchen for its boiler, or a thing. | Комната или место, например кухня для котла в ней, или вещь. | components/schedules/schedule-sheet.tsx |
| 33 | A whole number of days. | Целое число дней. | components/schedules/schedule-sheet.tsx |
| 34 | A whole number of months, 1 or more. | Целое число месяцев, 1 или больше. | components/schedules/schedule-sheet.tsx |
| 35 | Add line items or an invoice | Добавить строки или счёт | components/schedules/complete-sheet.tsx |
| 36 | At {at} | На {at} | components/schedules/labels.tsx |
| 37 | Boiler service | Обслуживание котла | components/schedules/schedule-sheet.tsx |
| 38 | Choose what it's for. | Выберите, для чего он. | components/schedules/schedule-sheet.tsx |
| 39 | Complete {0} | Готово: {0} | components/schedules/complete-sheet.tsx |
| 40 | Couldn't complete it | Не удалось отметить выполнение | components/schedules/complete-sheet.tsx |
| 41 | Couldn't delete it | Не удалось удалить | components/schedules/schedule-row.tsx |
| 42 | Couldn't skip it | Не удалось пропустить | components/schedules/schedule-row.tsx |
| 43 | Couldn't snooze it | Не удалось отложить | components/schedules/snooze-sheet.tsx |
| 44 | Couldn't unsnooze it | Не удалось снять откладывание | components/schedules/schedule-row.tsx |
| 45 | Delete {0}? | Удалить {0}? | components/schedules/schedule-row.tsx |
| 46 | Deleted {0} | Удалено: {0} | components/schedules/schedule-row.tsx |
| 47 | [schedule state] Done | Выполнено | components/schedules/labels.tsx |
| 48 | Done {day} | Выполнено {day} | components/schedules/labels.tsx |
| 49 | Done: {0} | Выполнено: {0} | components/schedules/complete-sheet.tsx |
| 50 | Enter a number, like 10000. | Введите число, например 10000. | components/schedules/schedule-sheet.tsx |
| 51 | Enter a number, like 60250. | Введите число, например 60250. | components/schedules/complete-sheet.tsx |
| 52 | Every … {0} | Каждые … {0} | components/schedules/schedule-sheet.tsx |
| 53 | Every … months | Каждые … мес. | components/schedules/schedule-sheet.tsx |
| 54 | Every {every} | Каждые {every} | components/schedules/labels.tsx |
| 55 | For | Для чего | components/schedules/schedule-sheet.tsx |
| 56 | Give it a name, like "Boiler service". | Дайте название, например «Обслуживание котла». | components/schedules/schedule-sheet.tsx |
| 57 | Its reminders stop. The services it recorded stay on their thing or place. | Напоминания прекратятся. Записанные обслуживания останутся у своей вещи или места. | components/schedules/schedule-row.tsx |
| 58 | Last done | Последний раз | components/schedules/schedule-sheet.tsx |
| 59 | Last done {day} | Последний раз {day} | components/schedules/labels.tsx |
| 60 | Log a service | Записать обслуживание | components/schedules/schedule-row.tsx |
| 61 | No due date yet | Срока пока нет | components/schedules/labels.tsx |
| 62 | Once | Один раз | components/schedules/schedule-sheet.tsx |
| 63 | Once, on {day} | Один раз, {day} | components/schedules/labels.tsx |
| 64 | Optional: count on a meter too, whichever comes first. | Необязательно: считать и по счётчику, что наступит раньше. | components/schedules/schedule-sheet.tsx |
| 65 | Optional. | Необязательно. | components/schedules/complete-sheet.tsx |
| 66 | Optional. It was due at {dueAt}. | Необязательно. Срок был на {dueAt}. | components/schedules/complete-sheet.tsx |
| 67 | Optional. The count starts here; today if you leave it. | Необязательно. Отсчёт начнётся отсюда; если оставить пустым, с сегодняшнего дня. | components/schedules/schedule-sheet.tsx |
| 68 | Pick a day after today. | Выберите день после сегодняшнего. | components/schedules/snooze-sheet.tsx |
| 69 | Pick the day it was done. | Выберите день, когда это сделали. | components/schedules/complete-sheet.tsx |
| 70 | Pick the day it's due. | Выберите срок. | components/schedules/schedule-sheet.tsx |
| 71 | Repeats | Повторяется | components/schedules/schedule-sheet.tsx |
| 72 | Saved {0} | Сохранено: {0} | components/schedules/schedule-sheet.tsx |
| 73 | Search rooms, spots and things | Поиск комнат, мест и вещей | components/schedules/schedule-sheet.tsx |
| 74 | Set how often: every so many months or units, or a date. | Укажите, как часто: раз в несколько месяцев, по счётчику или к дате. | components/schedules/schedule-sheet.tsx |
| 75 | Skip once | Пропустить раз | components/schedules/schedule-row.tsx |
| 76 | Skipping {0} once | Один раз пропускается: {0} | components/schedules/schedule-row.tsx |
| 77 | Skipping once | Один раз пропускается | components/schedules/labels.tsx |
| 78 | Snooze {0} | Отложить: {0} | components/schedules/snooze-sheet.tsx |
| 79 | Snooze until | Отложить до | components/schedules/snooze-sheet.tsx |
| 80 | Snooze until, {0} | Отложить до, {0} | components/schedules/snooze-sheet.tsx |
| 81 | Snoozed until {at} | Отложено до {at} | components/schedules/labels.tsx |
| 82 | Snoozed until {day} | Отложено до {day} | components/schedules/labels.tsx |
| 83 | Snoozed until {said} | Отложено до {said} | components/schedules/snooze-sheet.tsx |
| 84 | Unsnooze | Не откладывать | components/schedules/schedule-row.tsx |
| 85 | Unsnoozed {0} | Откладывание снято: {0} | components/schedules/schedule-row.tsx |
| 86 | Upcoming | Предстоит | components/schedules/labels.tsx |
| 87 | {count} found | Найдено: {count} | components/search/palette.tsx |
| 88 | {countText}+ | {countText}+ | components/search/results.tsx |
| 89 | Ask the assistant | Спросить помощника | components/search/palette.tsx |
| 90 | Ask the assistant about “{0}” | Спросить помощника: «{0}» | components/search/palette.tsx |
| 91 | Best match first | Сначала самые подходящие | components/search/results.tsx |
| 92 | close | закрыть | components/search/palette.tsx |
| 93 | Delete {0} | Удалить {0} | components/search/saved-views.tsx |
| 94 | Delete the saved search {name}? | Удалить сохранённый поиск «{name}»? | components/search/saved-views.tsx |
| 95 | Did you mean | Возможно, вы искали | components/search/results.tsx |
| 96 | Documents need a connection | Для документов нужен интернет | components/search/documents.tsx |
| 97 | Every result, with filters | Все результаты, с фильтрами | components/search/palette.tsx |
| 98 | Everything is searched again when you're back online. | Когда появится интернет, поиск повторится по всем данным. | components/search/offline-results.tsx |
| 99 | In {addToName} | В локации {addToName} | components/search/palette.tsx |
| 100 | It goes for everyone it's shared with. The things it finds stay. | Он исчезнет у всех, кому доступен. Найденные им вещи останутся. | components/search/saved-views.tsx |
| 101 | Jump to | Перейти | components/search/palette.tsx |
| 102 | matched by meaning | найдено по смыслу | components/search/semantic-note.tsx |
| 103 | matched: <0>{0}</0> | совпадение: <0>{0}</0> | components/search/palette.tsx |
| 104 | matched: <0><1/></0> | совпадение: <0><1/></0> | components/search/results.tsx |
| 105 | move | выбор | components/search/palette.tsx |
| 106 | No match for ‘<0>{q}</0>’ | Ничего не найдено: «<0>{q}</0>» | components/search/results.tsx |
| 107 | Nothing matches these filters | С этими фильтрами ничего не найдено | components/search/results.tsx |
| 108 | Nothing on this phone matches ‘<0>{q}</0>’ | На этом телефоне не найдено: «<0>{q}</0>» | components/search/offline-results.tsx |
| 109 | Offline, search uses the words, the location, the type and the tags. The other filters apply when you're back online. | Без интернета поиск учитывает слова, локацию, тип и теги. Остальные фильтры заработают, когда появится интернет. | components/search/offline-results.tsx |
| 110 | open | открыть | components/search/palette.tsx |
| 111 | Saved searches | Сохранённые поиски | components/search/saved-views.tsx |
| 112 | Search for “{q}” | Искать «{q}» | components/search/palette.tsx |
| 113 | Search or jump to | Найти или перейти | components/search/palette.tsx |
| 114 | Search things, or jump to a place | Найдите вещь или перейдите к месту | components/search/palette.tsx |
| 115 | Searched by name only: no embeddings model is set, so "laptop" won't find a MacBook Pro. <0>Settings → AI</0> | Поиск только по названиям: модель эмбеддингов не задана, поэтому по слову «ноутбук» не найдётся MacBook Pro. <0>Настройки → ИИ</0> | components/search/semantic-note.tsx |
| 116 | Searching… | Ищем… | components/search/palette.tsx |
| 117 | Semantic search is off on this server, keyword results | Семантический поиск на этом сервере выключен, результаты по словам | components/search/semantic-note.tsx |
| 118 | Semantic search is waiting for the AI provider, keyword results | Семантический поиск ждёт провайдера ИИ, результаты по словам | components/search/semantic-note.tsx |
| 119 | Semantic search paused until {until}, keyword results | Семантический поиск на паузе до {until}, результаты по словам | components/search/semantic-note.tsx |
| 120 | Semantic search paused, keyword results | Семантический поиск на паузе, результаты по словам | components/search/semantic-note.tsx |
| 121 | Shops and services | Магазины и сервисы | components/search/results.tsx |
| 122 | Show all | Показать все | components/search/documents.tsx |
| 123 | The things it finds stay. | Найденные им вещи останутся. | components/search/saved-views.tsx |
| 124 | Their text isn't kept on this phone. They're searched again when you're back online. | Их текст не хранится на этом телефоне. Поиск по ним повторится, когда появится интернет. | components/search/documents.tsx |
| 125 | Things found | Найденные вещи | components/search/offline-results.tsx |
| 126 | Try fewer words, another spelling, or clear a filter. | Попробуйте меньше слов, другое написание или сбросьте фильтр. | components/search/results.tsx |
| 127 | {count, plural, one {# line} other {# lines}} | {count, plural, one {# строка} few {# строки} many {# строк} other {# строки}} | components/services/invoice-suggestions.tsx |
| 128 | {left} left | Осталось: {left} | components/services/log-service-sheet.tsx |
| 129 | × {0} | × {0} | components/services/invoice-suggestions.tsx |
| 130 | A new vendor: it's added to your list when you save. | Новый продавец: он добавится в ваш список при сохранении. | components/services/vendor-field.tsx |
| 131 | Add a line | Добавить строку | components/services/log-service-sheet.tsx |
| 132 | AI is paused here, so the invoice waits to be read. Type the lines, or come back later. | ИИ здесь на паузе, поэтому счёт ждёт чтения. Введите строки сами или вернитесь позже. | components/services/invoice-suggestions.tsx |
| 133 | At most 50 lines. | Не больше 50 строк. | components/services/log-service-sheet.tsx |
| 134 | Canadian dollars (CAD) | Канадские доллары (CAD) | components/services/invoice-suggestions.tsx |
| 135 | Completes | Выполненные графики | components/services/log-service-sheet.tsx |
| 136 | Confirm all | Подтвердить все | components/services/invoice-suggestions.tsx |
| 137 | Cost each | Цена за единицу | components/services/log-service-sheet.tsx |
| 138 | Couldn't read the invoice | Не удалось прочитать счёт | components/services/log-service-sheet.tsx |
| 139 | Couldn't save the service | Не удалось сохранить обслуживание | components/services/log-service-sheet.tsx |
| 140 | Delete this service? | Удалить это обслуживание? | components/services/service-sheet.tsx |
| 141 | Due {0} | Срок: {0} | components/services/log-service-sheet.tsx |
| 142 | Due at {0} {1} | Срок: {0} {1} | components/services/log-service-sheet.tsx |
| 143 | Edit the service | Изменить обслуживание | components/services/log-service-sheet.tsx |
| 144 | Enter a number, like 2 or 380. | Введите число, например 2 или 380. | components/services/log-service-sheet.tsx |
| 145 | Fluid | Жидкость | components/services/labels.ts |
| 146 | Higher than the reading after it ({after} {unit}). Check the value and the date it was taken. | Больше следующего показания ({after} {unit}). Проверьте значение и дату, когда оно снято. | components/services/fields.tsx |
| 147 | Invoice | Счёт | components/services/log-service-sheet.tsx |
| 148 | Invoice page {0} | Страница счёта {0} | components/services/log-service-sheet.tsx |
| 149 | Its lines and invoice go too. Schedules it completed count from the service before. You can undo this. | Строки и счёт тоже удалятся. Выполненные им графики будут отсчитываться от предыдущего обслуживания. Это можно отменить. | components/services/service-sheet.tsx |
| 150 | Kept as a draft on its Services tab until you save it. | Хранится как черновик на вкладке «Обслуживание», пока вы его не сохраните. | components/services/log-service-sheet.tsx |
| 151 | Kept couldn't read the invoice. Type the lines. | Kept не смог прочитать счёт. Введите строки сами. | components/services/invoice-suggestions.tsx |
| 152 | Labour | Работа | components/services/labels.ts |
| 153 | Line {0} | Строка {0} | components/services/log-service-sheet.tsx |
| 154 | Line items | Строки | components/services/log-service-sheet.tsx |
| 155 | Logged by | Кто записал | components/services/service-sheet.tsx |
| 156 | Lower than the reading before it ({before} {unit}). Check the value, or record that the meter was replaced first. | Меньше предыдущего показания ({before} {unit}). Проверьте значение или сначала отметьте, что счётчик заменили. | components/services/fields.tsx |
| 157 | Matches “{match}” | Совпадает с «{match}» | components/services/log-service-sheet.tsx |
| 158 | No match: this name is added as a new vendor | Совпадений нет: это название добавится как новый продавец | components/services/vendor-field.tsx |
| 159 | no matching line | нет подходящей строки | components/services/log-service-sheet.tsx |
| 160 | Not done this time | В этот раз не сделано | components/services/log-service-sheet.tsx |
| 161 | Not from stock | Не из запасов | components/services/log-service-sheet.tsx |
| 162 | Only {left} left of {name}. | {name}: осталось только {left}. | components/services/log-service-sheet.tsx |
| 163 | Only {left} left. | Осталось только {left}. | components/services/log-service-sheet.tsx |
| 164 | Optional. Saving takes the quantity off its count. | Необязательно. При сохранении количество вычтется из остатка. | components/services/log-service-sheet.tsx |
| 165 | Part | Запчасть | components/services/labels.ts |
| 166 | Photo added. It joins the odometer proof strip. | Фото добавлено. Оно появится среди фото-подтверждений одометра. | components/services/log-service-sheet.tsx |
| 167 | Photo or file | Фото или файл | components/services/log-service-sheet.tsx |
| 168 | Read by AI: {0}, and they don't add up to the total | Прочитано ИИ: {0}, но их сумма не сходится с итогом | components/services/invoice-suggestions.tsx |
| 169 | Read by AI: {0}, total matches | Прочитано ИИ: {0}, итог сходится | components/services/invoice-suggestions.tsx |
| 170 | Read by AI: no lines found. Type them. | Прочитано ИИ: строк не найдено. Введите их сами. | components/services/invoice-suggestions.tsx |
| 171 | Reading the invoice… | Читаем счёт… | components/services/invoice-suggestions.tsx |
| 172 | Remove {0} | Убрать: {0} | components/services/log-service-sheet.tsx |
| 173 | Remove this line | Убрать эту строку | components/services/log-service-sheet.tsx |
| 174 | restarts at {0} {1} | новый отсчёт от {0} {1} | components/services/log-service-sheet.tsx |
| 175 | Saving restarts its count | После сохранения отсчёт начнётся заново | components/services/log-service-sheet.tsx |
| 176 | Say what it was. | Напишите, что это было. | components/services/log-service-sheet.tsx |
| 177 | Search shops | Поиск магазинов | components/services/vendor-field.tsx |
| 178 | Service | Обслуживание | components/services/service-sheet.tsx |
| 179 | Suggested line items from the invoice | Предложенные строки из счёта | components/services/invoice-suggestions.tsx |
| 180 | The invoice didn't attach. Add it again from the service. | Счёт не прикрепился. Добавьте его снова в обслуживании. | components/services/log-service-sheet.tsx |
| 181 | The invoice shows $. Is it US dollars or Canadian dollars? | В счёте указан знак $. Это доллары США или канадские доллары? | components/services/invoice-suggestions.tsx |
| 182 | The lines add up to {0}; that's the total unless you type one. | Сумма строк — {0}; это и будет итог, если вы не введёте другой. | components/services/log-service-sheet.tsx |
| 183 | The lines add up to {0}. Check the total or the lines. | Сумма строк — {0}. Проверьте итог или строки. | components/services/log-service-sheet.tsx |
| 184 | They have prices you can't see, so they stay as they are. | В них есть цены, которые вы не видите, поэтому они остаются как есть. | components/services/log-service-sheet.tsx |
| 185 | US dollars (USD) | Доллары США (USD) | components/services/invoice-suggestions.tsx |
| 186 | was estimated ~{0} | ожидалось ~{0} | components/services/log-service-sheet.tsx |
| 187 | {0, plural, =0 {Not opened yet} one {Opened once} other {Opened # times}} | {0, plural, =0 {Ещё не открывали} =1 {Открыто один раз} one {Открыто # раз} few {Открыто # раза} many {Открыто # раз} other {Открыто # раза}} | components/sharelinks/list.tsx |
| 188 | 30 days | 30 дней | components/sharelinks/words.tsx |
| 189 | 90 days | 90 дней | components/sharelinks/words.tsx |
| 190 | A day | День | components/sharelinks/words.tsx |
| 191 | A link shows the first {0} of them, A to Z. | По ссылке видны первые {0} из них, от А до Я. | components/sharelinks/shared-view.tsx |
| 192 | A week | Неделя | components/sharelinks/words.tsx |
| 193 | A year | Год | components/sharelinks/words.tsx |
| 194 | Anyone who opens it sees "This link has expired" from now on. It can't be turned back on. | Теперь каждый, кто её откроет, увидит «Срок действия этой ссылки истёк». Включить её снова нельзя. | components/sharelinks/list.tsx |
| 195 | Anyone with the link sees <0>{name}</0> and everything in it. No account needed. | Любой, у кого есть ссылка, видит «<0>{name}</0>» и всё внутри. Аккаунт не нужен. | components/sharelinks/share-sheet.tsx |
| 196 | Anyone with the link sees what this search finds in <0>{locationName}</0> when they open it. No account needed. | Любой, у кого есть ссылка, видит то, что этот поиск находит в локации «<0>{locationName}</0>» в момент открытия. Аккаунт не нужен. | components/sharelinks/share-sheet.tsx |
| 197 | Anyone with this link can open it until {until}. | Любой, у кого есть эта ссылка, может открыть её до {until}. | components/sharelinks/share-sheet.tsx |
| 198 | by where | по месту | components/sharelinks/shared-view.tsx |
| 199 | Copy it now. Kept shows this link once; make a new one if it's lost. | Скопируйте её сейчас. Kept показывает эту ссылку один раз; если она потеряется, создайте новую. | components/sharelinks/share-sheet.tsx |
| 200 | Expired {until} | Истекла {until} | components/sharelinks/list.tsx |
| 201 | Filter it to one location you run to share this list. | Чтобы поделиться этим списком, оставьте в фильтре одну локацию, которой вы управляете. | components/sharelinks/share-search.tsx |
| 202 | Give the list a name. | Дайте списку название. | components/sharelinks/share-sheet.tsx |
| 203 | It stopped because <0>{0}</0> no longer runs this location. | Она остановлена: <0>{0}</0> больше не управляет этой локацией. | components/sharelinks/list.tsx |
| 204 | Last opened {opened} | Последний раз открыта {opened} | components/sharelinks/list.tsx |
| 205 | Make link | Создать ссылку | components/sharelinks/share-sheet.tsx |
| 206 | Name on the page | Название на странице | components/sharelinks/share-sheet.tsx |
| 207 | No longer here | Этого здесь больше нет | components/sharelinks/list.tsx |
| 208 | No share links here | Ссылок для доступа здесь нет | components/sharelinks/list.tsx |
| 209 | Open a box or a place and choose Share a read-only link, or share a search's list from Search. | Откройте коробку или место и нажмите «Поделиться ссылкой для просмотра» или поделитесь списком из поиска. | components/sharelinks/list.tsx |
| 210 | Preview as recipient | Посмотреть как получатель | components/sharelinks/list.tsx |
| 211 | Quantity {quantity} | Количество: {quantity} | components/sharelinks/shared-view.tsx |
| 212 | Read-only links to a box, a place or a list, for someone without an account. Make one from a box's or a place's page, or from Search. | Ссылки только для просмотра на коробку, место или список — для тех, у кого нет аккаунта. Создайте их на странице коробки или места либо в поиске. | components/sharelinks/list.tsx |
| 213 | Remove the state and price filters to share this list. | Чтобы поделиться этим списком, уберите фильтры состояния и цены. | components/sharelinks/share-search.tsx |
| 214 | Revoke this link? | Отозвать эту ссылку? | components/sharelinks/list.tsx |
| 215 | Revoked {revokedOn} | Отозвана {revokedOn} | components/sharelinks/list.tsx |
| 216 | Search share links | Поиск ссылок для доступа | components/sharelinks/list.tsx |
| 217 | Search this list | Поиск в этом списке | components/sharelinks/shared-view.tsx |
| 218 | See this location's share links | Все ссылки для доступа этой локации | components/sharelinks/share-sheet.tsx |
| 219 | Share a read-only link | Поделиться ссылкой для просмотра | components/sharelinks/share-sheet.tsx |
| 220 | Share this list | Поделиться этим списком | components/sharelinks/share-search.tsx |
| 221 | Shared by <0>{0}</0> | Кто поделился: <0>{0}</0> | components/sharelinks/list.tsx |
| 222 | They see names, photos, types, where things are, quantities, condition and notes. Never prices, serial numbers, secrets, people, loans or documents. | Видны названия, фото, типы, где что лежит, количество, состояние и заметки. Никогда не видны цены, серийные номера, секреты, люди, одолженное и документы. | components/sharelinks/words.tsx |
| 223 | This link works until {until}. | Эта ссылка работает до {until}. | components/sharelinks/shared-view.tsx |
| 224 | Until {until} | До {until} | components/sharelinks/list.tsx |
| 225 | Works for | Срок действия | components/sharelinks/share-sheet.tsx |
| 226 | {0, plural, one {# change isn't saved yet.} other {# changes aren't saved yet.}} | {0, plural, one {# изменение ещё не сохранено.} few {# изменения ещё не сохранены.} many {# изменений ещё не сохранено.} other {# изменения ещё не сохранено.}} | components/sheet/staging.tsx |
| 227 | {0, plural, one {# change} other {# changes}} | {0, plural, one {# изменение} few {# изменения} many {# изменений} other {# изменения}} | components/sheet/staging.tsx |
| 228 | {0, plural, one {# row needs a fix} other {# rows need a fix}} | {0, plural, one {# строку нужно исправить} few {# строки нужно исправить} many {# строк нужно исправить} other {# строки нужно исправить}} | components/sheet/staging.tsx |
| 229 | {0, plural, one {# row wasn't saved} other {# rows weren't saved}} | {0, plural, one {# строка не сохранена} few {# строки не сохранены} many {# строк не сохранено} other {# строки не сохранено}} | components/sheet/staging.tsx |
| 230 | {0, plural, one {Discard # change?} other {Discard # changes?}} | {0, plural, one {Отбросить # изменение?} few {Отбросить # изменения?} many {Отбросить # изменений?} other {Отбросить # изменения?}} | components/sheet/staging.tsx |
| 231 | {0, plural, one {Fix # row before saving} other {Fix # rows before saving}} | {0, plural, one {Перед сохранением исправьте # строку} few {Перед сохранением исправьте # строки} many {Перед сохранением исправьте # строк} other {Перед сохранением исправьте # строки}} | components/sheet/staging.tsx |
| 232 | {0, plural, one {on # thing} other {on # things}} | {0, plural, one {у # вещи} few {у # вещей} many {у # вещей} other {у # вещи}} | components/sheet/staging.tsx |
| 233 | {0, plural, one {Save # change} other {Save # changes}} | {0, plural, one {Сохранить # изменение} few {Сохранить # изменения} many {Сохранить # изменений} other {Сохранить # изменения}} | components/sheet/staging.tsx |
| 234 | {0, plural, one {Sent # thing to the Trash} other {Sent # things to the Trash}} | {0, plural, one {В корзину убрана # вещь} few {В корзину убраны # вещи} many {В корзину убрано # вещей} other {В корзину убрано # вещи}} | components/sheet/sheet-view.tsx |
| 235 | {cells, plural, one {Saved # change} other {Saved # changes}} | {cells, plural, one {Сохранено # изменение} few {Сохранены # изменения} many {Сохранено # изменений} other {Сохранено # изменения}} | components/sheet/staging.tsx |
| 236 | {count, plural, one {Move # thing} other {Move # things}} | {count, plural, one {Переместить # вещь} few {Переместить # вещи} many {Переместить # вещей} other {Переместить # вещи}} | components/sheet/bulk.tsx |
| 237 | {count, plural, one {Set a field on # thing} other {Set a field on # things}} | {count, plural, one {Задать поле у # вещи} few {Задать поле у # вещей} many {Задать поле у # вещей} other {Задать поле у # вещи}} | components/sheet/bulk.tsx |
| 238 | {count, plural, one {Tags of # thing} other {Tags of # things}} | {count, plural, one {Теги # вещи} few {Теги # вещей} many {Теги # вещей} other {Теги # вещи}} | components/sheet/bulk.tsx |
| 239 | {who} changed this since you opened it. | Изменилось с тех пор, как вы это открыли ({who}). | components/sheet/staging.tsx |
| 240 | A box | Коробка | components/sheet/sheet-view.tsx |
| 241 | Add or remove | Добавить или убрать | components/sheet/bulk.tsx |
| 242 | Add tags | Добавить теги | components/sheet/bulk.tsx |
| 243 | Changes | Изменения | components/sheet/staging.tsx |
| 244 | Check the highlighted cells. | Проверьте выделенные ячейки. | components/sheet/staging.tsx |
| 245 | Discard my change | Отбросить моё изменение | components/sheet/staging.tsx |
| 246 | Enter a whole number, 0 or more. | Введите целое число, 0 или больше. | components/sheet/labels.ts |
| 247 | It's no longer here. | Этого здесь больше нет. | components/sheet/staging.tsx |
| 248 | Leave it empty to clear it. | Чтобы очистить, оставьте пустым. | components/sheet/bulk.tsx |
| 249 | Leave without saving? | Пропустить сохранение и выйти? | components/sheet/staging.tsx |
| 250 | Move to Trash | Убрать в корзину | components/sheet/sheet-view.tsx |
| 251 | Not saved: {0} | Не сохранено: {0} | components/sheet/sheet-view.tsx |
| 252 | Remove tags | Убрать теги | components/sheet/bulk.tsx |
| 253 | Reset | Сбросить | components/sheet/bulk.tsx |
| 254 | Select none | Снять выбор | components/sheet/sheet-view.tsx |
| 255 | Send at most 200 to the Trash at a time. | За раз можно убрать в корзину не больше 200. | components/sheet/sheet-view.tsx |
| 256 | Short ID | Короткий ID | components/sheet/labels.ts |
| 257 | Someone changed this since you opened it. | Изменилось с тех пор, как вы это открыли. | components/sheet/staging.tsx |
| 258 | Stay | Остаться | components/sheet/staging.tsx |
| 259 | Tags… | Теги… | components/sheet/sheet-view.tsx |
| 260 | The move waits with your other changes until you save. To move to another location, use Move on the list. | Перемещение ждёт сохранения вместе с остальными изменениями. Чтобы переместить в другую локацию, нажмите «Переместить» в списке. | components/sheet/bulk.tsx |
| 261 | This one is counted one by one: its quantity stays 1. | Эта вещь учитывается поштучно: количество всегда 1. | components/sheet/labels.ts |
| 262 | Warranty ends | Гарантия до | components/sheet/labels.ts |
| 263 | You can view this location but not change it. | Эту локацию можно просматривать, но не менять. | components/sheet/staging.tsx |
