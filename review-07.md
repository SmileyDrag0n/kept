# Batch 07 review (src/components/documents … src/components/fuel)

Edit `tr-07.txt` (index|Russian), then `node .tmp/ru/tr2out.mjs 07 && node .tmp/ru/po.mjs merge 07`.

| # | English | Russian | File |
|---|---|---|---|
| 0 | Registration | Регистрация | components/documents/labels.ts |
| 1 | Remind me, days before | Напомнить за сколько дней | components/documents/document-sheets.tsx |
| 2 | Remove {name}? | Удалить {name}? | components/documents/subject-paperwork.tsx |
| 3 | Removed {name} | Удалено: {name} | components/documents/subject-paperwork.tsx |
| 4 | Renewed {name} | Продлено: {name} | components/documents/document-sheets.tsx |
| 5 | Runs out on | Заканчивается | components/documents/document-sheets.tsx |
| 6 | The new term has to end after the current one. | Новый срок должен заканчиваться позже текущего. | components/documents/document-sheets.tsx |
| 7 | The old term stays in its history. | Старый срок остаётся в истории. | components/documents/document-sheets.tsx |
| 8 | This document was renewed or removed since. Refresh to see it now. | С тех пор этот документ продлили или удалили. Обновите страницу, чтобы увидеть его сейчас. | components/documents/document-sheets.tsx |
| 9 | <0>{hiddenName}</0> is hidden, so it isn't in this file. To export it, choose it under Export a location. | <0>{hiddenName}</0> скрыта, поэтому её нет в этом файле. Чтобы экспортировать её, выберите её в разделе «Экспорт локации». | components/export/export-sheet.tsx |
| 10 | <0>{name}</0> stays restorable for 30 days, then it's gone with its files. | <0>{name}</0> можно восстановить в течение 30 дней, затем она будет удалена вместе с файлами. | components/export/delete-location-sheet.tsx |
| 11 | <0>{personal}</0> with its files, your profile and preferences, and the AI calls you made. Locations you own are exported one by one. | <0>{personal}</0> с её файлами, ваш профиль и настройки, а также ваши вызовы ИИ. Локации, которыми вы владеете, экспортируются по отдельности. | components/export/export-sheet.tsx |
| 12 | A copy of everything in <0>{name}</0>, its files and a readable copy, before it goes. | Копия всего, что есть в <0>{name}</0>, её файлов и читаемая копия — до удаления. | components/export/export-first.tsx |
| 13 | A copy you can read without Kept | Копия, которую можно читать без Kept | components/export/export-sheet.tsx |
| 14 | A location you no longer run | Локация, которой вы больше не управляете | components/export/export-list.tsx |
| 15 | An export of this location is already running. | Экспорт этой локации уже идёт. | components/export/labels.ts |
| 16 | Anyone with this file and the passphrase can read every secret in it. Kept can't recover a forgotten passphrase. | Любой, у кого есть этот файл и фраза-пароль, может прочитать все секреты в нём. Kept не может восстановить забытую фразу-пароль. | components/export/export-sheet.tsx |
| 17 | Asked for {0} | Запрошено {0} | components/export/export-list.tsx |
| 18 | At least {min} characters. | Не меньше {min} символов. | components/export/passphrase-field.tsx |
| 19 | Delete <0>{name}</0> | Удалить <0>{name}</0> | components/export/delete-location-sheet.tsx |
| 20 | Delete <0>{name}</0>? | Удалить <0>{name}</0>? | components/export/delete-location-sheet.tsx |
| 21 | Delete <0>{name}</0>… | Удалить <0>{name}</0>… | components/export/delete-location-sheet.tsx |
| 22 | Deleted {0}. It can be restored for 30 days. | Удалено: {0}. Восстановить можно в течение 30 дней. | components/export/delete-location-sheet.tsx |
| 23 | Deleting <0>{name}</0> removes it for everyone in it. It stays restorable for 30 days. | Удаление <0>{name}</0> убирает её для всех её участников. Восстановить её можно в течение 30 дней. | components/export/delete-location-sheet.tsx |
| 24 | Download | Скачать | components/export/export-first.tsx |
| 25 | Download the export of {name} | Скачать экспорт {name} | components/export/export-list.tsx |
| 26 | Each export is kept here for seven days after it's ready. | Каждый экспорт хранится здесь семь дней после готовности. | components/export/export-list.tsx |
| 27 | Encrypted with a passphrase you choose. The readable copy never holds them. | Шифруются фразой-паролем, которую вы выберете. В читаемой копии их никогда нет. | components/export/export-sheet.tsx |
| 28 | Ended things (sold, given away, thrown out) | Списанные вещи (проданные, отданные, выброшенные) | components/export/export-sheet.tsx |
| 29 | Every thing, place, photo and document is always in it. | Все вещи, места, фото и документы входят всегда. | components/export/export-sheet.tsx |
| 30 | Export <0>{name}</0> | Экспортировать <0>{name}</0> | components/export/export-sheet.tsx |
| 31 | Export a location | Экспорт локации | components/export/export-sheet.tsx |
| 32 | Export again | Экспортировать снова | components/export/export-list.tsx |
| 33 | Export first | Сначала экспортировать | components/export/export-first.tsx |
| 34 | Exported | Экспортировано | components/export/export-first.tsx |
| 35 | Exporting | Экспорт | components/export/labels.ts |
| 36 | Exporting… | Экспорт… | components/export/export-first.tsx |
| 37 | Exports | Экспорты | components/export/export-list.tsx |
| 38 | Failed | Ошибка | components/export/labels.ts |
| 39 | Five exports an hour at most. Try again a little later. | Не больше пяти экспортов в час. Попробуйте чуть позже. | components/export/labels.ts |
| 40 | History | История | components/export/export-sheet.tsx |
| 41 | Include secrets | Включить секреты | components/export/export-sheet.tsx |
| 42 | it stopped before the end | остановился, не дойдя до конца | components/export/labels.ts |
| 43 | Its digits | Цифры | components/export/export-sheet.tsx |
| 44 | Made {0} | Сделан {0} | components/export/export-list.tsx |
| 45 | My data | Мои данные | components/export/export-list.tsx |
| 46 | No exports yet | Экспортов пока нет | components/export/export-list.tsx |
| 47 | Only owners and admins export a location; only its owner includes secrets. | Экспортировать локацию могут только владельцы и администраторы; включить секреты — только её владелец. | components/export/labels.ts |
| 48 | Over plain HTTP, secret values stay out of the export. Each one is marked as left out, and the rest imports as usual. | По обычному HTTP секретные значения в экспорт не попадают. Каждое отмечено как пропущенное, а остальное импортируется как обычно. | components/export/export-sheet.tsx |
| 49 | Passphrase | Фраза-пароль | components/export/passphrase-field.tsx |
| 50 | Ready | Готов | components/export/labels.ts |
| 51 | Ready {0} | Готов {0} | components/export/export-list.tsx |
| 52 | Search exports | Поиск экспортов | components/export/export-list.tsx |
| 53 | Secrets leave Kept only once the recovery kit is saved. An instance admin saves it from the status page. | Секреты покидают Kept, только когда сохранён набор для восстановления. Его сохраняет администратор сервера на странице состояния. | components/export/labels.ts |
| 54 | Started {0}{1}{done} of {total} | Начат {0}{1}{done} из {total} | components/export/export-list.tsx |
| 55 | That didn't work | Не получилось | components/export/delete-location-sheet.tsx |
| 56 | That isn't the location's name. | Это не название локации. | components/export/delete-location-sheet.tsx |
| 57 | The export didn't finish | Экспорт не завершился | components/export/export-first.tsx |
| 58 | The passphrase again | Фраза-пароль ещё раз | components/export/passphrase-field.tsx |
| 59 | The readable copy's language | Язык читаемой копии | components/export/export-sheet.tsx |
| 60 | the server ran out of space | на сервере закончилось место | components/export/labels.ts |
| 61 | the server restarted while it ran | сервер перезапустился во время работы | components/export/labels.ts |
| 62 | The two passphrases are different. | Фразы-пароли не совпадают. | components/export/passphrase-field.tsx |
| 63 | Things in the Trash | Вещи в корзине | components/export/export-sheet.tsx |
| 64 | This export has expired. Export again for a new one. | Срок этого экспорта истёк. Экспортируйте снова, чтобы получить новый. | components/export/export-list.tsx |
| 65 | Type {name} to confirm | Введите {name}, чтобы подтвердить | components/export/delete-location-sheet.tsx |
| 66 | until {0} | до {0} | components/export/export-list.tsx |
| 67 | Use a passphrase of at least 12 characters, the same both times. | Используйте фразу-пароль не короче 12 символов, одинаковую оба раза. | components/export/labels.ts |
| 68 | Waiting | Ожидание | components/export/labels.ts |
| 69 | What goes in | Что входит | components/export/export-sheet.tsx |
| 70 | with secrets | с секретами | components/export/export-list.tsx |
| 71 | with the inventory PDF | с PDF-инвентарём | components/export/export-sheet.tsx |
| 72 | you're no longer an owner or admin there | вы больше не владелец и не администратор там | components/export/labels.ts |
| 73 | ,  | , | components/filters/strip.tsx |
| 74 | (changed) | (изменено) | components/filters/views.tsx |
| 75 | (in use) | (используется) | components/filters/panel.tsx |
| 76 | {0, plural, one {# chosen} other {# chosen}} | {0, plural, one {Выбрано: #} few {Выбрано: #} many {Выбрано: #} other {Выбрано: #}} | components/filters/strip.tsx |
| 77 | {label}: {summary} | {label}: {summary} | components/filters/strip.tsx |
| 78 | {label}: all of {summary} | {label}: все из {summary} | components/filters/strip.tsx |
| 79 | {label}: not {summary} | {label}: не {summary} | components/filters/strip.tsx |
| 80 | {name}, {extra} | {name}, {extra} | components/filters/display.tsx |
| 81 | {unnamed, plural, one {and # more} other {and # more}} | {unnamed, plural, one {и ещё #} few {и ещё #} many {и ещё #} other {и ещё #}} | components/filters/strip.tsx |
| 82 | A PDF of this list, up to {0} things | PDF этого списка, до {0} вещей | components/filters/list-export.household.tsx |
| 83 | All | Все | components/filters/views.tsx |
| 84 | All filters | Все фильтры | components/filters/panel.tsx |
| 85 | Apply | Применить | components/filters/panel.tsx |
| 86 | Archived | В архиве | components/filters/registry.tsx |
| 87 | Borrowed | Взятое | components/filters/registry.tsx |
| 88 | Brands | Бренды | components/filters/registry.tsx |
| 89 | by {groupName} | по: {groupName} | components/filters/display.tsx |
| 90 | Clear | Очистить | components/filters/panel.tsx |
| 91 | Clear all | Очистить всё | components/filters/strip.tsx |
| 92 | Clear search | Очистить поиск | components/filters/strip.tsx |
| 93 | Couldn't load the choices. Try again in a moment. | Не удалось загрузить варианты. Попробуйте через минуту. | components/filters/panel.tsx |
| 94 | CSV | CSV | components/filters/registry.tsx |
| 95 | Custom range | Свой период | components/filters/panel.tsx |
| 96 | Default | По умолчанию | components/filters/views.tsx |
| 97 | Delete {name} | Удалить {name} | components/filters/views.tsx |
| 98 | Delete the saved view {name}? | Удалить сохранённую подборку {name}? | components/filters/views.tsx |
| 99 | Deleted {name} | Удалено: {name} | components/filters/views.tsx |
| 100 | Deleted by | Кем удалено | components/filters/registry.tsx |
| 101 | Display | Вид | components/filters/display.tsx |
| 102 | Display options | Параметры вида | components/filters/display.tsx |
| 103 | Display options: sorted by {sortName}, {dirName} | Параметры вида: сортировка — {sortName}, {dirName} | components/filters/display.tsx |
| 104 | Draft | Черновик | components/filters/registry.tsx |
| 105 | Ended | Списано | components/filters/registry.tsx |
| 106 | Everyone in {where} | Все в локации {where} | components/filters/views.tsx |
| 107 | Export | Экспорт | components/filters/list-export.household.tsx |
| 108 | Export or print this list | Экспортировать или распечатать этот список | components/filters/list-export.household.tsx |
| 109 | Export view (CSV) | Экспортировать подборку (CSV) | components/filters/list-export.household.tsx |
| 110 | Filter | Фильтр | components/filters/strip.tsx |
| 111 | Filter by | Фильтровать по | components/filters/panel.tsx |
| 112 | Filters | Фильтры | components/filters/strip.tsx |
| 113 | Filters in use | Активные фильтры | components/filters/strip.tsx |
| 114 | Find a brand | Найти бренд | components/filters/registry.tsx |
| 115 | Find a filter | Найти фильтр | components/filters/panel.tsx |
| 116 | Find a tag | Найти тег | components/filters/registry.tsx |
| 117 | Find a type | Найти тип | components/filters/registry.tsx |
| 118 | Find a value | Найти значение | components/filters/panel.tsx |
| 119 | From {0} | От {0} | components/filters/strip.tsx |
| 120 | From {from} | С {from} | components/filters/strip.tsx |
| 121 | Give it a name, like Cables or This week. | Дайте название, например «Кабели» или «Эта неделя». | components/filters/views.tsx |
| 122 | Group | Группировать | components/filters/display.tsx |
| 123 | has all of | содержит все | components/filters/panel.tsx |
| 124 | Homebox | Homebox | components/filters/registry.tsx |
| 125 | Homebox export | Экспорт Homebox | components/filters/registry.tsx |
| 126 | Imported by | Кем импортировано | components/filters/registry.tsx |
| 127 | Incomplete kits | Неполные наборы | components/filters/registry.tsx |
| 128 | is any of | любое из | components/filters/panel.tsx |
| 129 | is none of | ни одно из | components/filters/panel.tsx |
| 130 | It goes for everyone it's shared with. What it shows stays. | Она исчезнет у всех, с кем ею поделились. Показанные вещи останутся. | components/filters/views.tsx |
| 131 | It stays in your saved views. | Она останется в ваших сохранённых подборках. | components/filters/views.tsx |
| 132 | Kept export | Экспорт Kept | components/filters/registry.tsx |
| 133 | Kept exports at most five lists an hour. Try again later. | Kept экспортирует не больше пяти списков в час. Попробуйте позже. | components/filters/list-export.household.tsx |
| 134 | Kits | Наборы | components/filters/registry.tsx |
| 135 | Last 30 days | Последние 30 дней | components/filters/panel.tsx |
| 136 | Last 7 days | Последние 7 дней | components/filters/panel.tsx |
| 137 | Latest first | Сначала последние | components/filters/display.tsx |
| 138 | Layout | Раскладка | components/filters/display.tsx |
| 139 | Loading… | Загрузка… | components/filters/panel.tsx |
| 140 | LubeLogger CSV | CSV LubeLogger | components/filters/registry.tsx |
| 141 | Match | Совпадение | components/filters/panel.tsx |
| 142 | Members of {where} see it too. Each still sees only what they may. | Участники локации {where} тоже его видят. Каждый видит только то, что ему можно. | components/filters/views.tsx |
| 143 | Narrow the list to {0} things to print it. | Сузьте список до {0} вещей, чтобы распечатать его. | components/filters/list-export.household.tsx |
| 144 | Newest first | Сначала новые | components/filters/display.tsx |
| 145 | Next month | Следующий месяц | components/filters/panel.tsx |
| 146 | No matches | Совпадений нет | components/filters/panel.tsx |
| 147 | No saved views yet. Filter the list, then save it to come back to it. | Сохранённых подборок пока нет. Отфильтруйте список и сохраните его, чтобы вернуться к нему. | components/filters/views.tsx |
| 148 | Not seen for a long time | Давно не видели | components/filters/registry.tsx |
| 149 | Not sure where | Неясно где | components/filters/registry.tsx |
| 150 | Oldest first | Сначала старые | components/filters/display.tsx |
| 151 | Only {0} | Только {0} | components/filters/panel.tsx |
| 152 | Only me | Только я | components/filters/views.tsx |
| 153 | Only this | Только это | components/filters/panel.tsx |
| 154 | Only you | Только вы | components/filters/views.tsx |
| 155 | Open {name} first here | Открывать {name} здесь первым | components/filters/views.tsx |
| 156 | Open this list with it | Открывать этот список с ней | components/filters/views.tsx |
| 157 | People | Люди | components/filters/registry.tsx |
| 158 | Pin {name} | Закрепить {name} | components/filters/views.tsx |
| 159 | Pin it as a tab above the list | Закрепить вкладкой над списком | components/filters/views.tsx |
| 160 | Pinned views | Закреплённые подборки | components/filters/views.tsx |
| 161 | Previous month | Прошлый месяц | components/filters/panel.tsx |
| 162 | Price hidden here | Цена здесь скрыта | components/filters/views.tsx |
| 163 | Print | Печать | components/filters/list-export.household.tsx |
| 164 | Print this list | Распечатать этот список | components/filters/list-export.household.tsx |
| 165 | Reading the list… | Чтение списка… | components/filters/list-export.household.tsx |
| 166 | Readings to review | Показания на проверку | components/filters/registry.tsx |
| 167 | Remove the {label} filter | Убрать фильтр «{label}» | components/filters/strip.tsx |
| 168 | Save as new | Сохранить как новую | components/filters/views.tsx |
| 169 | Save changes | Сохранить изменения | components/filters/views.tsx |
| 170 | Save view | Сохранить подборку | components/filters/views.tsx |
| 171 | Saved {name} | Сохранено: {name} | components/filters/views.tsx |
| 172 | Saved {saved} | Сохранено: {saved} | components/filters/views.tsx |
| 173 | Saved views | Сохранённые подборки | components/filters/views.tsx |
| 174 | Search or filter the list first; a view keeps what you chose. | Сначала найдите или отфильтруйте что-нибудь в списке; подборка запоминает ваш выбор. | components/filters/views.tsx |
| 175 | Shared with {name} | Доступно: {name} | components/filters/views.tsx |
| 176 | Shared with {name}, by {by} | Доступно: {name}, от {by} | components/filters/views.tsx |
| 177 | Show everything | Показать всё | components/filters/panel.tsx |
| 178 | Soonest first | Сначала ближайшие | components/filters/display.tsx |
| 179 | Sort | Сортировка | components/filters/display.tsx |
| 180 | Stop opening {name} first | Не открывать {name} первым | components/filters/views.tsx |
| 181 | Tag | Тег | components/filters/registry.tsx |
| 182 | The lowest is above the highest. | Нижняя граница больше верхней. | components/filters/panel.tsx |
| 183 | The price paid for one, as recorded on its purchase. | Цена за одну штуку, как записано в покупке. | components/filters/panel.tsx |
| 184 | The things in this list, as a spreadsheet | Вещи из этого списка в виде таблицы | components/filters/list-export.household.tsx |
| 185 | There's nothing in this list to print. | В этом списке нечего печатать. | components/filters/list-export.household.tsx |
| 186 | Things | Вещи | components/filters/registry.tsx |
| 187 | This list holds things from more than one account. Filter it to one location to print it. | В этом списке вещи из нескольких аккаунтов. Чтобы распечатать, отфильтруйте его до одной локации. | components/filters/list-export.household.tsx |
| 188 | This year | Этот год | components/filters/panel.tsx |
| 189 | Today | Сегодня | components/filters/panel.tsx |
| 190 | Types | Типы | components/filters/registry.tsx |
| 191 | Undo changes | Отменить изменения | components/filters/views.tsx |
| 192 | Unpin {name} | Открепить {name} | components/filters/views.tsx |
| 193 | Until {to} | До {to} | components/filters/strip.tsx |
| 194 | Up to | До | components/filters/panel.tsx |
| 195 | Up to {0} | До {0} | components/filters/strip.tsx |
| 196 | Vendors | Продавцы | components/filters/registry.tsx |
| 197 | Views | Подборки | components/filters/views.tsx |
| 198 | Waiting for a place | Ждут места | components/filters/registry.tsx |
| 199 | What it shows stays. | Показанные вещи останутся. | components/filters/views.tsx |
| 200 | Who sees it | Кто видит | components/filters/views.tsx |
| 201 | You | Вы | components/filters/registry.tsx |
| 202 | You changed <0>{name}</0>. | Вы изменили <0>{name}</0>. | components/filters/views.tsx |
| 203 | You have 100 saved views, the most there can be. Delete one to save this. | У вас 100 сохранённых подборок — это максимум. Удалите одну, чтобы сохранить эту. | components/filters/views.tsx |
| 204 | Z to A | От Я до А | components/filters/display.tsx |
| 205 | {0, plural, one {a month, over the last month} other {a month, over the last # months}} | {0, plural, =1 {в месяц, за последний месяц} one {в месяц, за последний # месяц} few {в месяц, за последние # месяца} many {в месяц, за последние # месяцев} other {в месяц, за последние # месяца}} | components/fuel/fuel-summary.tsx |
| 206 | {0, plural, one {the last full fill} other {the last # full fills}} | {0, plural, =1 {последняя полная заправка} one {последняя # полная заправка} few {последние # полные заправки} many {последние # полных заправок} other {последние # полной заправки}} | components/fuel/fuel-summary.tsx |
| 207 | {amount} per {u} | {amount} за {u} | components/fuel/fuel-trends.tsx |
| 208 | {amount}/{unit} | {amount}/{unit} | components/fuel/fuel-summary.tsx |
| 209 | {price} per {unit} | {price} за {unit} | components/fuel/fuel-tab.tsx |
| 210 | {v} {u} an hour | {v} {u} в час | components/fuel/labels.tsx |
| 211 | {v} kWh/100 km | {v} кВт-ч/100 км | components/fuel/labels.tsx |
| 212 | {v} L/100 km | {v} л/100 км | components/fuel/labels.tsx |
| 213 | {v} mi/kWh | {v} миль/кВт-ч | components/fuel/labels.tsx |
| 214 | {v} mpg | {v} миль/гал | components/fuel/labels.tsx |
| 215 | ≈ {amount} | ≈ {amount} | components/fuel/fuel-summary.tsx |
| 216 | A missed fill-up breaks the count. Consumption shows again after two full fills with odometer readings. | Пропущенная заправка сбивает расчёт. Расход снова появится после двух полных заправок с показаниями одометра. | components/fuel/labels.tsx |
| 217 | A new station: it's added to your vendors when you save. | Новая АЗС: она добавится к вашим продавцам при сохранении. | components/fuel/log-fuel-sheet.tsx |
| 218 | Amount, {0} | Количество, {0} | components/fuel/log-fuel-sheet.tsx |
| 219 | by unit | по единицам | components/fuel/fuel-tab.tsx |
| 220 | Charge | Зарядка | components/fuel/log-fuel-sheet.tsx |
| 221 | Consumption | Расход | components/fuel/fuel-trends.tsx |
| 222 | Consumption is measured from one full fill to the next; this one counts in the next full's. | Расход считается от одной полной заправки до следующей; эта войдёт в расчёт следующей полной. | components/fuel/log-fuel-sheet.tsx |
| 223 | Consumption needs the odometer on the fills. Add it when you log fuel. | Для расхода нужен одометр в заправках. Укажите его, когда записываете топливо. | components/fuel/labels.tsx |
| 224 | Consumption needs two full fills in the same unit, with no fill in another unit between them. | Для расхода нужны две полные заправки в одних единицах без заправки в других единицах между ними. | components/fuel/labels.tsx |
| 225 | Consumption needs two full fills with odometer readings. | Для расхода нужны две полные заправки с показаниями одометра. | components/fuel/labels.tsx |
| 226 | Consumption skips the gap, so it stays right. | Расход пропускает разрыв, поэтому остаётся верным. | components/fuel/log-fuel-sheet.tsx |
| 227 | Consumption, {0} | Расход, {0} | components/fuel/fuel-trends.tsx |
| 228 | Costs: | Затраты: | components/fuel/fuel-summary.tsx |
| 229 | Couldn't log the fuel | Не удалось записать заправку | components/fuel/log-fuel-sheet.tsx |
| 230 | Couldn't upload {0} | Не удалось загрузить {0} | components/fuel/log-fuel-sheet.tsx |
| 231 | Enter a number, like 52340. | Введите число, например 52340. | components/fuel/log-fuel-sheet.tsx |
| 232 | Enter how much, like 40 or 38.5. | Введите количество, например 40 или 38,5. | components/fuel/log-fuel-sheet.tsx |
| 233 | Fill | Заправка | components/fuel/fuel-tab.tsx |
| 234 | Fills and charges | Заправки и зарядки | components/fuel/fuel-tab.tsx |
| 235 | Find a station | Найти АЗС | components/fuel/fuel-tab.tsx |
| 236 | Fuel | Топливо | components/fuel/fuel-summary.tsx |
| 237 | Fuel & charging | Топливо и зарядка | components/fuel/fuel-tab.tsx |
| 238 | Fuel logged | Заправка записана | components/fuel/log-fuel-sheet.tsx |
| 239 | fuel only | только топливо | components/fuel/fuel-summary.tsx |
| 240 | Full | Полный бак | components/fuel/fuel-tab.tsx |
| 241 | Full fill | Полная заправка | components/fuel/fuel-trends.tsx |
| 242 | gal | гал | components/fuel/labels.tsx |
| 243 | I missed a fill-up before this one | До этой была пропущена заправка | components/fuel/log-fuel-sheet.tsx |
| 244 | Its odometer reading goes with it. You can undo this. | Её показание одометра удаляется вместе с ней. Это можно отменить. | components/fuel/fuel-tab.tsx |
| 245 | kWh | кВт-ч | components/fuel/labels.tsx |
| 246 | L | л | components/fuel/labels.tsx |
| 247 | Latest: | Последнее: | components/fuel/fuel-summary.tsx |
| 248 | Litres | Литры | components/fuel/labels.tsx |
| 249 | Log fuel | Записать заправку | components/fuel/fuel-summary.tsx |
| 250 | Log fuel after a fill-up or a charge to see consumption and the cost per km. | После заправки или зарядки записывайте её, чтобы видеть расход и стоимость километра. | components/fuel/fuel-tab.tsx |
| 251 | Missed a fill-up before this one | Перед этой пропущена заправка | components/fuel/fuel-tab.tsx |
| 252 | Needs a connection: it has money. | Нужен интернет: здесь есть деньги. | components/fuel/fuel-summary.tsx |
| 253 | Needs a connection: it has money. A reading alone can be logged offline. | Нужен интернет: здесь есть деньги. Одно показание можно записать офлайн. | components/fuel/log-fuel-sheet.tsx |
| 254 | No fills yet | Заправок пока нет | components/fuel/fuel-tab.tsx |
| 255 | No fills yet. Log one to start the consumption and the cost per km. | Заправок пока нет. Запишите первую, чтобы начать расчёт расхода и стоимости километра. | components/fuel/fuel-summary.tsx |
| 256 | No match: this name is added as a new station | Совпадений нет: это название добавится как новая АЗС | components/fuel/log-fuel-sheet.tsx |
| 257 | Odometer, {0} | Одометр, {0} | components/fuel/log-fuel-sheet.tsx |
| 258 | Optional. Checked against the readings before and after it. | Необязательно. Сверяется с показаниями до и после. | components/fuel/log-fuel-sheet.tsx |
| 259 | Optional. Pick one, or type a new name. | Необязательно. Выберите или введите новое название. | components/fuel/log-fuel-sheet.tsx |
| 260 | Partial | Неполная | components/fuel/fuel-tab.tsx |
| 261 | Photo added | Фото добавлено | components/fuel/log-fuel-sheet.tsx |
| 262 | Photo of the odometer | Фото одометра | components/fuel/log-fuel-sheet.tsx |
| 263 | Pick the day. | Выберите дату. | components/fuel/log-fuel-sheet.tsx |
| 264 | Price per {u}, {0} | Цена за {u}, {0} | components/fuel/fuel-trends.tsx |
| 265 | Pump receipt | Чек с заправки | components/fuel/fuel-tab.tsx |
| 266 | Remove the fill of {what} on {day}? | Удалить заправку {what} от {day}? | components/fuel/fuel-tab.tsx |
| 267 | Removed the fill of {what} | Заправка {what} удалена | components/fuel/fuel-tab.tsx |
| 268 | Replace the photo | Заменить фото | components/fuel/log-fuel-sheet.tsx |
| 269 | Replace the receipt | Заменить чек | components/fuel/log-fuel-sheet.tsx |
| 270 | Search stations | Поиск АЗС | components/fuel/log-fuel-sheet.tsx |
| 271 | Station | АЗС | components/fuel/fuel-tab.tsx |
| 272 | The odometer reading looks off, so it waits in your Inbox for a look. | Показание одометра выглядит странно, поэтому ждёт проверки во «Входящих». | components/fuel/log-fuel-sheet.tsx |
| 273 | The odometer reading waits for review | Показание одометра ждёт проверки | components/fuel/fuel-tab.tsx |
| 274 | To full | До полного | components/fuel/log-fuel-sheet.tsx |
| 275 | Unit | Единица | components/fuel/fuel-tab.tsx |
| 276 | Uploading… | Загрузка… | components/fuel/log-fuel-sheet.tsx |
| 277 | US gallons | Галлоны США | components/fuel/labels.tsx |
| 278 | Use the arrow keys to move between points. | Используйте клавиши со стрелками, чтобы переходить между точками. | components/fuel/fuel-trends.tsx |
