# Batch 15 review (src/components/money … src/components/notifications/settings)

Edit `tr-15.txt` (index|Russian), then `node .tmp/ru/tr2out.mjs 15 && node .tmp/ru/po.mjs merge 15`.

| # | English | Russian | File |
|---|---|---|---|
| 0 | {count, plural, one {the only valuation} other {latest of # valuations}} | {count, plural, =1 {единственная оценка} one {последняя из # оценки} few {последняя из # оценок} many {последняя из # оценок} other {последняя из # оценки}} | components/money/value-section.tsx |
| 1 | {source} by <0>{by}</0>, {on}, {latestOf} | {source}: <0>{by}</0>, {on}, {latestOf} | components/money/value-section.tsx |
| 2 | 1 {from} is worth | 1 {from} стоит | components/money/exchange-rates.tsx |
| 3 | A number above 0, with at most 8 decimals, like 48.65. | Число больше 0, не больше 8 знаков после запятой, например 48,65. | components/money/exchange-rates.tsx |
| 4 | A value needs a currency. | Для стоимости нужна валюта. | components/money/value-section.tsx |
| 5 | A value needs a date. | Для стоимости нужна дата. | components/money/value-section.tsx |
| 6 | Add a rate | Добавить курс | components/money/exchange-rates.tsx |
| 7 | Add a valuation | Добавить оценку | components/money/value-section.tsx |
| 8 | Add one when you want totals in several currencies turned into one, like USD to EGP. | Добавьте курс, если хотите сводить итоги в разных валютах к одной, например USD к EGP. | components/money/exchange-rates.tsx |
| 9 | An estimate, an appraisal or the insurer's figure: the latest one is its value. | Примерная оценка, заключение оценщика или сумма страховщика: стоимостью считается последняя. | components/money/value-section.tsx |
| 10 | Applies from | Действует с | components/money/exchange-rates.tsx |
| 11 | Bought {0} for {1} | Куплено {0} за {1} | components/money/value-section.tsx |
| 12 | Bought {0} for {1}, <0>{2}</0> | Куплено {0} за {1}, <0>{2}</0> | components/money/value-section.tsx |
| 13 | Change the rate | Изменить курс | components/money/exchange-rates.tsx |
| 14 | Change the rate from {day} | Изменить курс от {day} | components/money/exchange-rates.tsx |
| 15 | Choose the currency you convert from. | Выберите валюту, из которой переводите. | components/money/exchange-rates.tsx |
| 16 | Choose the currency you convert to. | Выберите валюту, в которую переводите. | components/money/exchange-rates.tsx |
| 17 | Choose two different currencies. | Выберите две разные валюты. | components/money/exchange-rates.tsx |
| 18 | current | текущая | components/money/value-section.tsx |
| 19 | Delete the {pair} rate from {day}? | Удалить курс {pair} от {day}? | components/money/exchange-rates.tsx |
| 20 | Delete the rate from {day} | Удалить курс от {day} | components/money/exchange-rates.tsx |
| 21 | Edit the valuation | Изменить оценку | components/money/value-section.tsx |
| 22 | From {0} to {1}. To change the pair or the day, add a new rate. | Из {0} в {1}. Чтобы изменить пару или день, добавьте новый курс. | components/money/exchange-rates.tsx |
| 23 | From {day}, by <0>{who}</0> | С {day}, кто задал: <0>{who}</0> | components/money/exchange-rates.tsx |
| 24 | How much one unit is worth in the other. | Сколько стоит единица одной валюты в другой. | components/money/exchange-rates.tsx |
| 25 | Kept converts totals only with a rate you entered here, for that pair or its inverse. It never estimates one, and never goes through a third currency: without a rate, totals stay per currency. | Kept пересчитывает итоги только по курсу, который вы ввели здесь, для этой пары или обратной. Он никогда не прикидывает курс сам и не считает через третью валюту: без курса итоги остаются в каждой валюте отдельно. | components/money/exchange-rates.tsx |
| 26 | Loading the value | Загрузка стоимости | components/money/value-section.tsx |
| 27 | No exchange rates yet | Курсов валют пока нет | components/money/exchange-rates.tsx |
| 28 | No value recorded | Стоимость не указана | components/money/value-section.tsx |
| 29 | Only an owner or admin of this account changes its rates. | Курсы меняет только владелец или администратор этого аккаунта. | components/money/exchange-rates.tsx |
| 30 | Pick the day it applies from. | Выберите день, с которого он действует. | components/money/exchange-rates.tsx |
| 31 | Rate | Курс | components/money/exchange-rates.tsx |
| 32 | Rate added | Курс добавлен | components/money/exchange-rates.tsx |
| 33 | Rate changed | Курс изменён | components/money/exchange-rates.tsx |
| 34 | Rate deleted | Курс удалён | components/money/exchange-rates.tsx |
| 35 | Remove this valuation? | Удалить эту оценку? | components/money/value-section.tsx |
| 36 | The value falls back to the one before it. You can undo this for 7 days. | Стоимостью снова станет предыдущая оценка. Отменить это можно в течение 7 дней. | components/money/value-section.tsx |
| 37 | Totals from that day use the rate before it, or show per currency. | Итоги с этого дня пойдут по предыдущему курсу или будут показаны в каждой валюте отдельно. | components/money/exchange-rates.tsx |
| 38 | Until a newer rate for the same pair. | До более нового курса той же пары. | components/money/exchange-rates.tsx |
| 39 | Valuation removed | Оценка удалена | components/money/value-section.tsx |
| 40 | Valuation saved | Оценка сохранена | components/money/value-section.tsx |
| 41 | Valuations | Оценки | components/money/value-section.tsx |
| 42 | {0, plural, one {# box is going in the van.} other {# boxes are going in the van.}} | {0, plural, one {# коробка отправляется в путь.} few {# коробки отправляются в путь.} many {# коробок отправляются в путь.} other {# коробки отправляются в путь.}} | components/moving/move-screen.tsx |
| 43 | {0, plural, one {# box still to unpack} other {# boxes still to unpack}} | {0, plural, one {Осталось распаковать # коробку} few {Осталось распаковать # коробки} many {Осталось распаковать # коробок} other {Осталось распаковать # коробки}} | components/moving/move-screen.tsx |
| 44 | {0, plural, one {# box} other {# boxes}} | {0, plural, one {# коробка} few {# коробки} many {# коробок} other {# коробки}} | components/moving/moves-screen.tsx |
| 45 | {0, plural, one {Holds # thing} other {Holds # things}} | {0, plural, one {В ней # вещь} few {В ней # вещи} many {В ней # вещей} other {В ней # вещи}} | components/moving/box-screen.tsx |
| 46 | {0, plural, one {Inside: # thing} other {Inside: # things}} | {0, plural, one {Внутри: # вещь} few {Внутри: # вещи} many {Внутри: # вещей} other {Внутри: # вещи}} | components/moving/box-screen.tsx |
| 47 | {name} added | Добавлено: {name} | components/moving/move-screen.tsx |
| 48 | {name} goes to {where} | {name} → {where} | components/moving/box-screen.tsx |
| 49 | {name} unpacked into {where} | Распаковано: {name} → {where} | components/moving/box-write.tsx |
| 50 | {name}: {0} | {name}: {0} | components/moving/box-write.tsx |
| 51 | {title} taken out of the move. The box stays where it is. | {title} больше не в этом переезде. Сама коробка остаётся на месте. | components/moving/box-screen.tsx |
| 52 | A page per box: its number, the room it goes to, what's inside and its code. Tape it to the box; scanning the code opens the box in Kept. | По странице на коробку: её номер, комната назначения, содержимое и код. Приклейте страницу к коробке; сканирование кода откроет коробку в Kept. | components/moving/contents-sheets.tsx |
| 53 | Add a box | Добавить коробку | components/moving/move-screen.tsx |
| 54 | Add a box first. | Сначала добавьте коробку. | components/moving/contents-sheets.tsx |
| 55 | Add the box | Добавить коробку | components/moving/sheets.tsx |
| 56 | Already unpacked into <0>{0}</0>. | Уже распаковано, место: <0>{0}</0>. | components/moving/unpack-answer.tsx |
| 57 | Already unpacked. | Уже распаковано. | components/moving/unpack-answer.tsx |
| 58 | As of {asOf}. Changes you make wait on this phone and sync when you're online. | Данные на {asOf}. Ваши изменения ждут на этом телефоне и синхронизируются, когда появится интернет. | components/moving/move-screen.tsx |
| 59 | As this phone last saw it. | По последним данным на этом телефоне. | components/moving/box-screen.tsx |
| 60 | Back to packed | Вернуть в «Упаковано» | components/moving/box-screen.tsx |
| 61 | Box {number} | Коробка {number} | components/moving/labels.ts |
| 62 | Boxes | Коробки | components/moving/move-screen.tsx |
| 63 | by room | по комнатам | components/moving/move-screen.tsx |
| 64 | by state | по состоянию | components/moving/move-screen.tsx |
| 65 | Check that a code on the sheets scans. Yes records today as their print date, so the boxes show their label. | Проверьте, что код на описях сканируется. Ответ «Да» запишет сегодня как дату печати, и у коробок будет отмечена этикетка. | components/moving/sheets-printed.tsx |
| 66 | Choose | Выбрать | components/moving/box-screen.tsx |
| 67 | Choose a room | Выберите комнату | components/moving/box-write.tsx |
| 68 | Contents sheet | Опись | components/moving/box-screen.tsx |
| 69 | Contents sheets | Описи | components/moving/move-screen.tsx |
| 70 | Delete the move | Удалить переезд | components/moving/move-screen.tsx |
| 71 | Delete this move? | Удалить этот переезд? | components/moving/move-screen.tsx |
| 72 | Each box gets a number. Print its label, pack it, and scan it at the other end. | Каждая коробка получает номер. Распечатайте её этикетку, упакуйте коробку и отсканируйте её на новом месте. | components/moving/move-screen.tsx |
| 73 | Every box is unpacked | Все коробки распакованы | components/moving/move-screen.tsx |
| 74 | Everything in the box goes with it. | Всё содержимое переместится вместе с ней. | components/moving/box-write.tsx |
| 75 | Give the move a name. | Введите название переезда. | components/moving/moves-screen.tsx |
| 76 | Goes to | Куда | components/moving/box-screen.tsx |
| 77 | Goes to <0>{0}</0> | Куда: <0>{0}</0> | components/moving/move-screen.tsx |
| 78 | Going to | Куда переезжаете | components/moving/moves-screen.tsx |
| 79 | In a location you can't see | В локации, которую вы не видите | components/moving/move-screen.tsx |
| 80 | In progress | Идёт | components/moving/labels.ts |
| 81 | In transit | В пути | components/moving/labels.ts |
| 82 | It gets the next number. Put things in it from its page, or with the scanner. | Она получит следующий номер. Складывайте в неё вещи на её странице или сканером. | components/moving/sheets.tsx |
| 83 | It has already synced. Choose the room again. | Это уже синхронизировано. Выберите комнату снова. | components/moving/box-screen.tsx |
| 84 | It has already synced. Undo it from the thing's history. | Это уже синхронизировано. Отмените в истории вещи. | components/moving/box-write.tsx |
| 85 | It was unpacked into a location you can't see. | Коробка распакована в локации, которую вы не видите. | components/moving/box-screen.tsx |
| 86 | Loading the move | Загрузка переезда | components/moving/move-screen.tsx |
| 87 | Loading what's inside | Загрузка содержимого | components/moving/box-screen.tsx |
| 88 | Mark all in transit | Все «В пути» | components/moving/move-screen.tsx |
| 89 | Mark every packed box in transit? | Отметить все упакованные коробки «В пути»? | components/moving/move-screen.tsx |
| 90 | Mark in transit | Отметить «В пути» | components/moving/box-screen.tsx |
| 91 | Mark the move done | Завершить переезд | components/moving/move-screen.tsx |
| 92 | Mark the move done when you're settled in. | Завершите переезд, когда обустроитесь. | components/moving/move-screen.tsx |
| 93 | Move deleted. Its boxes stay where they are. | Переезд удалён. Его коробки остались на своих местах. | components/moving/move-screen.tsx |
| 94 | Moves | Переезды | components/moving/moves-screen.tsx |
| 95 | Moving house? Pack into numbered boxes, print a label and a contents sheet for each, and scan a box at the other end to unpack it into its room. | Переезжаете? Упакуйте вещи в пронумерованные коробки, распечатайте для каждой этикетку и опись, а на новом месте отсканируйте коробку, чтобы распаковать её в нужной комнате. | components/moving/moves-screen.tsx |
| 96 | Moving to a new home? Add it as a location first, so each box can be unpacked into its rooms. | Переезжаете в новый дом? Сначала добавьте его как локацию, чтобы распаковывать коробки по его комнатам. | components/moving/moves-screen.tsx |
| 97 | Name or location | Название или локация | components/moving/moves-screen.tsx |
| 98 | No boxes yet | Коробок пока нет | components/moving/move-screen.tsx |
| 99 | No moves yet | Переездов пока нет | components/moving/moves-screen.tsx |
| 100 | No room chosen yet | Комната ещё не выбрана | components/moving/box-screen.tsx |
| 101 | Not a box of this move | Это не коробка этого переезда | components/moving/box-screen.tsx |
| 102 | Nothing in it yet | Внутри пока пусто | components/moving/box-screen.tsx |
| 103 | Now in <0>{0}</0> | Сейчас здесь: <0>{0}</0> | components/moving/box-screen.tsx |
| 104 | Number | Число | components/moving/move-screen.tsx |
| 105 | Number, name or room | Номер, название или комната | components/moving/move-screen.tsx |
| 106 | Offline: these are the moves this phone has opened. | Нет сети: показаны переезды, которые открывали на этом телефоне. | components/moving/moves-screen.tsx |
| 107 | On this phone; it syncs when you're online. | На этом телефоне; синхронизируется, когда появится интернет. | components/moving/box-screen.tsx |
| 108 | Open it | Открыть | components/moving/move-screen.tsx |
| 109 | Open it again | Открыть снова | components/moving/move-screen.tsx |
| 110 | Open the box to add things here, or pack with the scanner. | Откройте коробку, чтобы добавить вещи здесь, или упаковывайте сканером. | components/moving/box-screen.tsx |
| 111 | Open this move once with a connection, and it is on this phone after that. | Откройте этот переезд один раз с интернетом, и дальше он будет на этом телефоне. | components/moving/move-screen.tsx |
| 112 | Pack boxes | Упаковать коробки | components/moving/move-screen.tsx |
| 113 | Pack with the scanner | Упаковать сканером | components/moving/box-screen.tsx |
| 114 | Packed | Упаковано | components/moving/labels.ts |
| 115 | Packing up | Откуда переезжаете | components/moving/moves-screen.tsx |
| 116 | Print its label | Распечатать этикетку | components/moving/box-screen.tsx |
| 117 | Room it goes to | Комната назначения | components/moving/box-screen.tsx |
| 118 | Room it goes to (optional) | Комната назначения (необязательно) | components/moving/sheets.tsx |
| 119 | Rooms of {fromName} | Комнаты: {fromName} | components/moving/moves-screen.tsx |
| 120 | Scan another box | Сканировать другую коробку | components/moving/unpack-answer.tsx |
| 121 | Scan result | Результат сканирования | components/moving/unpack-answer.tsx |
| 122 | Scan to unpack | Сканировать и распаковать | components/moving/move-screen.tsx |
| 123 | Search boxes | Поиск коробок | components/moving/move-screen.tsx |
| 124 | Search moves | Поиск переездов | components/moving/moves-screen.tsx |
| 125 | Since {when} | С {when} | components/moving/box-screen.tsx |
| 126 | Since {when}, by <0>{by}</0> | С {when}, кто отметил: <0>{by}</0> | components/moving/box-screen.tsx |
| 127 | Started | Дата начала | components/moving/moves-screen.tsx |
| 128 | Take {title} out of the move? | Убрать из переезда: {title}? | components/moving/box-screen.tsx |
| 129 | Take it out | Убрать | components/moving/box-screen.tsx |
| 130 | Take it out of the move | Убрать из переезда | components/moving/box-screen.tsx |
| 131 | The box and what's in it stay where they are. | Коробка и её содержимое остаются на месте. | components/moving/box-screen.tsx |
| 132 | The boxes and everything in them stay where they are; only their numbers and states go. | Коробки и всё их содержимое остаются на месте; удаляются только номера и состояния. | components/moving/move-screen.tsx |
| 133 | This location has no rooms yet. | В этой локации пока нет комнат. | components/moving/room-picker.tsx |
| 134 | This move is marked done. Open it again to change its boxes. | Этот переезд завершён. Откройте его снова, чтобы менять коробки. | components/moving/move-screen.tsx |
| 135 | To the new house | В новый дом | components/moving/moves-screen.tsx |
| 136 | Unpack | Распаковать | components/moving/box-screen.tsx |
| 137 | Unpack {title} | Распаковать: {title} | components/moving/box-screen.tsx |
| 138 | Unpack into {where} | Распаковать: {where} | components/moving/box-write.tsx |
| 139 | Unpacked | Распаковано | components/moving/labels.ts |
| 140 | Waiting to sync | Ждёт синхронизации | components/moving/move-screen.tsx |
| 141 | {unreadText} unread | Непрочитанных: {unreadText} | components/notifications/centre.tsx |
| 142 | {who} joined {where} | {who} теперь в локации «{where}» | components/notifications/notification-row.tsx |
| 143 | {who} no longer has access to {where} | {who} больше не в локации «{where}» | components/notifications/notification-row.tsx |
| 144 | AI | ИИ | components/notifications/centre.tsx |
| 145 | AI reached this month's cap | ИИ достиг лимита на этот месяц | components/notifications/notification-row.tsx |
| 146 | AI used 80% of this month's cap | ИИ израсходовал 80 % лимита на этот месяц | components/notifications/notification-row.tsx |
| 147 | Complete {heading} | Готово: {heading} | components/notifications/notification-row.tsx |
| 148 | Copy a reminder | Скопировать напоминание | components/notifications/notification-row.tsx |
| 149 | Copy a reminder for {heading} | Скопировать напоминание: {heading} | components/notifications/notification-row.tsx |
| 150 | Couldn't mark it read | Не удалось отметить прочитанным | components/notifications/centre.tsx |
| 151 | Couldn't open it | Не удалось открыть | components/notifications/centre.tsx |
| 152 | Downloads | Загрузки | components/notifications/centre.tsx |
| 153 | Due and coming up | Сроки | components/notifications/centre.tsx |
| 154 | Due at {value} | Срок: {value} | components/notifications/notification-row.tsx |
| 155 | It's no longer there. | Этого там больше нет. | components/notifications/centre.tsx |
| 156 | Last month's AI use, sent to your email. | Использование ИИ за прошлый месяц, отправлено вам на почту. | components/notifications/notification-row.tsx |
| 157 | Mark all read | Отметить все прочитанными | components/notifications/centre.tsx |
| 158 | Needs a connection: completing, snoozing, returning and marking read wait until you're back online. | Нужен интернет: выполнить, отложить, отметить возврат или прочтение можно будет, когда вы снова будете онлайн. | components/notifications/centre.tsx |
| 159 | No longer due | Больше не требуется | components/notifications/notification-row.tsx |
| 160 | Nothing new | Ничего нового | components/notifications/centre.tsx |
| 161 | Open {heading} | Открыть: {heading} | components/notifications/notification-row.tsx |
| 162 | Past {at} | Пройдено: {at} | components/notifications/notification-row.tsx |
| 163 | Reading needed, {on} | Нужно показание, {on} | components/notifications/notification-row.tsx |
| 164 | Reminders that are due, loans that are overdue, and news about your locations, with the next step one tap away. | Напоминания о сроках, просроченные возвраты и новости ваших локаций — со следующим шагом в одно нажатие. | components/notifications/centre.tsx |
| 165 | Renew {heading} | Продлить: {heading} | components/notifications/notification-row.tsx |
| 166 | Role: {role} | Роль: {role} | components/notifications/notification-row.tsx |
| 167 | Snooze {heading} | Отложить: {heading} | components/notifications/notification-row.tsx |
| 168 | Unread | Непрочитанные | components/notifications/centre.tsx |
| 169 | Unread: | Не прочитано: | components/notifications/notification-row.tsx |
| 170 | Warranty registration, {on} | Регистрация гарантии, {on} | components/notifications/notification-row.tsx |
| 171 | Warranty, {on} | Гарантия, {on} | components/notifications/notification-row.tsx |
| 172 | Was due {day} | Срок был {day} | components/notifications/notification-row.tsx |
| 173 | Was due back {day} | Срок возврата был {day} | components/notifications/notification-row.tsx |
| 174 | Was: {role} | Роль была: {role} | components/notifications/notification-row.tsx |
| 175 | Your account | Ваш аккаунт | components/notifications/notification-row.tsx |
| 176 | Your claim pack is ready | Ваш пакет для страховой готов | components/notifications/notification-row.tsx |
| 177 | Your data export is ready | Ваш экспорт данных готов | components/notifications/notification-row.tsx |
| 178 | Your export is ready | Ваш экспорт готов | components/notifications/notification-row.tsx |
| 179 | Your insurance report is ready | Ваш отчёт для страховой готов | components/notifications/notification-row.tsx |
| 180 | Your monthly AI summary | Ваша ежемесячная сводка по ИИ | components/notifications/notification-row.tsx |
| 181 | Your personal AI | Ваш личный ИИ | components/notifications/notification-row.tsx |
| 182 | {browser} on {os} | {browser}, {os} | components/notifications/settings/channels.tsx |
| 183 | {how} ({n}) | {how} ({n}) | components/notifications/settings/kinds.tsx |
| 184 | {MAX_CALENDAR_FEEDS, plural, one {# link is the most. Revoke one to make another.} other {# links are the most. Revoke one to make another.}} | {MAX_CALENDAR_FEEDS, plural, one {Можно создать не больше # ссылки. Отзовите одну, чтобы создать другую.} few {Можно создать не больше # ссылок. Отзовите одну, чтобы создать другую.} many {Можно создать не больше # ссылок. Отзовите одну, чтобы создать другую.} other {Можно создать не больше # ссылки. Отзовите одну, чтобы создать другую.}} | components/notifications/settings/calendar.tsx |
| 185 | {MAX_WEBHOOK_CHANNELS, plural, one {You have # webhook, the most Kept allows.} other {You have # webhooks, the most Kept allows.}} | {MAX_WEBHOOK_CHANNELS, plural, one {У вас # вебхук, больше Kept не разрешает.} few {У вас # вебхука, больше Kept не разрешает.} many {У вас # вебхуков, больше Kept не разрешает.} other {У вас # вебхука, больше Kept не разрешает.}} | components/notifications/settings/channels.tsx |
| 186 | {what} by {how} in {where} | {what}: {how}, {where} | components/notifications/settings/kinds.tsx |
| 187 | {what} by {how} in {where}, set for this location only | {what}: {how}, {where}, задано только для этой локации | components/notifications/settings/kinds.tsx |
| 188 | {where} follows all locations again | {where}: снова как во всех локациях | components/notifications/settings/kinds.tsx |
| 189 | A device | Устройство | components/notifications/settings/channels.tsx |
| 190 | A private link your calendar app subscribes to: what's due and what runs out, as all-day events, from a month back to 13 months ahead. Titles and dates only, never money. | Личная ссылка, на которую подписывается ваш календарь: что на подходе и что истекает, событиями на весь день, от месяца назад до 13 месяцев вперёд. Только названия и даты, никаких сумм. | components/notifications/settings/calendar.tsx |
| 191 | Access token | Токен доступа | components/notifications/settings/channels.tsx |
| 192 | Add a webhook | Добавить вебхук | components/notifications/settings/channels.tsx |
| 193 | Add Apprise | Добавить Apprise | components/notifications/settings/channels.tsx |
| 194 | Add more channels | Добавить каналы | components/notifications/settings/kinds.tsx |
| 195 | Add ntfy | Добавить ntfy | components/notifications/settings/channels.tsx |
| 196 | Add Telegram | Добавить Telegram | components/notifications/settings/channels.tsx |
| 197 | AI monthly summary | Ежемесячная сводка по ИИ | components/notifications/settings/kinds.tsx |
| 198 | AI spending caps | Лимиты расходов на ИИ | components/notifications/settings/kinds.tsx |
| 199 | all locations | все локации | components/notifications/settings/kinds.tsx |
| 200 | All locations | Все локации | components/notifications/settings/kinds.tsx |
| 201 | Allow notifications for Kept in this browser's settings, then try again. | Разрешите уведомления для Kept в настройках этого браузера и попробуйте снова. | components/notifications/settings/channels.tsx |
| 202 | Applies to every location, ones you add later too. Pick a location to change it there only. | Действует во всех локациях, и в тех, что вы добавите позже. Выберите локацию, чтобы изменить это только в ней. | components/notifications/settings/kinds.tsx |
| 203 | Apprise URLs | URL Apprise | components/notifications/settings/channels.tsx |
| 204 | Bot token | Токен бота | components/notifications/settings/channels.tsx |
| 205 | Browser | Браузер | components/notifications/settings/channels.tsx |
| 206 | Calendar feed | Подписка на календарь | components/notifications/settings/notification-settings.tsx |
| 207 | Calendar links | Ссылки на календарь | components/notifications/settings/calendar.tsx |
| 208 | Calendars subscribed to it stop updating. A new link can be made any time. | Подписанные на неё календари перестанут обновляться. Новую ссылку можно создать в любой момент. | components/notifications/settings/calendar.tsx |
| 209 | Chat ID | ID чата | components/notifications/settings/channels.tsx |
| 210 | Copy the link | Скопировать ссылку | components/notifications/settings/calendar.tsx |
| 211 | Copy the link now | Скопируйте ссылку сейчас | components/notifications/settings/calendar.tsx |
| 212 | Copy the secret | Скопировать секрет | components/notifications/settings/channels.tsx |
| 213 | Copy the signing secret now | Скопируйте секрет подписи сейчас | components/notifications/settings/channels.tsx |
| 214 | Couldn't create a link | Не удалось создать ссылку | components/notifications/settings/calendar.tsx |
| 215 | Couldn't revoke it | Не удалось отозвать | components/notifications/settings/calendar.tsx |
| 216 | Couldn't save that | Не удалось сохранить | components/notifications/settings/kinds.tsx |
| 217 | Couldn't send a test | Не удалось отправить проверку | components/notifications/settings/channels.tsx |
| 218 | Couldn't turn notifications on | Не удалось включить уведомления | components/notifications/settings/channels.tsx |
| 219 | Couldn't turn them off | Не удалось их выключить | components/notifications/settings/channels.tsx |
| 220 | Create a link | Создать ссылку | components/notifications/settings/calendar.tsx |
| 221 | Daily digest | Ежедневная сводка | components/notifications/settings/notification-settings.tsx |
| 222 | Digest and quiet hours | Сводка и тихие часы | components/notifications/settings/notification-settings.tsx |
| 223 | Documents running out | Истекающие документы | components/notifications/settings/kinds.tsx |
| 224 | Due dates | Сроки | components/notifications/settings/kinds.tsx |
| 225 | Email and the notification centre still reach you. | Почта и центр уведомлений по-прежнему работают. | components/notifications/settings/channels.tsx |
| 226 | Enable | Включить | components/notifications/settings/channels.tsx |
| 227 | Enter the full address, starting with https:// | Введите полный адрес, начиная с https:// | components/notifications/settings/channels.tsx |
| 228 | Every Monday | Каждый понедельник | components/notifications/settings/scheduled-reports.tsx |
| 229 | Everything lands in the notification centre. These reach you outside Kept as well. | Всё попадает в центр уведомлений. Эти каналы доставляют уведомления и вне Kept. | components/notifications/settings/notification-settings.tsx |
| 230 | Failing since {since} | Не работает с {since} | components/notifications/settings/channels.tsx |
| 231 | For your own automations: Kept posts a signed message when something is due, with ids and dates only, never names. | Для ваших автоматизаций: Kept отправляет подписанное сообщение, когда подходит срок. В нём только ID и даты, без названий и имён. | components/notifications/settings/channels.tsx |
| 232 | For your whole account: set it under All locations. | Для всего аккаунта: задайте это в разделе «Все локации». | components/notifications/settings/kinds.tsx |
| 233 | From @BotFather in Telegram, when you make the bot. | Его выдаёт @BotFather в Telegram, когда вы создаёте бота. | components/notifications/settings/channels.tsx |
| 234 | How Kept reaches you | Как Kept связывается с вами | components/notifications/settings/notification-settings.tsx |
| 235 | How to install | Как установить | components/notifications/settings/channels.tsx |
| 236 | In Kept | В Kept | components/notifications/settings/kinds.tsx |
| 237 | In Kept is off, so nothing is sent. | «В Kept» выключено, поэтому ничего не отправляется. | components/notifications/settings/kinds.tsx |
| 238 | Insurance report of <0>{name}</0> | Отчёт для страховой: <0>{name}</0> | components/notifications/settings/scheduled-reports.tsx |
| 239 | Inventory of <0>{name}</0> | Инвентарь: <0>{name}</0> | components/notifications/settings/scheduled-reports.tsx |
| 240 | It answered {code}. | Ответ: {code}. | components/notifications/settings/channels.tsx |
| 241 | It couldn't be reached. | Не удалось связаться. | components/notifications/settings/channels.tsx |
| 242 | Kept keeps these settings encrypted and never shows them again. | Kept хранит эти настройки в зашифрованном виде и больше их не показывает. | components/notifications/settings/channels.tsx |
| 243 | Kept sends at most 5 tests an hour, across all your channels and devices. Try again later. | Kept отправляет не больше 5 проверок в час на все ваши каналы и устройства. Попробуйте позже. | components/notifications/settings/channels.tsx |
| 244 | Kept shows it only this once. Anyone with it can read the titles and dates. | Kept показывает её только один раз. Любой, у кого она есть, может прочитать названия и даты. | components/notifications/settings/calendar.tsx |
| 245 | Kept shows it only this once. Your receiver checks each message's Kept-Signature header with it. | Kept показывает его только один раз. С его помощью получатель проверяет заголовок Kept-Signature в каждом сообщении. | components/notifications/settings/channels.tsx |
| 246 | Kept stops emailing it. You can print it any time. | Kept перестанет отправлять его по почте. Распечатать его можно в любой момент. | components/notifications/settings/scheduled-reports.tsx |
| 247 | Kept stops posting to it. Its secret can't be used again. | Kept перестанет отправлять туда сообщения. Его секрет нельзя будет использовать снова. | components/notifications/settings/channels.tsx |
| 248 | Kept stops sending to it, and forgets its settings. | Kept перестанет отправлять туда уведомления и забудет его настройки. | components/notifications/settings/channels.tsx |
| 249 | Last fetched {fetched} | Последний запрос: {fetched} | components/notifications/settings/calendar.tsx |
| 250 | Last sent {0} | Последняя отправка: {0} | components/notifications/settings/scheduled-reports.tsx |
| 251 | Letters, digits, - and _. On ntfy.sh anyone who knows it can read it, so make it hard to guess. | Буквы, цифры, дефис и _. На ntfy.sh тему может читать любой, кто знает её название, поэтому придумайте такое, которое трудно угадать. | components/notifications/settings/channels.tsx |
| 252 | Link made {made} | Ссылка создана: {made} | components/notifications/settings/calendar.tsx |
| 253 | Locations that require two-factor are left out of the feed. Google Calendar fetches the link from Google's servers, so it works there only when Kept can be reached from the internet. | Локации, где требуется двухфакторная аутентификация, в подписку не входят. Google Календарь загружает ссылку со своих серверов, поэтому там она работает, только если Kept доступен из интернета. | components/notifications/settings/calendar.tsx |
| 254 | Mail isn't configured on this server, so no email goes out yet. | Почта на этом сервере не настроена, поэтому письма пока не отправляются. | components/notifications/settings/channels.tsx |
| 255 | Mail isn't configured on this server. | Почта на этом сервере не настроена. | components/notifications/settings/channels.tsx |
| 256 | Members joining and leaving | Приход и уход участников | components/notifications/settings/kinds.tsx |
| 257 | Meters not read lately | Счётчики без свежих показаний | components/notifications/settings/kinds.tsx |
| 258 | Not fetched yet | Ещё не запрашивалась | components/notifications/settings/calendar.tsx |
| 259 | Not sent here. | Сюда не отправляется. | components/notifications/settings/kinds.tsx |
| 260 | Not sent this way | Так не отправляется | components/notifications/settings/kinds.tsx |
| 261 | Nothing is pushed or emailed in these hours; it waits until they end. | В эти часы push-уведомления и письма не отправляются: они ждут их окончания. | components/notifications/settings/notification-settings.tsx |
| 262 | Notifications are blocked | Уведомления заблокированы | components/notifications/settings/channels.tsx |
| 263 | Notifications are blocked for Kept in this browser's settings. Allow them there, then come back. | Уведомления для Kept заблокированы в настройках этого браузера. Разрешите их там и вернитесь. | components/notifications/settings/channels.tsx |
| 264 | Notifications are on for this device | Уведомления на этом устройстве включены | components/notifications/settings/channels.tsx |
| 265 | ntfy.sh, or the address of your own ntfy server. | ntfy.sh или адрес вашего сервера ntfy. | components/notifications/settings/channels.tsx |
| 266 | On iPhone and iPad, notifications work only from the installed app. Add Kept to your Home Screen, open it from there and turn them on. Until then, email reaches you. | На iPhone и iPad уведомления работают только в установленном приложении. Добавьте Kept на экран «Домой», откройте его оттуда и включите их. А пока уведомления приходят по почте. | components/notifications/settings/channels.tsx |
| 267 | On the 1st of every month | 1-го числа каждого месяца | components/notifications/settings/scheduled-reports.tsx |
| 268 | Once a month: what AI did for you and what it used. | Раз в месяц: что ИИ сделал для вас и сколько израсходовал. | components/notifications/settings/kinds.tsx |
| 269 | One or more, separated by spaces or commas, like discord://… or mailto://…. Apprise's documentation lists every service. | Один или несколько, через пробел или запятую, например discord://… или mailto://…. Все сервисы перечислены в документации Apprise. | components/notifications/settings/channels.tsx |
| 270 | Optional, to tell them apart. | Необязательно, чтобы их различать. | components/notifications/settings/channels.tsx |
| 271 | Optional, to tell your webhooks apart. | Необязательно, чтобы различать вебхуки. | components/notifications/settings/channels.tsx |
| 272 | Optional: for a topic that needs one. | Необязательно: для темы, которой он нужен. | components/notifications/settings/channels.tsx |
| 273 | Overdue loans | Просроченные возвраты | components/notifications/settings/kinds.tsx |
| 274 | Paused: {name} is off here. | На паузе: здесь выключено «{name}». | components/notifications/settings/kinds.tsx |
| 275 | Push | Push | components/notifications/settings/kinds.tsx |
| 276 | Push is off in this demo. | В этом демо push-уведомления выключены. | components/notifications/settings/channels.tsx |
| 277 | Push is on | Push-уведомления включены | components/notifications/settings/channels.tsx |
| 278 | Push isn't set up on this server. Email and the notification centre still work. | Push-уведомления на этом сервере не настроены. Почта и центр уведомлений работают. | components/notifications/settings/channels.tsx |
| 279 | Push needs HTTPS. Over plain HTTP, email and the notification centre still work. | Для push-уведомлений нужен HTTPS. По обычному HTTP почта и центр уведомлений работают. | components/notifications/settings/channels.tsx |
