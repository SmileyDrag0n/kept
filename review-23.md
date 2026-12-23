# Batch 23 review (src/components/warranties … src/map)

Edit `tr-23.txt` (index|Russian), then `node .tmp/ru/tr2out.mjs 23 && node .tmp/ru/po.mjs merge 23`.

| # | English | Russian | File |
|---|---|---|---|
| 0 | {0, plural, one {# year} other {# years}} | {0, plural, one {# год} few {# года} many {# лет} other {# года}} | components/warranties/labels.ts |
| 1 | {0} from {started} | {0} с {started} | components/warranties/warranties-section.tsx |
| 2 | {0}: {1} (from the brand) | {0}: {1} (по бренду) | components/warranties/warranty-sheet.tsx |
| 3 | {0}: {1} (from the type) | {0}: {1} (по типу) | components/warranties/warranty-sheet.tsx |
| 4 | {months, plural, one {# month} other {# months}} | {months, plural, one {# месяц} few {# месяца} many {# месяцев} other {# месяца}} | components/warranties/labels.ts |
| 5 | A phone number, an email or a web page. | Номер телефона, почта или веб-страница. | components/warranties/warranty-sheet.tsx |
| 6 | A term | Срок | components/warranties/warranty-sheet.tsx |
| 7 | A warranty covers one thing: split this one first to add one. | Гарантия относится к одной вещи: чтобы добавить её, сначала отделите одну. | components/warranties/warranties-section.tsx |
| 8 | A warranty needs a start date. | У гарантии должна быть дата начала. | components/warranties/warranty-sheet.tsx |
| 9 | A whole number of months, from 1 to 600. | Целое число месяцев, от 1 до 600. | components/warranties/warranty-sheet.tsx |
| 10 | Add a warranty | Добавить гарантию | components/warranties/warranty-sheet.tsx |
| 11 | An end date on or after the start. | Дата окончания не раньше начала. | components/warranties/warranty-sheet.tsx |
| 12 | Attach the card or certificate | Прикрепить талон или сертификат | components/warranties/warranty-sheet.tsx |
| 13 | Bought {first}, covered from {from} to {until}; today is {pct} of the way | Покупка {first}, гарантия с {from} до {until}; прошло {pct} срока | components/warranties/coverage-bar.tsx |
| 14 | claims: | для обращений: | components/warranties/warranties-section.tsx |
| 15 | Covered for life, from {from} | Пожизненная гарантия с {from} | components/warranties/coverage-bar.tsx |
| 16 | Covered from {from} to {until}; today is {pct} of the way | Гарантия с {from} до {until}; прошло {pct} срока | components/warranties/coverage-bar.tsx |
| 17 | Covered to {0} | Действует до {0} | components/warranties/warranties-section.tsx |
| 18 | Covered until | Действует до | components/warranties/warranty-sheet.tsx |
| 19 | Credit card cover | Защита по карте | components/warranties/labels.ts |
| 20 | Document {0} | Документ {0} | components/warranties/warranty-sheet.tsx |
| 21 | Edit the warranty | Изменить гарантию | components/warranties/warranty-sheet.tsx |
| 22 | Ended {0} | Истекла {0} | components/warranties/warranties-section.tsx |
| 23 | for life, from {started} | пожизненно, с {started} | components/warranties/warranties-section.tsx |
| 24 | from {started} | с {started} | components/warranties/warranties-section.tsx |
| 25 | From the purchase date; change it if it started later. | Дата покупки; измените, если гарантия началась позже. | components/warranties/warranty-sheet.tsx |
| 26 | How long | Срок действия | components/warranties/warranty-sheet.tsx |
| 27 | Loading the defaults | Загрузка значений по умолчанию | components/warranties/warranty-sheet.tsx |
| 28 | Loading the warranties | Загрузка гарантий | components/warranties/warranties-section.tsx |
| 29 | Longest cover | Действует дольше всех | components/warranties/warranties-section.tsx |
| 30 | Manufacturer warranty | Гарантия производителя | components/warranties/labels.ts |
| 31 | No default term on this brand or type. | У этого бренда и типа нет срока по умолчанию. | components/warranties/warranty-sheet.tsx |
| 32 | No warranties yet | Гарантий пока нет | components/warranties/warranties-section.tsx |
| 33 | Not registered yet, register by {deadline} | Ещё не зарегистрирована, зарегистрируйте до {deadline} | components/warranties/warranties-section.tsx |
| 34 | Optional. Kept reminds you before this day. | Необязательно. Kept напомнит заранее. | components/warranties/warranty-sheet.tsx |
| 35 | Remove this warranty? | Убрать эту гарантию? | components/warranties/warranty-sheet.tsx |
| 36 | The maker, the shop or the insurer. | Производитель, магазин или страховщик. | components/warranties/warranty-sheet.tsx |
| 37 | The maker's, the shop's, an extended one: each with its own end date. | От производителя, от магазина, расширенная: у каждой своя дата окончания. | components/warranties/warranties-section.tsx |
| 38 | Until a date | До даты | components/warranties/warranty-sheet.tsx |
| 39 | Warranties | Гарантии | components/warranties/warranties-section.tsx |
| 40 | Warranties, {0} | Гарантии, {0} | components/warranties/warranties-section.tsx |
| 41 | Warranty saved | Гарантия сохранена | components/warranties/warranty-sheet.tsx |
| 42 | {at}, HTTP <0>{0}</0>, {1, plural, one {# attempt} other {# attempts}} | {at}, HTTP <0>{0}</0>, {1, plural, one {# попытка} few {# попытки} many {# попыток} other {# попытки}} | components/webhooks/deliveries.tsx |
| 43 | {at}, no answer, {0, plural, one {# attempt} other {# attempts}} | {at}, нет ответа, {0, plural, one {# попытка} few {# попытки} many {# попыток} other {# попытки}} | components/webhooks/deliveries.tsx |
| 44 | A meter reading is logged | Записано показание счётчика | components/webhooks/words.tsx |
| 45 | A reminder is due | Наступил срок напоминания | components/webhooks/words.tsx |
| 46 | A signed message to your own server when things change here. It carries ids and the names of changed fields, never names, places or values. | Подписанное сообщение на ваш сервер, когда здесь что-то меняется. В нём только ID и названия изменённых полей, без названий вещей, мест и значений. | components/webhooks/list.tsx |
| 47 | A thing comes back from Trash | Вещь восстановлена из корзины | components/webhooks/words.tsx |
| 48 | A thing goes to Trash | Вещь убрана в корзину | components/webhooks/words.tsx |
| 49 | A thing is added | Вещь добавлена | components/webhooks/words.tsx |
| 50 | A thing is changed | Вещь изменена | components/webhooks/words.tsx |
| 51 | A thing is moved | Вещь перемещена | components/webhooks/words.tsx |
| 52 | A thing's state changes, such as lost or sold | Изменился статус вещи, например потеряна или продана | components/webhooks/words.tsx |
| 53 | Add one to tell a home server, Home Assistant or a script when a thing is added, moved or changed in this location. | Добавьте вебхук, чтобы сообщать домашнему серверу, Home Assistant или скрипту, когда в этой локации добавляют, перемещают или меняют вещь. | components/webhooks/list.tsx |
| 54 | Add webhook | Добавить вебхук | components/webhooks/edit.tsx |
| 55 | Added by <0>{0}</0> | Кто добавил: <0>{0}</0> | components/webhooks/list.tsx |
| 56 | Change webhook | Изменить вебхук | components/webhooks/edit.tsx |
| 57 | Check a delivery (Node.js) | Проверка доставки (Node.js) | components/webhooks/edit.tsx |
| 58 | Copy code | Скопировать код | components/webhooks/edit.tsx |
| 59 | Copy it now. You won't see it again; rotate it if it's lost. | Скопируйте его сейчас. Больше он не появится; если потеряете, замените его. | components/webhooks/edit.tsx |
| 60 | Copy secret | Скопировать секрет | components/webhooks/edit.tsx |
| 61 | Delete this webhook? | Удалить этот вебхук? | components/webhooks/list.tsx |
| 62 | Delivered | Доставлено | components/webhooks/words.tsx |
| 63 | Deliveries | Доставки | components/webhooks/deliveries.tsx |
| 64 | Deliveries from the last 30 days appear here. Send a test to try it. | Здесь появятся доставки за последние 30 дней. Для начала отправьте проверку. | components/webhooks/deliveries.tsx |
| 65 | Each message carries ids and the names of the fields that changed, never names, places or values. Your server fetches what it needs with its own token. | В каждом сообщении только ID и названия изменённых полей, без названий вещей, мест и значений. Остальное ваш сервер запрашивает сам, со своим токеном. | components/webhooks/edit.tsx |
| 66 | Failed, trying again | Ошибка, будет повтор | components/webhooks/words.tsx |
| 67 | Failing | Сбой | components/webhooks/list.tsx |
| 68 | Failing since {failingSince} | Сбой с {failingSince} | components/webhooks/list.tsx |
| 69 | Gave up | Попытки прекращены | components/webhooks/words.tsx |
| 70 | Kept can't reach that address. Check it for typos. | Kept не может связаться с этим адресом. Проверьте, нет ли опечаток. | components/webhooks/edit.tsx |
| 71 | Kept signs every delivery with this secret, so your server can tell it came from Kept. | Kept подписывает этим секретом каждую доставку, чтобы ваш сервер мог убедиться, что она от Kept. | components/webhooks/edit.tsx |
| 72 | Kept stops sending to it, and its deliveries are forgotten. | Kept перестанет отправлять сюда сообщения и забудет прошлые доставки. | components/webhooks/list.tsx |
| 73 | Last: {lastWords} {lastAt} | Последняя: {lastWords}, {lastAt} | components/webhooks/list.tsx |
| 74 | Last: {lastWords} {lastAt}, HTTP <0>{0}</0> | Последняя: {lastWords}, {lastAt}, HTTP <0>{0}</0> | components/webhooks/list.tsx |
| 75 | Loading deliveries | Загрузка доставок | components/webhooks/deliveries.tsx |
| 76 | Make a new signing secret? | Создать новый секрет подписи? | components/webhooks/list.tsx |
| 77 | New secret | Новый секрет | components/webhooks/list.tsx |
| 78 | New webhook | Новый вебхук | components/webhooks/edit.tsx |
| 79 | No webhooks here | Вебхуков здесь нет | components/webhooks/list.tsx |
| 80 | Nothing sent yet | Пока ничего не отправлено | components/webhooks/deliveries.tsx |
| 81 | Off: the person who made it is no longer an admin here. | Выключен: тот, кто его создал, больше не администратор здесь. | components/webhooks/words.tsx |
| 82 | Pick at least one event. | Выберите хотя бы одно событие. | components/webhooks/edit.tsx |
| 83 | Search by address | Поиск по адресу | components/webhooks/list.tsx |
| 84 | Search webhooks | Поиск вебхуков | components/webhooks/list.tsx |
| 85 | Send a test | Отправить проверку | components/webhooks/list.tsx |
| 86 | Send to | Куда отправлять | components/webhooks/edit.tsx |
| 87 | Send to {0} | Отправлять на {0} | components/webhooks/list.tsx |
| 88 | Signing secret | Секрет подписи | components/webhooks/edit.tsx |
| 89 | Test sent: your server answered {code} | Проверка отправлена: ваш сервер ответил {code} | components/webhooks/list.tsx |
| 90 | That address is on a private network, which this server doesn't allow. | Этот адрес в частной сети, а этот сервер такое не разрешает. | components/webhooks/edit.tsx |
| 91 | The current secret stops working at once. Deliveries fail to verify until your server has the new one. | Текущий секрет сразу перестанет работать. Доставки не будут проходить проверку, пока на вашем сервере не появится новый. | components/webhooks/list.tsx |
| 92 | The old secret stopped working. Put this one on your server; every delivery from now on is signed with it. | Старый секрет больше не работает. Укажите этот на своём сервере: теперь им подписывается каждая доставка. | components/webhooks/edit.tsx |
| 93 | Trying again {next} | Следующая попытка: {next} | components/webhooks/deliveries.tsx |
| 94 | Turned off by an admin. | Выключен администратором. | components/webhooks/words.tsx |
| 95 | Waiting to send | Ждёт отправки | components/webhooks/words.tsx |
| 96 | Webhook deleted | Вебхук удалён | components/webhooks/list.tsx |
| 97 | Webhook off | Вебхук выключен | components/webhooks/list.tsx |
| 98 | Webhook on | Вебхук включён | components/webhooks/list.tsx |
| 99 | Webhook saved | Вебхук сохранён | components/webhooks/edit.tsx |
| 100 | Your server didn't answer | Ваш сервер не ответил | components/webhooks/list.tsx |
| 101 | Your server's address. Kept sends a signed POST there. | Адрес вашего сервера. Kept отправляет туда подписанный POST. | components/webhooks/edit.tsx |
| 102 | {0} in <0>{1}</0> | <0>{1}</0>: {0} | graph/card.tsx |
| 103 | {0} inside | внутри {0} | graph/card.tsx |
| 104 | {count, plural, one {# due soon} other {# due soon}} | {count, plural, one {скоро срок: #} few {скоро срок: #} many {скоро срок: #} other {скоро срок: #}} | graph/words.ts |
| 105 | {count, plural, one {# lent out} other {# lent out}} | {count, plural, one {одолжено: #} few {одолжено: #} many {одолжено: #} other {одолжено: #}} | graph/words.ts |
| 106 | {count, plural, one {# low on stock} other {# low on stock}} | {count, plural, one {мало осталось: #} few {мало осталось: #} many {мало осталось: #} other {мало осталось: #}} | graph/words.ts |
| 107 | {count, plural, one {# more in {where}} other {# more in {where}}} | {count, plural, one {{where}: ещё #} few {{where}: ещё #} many {{where}: ещё #} other {{where}: ещё #}} | graph/words.ts |
| 108 | {more, plural, one {# more thing is counted in its place but not drawn.} other {# more things are counted in their places but not drawn.}} | {more, plural, one {Ещё # вещь учтена в своём месте, но не нарисована.} few {Ещё # вещи учтены в своих местах, но не нарисованы.} many {Ещё # вещей учтено в своих местах, но не нарисовано.} other {Ещё # вещи учтено в своих местах, но не нарисовано.}} | graph/graph-view.tsx |
| 109 | 2D or 3D | 2D или 3D | graph/graph-view.tsx |
| 110 | All floors | Все этажи | graph/floors-3d.tsx |
| 111 | due soon | скоро срок | graph/words.ts |
| 112 | Go in | Внутрь | graph/card.tsx |
| 113 | Graph of {0} | Граф: {0} | graph/floors-3d.tsx |
| 114 | In <0>{0}</0> | Внутри: <0>{0}</0> | graph/graph-view.tsx |
| 115 | In this graph | На этом графе | graph/graph-view.tsx |
| 116 | Inside it | Внутри | graph/card.tsx |
| 117 | It turns slowly until you touch it. Drag to turn it; pick a room to bring it forward. | Граф медленно вращается, пока вы его не коснётесь. Перетащите, чтобы повернуть; выберите комнату, чтобы приблизить её. | graph/graph-view.tsx |
| 118 | lent out | одолжено | graph/words.ts |
| 119 | Look from higher | Смотреть выше | graph/floors-3d.tsx |
| 120 | Look from lower | Смотреть ниже | graph/floors-3d.tsx |
| 121 | low on stock | мало осталось | graph/words.ts |
| 122 | Rooms on no floor | Комнаты без этажа | graph/floors-3d.tsx |
| 123 | Selected | Выбрано | graph/card.tsx |
| 124 | Show on the map | Показать на плане | graph/card.tsx |
| 125 | Show the whole house | Показать весь дом | graph/floors-3d.tsx |
| 126 | Size shows how much is inside. Pick twice to go in; the path above takes you back. | Размер показывает, сколько всего внутри. Чтобы зайти внутрь, выберите дважды; путь вверху вернёт назад. | graph/graph-view.tsx |
| 127 | Stop turning | Остановить вращение | graph/floors-3d.tsx |
| 128 | Tagged | С этим тегом | graph/card.tsx |
| 129 | The graph is drawn from Kept’s server. The list has everything offline. | Граф приходит с сервера Kept. В списке всё доступно и офлайн. | graph/graph-view.tsx |
| 130 | Turn left | Повернуть влево | graph/floors-3d.tsx |
| 131 | Turn right | Повернуть вправо | graph/floors-3d.tsx |
| 132 | Turn slowly | Медленно вращать | graph/floors-3d.tsx |
| 133 | Where you are in the graph | Где вы на графе | graph/graph-view.tsx |
| 134 | Adds fuel, things you run out of, passwords and codes, moving house, and "Connect ChatGPT or Claude". | Добавляет топливо, расходники, пароли и коды, переезд и «Подключить ChatGPT или Claude». | lib/labels.ts |
| 135 | Adds receipts and warranties, reminders, lending, paperwork and vehicles. | Добавляет чеки и гарантии, напоминания, одолженное, документы и транспорт. | lib/labels.ts |
| 136 | Admin | Администратор | lib/labels.ts |
| 137 | Admins | Администраторы | lib/labels.ts |
| 138 | Admins manage members, viewers and settings. Only the owner changes admins. | Администраторы управляют участниками, наблюдателями и настройками. Менять администраторов может только владелец. | lib/labels.ts |
| 139 | AI assistant | ИИ-ассистент | lib/labels.ts |
| 140 | AI capture | Добавление с ИИ | lib/labels.ts |
| 141 | Apartment | Квартира | lib/labels.ts |
| 142 | Balcony | Балкон | lib/labels.ts |
| 143 | Bathroom | Ванная | lib/labels.ts |
| 144 | Bedroom | Спальня | lib/labels.ts |
| 145 | [preset] Complete | Полный | lib/labels.ts |
| 146 | Connect ChatGPT or Claude | Подключить ChatGPT или Claude | lib/labels.ts |
| 147 | Essentials | Основное | lib/labels.ts |
| 148 | Finding things: rooms, boxes, labels and search. | Чтобы находить вещи: комнаты, коробки, этикетки и поиск. | lib/labels.ts |
| 149 | Garage | Гараж | lib/labels.ts |
| 150 | Hallway | Коридор | lib/labels.ts |
| 151 | House | Дом | lib/labels.ts |
| 152 | Household | Дом | lib/labels.ts |
| 153 | Kitchen | Кухня | lib/labels.ts |
| 154 | Labels and QR codes | Этикетки и QR-коды | lib/labels.ts |
| 155 | Living room | Гостиная | lib/labels.ts |
| 156 | Member | Участник | lib/labels.ts |
| 157 | Members add, move and edit things. They can't change settings or people. | Участники добавляют, перемещают и изменяют вещи. Менять настройки и состав людей они не могут. | lib/labels.ts |
| 158 | Money and spending | Деньги и траты | lib/labels.ts |
| 159 | Moving house | Переезд | lib/labels.ts |
| 160 | Office | Офис | lib/labels.ts |
| 161 | Owner | Владелец | lib/labels.ts |
| 162 | Owns this location and decides who runs it. | Владеет этой локацией и решает, кто ею управляет. | lib/labels.ts |
| 163 | Personal | Личная | lib/labels.ts |
| 164 | Receipts and warranties | Чеки и гарантии | lib/labels.ts |
| 165 | Second bedroom | Вторая спальня | lib/labels.ts |
| 166 | Second floor | Второй этаж | lib/labels.ts |
| 167 | Storage room | Кладовая | lib/labels.ts |
| 168 | Storage unit | Склад | lib/labels.ts |
| 169 | Things you run out of | Расходники | lib/labels.ts |
| 170 | Tool wall | Стена с инструментами | lib/labels.ts |
| 171 | Vacation home | Дача | lib/labels.ts |
| 172 | Viewer | Наблюдатель | lib/labels.ts |
| 173 | Viewers | Наблюдатели | lib/labels.ts |
| 174 | Viewers look around and copy links. They can't change anything. | Наблюдатели смотрят и копируют ссылки. Изменить они ничего не могут. | lib/labels.ts |
| 175 | You own it | Вы владелец | lib/labels.ts |
| 176 | You're a member | Вы участник | lib/labels.ts |
| 177 | You're a viewer | Вы наблюдатель | lib/labels.ts |
| 178 | You're an admin | Вы администратор | lib/labels.ts |
| 179 | {0, plural, one {# floor} other {# floors}} | {0, plural, one {# этаж} few {# этажа} many {# этажей} other {# этажа}} | map/whats-in.tsx |
| 180 | {0, plural, one {Add # room} other {Add # rooms}} | {0, plural, one {Добавить # комнату} few {Добавить # комнаты} many {Добавить # комнат} other {Добавить # комнаты}} | map/map-view.tsx |
| 181 | {c} due inside | Внутри ждут срока: {c} | map/card.tsx |
| 182 | {c} lent out inside | Внутри одолжено: {c} | map/card.tsx |
| 183 | {c} running low inside | Внутри заканчивается: {c} | map/card.tsx |
| 184 | {left, plural, one {Room for one more.} other {Room for # more.}} | {left, plural, =1 {Поместится ещё один.} one {Поместится ещё #.} few {Поместятся ещё #.} many {Поместятся ещё #.} other {Поместится ещё #.}} | map/put-on.tsx |
| 185 | {left} left, keep at least {min} | осталось {left}, минимум {min} | map/card.tsx |
| 186 | {max, plural, one {Full: it holds one monitor.} other {Full: it holds # monitors.}} | {max, plural, =1 {Места нет: держит один монитор.} one {Места нет: держит # монитор.} few {Места нет: держит # монитора.} many {Места нет: держит # мониторов.} other {Места нет: держит # монитора.}} | map/put-on.tsx |
| 187 | {n, plural, one {# place in it} other {# places in it}} | {n, plural, one {внутри # место} few {внутри # места} many {внутри # мест} other {внутри # места}} | map/card.tsx |
| 188 | {n, plural, one {# thing inside} other {# things inside}} | {n, plural, one {внутри # вещь} few {внутри # вещи} many {внутри # вещей} other {внутри # вещи}} | map/card.tsx |
| 189 | {n, plural, one {Added # room from the plan} other {Added # rooms from the plan}} | {n, plural, one {Добавлена # комната с плана этажа} few {Добавлены # комнаты с плана этажа} many {Добавлено # комнат с плана этажа} other {Добавлено # комнаты с плана этажа}} | map/map-view.tsx |
| 190 | {n, plural, one {Put # on it} other {Put # on it}} | {n, plural, one {Поставить сюда: #} few {Поставить сюда: #} many {Поставить сюда: #} other {Поставить сюда: #}} | map/put-on.tsx |
| 191 | {n} inside | внутри: {n} | map/map-view.tsx |
| 192 | {shape}, on {on} | {shape}, на «{on}» | map/put-on.tsx |
| 193 | {what}: due {when} | {what}: срок {when} | map/card.tsx |
| 194 | {what}: overdue since {when} | {what}: просрочено с {when} | map/card.tsx |
| 195 | +{n} more | ещё {n} | map/map-view.tsx |
| 196 | <0>{0}</0> due | На подходе: <0>{0}</0> | map/whats-in.tsx |
| 197 | <0>{0}</0> lent | Одолжено: <0>{0}</0> | map/whats-in.tsx |
| 198 | <0>{0}</0> low | Мало: <0>{0}</0> | map/whats-in.tsx |
| 199 | <0>{place}</0> isn’t drawn on the map. It’s in <1>{holder}</1>. | На плане не нарисовано: <0>{place}</0>. Находится здесь: <1>{holder}</1>. | map/map-view.tsx |
| 200 | <0>{place}</0> isn’t on the map | Нет на плане: <0>{place}</0> | map/map-view.tsx |
| 201 | <0>{room}</0> isn’t on a floor yet. Move it into a floor to put it on one. | Комната <0>{room}</0> пока не на этаже. Переместите её на этаж, чтобы она там появилась. | map/map-view.tsx |
| 202 | <0>{room}</0>, from the plan, not added, {w} by {d} | <0>{room}</0>, с плана этажа, не добавлена, {w} на {d} | map/map-view.tsx |
| 203 | <0>{room}</0>, from the plan, not added, {w} by {d} metres | <0>{room}</0>, с плана этажа, не добавлена, {w} на {d} м | map/map-view.tsx |
| 204 | 3D | 3D | map/map-view.tsx |
| 205 | AC outdoor unit | Внешний блок кондиционера | map/labels.ts |
| 206 | Add a floor | Добавить этаж | map/map-view.tsx |
| 207 | Add on {0} | Что поставить на «{0}» | map/put-on.tsx |
| 208 | Add on it | Поставить сюда | map/card.tsx |
| 209 | Aquarium | Аквариум | map/labels.ts |
| 210 | Area | Зона | map/labels.ts |
| 211 | Armchair | Кресло | map/labels.ts |
| 212 | Arrange tool | Инструмент расстановки | map/map-view.tsx |
| 213 | Basket | Корзинка | map/labels.ts |
| 214 | Bed | Кровать | map/labels.ts |
| 215 | Bedside table | Прикроватная тумба | map/labels.ts |
| 216 | Bike | Велосипед | map/labels.ts |
| 217 | Bistro set | Столик со стульями | map/labels.ts |
| 218 | Bookshelf | Книжный шкаф | map/labels.ts |
| 219 | Boombox | Магнитола | map/labels.ts |
| 220 | By room | По комнатам | map/whats-in.tsx |
| 221 | [map shape] Camera | Камера | map/labels.ts |
| 222 | click to change floor | нажмите, чтобы сменить этаж | map/map-view.tsx |
| 223 | click to open | нажмите, чтобы открыть | map/map-view.tsx |
| 224 | Coffee machine | Кофемашина | map/labels.ts |
| 225 | Coffee table | Журнальный столик | map/labels.ts |
| 226 | Concrete | Бетон | map/labels.ts |
| 227 | Corner sofa | Угловой диван | map/labels.ts |
| 228 | Couldn’t add the floor | Не удалось добавить этаж | map/map-view.tsx |
| 229 | Couldn’t add the room | Не удалось добавить комнату | map/map-view.tsx |
| 230 | Couldn’t save the map | Не удалось сохранить план | map/map-view.tsx |
| 231 | Count this room | Пересчитать эту комнату | map/card.tsx |
| 232 | Crate | Ящик | map/labels.ts |
| 233 | Cube shelf | Стеллаж с ячейками | map/labels.ts |
| 234 | Cube storage | Ячейки для хранения | map/labels.ts |
| 235 | Cubes across | Ячеек в ширину | map/size.tsx |
| 236 | Cubes up | Ячеек в высоту | map/size.tsx |
| 237 | Dashed rooms are from the plan and not added yet. Drag to move one; drag its corner to resize it. | Комнаты с пунктиром взяты с плана этажа и пока не добавлены. Перетащите комнату, чтобы переместить её; потяните за угол, чтобы изменить размер. | map/map-view.tsx |
| 238 | Deck | Настил | map/labels.ts |
| 239 | Desk | Письменный стол | map/labels.ts |
| 240 | Desk chair | Офисное кресло | map/labels.ts |
| 241 | Desk speaker | Настольная колонка | map/labels.ts |
| 242 | Desktop PC | Настольный ПК | map/labels.ts |
| 243 | Detailed models | Подробные модели | map/map-view.tsx |
| 244 | Dining chair | Обеденный стул | map/labels.ts |
| 245 | Dining table | Обеденный стол | map/labels.ts |
| 246 | Discard this plan? | Отбросить этот план этажа? | map/map-view.tsx |
| 247 | Dishwasher | Посудомоечная машина | map/labels.ts |
| 248 | Down to {0} | Вниз: {0} | map/card.tsx |
| 249 | Drag anything to move it. Drop small things on a counter, desk, shelf or box; wall things go on the nearest wall. To move a room, hold its floor, then drag. Drag its amber corner to resize it. | Перетащите что угодно, чтобы переместить. Мелкие вещи ставьте на столешницу, стол, полку или коробку; настенные крепятся к ближайшей стене. Чтобы переместить комнату, удерживайте её пол, затем тяните. Чтобы изменить её размер, потяните за жёлтый угол. | map/map-view.tsx |
| 250 | Drag on empty ground to draw a new room on this floor. | Проведите по пустому месту, чтобы нарисовать новую комнату на этом этаже. | map/map-view.tsx |
| 251 | Draw a room | Нарисовать комнату | map/map-view.tsx |
| 252 | Drill | Дрель | map/labels.ts |
| 253 | Dual monitor arm | Кронштейн для двух мониторов | map/labels.ts |
| 254 | Earbuds | Наушники-вкладыши | map/labels.ts |
| 255 | Electronics | Электроника | map/labels.ts |
| 256 | Enter inches, like {example}. | Введите дюймы, например {example}. | map/size.tsx |
| 257 | Everything here is on the map. | Всё, что здесь есть, уже на плане. | map/card.tsx |
| 258 | Everything small in {roomName} is on something already. | В комнате «{roomName}» все мелкие вещи уже на чём-то стоят. | map/put-on.tsx |
| 259 | External drive | Внешний диск | map/labels.ts |
| 260 | Filing cabinet | Шкаф для документов | map/labels.ts |
| 261 | Find a place to put it | Найти, куда поставить | map/put-on.tsx |
| 262 | Find a shape | Найти фигуру | map/shapes.tsx |
| 263 | Find a shape: TV, shelf, box… | Найти фигуру: телевизор, полка, коробка… | map/shapes.tsx |
| 264 | Find a thing in {0} | Поиск по комнате «{0}» | map/card.tsx |
| 265 | Find a thing or a short ID | Найти вещь или короткий ID | map/whats-in.tsx |
| 266 | Find a thing to add | Найти вещь, чтобы добавить | map/put-on.tsx |
| 267 | Find a thing to put on the map | Найти вещь, чтобы разместить на плане | map/card.tsx |
| 268 | Find in {roomName} | Поиск по комнате «{roomName}» | map/put-on.tsx |
| 269 | Find inside | Найти внутри | map/card.tsx |
| 270 | Find inside {0} | Найти внутри: {0} | map/card.tsx |
| 271 | Floor {n} | Этаж {n} | map/map-view.tsx |
| 272 | Floor lamp | Торшер | map/labels.ts |
| 273 | Fridge | Холодильник | map/labels.ts |
| 274 | From a plan | С плана этажа | map/map-view.tsx |
| 275 | From the floor to its middle | От пола до середины | map/height.tsx |
| 276 | Furniture, plants and the AC units are free models from Poly Haven (CC0), shrunk for phones. Turn off Detailed models to download none. | Мебель, растения и блоки кондиционера — бесплатные модели Poly Haven (CC0), уменьшенные для телефонов. Выключите «Подробные модели», чтобы ничего не загружать. | map/map-view.tsx |
| 277 | Game console | Игровая приставка | map/labels.ts |
| 278 | Game controller | Геймпад | map/labels.ts |
| 279 | Grass | Трава | map/labels.ts |
