# Batch 28 review (src/assistant … src/routes/_app)

Edit `tr-28.txt` (index|Russian), then `node .tmp/ru/tr2out.mjs 28 && node .tmp/ru/po.mjs merge 28`.

| # | English | Russian | File |
|---|---|---|---|
| 0 | {0, plural, one {# compartment} other {# compartments}} | {0, plural, one {# отсек} few {# отсека} many {# отсеков} other {# отсека}} | assistant/confirm-card.tsx |
| 1 | {across} across | {across} в ширину | assistant/confirm-card.tsx |
| 2 | {across} across, {up} up | {across} в ширину, {up} в высоту | assistant/confirm-card.tsx |
| 3 | {rows, plural, one {# drawer} other {# drawers}} | {rows, plural, one {# ящик} few {# ящика} many {# ящиков} other {# ящика}} | assistant/confirm-card.tsx |
| 4 | {rows, plural, one {# shelf} other {# shelves}} | {rows, plural, one {# полка} few {# полки} many {# полок} other {# полки}} | assistant/confirm-card.tsx |
| 5 | {up} up | {up} в высоту | assistant/confirm-card.tsx |
| 6 | Add compartments | Добавить отсеки | assistant/confirm-card.tsx |
| 7 | Codes {pattern} | Коды {pattern} | assistant/confirm-card.tsx |
| 8 | [compartment] Layout | Раскладка | assistant/confirm-card.tsx |
| 9 | new ones at the bottom | новые снизу | assistant/confirm-card.tsx |
| 10 | new ones at the bottom and right | новые снизу и справа | assistant/confirm-card.tsx |
| 11 | new ones at the left | новые слева | assistant/confirm-card.tsx |
| 12 | new ones at the right | новые справа | assistant/confirm-card.tsx |
| 13 | new ones at the top | новые сверху | assistant/confirm-card.tsx |
| 14 | new ones at the top and left | новые сверху и слева | assistant/confirm-card.tsx |
| 15 | No codes | Без кодов | assistant/confirm-card.tsx |
| 16 | No template | Без шаблона | assistant/confirm-card.tsx |
| 17 | This place already has compartments. | У этого места уже есть отсеки. | assistant/confirm-card.tsx |
| 18 | This takes compartments out, which is done on the furniture’s page, so Kept will refuse it here. | Здесь убираются отсеки, а это делается на странице мебели, поэтому Kept откажет. | assistant/confirm-card.tsx |
| 19 | Enter a whole number of seconds, from {min} to {max}. | Введите целое число секунд, от {min} до {max}. | components/ai/advanced.tsx |
| 20 | In seconds, {usual} unless you change it. A local model that has to load first may need longer. | В секундах, по умолчанию {usual}. Локальной модели, которой нужно сначала загрузиться, может понадобиться больше. | components/ai/advanced.tsx |
| 21 | Kept was restarting | Kept перезапускался | components/ai/labels.ts |
| 22 | Wait for an answer | Ожидание ответа | components/ai/advanced.tsx |
| 23 | Edit the fill | Изменить заправку | components/fuel/log-fuel-sheet.tsx |
| 24 | {0, plural, one {The code {list} is on something else now, so it stays there.} other {The codes {list} are on something else now, so they stay there.}} | {0, plural, =1 {Код {list} теперь у чего-то другого, поэтому останется там.} one {Коды {list} теперь у чего-то другого, поэтому останутся там.} few {Коды {list} теперь у чего-то другого, поэтому останутся там.} many {Коды {list} теперь у чего-то другого, поэтому останутся там.} other {Коды {list} теперь у чего-то другого, поэтому останутся там.}} | components/history/undo.ts |
| 25 | {more, plural, one {{shown} and # more} other {{shown} and # more}} | {more, plural, one {{shown} и ещё #} few {{shown} и ещё #} many {{shown} и ещё #} other {{shown} и ещё #}} | components/history/undo.ts |
| 26 | Added compartments to {name} | Добавлены отсеки: {name} | components/history/labels.ts |
| 27 | Changed the layout of {name} | Изменена раскладка: {name} | components/history/labels.ts |
| 28 | Put the floors of {name} in a new order | Изменён порядок этажей: {name} | components/history/labels.ts |
| 29 | {more, plural, one {{moreCount} more field on its page} other {{moreCount} more fields on its page}} | {more, plural, one {Ещё {moreCount} поле на странице вещи} few {Ещё {moreCount} поля на странице вещи} many {Ещё {moreCount} полей на странице вещи} other {Ещё {moreCount} поля на странице вещи}} | components/inbox/item-card.tsx |
| 30 | {when}, {count} added, <0>{where}</0> | {when}, добавлено: {count}, <0>{where}</0> | components/inbox/inbox-list.tsx |
| 31 | Added by a connection | Добавлено через подключение | components/inbox/item-card.tsx |
| 32 | Added by the connection {who} | Добавлено через подключение {who} | components/inbox/item-card.tsx |
| 33 | Discard this receipt? | Отбросить этот чек? | components/inbox/receipt-review.tsx |
| 34 | Discarded the receipt | Чек отброшен | components/inbox/receipt-review.tsx |
| 35 | Its photos and what was read from them go too. This can't be undone. | Фото и всё, что с них прочитано, тоже удалятся. Это нельзя отменить. | components/inbox/receipt-review.tsx |
| 36 | The purchase stays as it is, with its photos. This can't be undone. | Покупка останется как есть, вместе с фото. Это нельзя отменить. | components/inbox/receipt-review.tsx |
| 37 | Leave it off for things that move around. Scanning the label shows where a thing is now. | Не включайте для вещей, которые часто перемещаются. Где вещь сейчас, видно при сканировании этикетки. | components/labels/stock-picker.tsx |
| 38 | Print the place | Печатать место | components/labels/stock-picker.tsx |
| 39 | Between {min} and {max}. | От {min} до {max}. | components/lending/lend-sheet.tsx |
| 40 | STARTTLS ({starttlsPort}) | STARTTLS ({starttlsPort}) | components/mailin/mailbox-settings.tsx |
| 41 | TLS ({tlsPort}) | TLS ({tlsPort}) | components/mailin/mailbox-settings.tsx |
| 42 | {label}: write or preview | {label}: правка или предпросмотр | components/markdown/markdown-field.tsx |
| 43 | Image: <0>{words}</0> | Изображение: <0>{words}</0> | components/markdown/markdown.tsx |
| 44 | Markdown works here: headings, lists, tables, links, bold and italic. | Здесь работает Markdown: заголовки, списки, таблицы, ссылки, жирный шрифт и курсив. | components/markdown/markdown-field.tsx |
| 45 | Nothing to preview yet. | Пока нечего показать. | components/markdown/markdown-field.tsx |
| 46 | Write | Правка | components/markdown/markdown-field.tsx |
| 47 | About this server: set it under All locations. | Об этом сервере: задайте это в разделе «Все локации». | components/notifications/settings/kinds.tsx |
| 48 | Add Discord | Добавить Discord | components/notifications/settings/channels.tsx |
| 49 | Add Slack | Добавить Slack | components/notifications/settings/channels.tsx |
| 50 | Admin alerts | Оповещения администратора | components/notifications/settings/kinds.tsx |
| 51 | It asked Kept to slow down. Try again in a minute. | Сервис просит Kept отправлять реже. Повторите через минуту. | components/notifications/settings/channels.tsx |
| 52 | Nothing here reaches you now. Admin alerts show only in Admin → Alerts. | Сейчас они до вас не доходят и видны только в «Администрирование → Оповещения». | components/notifications/settings/kinds.tsx |
| 53 | Problems with this server. Always listed in Admin → Alerts too. | Проблемы с этим сервером. Всегда видны и в «Администрирование → Оповещения». | components/notifications/settings/kinds.tsx |
| 54 | Reminders in a Discord channel, with the same words as the reminder email. | Напоминания в канале Discord с тем же текстом, что и в письме. | components/notifications/settings/channels.tsx |
| 55 | Reminders in a Slack channel, with the same words as the reminder email. | Напоминания в канале Slack с тем же текстом, что и в письме. | components/notifications/settings/channels.tsx |
| 56 | That webhook no longer exists. Remove it here and add a new one. | Этого вебхука больше нет. Уберите его здесь и добавьте новый. | components/notifications/settings/channels.tsx |
| 57 | The incoming webhook URL Slack gives you, like https://hooks.slack.com/services/…. | URL входящего вебхука из Slack, например https://hooks.slack.com/services/…. | components/notifications/settings/channels.tsx |
| 58 | The webhook URL Discord gives you, like https://discord.com/api/webhooks/…. | URL вебхука из Discord, например https://discord.com/api/webhooks/…. | components/notifications/settings/channels.tsx |
| 59 | Webhook URL | URL вебхука | components/notifications/settings/channels.tsx |
| 60 | You have {most}, the most Kept allows. | У вас {most}, больше Kept не разрешает. | components/notifications/settings/channels.tsx |
| 61 | Kept doesn't ask for new versions. Turn it on in Admin → Settings. | Kept не проверяет новые версии. Включите это в «Администрирование → Настройки». | components/ops/status-tiles.tsx |
| 62 | {name}: {what} | {name}: {what} | components/places/compartments.tsx |
| 63 | A compartment can't have compartments of its own: add them to the furniture or to a place inside it. | У отсека не может быть своих отсеков: добавьте их к мебели или к месту внутри него. | components/places/furniture.tsx |
| 64 | A floor can't take compartments: add a room or a piece of furniture to it instead. | К этажу нельзя добавить отсеки: добавьте на него комнату или мебель. | components/places/furniture.tsx |
| 65 | A rack has units, not compartments. Choose another template. | У стойки юниты, а не отсеки. Выберите другой шаблон. | components/places/furniture.tsx |
| 66 | A room can't take compartments: if this is furniture, change its kind first. | К комнате нельзя добавить отсеки: если это мебель, сначала измените вид. | components/places/furniture.tsx |
| 67 | A to Z, numbers in order. Floors come first, in their own order. | От А до Я, числа по порядку. Сначала этажи, в своём порядке. | components/places/sub-places.tsx |
| 68 | Added compartments to {placeName} | Добавлены отсеки: {placeName} | components/places/furniture.tsx |
| 69 | At the bottom | Снизу | components/places/compartments.tsx |
| 70 | At the left | Слева | components/places/compartments.tsx |
| 71 | At the right | Справа | components/places/compartments.tsx |
| 72 | At the top | Сверху | components/places/compartments.tsx |
| 73 | Change layout… | Изменить раскладку… | components/places/compartments.tsx |
| 74 | Change the layout of {unit} | Изменить раскладку: {unit} | components/places/compartments.tsx |
| 75 | Changed the layout of {unit} | Изменена раскладка: {unit} | components/places/compartments.tsx |
| 76 | Columns taken out | Убираются столбцы | components/places/compartments.tsx |
| 77 | Compartments after the change | Отсеки после изменения | components/places/compartments.tsx |
| 78 | Drag a floor, or move it up or down. The first is the ground floor on the map; the other places here stay A to Z. | Перетащите этаж или сдвиньте его вверх или вниз. Первый — нижний этаж на плане; остальные места здесь идут от А до Я. | components/places/sub-places.tsx |
| 79 | Drag a place, or move it up or down. Back to A to Z keeps this order for next time. | Перетащите место или сдвиньте его вверх или вниз. Если вернуться к порядку от А до Я, этот сохранится на будущее. | components/places/sub-places.tsx |
| 80 | Each compartment's name is 1 to 120 characters. Make the names shorter. | Название каждого отсека — от 1 до 120 символов. Сократите названия. | components/places/furniture.tsx |
| 81 | Each gets the number and code of where it now stands, top left first. Printed labels stay with theirs; a code whose place is gone is freed. | Каждый получит номер и код нового положения, начиная с левого верхнего. Напечатанные этикетки остаются на своих отсеках; код исчезнувшего отсека освобождается. | components/places/compartments.tsx |
| 82 | Each keeps its number, name and codes; new ones are numbered after them. | Каждый сохраняет номер, название и коды; новые нумеруются после них. | components/places/compartments.tsx |
| 83 | [compartment] empty | пусто | components/places/compartments.tsx |
| 84 | Floors of {0} | Этажи: {0} | components/places/sub-places.tsx |
| 85 | Give the place its own code first: these codes start with it. | Сначала задайте код самого места: эти коды начинаются с него. | components/places/furniture.tsx |
| 86 | Give the place its own code first: these names start with it. | Сначала задайте код самого места: эти названия начинаются с него. | components/places/furniture.tsx |
| 87 | Its compartments are | Какие отсеки | components/places/compartments.tsx |
| 88 | [compartment] New | Новый | components/places/compartments.tsx |
| 89 | New columns go | Новые столбцы | components/places/compartments.tsx |
| 90 | New ones go | Новые отсеки | components/places/compartments.tsx |
| 91 | New rows go | Новые ряды | components/places/compartments.tsx |
| 92 | No floors here yet | Этажей здесь пока нет | components/places/sub-places.tsx |
| 93 | Nothing is put in the trash but the empty compartments. | В корзину попадут только пустые отсеки. | components/places/compartments.tsx |
| 94 | Nothing to change yet: choose another size or kind. | Менять пока нечего: выберите другой размер или вид. | components/places/compartments.tsx |
| 95 | Order of the floors in {0} | Порядок этажей: {0} | components/places/sub-places.tsx |
| 96 | Rows taken out | Убираются ряды | components/places/compartments.tsx |
| 97 | Split {name} first, or keep all its rows and columns. | Сначала разделите {name} или оставьте все его ряды и столбцы. | components/places/compartments.tsx |
| 98 | Taken out | Убираются | components/places/compartments.tsx |
| 99 | The Unplaced area can't take compartments: it is where things wait for a place. | К разделу «Без места» нельзя добавить отсеки: там вещи ждут своего места. | components/places/furniture.tsx |
| 100 | This place already has compartments: change its layout instead. | У этого места уже есть отсеки: измените раскладку. | components/places/furniture.tsx |
| 101 | This place holds compartments of another piece of furniture: move them out first. | В этом месте лежат отсеки другой мебели: сначала переместите их. | components/places/furniture.tsx |
| 102 | This place is a rack: it has units, not compartments. | Это место — стойка: у неё юниты, а не отсеки. | components/places/furniture.tsx |
| 103 | Up | В высоту | components/places/compartments.tsx |
| 104 | What is in them goes to | Куда переместить содержимое | components/places/compartments.tsx |
| 105 | {empty, plural, one {{count} more field for this type is empty. Edit to fill it in.} other {{count} more fields for this type are empty. Edit to fill them in.}} | {empty, plural, one {Ещё {count} поле этого типа не заполнено. Чтобы заполнить, измените вещь.} few {Ещё {count} поля этого типа не заполнены. Чтобы заполнить, измените вещь.} many {Ещё {count} полей этого типа не заполнено. Чтобы заполнить, измените вещь.} other {Ещё {count} поля этого типа не заполнено. Чтобы заполнить, измените вещь.}} | components/things/overview.tsx |
| 106 | Dimensions | Размеры | components/things/overview.tsx |
| 107 | The place is left out. Change this when you print. | Место не печатается. Изменить это можно при печати. | components/things/label-preview.tsx |
| 108 | Add compartments to <0>{current}</0> | Добавить отсеки: <0>{current}</0> | routes/_app/p.$id.tsx |
| 109 | Add compartments… | Добавить отсеки… | routes/_app/p.$id.tsx |
| 110 | If this is furniture, change its kind first | Если это мебель, сначала измените вид | routes/_app/p.$id.tsx |
| 111 | Kept raises an alert here when something on the server needs a person, and tells each instance admin at most once a day, on the channels they chose in their notification settings. | Здесь появляется оповещение, когда на сервере нужна помощь человека. Каждому администратору сервера Kept сообщает не чаще раза в день, по каналам из его настроек уведомлений. | routes/_app/admin.alerts.tsx |
| 112 | No admin is told about alerts: every instance admin has them all off, or nothing they chose gets through. They show only here. | Ни один администратор не получает оповещений: у всех администраторов сервера они выключены или выбранные каналы не работают. Оповещения видны только здесь. | routes/_app/admin.alerts.tsx |
| 113 | Order of the floors | Порядок этажей | routes/_app/loc.$id.tsx |
| 114 | Shelves, drawers or cubes, keeping what's in it | Полки, ящики или ячейки; содержимое останется на месте | routes/_app/p.$id.tsx |
