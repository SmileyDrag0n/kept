# Batch 08 review (src/components/hints … src/components/history)

Edit `tr-08.txt` (index|Russian), then `node .tmp/ru/tr2out.mjs 08 && node .tmp/ru/po.mjs merge 08`.

| # | English | Russian | File |
|---|---|---|---|
| 0 | {0, plural, one {The tour added # item to your library.} other {The tour added # items to your library.}} | {0, plural, one {Экскурсия добавила в ваш Kept # элемент.} few {Экскурсия добавила в ваш Kept # элемента.} many {Экскурсия добавила в ваш Kept # элементов.} other {Экскурсия добавила в ваш Kept # элемента.}} | components/hints/tour-keep.tsx |
| 1 | {done} of {total} | {done} из {total} | components/hints/hint-copy.ts |
| 2 | {failures, plural, one {# added item couldn't be removed. Check your connection and try Discard again, or Keep it.} other {# added items couldn't be removed. Check your connection and try Discard again, or Keep them.}} | {failures, plural, one {# добавленный элемент не удалось убрать. Проверьте интернет и снова нажмите «Отбросить» или оставьте его.} few {# добавленных элемента не удалось убрать. Проверьте интернет и снова нажмите «Отбросить» или оставьте их.} many {# добавленных элементов не удалось убрать. Проверьте интернет и снова нажмите «Отбросить» или оставьте их.} other {# добавленного элемента не удалось убрать. Проверьте интернет и снова нажмите «Отбросить» или оставьте их.}} | components/hints/tour-keep.tsx |
| 3 | 3D or plan | 3D или план | components/hints/hint-copy.ts |
| 4 | A kit remembers what should be in it. Its parts say where each one is: in the kit, elsewhere, or with someone. | Набор помнит, что в нём должно быть. Его части показывают, где каждая: в наборе, в другом месте или у кого-то. | components/hints/hint-copy.ts |
| 5 | A whole room | Целая комната | components/hints/hint-copy.ts |
| 6 | Actions | Действия | components/hints/hint-copy.ts |
| 7 | Add a box and print its label. Scan it at the other end to unpack. | Добавьте коробку и распечатайте её этикетку. На новом месте отсканируйте её, чтобы распаковать. | components/hints/hint-copy.ts |
| 8 | Add a car, a motorbike or a generator. | Добавьте машину, мотоцикл или генератор. | components/hints/hint-copy.ts |
| 9 | Add a file | Добавить файл | components/hints/hint-copy.ts |
| 10 | Add a thing, a box or a room to this location. | Добавьте вещь, коробку или комнату в эту локацию. | components/hints/hint-copy.ts |
| 11 | Add a vehicle | Добавить транспорт | components/hints/hint-copy.ts |
| 12 | Add here | Добавить сюда | components/hints/hint-copy.ts |
| 13 | AI wasn't sure of these. Confirm or reject each one: nothing is saved until you accept. | ИИ не был уверен в этом. Подтвердите или отклоните каждое: ничего не сохранится, пока вы не примете. | components/hints/hint-copy.ts |
| 14 | Arrange | Расстановка | components/hints/hint-copy.ts |
| 15 | Basics | Основы | components/hints/hint-copy.ts |
| 16 | Capture & Inbox | Добавление и входящие | components/hints/hint-copy.ts |
| 17 | Chapter {c} of {n} | Глава {c} из {n} | components/hints/hint-copy.ts |
| 18 | Check what Kept read, fix anything wrong, then tap Accept. | Проверьте, что прочитал Kept, исправьте ошибки и нажмите «Принять». | components/hints/hint-copy.ts |
| 19 | Choose how reminders reach you: in Kept, by email, push or a channel. | Выберите, как к вам приходят напоминания: в Kept, по почте, push-уведомлением или в канал. | components/hints/hint-copy.ts |
| 20 | Choose what reaches you, and how: in Kept, by email, push or a channel. | Выберите, что к вам приходит и как: в Kept, по почте, push-уведомлением или в канал. | components/hints/hint-copy.ts |
| 21 | [schedule action] Complete | Готово | components/hints/hint-copy.ts |
| 22 | Count checks what's there. Pack into and Move to put everything you scan in one box or place. | «Подсчёт» проверяет, что на месте. «Упаковать в» и «Переместить в» кладут всё отсканированное в одну коробку или одно место. | components/hints/hint-copy.ts |
| 23 | Count, pack or move | Пересчитать, упаковать или переместить | components/hints/hint-copy.ts |
| 24 | Counts lists each count and box check: what was found, what was missing, and what changed since the last one. | В «Подсчётах» есть каждый подсчёт и каждая проверка коробки: что нашлось, чего не хватало и что изменилось с прошлого раза. | components/hints/hint-copy.ts |
| 25 | Details, paperwork, history and the rest, each in its own tab. Tap a photo to see it full screen. | Подробности, документы, история и остальное — каждое на своей вкладке. Нажмите на фото, чтобы открыть его на весь экран. | components/hints/hint-copy.ts |
| 26 | Download a location or all your data, with its photos and documents. | Скачайте локацию или все свои данные вместе с фото и документами. | components/hints/hint-copy.ts |
| 27 | Draw rooms and add a floor. Drag a room to move it, with everything in it. | Нарисуйте комнаты и добавьте этаж. Перетащите комнату, чтобы переместить её вместе со всем содержимым. | components/hints/hint-copy.ts |
| 28 | Drop the file here, or choose it. Nothing is saved until you check it. | Перетащите файл сюда или выберите его. Ничего не сохранится, пока вы его не проверите. | components/hints/hint-copy.ts |
| 29 | Each home, garage or office you keep. Open one to see what's in it. | Каждый дом, гараж или офис, который вы ведёте. Откройте, чтобы увидеть, что в нём. | components/hints/hint-copy.ts |
| 30 | Each vehicle with its last reading and what's due next. | Каждое транспортное средство с последним показанием и ближайшим сроком. | components/hints/hint-copy.ts |
| 31 | Every count is kept | Каждый подсчёт сохраняется | components/hints/hint-copy.ts |
| 32 | Every fill or charge, with what it cost and how far it went. | Каждая заправка или зарядка — сколько стоила и на сколько хватило. | components/hints/hint-copy.ts |
| 33 | Every location you're in. Open one to change who's in it and what it tracks. | Каждая локация, в которой вы состоите. Откройте, чтобы изменить участников и то, что она отслеживает. | components/hints/hint-copy.ts |
| 34 | Every move, open or done. Tap one to see its boxes. | Каждый переезд, открытый или завершённый. Нажмите, чтобы увидеть его коробки. | components/hints/hint-copy.ts |
| 35 | Every other section: your modules, Activity, Trash, Settings and Help. | Все остальные разделы: ваши модули, журнал, корзина, настройки и справка. | components/hints/hint-copy.ts |
| 36 | Every schedule, soonest first. Overdue ones lead. | Все графики, сначала ближайшие. Просроченные — вверху. | components/hints/hint-copy.ts |
| 37 | Every section, one click away. A module shows here once it's on in one of your locations. | Все разделы в один клик. Модуль появляется здесь, как только его включат в одной из ваших локаций. | components/hints/hint-copy.ts |
| 38 | Every service with what it cost. Tap one to open all of it, with its invoice. | Каждое обслуживание с затратами. Нажмите, чтобы открыть его целиком, со счётом. | components/hints/hint-copy.ts |
| 39 | Everything in this location. Tap a thing to open it. | Всё в этой локации. Нажмите на вещь, чтобы открыть её. | components/hints/hint-copy.ts |
| 40 | Everything lent out or borrowed: who has it and when it's due back. | Всё одолженное и взятое: у кого оно и когда должно вернуться. | components/hints/hint-copy.ts |
| 41 | Expiring | Истекающее | components/hints/hint-copy.ts |
| 42 | Finish shows what was found and what's missing. Missing things stay as they are unless you choose. | «Завершить» показывает, что нашлось и чего не хватает. Недостающие вещи остаются как есть, если вы не решите иначе. | components/hints/hint-copy.ts |
| 43 | Floors | Этажи | components/hints/hint-copy.ts |
| 44 | Floors, rooms, boxes and things as a graph. Pick one for its card, pick it again to go in. | Этажи, комнаты, коробки и вещи в виде графа. Выберите элемент, чтобы увидеть карточку, выберите ещё раз, чтобы войти. | components/hints/hint-copy.ts |
| 45 | Got it | Понятно | components/hints/hint-copy.ts |
| 46 | Graph & 3D map | Граф и 3D-план | components/hints/hint-copy.ts |
| 47 | Graph, in 2D or 3D | Граф, в 2D или 3D | components/hints/hint-copy.ts |
| 48 | Import | Импорт | components/hints/hint-copy.ts |
| 49 | Import & export | Импорт и экспорт | components/hints/hint-copy.ts |
| 50 | Invite | Пригласить | components/hints/hint-copy.ts |
| 51 | Invite someone by link or email, and pick their role. | Пригласите человека по ссылке или по почте и выберите его роль. | components/hints/hint-copy.ts |
| 52 | Its sections | Разделы вещи | components/hints/hint-copy.ts |
| 53 | Keep leaves everything where it is. Discard removes only what the tour added: a thing goes to Trash for 30 days, a sample move is deleted. Your activity history stays either way. | «Оставить» сохраняет всё как есть. «Отбросить» убирает только то, что добавила экскурсия: вещь попадает в корзину на 30 дней, пример переезда удаляется. История в журнале сохраняется в любом случае. | components/hints/tour-keep.tsx |
| 54 | Keep what you added? | Оставить добавленное? | components/hints/tour-keep.tsx |
| 55 | List, Grid, Graph or Map | Список, Сетка, Граф или План | components/hints/hint-copy.ts |
| 56 | List, Grid, Graph, Table or Map | Список, Сетка, Граф, Таблица или План | components/hints/hint-copy.ts |
| 57 | Loans | Одолженное | components/hints/hint-copy.ts |
| 58 | Log a reading, a service or fuel from here. | Записывайте отсюда показание, обслуживание или заправку. | components/hints/hint-copy.ts |
| 59 | Log it | Записать | components/hints/hint-copy.ts |
| 60 | Mark returned | Отметить возврат | components/hints/hint-copy.ts |
| 61 | Mark what's running low, lent out or due, on the map. | Отмечайте на плане, что заканчивается, одолжено или ждёт срока. | components/hints/hint-copy.ts |
| 62 | Move it, lend it, print its label or move it to the Trash. | Переместить, одолжить, распечатать этикетку или убрать в корзину. | components/hints/hint-copy.ts |
| 63 | Name the move and say where it's going. | Назовите переезд и укажите, куда он. | components/hints/hint-copy.ts |
| 64 | Needs you | Ждёт вас | components/hints/hint-copy.ts |
| 65 | New schedule | Новый график | components/hints/hint-copy.ts |
| 66 | Next | Далее | components/hints/hint-copy.ts |
| 67 | Next: {chapter} | Далее: {chapter} | components/hints/hint-copy.ts |
| 68 | Nothing changes until you finish | Ничего не меняется, пока вы не завершите | components/hints/hint-copy.ts |
| 69 | Now stick one on and scan it | Теперь наклейте одну и отсканируйте | components/hints/hint-copy.ts |
| 70 | One chapter per section. Tap one to start there. | По главе на раздел. Нажмите, чтобы начать с неё. | components/hints/hint-copy.ts |
| 71 | Open a claim when it breaks under warranty, and follow the repair. | Если вещь сломалась на гарантии, откройте обращение и следите за ремонтом. | components/hints/hint-copy.ts |
| 72 | Pack | Упаковать | components/hints/hint-copy.ts |
| 73 | Packed, on the way and unpacked, counted. | Упаковано, в пути и распаковано — в цифрах. | components/hints/hint-copy.ts |
| 74 | Paperwork & warranties | Документы и гарантии | components/hints/hint-copy.ts |
| 75 | Pick a floor, or All for the whole building. | Выберите этаж или «Все» для всего здания. | components/hints/hint-copy.ts |
| 76 | Pick a place, or scan its label. A box counts its contents; a room the places inside it. | Выберите место или отсканируйте его этикетку. В коробке считается содержимое, в комнате — места внутри неё. | components/hints/hint-copy.ts |
| 77 | Pick how this location is shown. Graph shows what's inside what; Map draws it floor by floor. | Выберите, как показывать эту локацию. Граф показывает, что внутри чего; План рисует её по этажам. | components/hints/hint-copy.ts |
| 78 | Pick how this location is shown. Table, on a wide screen, works like a spreadsheet. | Выберите, как показывать эту локацию. Таблица на широком экране работает как электронная таблица. | components/hints/hint-copy.ts |
| 79 | Pick what it is, then add the file to the thing it belongs to. | Выберите, что это, и добавьте файл к вещи, к которой он относится. | components/hints/hint-copy.ts |
| 80 | Pick what you're capturing | Выберите, что вы добавляете | components/hints/hint-copy.ts |
| 81 | Pick where it comes from: a spreadsheet, Homebox or another Kept. | Выберите источник: таблица, Homebox или другой Kept. | components/hints/hint-copy.ts |
| 82 | Pins | Метки | components/hints/hint-copy.ts |
| 83 | Point at a Kept label | Наведите на этикетку Kept | components/hints/hint-copy.ts |
| 84 | Point the camera at a label to open what it's on. A blank one can go on a thing or place you have. | Наведите камеру на этикетку, чтобы открыть то, на чём она. Пустую можно привязать к вашей вещи или месту. | components/hints/hint-copy.ts |
| 85 | Previous | Назад | components/hints/hint-copy.ts |
| 86 | Print a sheet for everything still without a label, or a blank sheet to name later. | Распечатайте лист для всего, что ещё без этикетки, или пустой лист, чтобы назвать позже. | components/hints/hint-copy.ts |
| 87 | Print labels | Распечатать этикетки | components/hints/hint-copy.ts |
| 88 | Receipts, manuals and warranty cards from every thing and room. | Чеки, инструкции и гарантийные талоны всех вещей и комнат. | components/hints/hint-copy.ts |
| 89 | Reminders | Напоминания | components/hints/hint-copy.ts |
| 90 | Review | Проверка | components/hints/hint-copy.ts |
| 91 | Sample: Cordless drill | Пример: аккумуляторная дрель | components/hints/tour.ts |
| 92 | Sample: Move | Пример: переезд | components/hints/tour.ts |
| 93 | Save a search with its filters, and open it again in one tap. | Сохраните поиск с фильтрами и открывайте его снова в одно касание. | components/hints/hint-copy.ts |
| 94 | Scan | Сканировать | components/hints/hint-copy.ts |
| 95 | Scan a label | Отсканировать этикетку | components/hints/hint-copy.ts |
| 96 | Scan many at once | Сканировать много сразу | components/hints/hint-copy.ts |
| 97 | Scanning | Сканирование | components/hints/hint-copy.ts |
| 98 | Schedules & reminders | Графики и напоминания | components/hints/hint-copy.ts |
| 99 | Search & labels | Поиск и этикетки | components/hints/hint-copy.ts |
| 100 | Select several | Выбрать несколько | components/hints/hint-copy.ts |
| 101 | Select things in a list to move them, print their labels or move them to the Trash. | Выберите вещи в списке, чтобы переместить их, распечатать их этикетки или убрать в корзину. | components/hints/hint-copy.ts |
| 102 | Services | Обслуживание | components/hints/hint-copy.ts |
| 103 | Set something to repeat: every few months, or by the odometer. | Настройте повтор: каждые несколько месяцев или по одометру. | components/hints/hint-copy.ts |
| 104 | Settings & sharing | Настройки и доступ | components/hints/hint-copy.ts |
| 105 | Show me | Показать | components/hints/show-me.tsx |
| 106 | Start a move | Начать переезд | components/hints/hint-copy.ts |
| 107 | step {done} of {total} | шаг {done} из {total} | components/hints/hint-copy.ts |
| 108 | Stop here | Закончить здесь | components/hints/hint-copy.ts |
| 109 | Suggested values wait for you | Предложенные значения ждут вас | components/hints/hint-copy.ts |
| 110 | Switch between what you captured and what everyone in your locations did. | Переключайтесь между тем, что добавили вы, и тем, что сделали все в ваших локациях. | components/hints/hint-copy.ts |
| 111 | Take a photo, or pick one with Gallery. It waits in your Inbox. | Сделайте фото или выберите из галереи. Оно подождёт во «Входящих». | components/hints/hint-copy.ts |
| 112 | Take the photo | Сделайте фото | components/hints/hint-copy.ts |
| 113 | Tap Complete when it's done. The next date moves on. | Когда сделаете, нажмите «Готово». Следующая дата сдвинется. | components/hints/hint-copy.ts |
| 114 | Tap Lend to hand it to someone and set when it's due back. | Нажмите «Одолжить», чтобы передать вещь кому-то и указать, когда её вернут. | components/hints/hint-copy.ts |
| 115 | Tap Mark returned when it comes back. | Когда вещь вернётся, нажмите «Отметить возврат». | components/hints/hint-copy.ts |
| 116 | Tap Scan and point the camera at a Kept label. What it's on opens. | Нажмите «Сканировать» и наведите камеру на этикетку Kept. Откроется то, на чём она. | components/hints/hint-copy.ts |
| 117 | Tap Scan on Home and point the camera at a label: what it belongs to opens, with what's inside. A label keeps its code for good, so a lost one reprints the same. | Нажмите «Сканировать» на главной и наведите камеру на этикетку: откроется то, чему она принадлежит, с содержимым. Этикетка сохраняет свой код навсегда, поэтому потерянную можно распечатать такой же. | components/hints/hint-copy.ts |
| 118 | Tap Scan, then Start a session to count, pack or move many labels in one walk. | Нажмите «Сканировать», затем «Начать сеанс», чтобы пересчитать, упаковать или переместить много этикеток за один обход. | components/hints/hint-copy.ts |
| 119 | The file | Файл | components/hints/hint-copy.ts |
| 120 | The place it's in. Tap to go back there. | Место, где она находится. Нажмите, чтобы вернуться туда. | components/hints/hint-copy.ts |
| 121 | The tour | Экскурсия | components/hints/hint-copy.ts |
| 122 | Thing, receipt, label or reading. Switch any time; the camera stays open. | Вещь, чек, этикетка или показание. Переключайтесь в любой момент — камера остаётся открытой. | components/hints/hint-copy.ts |
| 123 | Thing, receipt, label, reading or room. Pick one before the photo. | Вещь, чек, этикетка, показание или комната. Выберите до того, как снимать. | components/hints/hint-copy.ts |
| 124 | Things & places | Вещи и места | components/hints/hint-copy.ts |
| 125 | Turn modules on or off here: lending, vehicles, schedules and the rest. | Здесь включаются и выключаются модули: одолженное, транспорт, графики и остальное. | components/hints/hint-copy.ts |
| 126 | Turn the map in 3D, or look straight down at the plan. | Поверните план в 3D или посмотрите на него сверху. | components/hints/hint-copy.ts |
| 127 | Type part of a name, a brand, a serial or a short ID. Each result says where it is. | Введите часть названия, бренд, серийный номер или короткий ID. У каждого результата указано, где он. | components/hints/hint-copy.ts |
| 128 | Type part of a name, a brand, a serial or a short ID. Filters narrow it down. | Введите часть названия, бренд, серийный номер или короткий ID. Фильтры сужают поиск. | components/hints/hint-copy.ts |
| 129 | Up to five photos of a room. AI lists what's in them as drafts, skipping what Kept already has. | До пяти фото комнаты. ИИ перечислит, что на них, в виде черновиков, пропуская то, что уже есть в Kept. | components/hints/hint-copy.ts |
| 130 | Vehicles & fuel | Транспорт и топливо | components/hints/hint-copy.ts |
| 131 | What it belongs to opens, with what's inside. A worn label, or no camera? Type the code instead. | Откроется то, чему она принадлежит, с содержимым. Этикетка стёрлась или нет камеры? Введите код вручную. | components/hints/hint-copy.ts |
| 132 | What runs out soon: warranties, insurance, a passport. | Что скоро истекает: гарантии, страховки, паспорт. | components/hints/hint-copy.ts |
| 133 | What to track | Что отслеживать | components/hints/hint-copy.ts |
| 134 | What you're capturing | Что вы добавляете | components/hints/hint-copy.ts |
| 135 | What's due | Что на подходе | components/hints/hint-copy.ts |
| 136 | What's due, lent out or running low, counted. Tap a tile for its list. | Что ждёт срока, одолжено или заканчивается — в цифрах. Нажмите на плитку, чтобы открыть список. | components/hints/hint-copy.ts |
| 137 | What's here | Что здесь | components/hints/hint-copy.ts |
| 138 | Where it is | Где находится | components/hints/hint-copy.ts |
| 139 | Where the boxes are | Где коробки | components/hints/hint-copy.ts |
| 140 | Your locations | Ваши локации | components/hints/hint-copy.ts |
| 141 | Your moves | Ваши переезды | components/hints/hint-copy.ts |
| 142 | Yours or everyone's | Ваше или всех | components/hints/hint-copy.ts |
| 143 | {count, plural, one {# thing taken out first} other {# things taken out first}} | {count, plural, one {Сначала вынута # вещь} few {Сначала вынуты # вещи} many {Сначала вынуто # вещей} other {Сначала вынуто # вещи}} | components/history/labels.ts |
| 144 | {count, plural, one {# thing} other {# things}} | {count, plural, one {# вещь} few {# вещи} many {# вещей} other {# вещи}} | components/history/labels.ts |
| 145 | {count, plural, one {Added # room from a floor plan} other {Added # rooms from a floor plan}} | {count, plural, one {Добавлена # комната с плана этажа} few {Добавлены # комнаты с плана этажа} many {Добавлено # комнат с плана этажа} other {Добавлено # комнаты с плана этажа}} | components/history/labels.ts |
| 146 | {count, plural, one {Arranged the map: # change} other {Arranged the map: # changes}} | {count, plural, one {План упорядочен: # изменение} few {План упорядочен: # изменения} many {План упорядочен: # изменений} other {План упорядочен: # изменения}} | components/history/labels.ts |
| 147 | {count, plural, one {Lent {name} to {person}} other {Lent {name} to {person}, # things}} | {count, plural, =1 {Одолжено: {name}, кому: {person}} one {Одолжено: {name}, кому: {person}, # вещь} few {Одолжено: {name}, кому: {person}, # вещи} many {Одолжено: {name}, кому: {person}, # вещей} other {Одолжено: {name}, кому: {person}, # вещи}} | components/history/labels.ts |
| 148 | {count, plural, one {Made # blank label} other {Made # blank labels}} | {count, plural, one {Создана # пустая этикетка} few {Созданы # пустые этикетки} many {Создано # пустых этикеток} other {Создано # пустой этикетки}} | components/history/labels.ts |
| 149 | {count, plural, one {Made labels for # place} other {Made labels for # places}} | {count, plural, one {Созданы этикетки для # места} few {Созданы этикетки для # мест} many {Созданы этикетки для # мест} other {Созданы этикетки для # места}} | components/history/labels.ts |
| 150 | {count, plural, one {Made labels for # thing} other {Made labels for # things}} | {count, plural, one {Созданы этикетки для # вещи} few {Созданы этикетки для # вещей} many {Созданы этикетки для # вещей} other {Созданы этикетки для # вещи}} | components/history/labels.ts |
| 151 | {count, plural, one {Moved # thing to {name}} other {Moved # things to {name}}} | {count, plural, one {Перемещена # вещь (место: {name})} few {Перемещены # вещи (место: {name})} many {Перемещено # вещей (место: {name})} other {Перемещено # вещи (место: {name})}} | components/history/labels.ts |
| 152 | {count, plural, one {Packed # thing into {name}} other {Packed # things into {name}}} | {count, plural, one {Упакована # вещь (коробка: {name})} few {Упакованы # вещи (коробка: {name})} many {Упаковано # вещей (коробка: {name})} other {Упаковано # вещи (коробка: {name})}} | components/history/labels.ts |
| 153 | {count, plural, one {Packed # thing into boxes} other {Packed # things into boxes}} | {count, plural, one {По коробкам разложена # вещь} few {По коробкам разложены # вещи} many {По коробкам разложено # вещей} other {По коробкам разложено # вещи}} | components/history/labels.ts |
| 154 | {count, plural, one {With # thing inside} other {With # things inside}} | {count, plural, one {Внутри # вещь} few {Внутри # вещи} many {Внутри # вещей} other {Внутри # вещи}} | components/history/labels.ts |
| 155 | {name} is no longer a kit | {name} больше не набор | components/history/labels.ts |
| 156 | a brand | бренд | components/history/labels.ts |
| 157 | a field | поле | components/history/labels.ts |
| 158 | A former member | Бывший участник | components/history/timeline.tsx |
| 159 | a person | человек | components/history/labels.ts |
| 160 | a place | место | components/history/labels.ts |
| 161 | a place kind | тип места | components/history/labels.ts |
| 162 | a tag | тег | components/history/labels.ts |
| 163 | a thing | вещь | components/history/labels.ts |
| 164 | a type | тип | components/history/labels.ts |
| 165 | a vendor | продавец | components/history/labels.ts |
| 166 | Acquired from | Откуда получено | components/history/labels.ts |
| 167 | Active | Активно | components/history/labels.ts |
| 168 | Added {name} | Добавлено: {name} | components/history/labels.ts |
| 169 | Added a notification channel | Добавлен канал уведомлений | components/history/labels.ts |
| 170 | Added a passkey | Добавлен ключ доступа | components/history/labels.ts |
| 171 | Added a photo to {name} | Добавлено фото: {name} | components/history/labels.ts |
| 172 | Added a room to a condition report | В акт осмотра добавлена комната | components/history/labels.ts |
| 173 | Added a template | Добавлен шаблон | components/history/labels.ts |
| 174 | Added to a move as a box | Добавлено в переезд как коробка | components/history/labels.ts |
| 175 | Address | Адрес | components/history/labels.ts |
| 176 | Appraisal | Оценка | components/history/labels.ts |
| 177 | Arranged the map | План упорядочен | components/history/labels.ts |
| 178 | Asked to delete the account | Запрошено удаление аккаунта | components/history/labels.ts |
| 179 | Attached a file to {name} | Прикреплён файл: {name} | components/history/labels.ts |
| 180 | Backup made | Резервная копия создана | components/history/labels.ts |
| 181 | Backup settings changed | Настройки резервного копирования изменены | components/history/labels.ts |
| 182 | Backup started by hand | Резервное копирование запущено вручную | components/history/labels.ts |
| 183 | Backup target tested | Место для резервных копий проверено | components/history/labels.ts |
| 184 | Borrowed from {person} | Взято у: {person} | components/history/labels.ts |
| 185 | Bought on | Дата покупки | components/history/labels.ts |
| 186 | Box | Коробка | components/history/labels.ts |
| 187 | Box unpacked | Коробка распакована | components/history/labels.ts |
| 188 | Brand added | Бренд добавлен | components/history/labels.ts |
| 189 | Brand changed | Бренд изменён | components/history/labels.ts |
| 190 | Brand deleted | Бренд удалён | components/history/labels.ts |
| 191 | Brand logo changed | Логотип бренда изменён | components/history/labels.ts |
| 192 | Brand logo removed | Логотип бренда удалён | components/history/labels.ts |
| 193 | Brand merged | Бренд объединён | components/history/labels.ts |
| 194 | Broken | Сломано | components/history/labels.ts |
| 195 | Brought back a tip | Подсказка возвращена | components/history/labels.ts |
| 196 | Brought back an inbox item | Элемент входящих возвращён | components/history/labels.ts |
| 197 | Burglary | Кража со взломом | components/history/labels.ts |
| 198 | Came back damaged from {person} | Кто вернул: {person}, с повреждениями | components/history/labels.ts |
| 199 | Came back from {person} | Кто вернул: {person} | components/history/labels.ts |
| 200 | Came back from {person}, {condition} | Кто вернул: {person}, {condition} | components/history/labels.ts |
| 201 | Can't undo: {who} changed {field} since | Нельзя отменить: {field} с тех пор меняли ({who}) | components/history/undo.ts |
| 202 | Can't undo: {who} changed it since | Нельзя отменить: с тех пор это меняли ({who}) | components/history/undo.ts |
| 203 | Can't undo: gear has been placed in the rack since | Нельзя отменить: с тех пор в стойку поставили оборудование | components/history/undo.ts |
| 204 | Can't undo: gear sits above U{top} now | Нельзя отменить: теперь оборудование стоит выше U{top} | components/history/undo.ts |
| 205 | Can't undo: it changed since | Нельзя отменить: с тех пор это изменилось | components/history/undo.ts |
| 206 | Can't undo: it's more than 7 days old | Нельзя отменить: прошло больше 7 дней | components/history/undo.ts |
| 207 | Cancelled an export | Экспорт отменён | components/history/labels.ts |
| 208 | Cancelled an import | Импорт отменён | components/history/labels.ts |
| 209 | Cancelled the account deletion | Удаление аккаунта отменено | components/history/labels.ts |
| 210 | Captured {name} from a photo | Добавлено по фото: {name} | components/history/labels.ts |
| 211 | Captured a receipt | Добавлен чек | components/history/labels.ts |
| 212 | Changed a claim’s status | Изменён статус обращения | components/history/labels.ts |
| 213 | Changed a condition report | Изменён акт осмотра | components/history/labels.ts |
| 214 | Changed a file on {name} | Изменён файл: {name} | components/history/labels.ts |
| 215 | Changed a room in a condition report | Изменена комната в акте осмотра | components/history/labels.ts |
| 216 | Changed a template | Изменён шаблон | components/history/labels.ts |
| 217 | Changed an access token | Изменён токен доступа | components/history/labels.ts |
| 218 | Changed an import’s choices | Изменены параметры импорта | components/history/labels.ts |
| 219 | Changed how {name} numbers its codes | Изменена нумерация кодов: {name} | components/history/labels.ts |
| 220 | Changed how a list shows | Изменён вид списка | components/history/labels.ts |
| 221 | Changed notification settings | Изменены настройки уведомлений | components/history/labels.ts |
| 222 | Changed notifications on a device | Изменены уведомления на устройстве | components/history/labels.ts |
| 223 | Changed preferences | Изменены настройки | components/history/labels.ts |
| 224 | Changed several inbox items at once | Изменено сразу несколько элементов входящих | components/history/labels.ts |
| 225 | Changed the account email | Изменена почта аккаунта | components/history/labels.ts |
| 226 | Changed the codes of {name} | Изменены коды: {name} | components/history/labels.ts |
| 227 | Changed the floor of {name}: {from} → {to} | Изменён этаж: {name}, {from} → {to} | components/history/labels.ts |
| 228 | Changed the hand-over | Изменена передача | components/history/labels.ts |
| 229 | Changed the kind of {name}: {from} → {to} | Изменён вид: {name}, {from} → {to} | components/history/labels.ts |
| 230 | Changed the mailbox | Изменён почтовый ящик | components/history/labels.ts |
| 231 | Changed the parts of {name} | Изменены части: {name} | components/history/labels.ts |
| 232 | Changed the photo shown | Изменено показываемое фото | components/history/labels.ts |
| 233 | Changed the shape of {name}: {from} → {to} | Изменена фигура: {name}, {from} → {to} | components/history/labels.ts |
| 234 | Changed the status of {name} | Изменён статус: {name} | components/history/labels.ts |
| 235 | Changed the type of {name} | Изменён тип: {name} | components/history/labels.ts |
| 236 | Changed when guest access ends | Изменено окончание гостевого доступа | components/history/labels.ts |
| 237 | Changed which notifications arrive | Изменено, какие уведомления приходят | components/history/labels.ts |
| 238 | changed, value not recorded | изменено, значение не записано | components/history/timeline.tsx |
| 239 | Changes to this place show here, newest first. | Здесь показываются изменения этого места, сначала новые. | components/history/timeline.tsx |
| 240 | Changes to this thing show here, newest first. | Здесь показываются изменения этой вещи, сначала новые. | components/history/timeline.tsx |
| 241 | Checked an import | Импорт проверен | components/history/labels.ts |
| 242 | Checked for updates | Проверены обновления | components/history/labels.ts |
| 243 | Checked what is in {name} | Проверено содержимое: {name} | components/history/labels.ts |
| 244 | Choices | Варианты | components/history/labels.ts |
| 245 | Chose where an import goes | Выбрано, куда идёт импорт | components/history/labels.ts |
| 246 | Claim changed | Обращение изменено | components/history/labels.ts |
| 247 | Claim contact | Контакт по обращению | components/history/labels.ts |
| 248 | Claim deleted | Обращение удалено | components/history/labels.ts |
| 249 | Confirmed | Подтверждено | components/history/labels.ts |
| 250 | Confirmed a receipt | Чек подтверждён | components/history/labels.ts |
| 251 | Connected to Homebox | Подключено к Homebox | components/history/labels.ts |
| 252 | Contact details changed | Контакты изменены | components/history/labels.ts |
| 253 | Container | Контейнер | components/history/labels.ts |
| 254 | Counted {name}: {found} | Подсчёт: {name}, найдено {found} | components/history/labels.ts |
| 255 | Counted {name}: {found} of {expected} | Подсчёт: {name}, найдено {found} из {expected} | components/history/labels.ts |
| 256 | Counted from | Отсчёт от | components/history/labels.ts |
| 257 | Counted from the reading | Отсчёт от показания | components/history/labels.ts |
| 258 | Covered | Покрыто | components/history/labels.ts |
| 259 | Cropped a photo | Фото обрезано | components/history/labels.ts |
| 260 | Days of notice | Предупредить за (дней) | components/history/labels.ts |
| 261 | Dealt with an inbox item | Элемент входящих обработан | components/history/labels.ts |
| 262 | Default warranty (months) | Гарантия по умолчанию (мес.) | components/history/labels.ts |
| 263 | Deleted {name} for good | Удалено навсегда: {name} | components/history/labels.ts |
| 264 | Deleted a condition report | Акт осмотра удалён | components/history/labels.ts |
| 265 | Deleted a template | Шаблон удалён | components/history/labels.ts |
| 266 | Description | Описание | components/history/labels.ts |
| 267 | Destroyed | Уничтожено | components/history/labels.ts |
| 268 | Direction | Направление | components/history/labels.ts |
| 269 | Discarded a draft | Черновик отброшен | components/history/labels.ts |
| 270 | Discarded a failed job | Неудачное задание отброшено | components/history/labels.ts |
| 271 | Discarded a floor plan | План этажа отброшен | components/history/labels.ts |
| 272 | Dismissed a tip | Подсказка скрыта | components/history/labels.ts |
| 273 | Disposed of | Утилизировано | components/history/labels.ts |
| 274 | Document added | Документ добавлен | components/history/labels.ts |
| 275 | Document changed | Документ изменён | components/history/labels.ts |
| 276 | Document deleted | Документ удалён | components/history/labels.ts |
| 277 | Document renewed | Документ продлён | components/history/labels.ts |
| 278 | Done on | Дата выполнения | components/history/labels.ts |
| 279 | Downloaded an export | Экспорт скачан | components/history/labels.ts |
