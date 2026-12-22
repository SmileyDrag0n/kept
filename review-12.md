# Batch 12 review (src/components/import … src/components/inbox)

Edit `tr-12.txt` (index|Russian), then `node .tmp/ru/tr2out.mjs 12 && node .tmp/ru/po.mjs merge 12`.

| # | English | Russian | File |
|---|---|---|---|
| 0 | This file is {mb} MB; an import takes at most {limitMb} MB. Split it into smaller files. | Размер файла — {mb} МБ; импорт принимает не больше {limitMb} МБ. Разделите его на файлы поменьше. | components/import/labels.ts |
| 1 | This file is empty. | Этот файл пустой. | components/import/archive-step.tsx |
| 2 | This is Homebox's spreadsheet export | Это экспорт Homebox в виде таблицы | components/import/archive-step.tsx |
| 3 | This location counts in <0>{locationCurrency}</0>; prices in another currency are kept as they are. | Эта локация считает в <0>{locationCurrency}</0>; цены в другой валюте остаются как есть. | components/import/homebox-choices.tsx |
| 4 | This type is counted one by one; kept in the notes. | Вещи этого типа учитываются поштучно; сохранено в заметках. | components/import/labels.ts |
| 5 | Ticked, they come in as boxes: things that hold things, carried with what's inside. The rest come in as places. You can change either later. | Отмеченные станут коробками: в них лежат другие вещи, и переносят их вместе с содержимым. Остальные станут местами. И то и другое можно изменить позже. | components/import/homebox-choices.tsx |
| 6 | Too many tries. Try again in an hour. | Слишком много попыток. Повторите через час. | components/import/kept-choices.tsx |
| 7 | Turns on {name} | Включает: {name} | components/import/track-step.tsx |
| 8 | Two of its files have the same name. | Два его файла называются одинаково. | components/import/labels.ts |
| 9 | Types aren't matched by name; kept in the notes. | Типы не сопоставляются по названию; сохранено в заметках. | components/import/labels.ts |
| 10 | Up to 5 GB. Nothing is imported until you've seen what's in it and checked it. | До 5 ГБ. Ничего не импортируется, пока вы не увидите содержимое и не проверите его. | components/import/archive-step.tsx |
| 11 | Uploading | Загрузка | components/import/archive-step.tsx |
| 12 | Uploading{0}{percent}% | Загрузка{0}{percent}% | components/import/archive-step.tsx |
| 13 | Used once to read Homebox, never stored. | Используется один раз, чтобы прочитать Homebox, и нигде не хранится. | components/import/inspect-step.tsx |
| 14 | Values in {column} | Значения: {column} | components/import/mapping-step.tsx |
| 15 | version <0>{version}</0> | версия <0>{version}</0> | components/import/inspect-step.tsx |
| 16 | version unknown | версия неизвестна | components/import/inspect-step.tsx |
| 17 | What happens to {0} | Что сделать с полем {0} | components/import/homebox-choices.tsx |
| 18 | What it already imported stays; nothing is made twice. | Всё, что уже импортировано, остаётся; ничего не создаётся дважды. | components/import/archive-run.tsx |
| 19 | What it imported before stopping stays in <0>{name}</0>. | Всё, что импортировано до остановки, остаётся в локации <0>{name}</0>. | components/import/archive-run.tsx |
| 20 | What needed a look | Что стоило проверить | components/import/archive-run.tsx |
| 21 | What the file can hold | Что может быть в файле | components/import/csv-help.tsx |
| 22 | What the import will do | Что сделает импорт | components/import/archive-run.tsx |
| 23 | What's in it | Что внутри | components/import/archive-run.tsx |
| 24 | What's unticked stays in the things' notes as text. Notes can't become records later: to keep it as records, tick it now. | Всё, что не отмечено, останется текстом в заметках вещей. Сделать из заметок записи потом нельзя: если нужны записи, отметьте сейчас. | components/import/track-step.tsx |
| 25 | Where it goes | Куда попадёт | components/import/archive-run.tsx |
| 26 | Words in each of the location's languages for every imported thing, so "drill" finds "Bosch GSB 18V". | Слова на каждом из языков локации для всех импортированных вещей, чтобы по слову «дрель» находилась «Bosch GSB 18V». | components/import/enrich-offer.tsx |
| 27 | Worked out from the dates in the file. | Определено по датам в файле. | components/import/choices-step.tsx |
| 28 | yes or no | да или нет | components/import/homebox-choices.tsx |
| 29 | You can leave this page; the import carries on, and Settings → Import shows how far it got. | Эту страницу можно закрыть: импорт продолжится, а в «Настройки → Импорт» видно, как он продвигается. | components/import/archive-run.tsx |
| 30 | Your own code (checked against your format rule) | Ваш собственный код (проверяется по вашему правилу формата) | components/import/labels.ts |
| 31 | “<0>{0}</0>” can mean more than one currency. Which was it? | «<0>{0}</0>» может означать разные валюты. Какая это была? | components/inbox/currency-item.tsx |
| 32 | “$” alone can mean US or Canadian dollars. Which was it? | «$» может означать доллары США или Канады. Какие это были? | components/inbox/currency-item.tsx |
| 33 | (this one) | (это) | components/inbox/reading-review.tsx |
| 34 | {0, plural, one {# already in Kept} other {# already in Kept}} | {0, plural, one {# уже в Kept} few {# уже в Kept} many {# уже в Kept} other {# уже в Kept}} | components/inbox/room-review.tsx |
| 35 | {0, plural, one {# line} other {# lines}} | {0, plural, one {# строка} few {# строки} many {# строк} other {# строки}} | components/inbox/receipt-review.tsx |
| 36 | {0, plural, one {# new thing to review below} other {# new things to review below}} | {0, plural, one {# новая вещь на проверку ниже} few {# новые вещи на проверку ниже} many {# новых вещей на проверку ниже} other {# новой вещи на проверку ниже}} | components/inbox/room-review.tsx |
| 37 | {0, plural, one {# photo was captured before AI was connected, so it has no name yet.} other {# photos were captured before AI was connected, so they have no names yet.}} | {0, plural, one {# фото добавлено до подключения ИИ, поэтому пока без названия.} few {# фото добавлены до подключения ИИ, поэтому пока без названий.} many {# фото добавлено до подключения ИИ, поэтому пока без названий.} other {# фото добавлено до подключения ИИ, поэтому пока без названий.}} | components/inbox/inbox-list.tsx |
| 38 | {0, plural, one {# piece of furniture to add as a place} other {# pieces of furniture to add as places}} | {0, plural, one {# предмет мебели можно добавить как место} few {# предмета мебели можно добавить как места} many {# предметов мебели можно добавить как места} other {# предмета мебели можно добавить как места}} | components/inbox/room-review.tsx |
| 39 | {0, plural, one {Add # place} other {Add all # places}} | {0, plural, one {Добавить # место} few {Добавить все # места} many {Добавить все # мест} other {Добавить все # места}} | components/inbox/room-review.tsx |
| 40 | {0, plural, one {Added # place} other {Added # places}} | {0, plural, one {Добавлено # место} few {Добавлено # места} many {Добавлено # мест} other {Добавлено # места}} | components/inbox/room-review.tsx |
| 41 | {0, plural, one {Mark # seen} other {Mark # seen}} | {0, plural, one {Отметить # вещь увиденной} few {Отметить # вещи увиденными} many {Отметить # вещей увиденными} other {Отметить # вещи увиденными}} | components/inbox/room-review.tsx |
| 42 | {0, plural, one {Marked # thing seen} other {Marked # things seen}} | {0, plural, one {# вещь отмечена увиденной} few {# вещи отмечены увиденными} many {# вещей отмечено увиденными} other {# вещи отмечено увиденными}} | components/inbox/room-review.tsx |
| 43 | {0, plural, one {Name # unnamed photo} other {Name # unnamed photos}} | {0, plural, one {Назвать # фото без названия} few {Назвать # фото без названия} many {Назвать # фото без названия} other {Назвать # фото без названия}} | components/inbox/inbox-list.tsx |
| 44 | {0, plural, one {Show everyone's (#)} other {Show everyone's (#)}} | {0, plural, one {Показать все (#)} few {Показать все (#)} many {Показать все (#)} other {Показать все (#)}} | components/inbox/inbox-list.tsx |
| 45 | {0} {unit} doesn't fit the readings around it | {0} {unit} не сходится с соседними показаниями | components/inbox/reading-review.tsx |
| 46 | {0} {unit} is higher than {1} on {2} | {0} {unit} больше, чем {1} ({2}) | components/inbox/reading-review.tsx |
| 47 | {0} {unit} is lower than {1} on {2} | {0} {unit} меньше, чем {1} ({2}) | components/inbox/reading-review.tsx |
| 48 | {0} couldn't be changed | Не удалось изменить: {0} | components/inbox/bulk-bar.tsx |
| 49 | {count} drafts | черновики ({count}) | components/inbox/bulk-bar.tsx |
| 50 | {links, plural, one {Accept the receipt and # link} other {Accept the receipt and # links}} | {links, plural, one {Принять чек и # привязку} few {Принять чек и # привязки} many {Принять чек и # привязок} other {Принять чек и # привязки}} | components/inbox/receipt-review.tsx |
| 51 | {n, plural, one {# selected} other {# selected}} | {n, plural, one {Выбрано: #} few {Выбрано: #} many {Выбрано: #} other {Выбрано: #}} | components/inbox/bulk-bar.tsx |
| 52 | {n, plural, one {Naming # photo} other {Naming # photos}} | {n, plural, one {Подбираются названия: # фото} few {Подбираются названия: # фото} many {Подбираются названия: # фото} other {Подбираются названия: # фото}} | components/inbox/inbox-list.tsx |
| 53 | {n} lines to link | Строк к привязке: {n} | components/inbox/inbox-list.tsx |
| 54 | {objects, plural, one {Photo {photo}: # thing} other {Photo {photo}: # things}} | {objects, plural, one {Фото {photo}: # вещь} few {Фото {photo}: # вещи} many {Фото {photo}: # вещей} other {Фото {photo}: # вещи}} | components/inbox/room-review.tsx |
| 55 | {provider} isn't answering, retrying at {0} | {provider} не отвечает, повтор в {0} | components/inbox/item-card.tsx |
| 56 | {provider} rejected the key. Replace it in AI settings | {provider}: ключ отклонён. Замените его в настройках ИИ | components/inbox/item-card.tsx |
| 57 | {seen} receipt | Чек: {seen} | components/inbox/receipt-review.tsx |
| 58 | {thingName}, {meterName} | {thingName}, {meterName} | components/inbox/reading-review.tsx |
| 59 | {v} receipt | Чек: {v} | components/inbox/inbox-list.tsx |
| 60 | {vendor} receipt | Чек: {vendor} | components/inbox/currency-item.tsx |
| 61 | {when}, {count} captured, <0>{where}</0> | {when}, добавлено: {count}, <0>{where}</0> | components/inbox/inbox-list.tsx |
| 62 | <0>{0}</0>, {when} | <0>{0}</0>, {when} | components/inbox/shell.tsx |
| 63 | <0>{entity}</0> was trashed by <1>{by}</1>. | <0>{entity}</0> теперь в корзине, кто удалил: <1>{by}</1>. | components/inbox/sync-drop-item.tsx |
| 64 | <0>{seen}</0> receipt | Чек: <0>{seen}</0> | components/inbox/receipt-review.tsx |
| 65 | <0>{thingName}</0>, {meterName} | <0>{thingName}</0>, {meterName} | components/inbox/reading-review.tsx |
| 66 | <0>{vendor}</0> receipt | Чек: <0>{vendor}</0> | components/inbox/currency-item.tsx |
| 67 | 1 line to link | Строк к привязке: 1 | components/inbox/inbox-list.tsx |
| 68 | A change couldn't apply | Изменение не применилось | components/inbox/inbox-list.tsx |
| 69 | A change made offline couldn't apply | Изменение, сделанное офлайн, не применилось | components/inbox/sync-drop-item.tsx |
| 70 | A new shop instead | Указать новый магазин | components/inbox/receipt-review.tsx |
| 71 | A number, like 52340. | Число, например 52340. | components/inbox/reading-review.tsx |
| 72 | A number, like 53100. | Число, например 53100. | components/inbox/reading-review.tsx |
| 73 | A number, like 5800.00. | Число, например 5800,00. | components/inbox/receipt-review.tsx |
| 74 | A thing needs a name. | Вещи нужно название. | components/inbox/item-card.tsx |
| 75 | Accept | Принять | components/inbox/item-card.tsx |
| 76 | Accept {0} names | Принять названия ({0}) | components/inbox/bulk-bar.tsx |
| 77 | Accept names | Принять названия | components/inbox/bulk-bar.tsx |
| 78 | Accept the receipt | Принять чек | components/inbox/receipt-review.tsx |
| 79 | Accept the selected names | Принять выбранные названия | components/inbox/keymap.ts |
| 80 | Accepted {display} | Принято: {display} | components/inbox/item-card.tsx |
| 81 | Accepted {n} names | Принято названий: {n} | components/inbox/bulk-bar.tsx |
| 82 | Accepted the receipt | Чек принят | components/inbox/receipt-review.tsx |
| 83 | Add as a place | Добавить как место | components/inbox/room-review.tsx |
| 84 | Add tags… | Добавить теги… | components/inbox/bulk-bar.tsx |
| 85 | Add them as places in <0>{name}</0>, so things can go in them. | <0>{name}</0>: добавьте их сюда как места, чтобы класть в них вещи. | components/inbox/room-review.tsx |
| 86 | Added to your shops when you accept. | Добавится к вашим магазинам, когда вы примете чек. | components/inbox/receipt-review.tsx |
| 87 | AI capture is off | Добавление с ИИ выключено | components/inbox/room-review.tsx |
| 88 | AI capture is off here, so nothing was listed. The photos wait on <0>{name}</0>. | Добавление с ИИ здесь выключено, поэтому список не составлен. Фото ждут здесь: <0>{name}</0>. | components/inbox/room-review.tsx |
| 89 | AI isn't working here, ask {0} | ИИ здесь не работает. Поможет: {0} | components/inbox/item-card.tsx |
| 90 | AI isn't working here, ask an admin | ИИ здесь не работает, обратитесь к администратору | components/inbox/item-card.tsx |
| 91 | All reviewed | Всё проверено | components/inbox/inbox-list.tsx |
| 92 | Already in Kept | Уже в Kept | components/inbox/duplicate-review.tsx |
| 93 | brand | бренд | components/inbox/labels.ts |
| 94 | brand and model match | бренд и модель совпадают | components/inbox/receipt-review.tsx |
| 95 | Choose an item to review it here. | Выберите запись, чтобы проверить её здесь. | components/inbox/inbox-list.tsx |
| 96 | Choose one of your shops | Выбрать один из ваших магазинов | components/inbox/receipt-review.tsx |
| 97 | Choose the currency. | Выберите валюту. | components/inbox/receipt-review.tsx |
| 98 | Choose the date on the receipt. | Выберите дату на чеке. | components/inbox/receipt-review.tsx |
| 99 | Choose the shop. | Выберите магазин. | components/inbox/receipt-review.tsx |
| 100 | Choose the thing each linked line is. | Выберите вещь для каждой привязанной строки. | components/inbox/receipt-review.tsx |
| 101 | Clear selection | Снять выбор | components/inbox/bulk-bar.tsx |
| 102 | Close this room? | Закрыть эту комнату? | components/inbox/room-review.tsx |
| 103 | colour | цвет | components/inbox/labels.ts |
| 104 | Confirm | Подтвердить | components/inbox/suggested-field.tsx |
| 105 | Confirm or reject each suggested value first (Y or N). | Сначала подтвердите или отклоните каждое предложенное значение (Y или N). | components/inbox/item-card.tsx |
| 106 | Confirm or reject each suggested value first. | Сначала подтвердите или отклоните каждое предложенное значение. | components/inbox/item-card.tsx |
| 107 | Confirm the suggested value | Подтвердить предложенное значение | components/inbox/keymap.ts |
| 108 | Couldn't read | Не удалось прочитать | components/inbox/room-review.tsx |
| 109 | Couldn't read photo {0} | Не удалось прочитать фото {0} | components/inbox/room-review.tsx |
| 110 | Couldn't read the photo | Не удалось прочитать фото | components/inbox/inbox-list.tsx |
| 111 | Couldn't read this photo (nothing in the answer could be used) | Не удалось прочитать это фото (в ответе нет ничего пригодного) | components/inbox/labels.ts |
| 112 | Couldn't read this photo (provider error) | Не удалось прочитать это фото (ошибка провайдера) | components/inbox/labels.ts |
| 113 | Couldn't read this photo (the answer made no sense) | Не удалось прочитать это фото (ответ не имел смысла) | components/inbox/labels.ts |
| 114 | Couldn't read this photo (the answer was cut off) | Не удалось прочитать это фото (ответ неполный) | components/inbox/labels.ts |
| 115 | Couldn't read this photo (the provider refused it) | Не удалось прочитать это фото (провайдер отклонил запрос) | components/inbox/labels.ts |
| 116 | Couldn't read this photo (the provider took too long) | Не удалось прочитать это фото (провайдер отвечал слишком долго) | components/inbox/labels.ts |
| 117 | Couldn't sync | Не синхронизировано | components/inbox/labels.ts |
| 118 | Create a new thing from this line | Создать новую вещь из этой строки | components/inbox/receipt-review.tsx |
| 119 | currency | валюта | components/inbox/labels.ts |
| 120 | Date on the receipt | Дата на чеке | components/inbox/receipt-review.tsx |
| 121 | Discard {count} drafts? | Отбросить черновики ({count})? | components/inbox/bulk-bar.tsx |
| 122 | Discard {display}? | Отбросить {display}? | components/inbox/item-card.tsx |
| 123 | Discard or dismiss | Отбросить или скрыть | components/inbox/keymap.ts |
| 124 | Discard these photos? | Отбросить эти фото? | components/inbox/room-review.tsx |
| 125 | Discarded {display} | Отброшено: {display} | components/inbox/item-card.tsx |
| 126 | Discarded {x} drafts | Отброшено черновиков: {x} | components/inbox/bulk-bar.tsx |
| 127 | Discarded the reading | Показание отброшено | components/inbox/reading-review.tsx |
| 128 | Dismissed | Скрыто | components/inbox/claim-item.tsx |
| 129 | Drafts | Черновики | components/inbox/labels.ts |
| 130 | Drafts without a name, or with values to confirm, are left for you to review. | Черновики без названия или со значениями на подтверждение остаются вам на проверку. | components/inbox/bulk-bar.tsx |
| 131 | Duplicates | Дубликаты | components/inbox/labels.ts |
| 132 | Everyone's | Все | components/inbox/inbox-list.tsx |
| 133 | Everyone's, {0} | Все, {0} | components/inbox/inbox-list.tsx |
| 134 | expires {day} | истекает {day} | components/inbox/suggested-field.tsx |
| 135 | expiry date | дата окончания | components/inbox/labels.ts |
| 136 | Fill in by hand | Заполнить вручную | components/inbox/item-card.tsx |
| 137 | Filled in by AI and accepted: {acceptedList}. | Заполнено ИИ и принято: {acceptedList}. | components/inbox/item-card.tsx |
| 138 | Fix the reading | Исправить показание | components/inbox/reading-review.tsx |
| 139 | Fixed the reading | Показание исправлено | components/inbox/reading-review.tsx |
| 140 | Furniture that holds things | Мебель, в которой хранят вещи | components/inbox/room-review.tsx |
| 141 | It depended on another change that couldn't apply. | Оно зависело от другого изменения, которое не применилось. | components/inbox/labels.ts |
| 142 | It goes to the trash with its photos. You can restore it for 30 days. | Черновик попадёт в корзину вместе с фото. Восстановить его можно в течение 30 дней. | components/inbox/item-card.tsx |
| 143 | Its label is in the photos | Этикетка этой вещи есть на фото | components/inbox/room-review.tsx |
| 144 | Keep as cover | Оставить обложкой | components/inbox/room-review.tsx |
| 145 | Keep it | Оставить | components/inbox/reading-review.tsx |
| 146 | Keep photo {0} as the cover | Оставить фото {0} обложкой | components/inbox/room-review.tsx |
| 147 | Kept both | Обе вещи оставлены | components/inbox/duplicate-review.tsx |
| 148 | Kept couldn't read these photos. Retry, or take them again. | Kept не смог прочитать эти фото. Повторите или снимите заново. | components/inbox/room-review.tsx |
| 149 | Kept the reading | Показание оставлено | components/inbox/reading-review.tsx |
| 150 | Keyboard shortcuts | Сочетания клавиш | components/inbox/inbox-list.tsx |
| 151 | Keys do nothing while you type in a field. | Клавиши не действуют, пока вы печатаете в поле. | components/inbox/inbox-list.tsx |
| 152 | Label {0} | Этикетка {0} | components/inbox/claim-item.tsx |
| 153 | Label <0/> | Этикетка <0/> | components/inbox/claim-item.tsx |
| 154 | Label already claimed | Этикетка уже привязана | components/inbox/claim-item.tsx |
| 155 | Label claims | Привязки этикеток | components/inbox/labels.ts |
| 156 | Later readings count on from it, so this one fits. | Следующие показания отсчитываются от него, поэтому новое сойдётся. | components/inbox/reading-review.tsx |
| 157 | Likely duplicate | Возможный дубликат | components/inbox/duplicate-review.tsx |
| 158 | Lines don't add up | Строки не сходятся с итогом | components/inbox/receipt-review.tsx |
| 159 | Link a receipt line | Привязать строку чека | components/inbox/keymap.ts |
| 160 | Link to an existing thing | Привязать к вещи, которая уже есть | components/inbox/receipt-review.tsx |
| 161 | Listing what is in the photos… | Составляем список того, что на фото… | components/inbox/room-review.tsx |
| 162 | manufacture date | дата изготовления | components/inbox/labels.ts |
| 163 | Merge | Объединить | components/inbox/duplicate-review.tsx |
| 164 | Merge a duplicate | Объединить дубликат | components/inbox/keymap.ts |
| 165 | Merge into {survivorName} | Объединить с «{survivorName}» | components/inbox/duplicate-review.tsx |
| 166 | Merged into {survivorName} | Объединено с «{survivorName}» | components/inbox/duplicate-review.tsx |
| 167 | Meter | Счётчик | components/inbox/reading-review.tsx |
| 168 | Mine | Мои | components/inbox/inbox-list.tsx |
| 169 | Mine, {0} | Мои, {0} | components/inbox/inbox-list.tsx |
| 170 | model | модель | components/inbox/labels.ts |
| 171 | More actions | Ещё действия | components/inbox/overflow-actions.tsx |
| 172 | Move {names} | Переместить {names} | components/inbox/item-card.tsx |
| 173 | Moved {names} | Перемещено: {names} | components/inbox/item-card.tsx |
| 174 | name | название | components/inbox/labels.ts |
| 175 | Name accepted by AI, ready | Название принял ИИ, готово | components/inbox/inbox-list.tsx |
| 176 | name matches | название совпадает | components/inbox/receipt-review.tsx |
| 177 | Needs a currency | Нужна валюта | components/inbox/currency-item.tsx |
| 178 | Needs a name | Нужно название | components/inbox/inbox-list.tsx |
| 179 | Needs a name: press E, or Edit, to type one. | Нужно название: нажмите E или «Изменить», чтобы его ввести. | components/inbox/item-card.tsx |
| 180 | Needs a name: tap Edit to type one. | Нужно название: нажмите «Изменить», чтобы его ввести. | components/inbox/item-card.tsx |
| 181 | Not a duplicate, keep both | Не дубликат, оставить обе | components/inbox/duplicate-review.tsx |
| 182 | Nothing found in these photos. | На этих фото ничего не нашлось. | components/inbox/room-review.tsx |
| 183 | Nothing of yours waits. What you capture lands here when it needs you: a value to confirm, a receipt to link, a duplicate. | Вас ничего не ждёт. То, что вы добавляете, появится здесь, когда понадобитесь вы: подтвердить значение, привязать чек, разобрать дубликат. | components/inbox/inbox-list.tsx |
| 184 | Nothing waits for anyone. What AI can't settle lands here. | Никого ничего не ждёт. Здесь появляется то, что ИИ не смог решить сам. | components/inbox/inbox-list.tsx |
| 185 | number plate | госномер | components/inbox/labels.ts |
| 186 | Offline | Офлайн | components/inbox/inbox-list.tsx |
| 187 | On this phone, waiting to sync | На этом телефоне, ждёт синхронизации | components/inbox/inbox-list.tsx |
| 188 | Open {title} | Открыть: {title} | components/inbox/inbox-list.tsx |
| 189 | Page {0} | Страница {0} | components/inbox/receipt-review.tsx |
| 190 | Pages | Страницы | components/inbox/receipt-review.tsx |
| 191 | Photo {0} was removed | Фото {0} убрано | components/inbox/room-review.tsx |
| 192 | Photo {0}: not read | Фото {0}: не прочитано | components/inbox/room-review.tsx |
| 193 | Photo {0}: reading… | Фото {0}: чтение… | components/inbox/room-review.tsx |
| 194 | Photo {n} stays on {where} as its cover; the other full photos are deleted. The drafts and their own pictures stay in the inbox. | Фото {n} останется обложкой ({where}); остальные полные фото удалятся. Черновики и их снимки останутся во входящих. | components/inbox/room-review.tsx |
| 195 | Photos discarded | Фото отброшены | components/inbox/room-review.tsx |
| 196 | Photos of {name} | Фото: {name} | components/inbox/inbox-list.tsx |
| 197 | Photos of <0>{name}</0> | Фото: <0>{name}</0> | components/inbox/room-review.tsx |
| 198 | price | цена | components/inbox/labels.ts |
| 199 | Prices hidden | Цены скрыты | components/inbox/receipt-review.tsx |
| 200 | purchase date | дата покупки | components/inbox/labels.ts |
| 201 | quantity | количество | components/inbox/labels.ts |
| 202 | reading | показание | components/inbox/labels.ts |
| 203 | Reading ({unit}) | Показание ({unit}) | components/inbox/reading-review.tsx |
| 204 | Reading doesn't fit | Показание не сходится | components/inbox/labels.ts |
| 205 | Reading photo {0} of {1}… | Чтение фото {0} из {1}… | components/inbox/room-review.tsx |
| 206 | Reading the photo again | Фото читается снова | components/inbox/item-card.tsx |
| 207 | Reading the photos again | Фото читаются снова | components/inbox/room-review.tsx |
| 208 | Readings | Показания | components/inbox/labels.ts |
| 209 | Readings around it | Соседние показания | components/inbox/reading-review.tsx |
| 210 | Receipts | Чеки | components/inbox/labels.ts |
| 211 | Record the new meter | Записать новый счётчик | components/inbox/reading-review.tsx |
| 212 | Recorded the new meter | Новый счётчик записан | components/inbox/reading-review.tsx |
| 213 | Reject | Отклонить | components/inbox/suggested-field.tsx |
| 214 | Reject the suggested value | Отклонить предложенное значение | components/inbox/keymap.ts |
| 215 | Restore | Восстановить | components/inbox/sync-drop-item.tsx |
| 216 | Restore {entity} | Восстановить {entity} | components/inbox/sync-drop-item.tsx |
| 217 | Restored, and the change applied | Восстановлено, изменение применено | components/inbox/sync-drop-item.tsx |
| 218 | Restored, but the change still couldn't apply | Восстановлено, но изменение всё равно не применилось | components/inbox/sync-drop-item.tsx |
| 219 | Restored; the change waits in the inbox | Восстановлено; изменение ждёт во входящих | components/inbox/sync-drop-item.tsx |
| 220 | Retry | Повторить | components/inbox/item-card.tsx |
| 221 | Reviewing needs a connection. What's here is as it was when you went offline. | Для проверки нужен интернет. Здесь всё так, как было, когда вы ушли в офлайн. | components/inbox/inbox-list.tsx |
| 222 | Room closed | Комната закрыта | components/inbox/room-review.tsx |
| 223 | Same brand and model | Те же бренд и модель | components/inbox/room-review.tsx |
| 224 | Same brand and model in the same place. Merging keeps both histories. | Те же бренд и модель в том же месте. При объединении сохранятся обе истории. | components/inbox/duplicate-review.tsx |
| 225 | same location | та же локация | components/inbox/receipt-review.tsx |
| 226 | Same name | То же название | components/inbox/room-review.tsx |
| 227 | Same serial number. Merging keeps both histories. | Тот же серийный номер. При объединении сохранятся обе истории. | components/inbox/duplicate-review.tsx |
| 228 | Saved {trimmed} | Сохранено: {trimmed} | components/inbox/item-card.tsx |
| 229 | Search names, shops, places | Поиск по названиям, магазинам, местам | components/inbox/inbox-list.tsx |
| 230 | Search the inbox | Поиск во входящих | components/inbox/inbox-list.tsx |
| 231 | search word ({language}) | слово для поиска ({language}) | components/inbox/labels.ts |
| 232 | Seen | Видели | components/inbox/room-review.tsx |
| 233 | Select | Выбрать | components/inbox/keymap.ts |
| 234 | Select {name} | Выбрать: {name} | components/inbox/inbox-list.tsx |
| 235 | Select drafts from one location to set a type, place or tags. | Выберите черновики из одной локации, чтобы задать тип, место или теги. | components/inbox/bulk-bar.tsx |
| 236 | Selected drafts | Выбранные черновики | components/inbox/bulk-bar.tsx |
| 237 | serial number | серийный номер | components/inbox/labels.ts |
| 238 | Set the currency to {currency} | Указать валюту: {currency} | components/inbox/currency-item.tsx |
| 239 | Set the type of {names} | Выбор типа: {names} | components/inbox/item-card.tsx |
| 240 | Set this on the thing's page. Here it can only be left out. | Это задаётся на странице вещи. Здесь это можно только пропустить. | components/inbox/suggested-field.tsx |
| 241 | Set type | Задать тип | components/inbox/bulk-bar.tsx |
| 242 | shop | магазин | components/inbox/labels.ts |
| 243 | Shop (new) | Магазин (новый) | components/inbox/receipt-review.tsx |
| 244 | Skip this line | Пропустить эту строку | components/inbox/receipt-review.tsx |
| 245 | Split | Разделить | components/inbox/keymap.ts |
| 246 | still a draft | ещё черновик | components/inbox/receipt-review.tsx |
| 247 | Suggested {fieldName} | Предложено: {fieldName} | components/inbox/suggested-field.tsx |
| 248 | Suggested, {fieldName} | Предложено: {fieldName} | components/inbox/suggested-field.tsx |
| 249 | Suggested, read from the receipt. Check it before you accept. | Предложено по чеку. Проверьте, прежде чем принять. | components/inbox/receipt-review.tsx |
| 250 | tags | теги | components/inbox/labels.ts |
| 251 | The current item | Текущая запись | components/inbox/inbox-list.tsx |
| 252 | The full photos are deleted. The drafts and their own pictures stay in the inbox. | Полные фото удаляются. Черновики и их снимки останутся во входящих. | components/inbox/room-review.tsx |
| 253 | The inbox is for members | Входящие доступны участникам | components/inbox/inbox-list.tsx |
| 254 | The lines don't add up to the total (more than 1% apart). Check them. | Строки не сходятся с итогом (расхождение больше 1%). Проверьте их. | components/inbox/receipt-review.tsx |
| 255 | The old meter's last reading ({unit}) | Последнее показание старого счётчика ({unit}) | components/inbox/reading-review.tsx |
| 256 | The one already in Kept, <0>{0}</0> | Уже есть в Kept: <0>{0}</0> | components/inbox/duplicate-review.tsx |
| 257 | The photo shows {seenUnit}, and this odometer counts {unit}. {0} {seenUnit} is {1} {unit}. | На фото {seenUnit}, а этот одометр считает в {unit}. {0} {seenUnit} — это {1} {unit}. | components/inbox/reading-review.tsx |
| 258 | The photos are deleted. Drafts already made stay in the inbox. | Фото удаляются. Уже созданные черновики останутся во входящих. | components/inbox/room-review.tsx |
| 259 | The photos stay on {0}. The drafts and their pictures stay in the inbox. | Фото остаются здесь: {0}. Черновики и их снимки останутся во входящих. | components/inbox/room-review.tsx |
| 260 | The photos stay on {where}, photo {n} as its cover. The drafts and their pictures stay in the inbox. | Фото остаются здесь: {where}, обложка — фото {n}. Черновики и их снимки останутся во входящих. | components/inbox/room-review.tsx |
| 261 | The server couldn't apply it. | Сервер не смог его применить. | components/inbox/labels.ts |
| 262 | The total is a number, like 5800.00. | Итог — это число, например 5800,00. | components/inbox/receipt-review.tsx |
| 263 | They go to the trash with their photos. You can restore them for 30 days. | Они попадут в корзину вместе с фото. Восстановить их можно в течение 30 дней. | components/inbox/bulk-bar.tsx |
| 264 | Things in the same location, by brand and model or by name. | Вещи в той же локации: по бренду и модели или по названию. | components/inbox/receipt-review.tsx |
| 265 | This draft | Этот черновик | components/inbox/duplicate-review.tsx |
| 266 | This draft, <0>{name}</0> | Этот черновик, <0>{name}</0> | components/inbox/duplicate-review.tsx |
| 267 | This label was claimed on another phone for <0>{name}</0>. What you claimed it for keeps its pending ID; print it another label. | Эту этикетку привязали на другом телефоне: <0>{name}</0>. Вещь, к которой привязывали её вы, остаётся с временным ID; напечатайте ей другую этикетку. | components/inbox/claim-item.tsx |
| 268 | This photo had more; take a closer one. | На этом фото было больше вещей; снимите ближе. | components/inbox/room-review.tsx |
| 269 | To confirm: {list} | Подтвердить: {list} | components/inbox/inbox-list.tsx |
| 270 | Total <0>{0} {1}</0> | Итого <0>{0} {1}</0> | components/inbox/currency-item.tsx |
| 271 | type | тип | components/inbox/labels.ts |
| 272 | Type the shop's name. | Введите название магазина. | components/inbox/receipt-review.tsx |
| 273 | Unnamed thing | Вещь без названия | components/inbox/duplicate-review.tsx |
| 274 | Use {0} {unit} | Использовать {0} {unit} | components/inbox/reading-review.tsx |
| 275 | Use it | Выбрать его | components/inbox/receipt-review.tsx |
| 276 | vehicle document | документ на транспорт | components/inbox/labels.ts |
| 277 | VIN | VIN | components/inbox/labels.ts |
| 278 | Waiting for {provider}, next in line | Ждём {provider}, следующее в очереди | components/inbox/item-card.tsx |
