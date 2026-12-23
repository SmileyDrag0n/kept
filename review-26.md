# Batch 26 review (src/routes/_app … src/routes/_app)

Edit `tr-26.txt` (index|Russian), then `node .tmp/ru/tr2out.mjs 26 && node .tmp/ru/po.mjs merge 26`.

| # | English | Russian | File |
|---|---|---|---|
| 0 | Last day | Последний день | routes/_app/settings.location.$id.invite.tsx |
| 1 | Last good backup {lastOk}. The next good run resolves this alert. | Последняя успешная копия {lastOk}. Следующая успешная закроет это оповещение. | routes/_app/admin.alerts.tsx |
| 2 | Last restore drill {last}. A new drill resolves this alert. | Последняя проверка восстановления {last}. Новая проверка закроет это оповещение. | routes/_app/admin.alerts.tsx |
| 3 | Last used | Последнее использование | routes/_app/assistant.index.tsx |
| 4 | Lend a thing from its page, and it shows here with who has it and when it's due back. | Одолжите вещь на её странице, и она появится здесь: у кого она и когда должна вернуться. | routes/_app/lending.tsx |
| 5 | Lending is off in your locations | Одолженное выключено в ваших локациях | routes/_app/lending.tsx |
| 6 | Link expires {expires} | Ссылка истекает {expires} | routes/_app/settings.location.$id.members.tsx |
| 7 | Loading backups | Загрузка резервных копий | routes/_app/admin.backups.tsx |
| 8 | Loading recent batches | Загрузка недавних партий | routes/_app/labels.tsx |
| 9 | Loading types | Загрузка типов | routes/_app/settings.account.types.tsx |
| 10 | Loading what needs you | Загрузка того, что ждёт вас | routes/_app/index.tsx |
| 11 | Loading your devices | Загрузка ваших устройств | routes/_app/settings.index.tsx |
| 12 | Loading your locations | Загрузка ваших локаций | routes/_app/index.tsx |
| 13 | Location icon | Значок локации | routes/_app/settings.location.$id.general.tsx |
| 14 | Location name | Название локации | routes/_app/settings.location.$id.general.tsx |
| 15 | Lock Kept with a PIN, and keep a location available offline. | Защитите Kept PIN-кодом и храните локацию офлайн. | routes/_app/settings.index.tsx |
| 16 | Look up products Kept doesn't know by their barcode | Искать по штрихкоду товары, которых Kept не знает | routes/_app/admin.settings.tsx |
| 17 | Mail | Почта | routes/_app/admin.status.tsx |
| 18 | Mail isn't configured | Почта не настроена | routes/_app/admin.status.tsx |
| 19 | Make {who} an instance admin? | Назначить администратором сервера: {who}? | routes/_app/admin.admins.tsx |
| 20 | Make admin | Назначить администратором | routes/_app/admin.admins.tsx |
| 21 | Make someone an admin | Назначить администратора | routes/_app/admin.admins.tsx |
| 22 | Make someone else an admin first, then remove {who}. | Сначала назначьте администратором кого-то ещё, затем снимите: {who}. | routes/_app/admin.admins.tsx |
| 23 | Manage | Управление | routes/_app/p.$id.tsx |
| 24 | Manage {who} | Управление: {who} | routes/_app/settings.location.$id.members.tsx |
| 25 | Managed account | Управляемый аккаунт | routes/_app/admin.users.tsx |
| 26 | Managed account, by {by} | Управляемый аккаунт, создатель: {by} | routes/_app/settings.location.$id.members.tsx |
| 27 | Managed and disabled accounts can't be admins. | Управляемые и отключённые аккаунты не могут быть администраторами. | routes/_app/admin.admins.tsx |
| 28 | member of {n} | участник: {n} | routes/_app/admin.users.tsx |
| 29 | Members and roles | Участники и роли | routes/_app/loc.$id.tsx |
| 30 | Members can open {name} with only their password again. | Участники снова смогут открывать локацию {name} только с паролем. | routes/_app/settings.location.$id.members.tsx |
| 31 | Members who haven't set up two-factor or a passkey can't open {name} until they do. | Участники без 2FA или ключа доступа не смогут открыть локацию {name}, пока их не настроят. | routes/_app/settings.location.$id.members.tsx |
| 32 | Merge into another place | Объединить с другим местом | routes/_app/p.$id.tsx |
| 33 | Move {name} into… | Куда переместить «{name}» | routes/_app/p.$id.tsx |
| 34 | Move into | Переместить в | routes/_app/p.$id.tsx |
| 35 | Move to the top level | Переместить на верхний уровень | routes/_app/p.$id.tsx |
| 36 | Moved into {where} | Перемещено: {where} | routes/_app/p.$id.tsx |
| 37 | Moved to the top level | Перемещено на верхний уровень | routes/_app/p.$id.tsx |
| 38 | Name, brand, serial or ID | Название, бренд, серийный номер или ID | routes/_app/search.tsx |
| 39 | Needs {needs} | Нужно: {needs} | routes/_app/settings.location.$id.track.tsx |
| 40 | Needs {needs}, off in this location | Нужно: {needs}, здесь выключено | routes/_app/settings.location.$id.track.tsx |
| 41 | Needs a connection: completing, snoozing and changing schedules wait until you're back online. | Нужен интернет: отметить выполнение, отложить или изменить график можно будет, когда он появится. | routes/_app/schedules.tsx |
| 42 | Needs a connection: marking things returned waits until you're back online. | Нужен интернет: отметить возврат можно будет, когда он появится. | routes/_app/lending.tsx |
| 43 | Needs email set up on this server | Нужна почта, настроенная на этом сервере | routes/_app/settings.location.$id.invite.tsx |
| 44 | New amounts default to this. Existing amounts keep theirs; converted totals need Account → Exchange rates. | Валюта по умолчанию для новых сумм. Прежние суммы сохраняют свою; для пересчёта итогов нужны «Аккаунт → Курсы валют». | routes/_app/settings.location.$id.general.tsx |
| 45 | New one-time code | Новый одноразовый код | routes/_app/settings.location.$id.members.tsx |
| 46 | New versions | Новые версии | routes/_app/admin.settings.tsx |
| 47 | Next time you sign in, Kept asks for a code from your app. | При следующем входе Kept запросит код из вашего приложения. | routes/_app/settings.two-factor.tsx |
| 48 | No activity matches | В журнале ничего не найдено | routes/_app/activity.tsx |
| 49 | No backup for more than 36 hours | Копий не было больше 36 часов | routes/_app/admin.alerts.tsx |
| 50 | No backup has finished yet. The next good run resolves this alert. | Ни одна копия пока не завершилась. Следующая успешная закроет это оповещение. | routes/_app/admin.alerts.tsx |
| 51 | No backup has succeeded yet. The next good run resolves this alert. | Ни одной успешной копии пока нет. Следующая успешная закроет это оповещение. | routes/_app/admin.alerts.tsx |
| 52 | No check for due reminders has finished yet, so nobody gets reminders. | Ни одна проверка напоминаний пока не завершилась, поэтому напоминания никому не приходят. | routes/_app/admin.alerts.tsx |
| 53 | No currencies | Валют нет | routes/_app/admin.currencies.tsx |
| 54 | No end date | Без даты окончания | routes/_app/settings.location.$id.invite.tsx |
| 55 | No failed jobs | Неудачных заданий нет | routes/_app/admin.jobs.tsx |
| 56 | No location to print labels for | Нет локации, для которой печатать этикетки | routes/_app/labels.tsx |
| 57 | No pending invites | Ожидающих приглашений нет | routes/_app/settings.location.$id.members.tsx |
| 58 | No restore drill yet. A drill resolves this alert. | Восстановление ещё не проверялось. Проверка закроет это оповещение. | routes/_app/admin.alerts.tsx |
| 59 | No target | Хранилище не задано | routes/_app/admin.backups.tsx |
| 60 | No two-factor | Без 2FA | routes/_app/admin.users.tsx |
| 61 | No two-factor yet, so {name} is hidden for them | 2FA пока нет, поэтому локация {name} скрыта для этого человека | routes/_app/settings.location.$id.members.tsx |
| 62 | No users yet | Пользователей пока нет | routes/_app/admin.users.tsx |
| 63 | None open | Открытых нет | routes/_app/admin.status.tsx |
| 64 | None. Kept answers only at its own address. | Нет. Kept отвечает только по своему адресу. | routes/_app/admin.settings.tsx |
| 65 | Not answering | Не отвечает | routes/_app/admin.status.tsx |
| 66 | Not confirmed | Не подтверждено | routes/_app/labels.tsx |
| 67 | Not printed | Не распечатался | routes/_app/labels.tsx |
| 68 | Not set up yet: {names} | Ещё не настроили: {names} | routes/_app/settings.location.$id.members.tsx |
| 69 | Nothing has happened yet | Пока ничего не происходило | routes/_app/activity.tsx |
| 70 | Nothing lent or borrowed | Ничего не одолжено и не взято | routes/_app/lending.tsx |
| 71 | Nothing needs you | От вас ничего не требуется | routes/_app/admin.alerts.tsx |
| 72 | Nothing runs out soon | В ближайшее время ничего не истекает | routes/_app/expiring.tsx |
| 73 | Notification settings | Настройки уведомлений | routes/_app/notifications.tsx |
| 74 | Off. A scanned product barcode finds only what Kept already holds. | Выключено. По штрихкоду товара находится только то, что уже есть в Kept. | routes/_app/admin.settings.tsx |
| 75 | Off. An AI provider's address must be on the public internet. | Выключено. Адрес провайдера ИИ должен быть в публичном интернете. | routes/_app/admin.settings.tsx |
| 76 | Off. Kept never asks; check the releases page yourself. | Выключено. Kept ничего не запрашивает; проверяйте страницу релизов сами. | routes/_app/admin.settings.tsx |
| 77 | Off. One photo, one thing. | Выключено. Одно фото — одна вещь. | routes/_app/admin.settings.tsx |
| 78 | Off. Only the owner changes this. | Выключено. Изменить это может только владелец. | routes/_app/settings.location.$id.members.tsx |
| 79 | Old host name | Старое имя хоста | routes/_app/admin.settings.tsx |
| 80 | On Home until every step is done. | На главной, пока не пройдены все шаги. | routes/_app/help.tsx |
| 81 | On once an AI provider is connected. Turn off to keep {name} out of AI. | Включается, когда подключён провайдер ИИ. Выключите, чтобы ИИ не работал с локацией {name}. | routes/_app/settings.location.$id.track.tsx |
| 82 | On your phone | На телефоне | routes/_app/help.tsx |
| 83 | On: a location uses it | Включена: используется в одной из локаций | routes/_app/admin.currencies.tsx |
| 84 | On. A scanned product barcode Kept doesn't know is looked up in Open Food Facts, Open Products Facts and Open Beauty Facts. Only the barcode is sent. | Включено. Если Kept не знает штрихкод товара, он ищет его в Open Food Facts, Open Products Facts и Open Beauty Facts. Отправляется только штрихкод. | routes/_app/admin.settings.tsx |
| 85 | On. An OpenAI-compatible AI provider can be on this server's own network, like a model you run at home. | Включено. Провайдер ИИ, совместимый с OpenAI, может быть в сети этого сервера, например модель, запущенная у вас дома. | routes/_app/admin.settings.tsx |
| 86 | On. Each thing AI finds in a photo becomes its own draft, with its own picture cut from the photo. | Включено. Каждая вещь, которую ИИ находит на фото, становится отдельным черновиком со своим снимком, вырезанным из фото. | routes/_app/admin.settings.tsx |
| 87 | On. Once a day the server asks GitHub for Kept's newest release, sending nothing but the request. Admin → Status says when one is out. | Включено. Раз в день сервер спрашивает у GitHub о последнем релизе Kept и не отправляет ничего, кроме самого запроса. О новом релизе сообщит «Администрирование → Статус». | routes/_app/admin.settings.tsx |
| 88 | On. Only the owner changes this. | Включено. Изменить это может только владелец. | routes/_app/settings.location.$id.members.tsx |
| 89 | Once Kept is installed it's in the Share sheet. Share photos or PDFs to it from any app, and they open in Capture. | После установки Kept появляется в меню «Поделиться». Отправляйте в него фото и PDF из любого приложения, и они откроются в разделе «Съёмка». | routes/_app/help.tsx |
| 90 | One after another, on the real screens. Stop any time. | Одна за другой, на настоящих экранах. Остановиться можно в любой момент. | routes/_app/help.tsx |
| 91 | One at a time with the move picker, or use Select below to move several at once. | По одной, выбирая место, или сразу несколько: кнопка «Выбрать» ниже. | routes/_app/p.$id.tsx |
| 92 | One file per location: everything in it, the original photos and documents, and a copy you can read without Kept. Import it into this Kept or another one. | Один файл на локацию: всё, что в ней есть, исходные фото и документы и копия, которую можно читать без Kept. Импортируйте его в этот Kept или в другой. | routes/_app/settings.export.tsx |
| 93 | One use. Works for 7 days, until {expires}. | Одно использование. Действует 7 дней, до {expires}. | routes/_app/settings.location.$id.invite.tsx |
| 94 | One-time code | Одноразовый код | routes/_app/settings.location.$id.members.tsx |
| 95 | Only for a server you host yourself. While this is on, anyone who can add an AI provider, and any location's admin through a webhook, can make this server send requests to machines on its network, such as your router or other services. A webhook's test shows the status they answer with. The Homebox import and OIDC sign-in can reach that network too. | Только для сервера, который вы держите сами. Пока это включено, любой, кто может добавить провайдера ИИ, и администратор любой локации через вебхук могут заставить этот сервер отправлять запросы машинам в его сети, например роутеру или другим сервисам. Проверка вебхука показывает статус их ответа. Импорт из Homebox и вход через OIDC тоже получают доступ к этой сети. | routes/_app/admin.settings.tsx |
| 96 | Only say yes once the two keys from kept admin recovery-kit are stored away from this server. Kept can't check. | Соглашайтесь, только если оба ключа из kept admin recovery-kit уже хранятся не на этом сервере. Kept не может это проверить. | routes/_app/admin.status.tsx |
| 97 | Only the name, like kept.home.example. | Только имя, например kept.home.example. | routes/_app/admin.settings.tsx |
| 98 | Only the owner changes admins | Менять администраторов может только владелец | routes/_app/settings.location.$id.members.tsx |
| 99 | Only the owner of {who}’s home location, or whoever created the account while still an admin there, can give {who} a new code. | Выдать новый код ({who}) может только владелец домашней локации этого человека или тот, кто создал аккаунт, пока остаётся там администратором. | routes/_app/settings.location.$id.members.tsx |
| 100 | Only you see these. Restore one to bring it back with everything in it and everyone who had access. | Их видите только вы. Восстановите локацию, и вернётся всё, что в ней было, и все, у кого был доступ. | routes/_app/settings.locations.tsx |
| 101 | Open the invite link they sent you, or scan its QR code with this phone's camera. | Откройте ссылку-приглашение, которую вам прислали, или отсканируйте её QR-код камерой этого телефона. | routes/_app/index.tsx |
| 102 | Open. New accounts get only their Personal location. | Открыта. Новые аккаунты получают только свою личную локацию. | routes/_app/admin.settings.tsx |
| 103 | Opening the camera | Открываем камеру | routes/_app/capture.tsx |
| 104 | Order of the places here | Порядок мест здесь | routes/_app/p.$id.tsx |
| 105 | Out now | Ещё не возвращено | routes/_app/lending.tsx |
| 106 | Out: lent | Одолженное другим | routes/_app/lending.tsx |
| 107 | Over plain HTTP, not renewed. <0/> makes it longer. | По обычному HTTP, не продлевается. Увеличить срок: <0/>. | routes/_app/admin.status.tsx |
| 108 | Over plain HTTP, set by <0/>. Renewed as it is used. | По обычному HTTP, задано в <0/>. Продлевается при использовании. | routes/_app/admin.status.tsx |
| 109 | owns {n} | владелец: {n} | routes/_app/admin.users.tsx |
| 110 | Owns {name} | Владелец локации {name} | routes/_app/settings.location.$id.members.tsx |
| 111 | Paperwork is off in every location. An admin turns it on in What to track. | Раздел «Документы» выключен во всех локациях. Администратор включает его в «Что отслеживать». | routes/_app/paperwork.tsx |
| 112 | Past counts | Прошлые подсчёты | routes/_app/p.$id.tsx |
| 113 | Pending invites | Ожидающие приглашения | routes/_app/settings.location.$id.members.tsx |
| 114 | Pick a type | Выберите тип | routes/_app/settings.account.types.tsx |
| 115 | Preset for {name} | Набор для локации {name} | routes/_app/settings.location.$id.track.tsx |
| 116 | print a label | распечатайте этикетку | routes/_app/index.tsx |
| 117 | Print labels for what's in here that never had one printed | Распечатать этикетки для всего здесь, у чего их ещё не было | routes/_app/p.$id.tsx |
| 118 | Printed | Распечатано | routes/_app/labels.tsx |
| 119 | Printed OK | Распечатался | routes/_app/labels.tsx |
| 120 | Printing labels is for members and admins of this location. | Печатать этикетки могут участники и администраторы этой локации. | routes/_app/labels.tsx |
| 121 | Private addresses | Частные адреса | routes/_app/admin.settings.tsx |
| 122 | private key saved | закрытый ключ сохранён | routes/_app/admin.backups.tsx |
| 123 | Put it inside another place in {locationName} | Поместить внутрь другого места в локации {locationName} | routes/_app/p.$id.tsx |
| 124 | QR code for the invite link | QR-код ссылки-приглашения | routes/_app/settings.location.$id.invite.tsx |
| 125 | Queued again | Снова в очереди | routes/_app/admin.jobs.tsx |
| 126 | Readings due | Пора снять показания | routes/_app/expiring.tsx |
| 127 | Receipts, manuals and warranty cards added to things, and the lease or insurance added to a location or a room, all show here. | Здесь видны чеки, инструкции и гарантийные талоны вещей, а также аренда или страховка локации или комнаты. | routes/_app/paperwork.tsx |
| 128 | Recent batches | Недавние партии | routes/_app/labels.tsx |
| 129 | Recent searches | Недавние запросы | routes/_app/search.tsx |
| 130 | Recently deleted | Недавно удалённые | routes/_app/settings.locations.tsx |
| 131 | Recovery kit | Набор для восстановления | routes/_app/admin.status.tsx |
| 132 | Reminders and alerts | Напоминания и оповещения | routes/_app/settings.index.tsx |
| 133 | Reminders have stopped going out | Напоминания перестали приходить | routes/_app/admin.alerts.tsx |
| 134 | Remove {host} | Убрать {host} | routes/_app/admin.settings.tsx |
| 135 | Remove {roomName} | Убрать: {roomName} | routes/_app/locations.new.tsx |
| 136 | Remove {who} as admin | Снять администратора: {who} | routes/_app/admin.admins.tsx |
| 137 | Remove {who} as an instance admin? | Снять администратора сервера: {who}? | routes/_app/admin.admins.tsx |
| 138 | Remove {who} from {place}? | Убрать {who} из локации {place}? | routes/_app/settings.location.$id.members.tsx |
| 139 | Remove as admin | Снять с роли администратора | routes/_app/admin.admins.tsx |
| 140 | Rename {current} | Переименовать: {current} | routes/_app/p.$id.tsx |
| 141 | Renamed to {trimmed} | Новое название: {trimmed} | routes/_app/settings.location.$id.general.tsx |
| 142 | Renewed as it is used. | Продлевается при использовании. | routes/_app/admin.status.tsx |
| 143 | Renewed as it is used. <0/> has no effect over HTTPS. | Продлевается при использовании. <0/> не действует по HTTPS. | routes/_app/admin.status.tsx |
| 144 | Require two-factor | Требовать 2FA | routes/_app/settings.location.$id.members.tsx |
| 145 | Require two-factor for {name}? | Требовать 2FA в локации {name}? | routes/_app/settings.location.$id.members.tsx |
| 146 | Reset two-factor | Сбросить 2FA | routes/_app/admin.users.tsx |
| 147 | Reset two-factor for {who}? | Сбросить 2FA: {who}? | routes/_app/admin.users.tsx |
| 148 | Resolved | Закрыто | routes/_app/admin.alerts.tsx |
| 149 | Resolved {resolvedAt} | Закрыто {resolvedAt} | routes/_app/admin.alerts.tsx |
| 150 | Restore {name} | Восстановить: {name} | routes/_app/settings.locations.tsx |
| 151 | Revoke this invite? | Отозвать это приглашение? | routes/_app/settings.location.$id.members.tsx |
| 152 | Room or spot {n} | Комната или место {n} | routes/_app/locations.new.tsx |
| 153 | Rooms in {name} | Комнаты в локации {name} | routes/_app/locations.new.tsx |
| 154 | Running as a Home Assistant app | Работает как приложение Home Assistant | routes/_app/admin.status.tsx |
| 155 | Runs | Запуски | routes/_app/admin.backups.tsx |
| 156 | Save contact | Сохранить контакт | routes/_app/admin.settings.tsx |
| 157 | Scan a blank label you've stuck on it | Отсканируйте пустую этикетку, которую вы наклеили | routes/_app/p.$id.tsx |
| 158 | Scan every label in {name} in one walk | Отсканируйте все этикетки за один обход: {name} | routes/_app/p.$id.tsx |
| 159 | Scan with their phone | Отсканировать другим телефоном | routes/_app/settings.location.$id.invite.tsx |
| 160 | Schedules are off in your locations | Графики выключены в ваших локациях | routes/_app/schedules.tsx |
| 161 | Search activity | Поиск по журналу | routes/_app/activity.tsx |
| 162 | Search by code or name | Поиск по коду или названию | routes/_app/admin.currencies.tsx |
| 163 | Search by name or thing | Поиск по названию или вещи | routes/_app/schedules.tsx |
| 164 | Search by name, a name it's also called, its brand, model or serial, or the 6-character ID on its label, in English or Arabic. Filters narrow it to a place, a type or a tag. | Ищите по названию, другому названию, бренду, модели, серийному номеру или 6-значному ID на этикетке, на английском или арабском. Фильтры сужают поиск до места, типа или тега. | routes/_app/search.tsx |
| 165 | Search by thing or person | Поиск по вещи или человеку | routes/_app/lending.tsx |
| 166 | Search currencies | Поиск валют | routes/_app/admin.currencies.tsx |
| 167 | Search everything | Искать везде | routes/_app/search.tsx |
| 168 | Search loans | Поиск одолженного | routes/_app/lending.tsx |
| 169 | Search schedules | Поиск графиков | routes/_app/schedules.tsx |
| 170 | Search the trash | Поиск в корзине | routes/_app/trash.tsx |
| 171 | Search your paperwork | Поиск по документам | routes/_app/paperwork.tsx |
| 172 | Search your questions and answers | Поиск по вопросам и ответам | routes/_app/assistant.index.tsx |
| 173 | secret key saved | секретный ключ сохранён | routes/_app/admin.backups.tsx |
| 174 | Send by email | Отправить по почте | routes/_app/settings.location.$id.invite.tsx |
| 175 | Sending | Отправляется | routes/_app/admin.status.tsx |
| 176 | Sessions and devices | Сеансы и устройства | routes/_app/settings.index.tsx |
| 177 | Set aside | Отложено | routes/_app/labels.tsx |
| 178 | Set by the environment | Задано в окружении | routes/_app/admin.settings.tsx |
| 179 | Several things in one photo | Несколько вещей на одном фото | routes/_app/admin.settings.tsx |
| 180 | Share a link or a QR code. Choose what they can do and for how long. | Поделитесь ссылкой или QR-кодом. Выберите, что человек сможет делать и как долго. | routes/_app/index.tsx |
| 181 | Share into Kept | Отправить в Kept | routes/_app/help.tsx |
| 182 | Share… | Поделиться… | routes/_app/settings.location.$id.invite.tsx |
| 183 | Show it again | Показывать снова | routes/_app/loc.$id.tsx |
| 184 | Show steps | Показать шаги | routes/_app/help.tsx |
| 185 | Show the recipe | Показать, как сделать | routes/_app/help.tsx |
| 186 | Shown in the menu, on Home and wherever this location is listed. Without one, the kind's icon shows. | Виден в меню, на главной и везде, где указана эта локация. Если его нет, показывается значок вида. | routes/_app/settings.location.$id.general.tsx |
| 187 | Sign {who} out everywhere? | Завершить все сеансы: {who}? | routes/_app/admin.users.tsx |
| 188 | Sign out {title}? | Завершить сеанс: {title}? | routes/_app/settings.index.tsx |
| 189 | Sign out everywhere | Завершить все сеансы | routes/_app/admin.users.tsx |
| 190 | Sign out of all other devices | Выйти на всех других устройствах | routes/_app/settings.index.tsx |
| 191 | Sign out of every other device? | Выйти на всех остальных устройствах? | routes/_app/settings.index.tsx |
| 192 | Sign out others | Выйти на других | routes/_app/settings.index.tsx |
| 193 | Sign-in length | Срок входа | routes/_app/admin.status.tsx |
| 194 | Sign-up | Регистрация | routes/_app/admin.settings.tsx |
| 195 | Signed in {since} | Вход: {since} | routes/_app/settings.index.tsx |
| 196 | Signed out {title} | Сеанс завершён: {title} | routes/_app/settings.index.tsx |
| 197 | Signed out of your other devices | Вы вышли на других устройствах | routes/_app/settings.index.tsx |
| 198 | Skip keeps only Unplaced. You can add rooms later from the location. | Если пропустить, останется только «Без места». Комнаты можно добавить позже на странице локации. | routes/_app/locations.new.tsx |
| 199 | So it can be carried, with what's in it, as one thing | Чтобы переносить его вместе с содержимым как одну вещь | routes/_app/p.$id.tsx |
| 200 | Something not working? | Что-то не работает? | routes/_app/help.tsx |
| 201 | Stick them on now, name them on the first scan. {b} unclaimed here. | Наклейте сейчас, а назовите при первом сканировании. Неприсвоенных здесь: {b}. | routes/_app/labels.tsx |
| 202 | Stop being an instance admin? | Снять с себя роль администратора сервера? | routes/_app/admin.admins.tsx |
| 203 | Stop requiring | Больше не требовать | routes/_app/settings.location.$id.members.tsx |
| 204 | Stop requiring two-factor for {name}? | Больше не требовать 2FA в локации {name}? | routes/_app/settings.location.$id.members.tsx |
| 205 | Take the tour | Пройти экскурсию | routes/_app/help.tsx |
| 206 | Tell your own server when things change here. | Сообщайте своему серверу, когда здесь что-то меняется. | routes/_app/settings.connections.tsx |
| 207 | Templates for | Шаблоны для | routes/_app/settings.account.templates.tsx |
| 208 | That account can't be made an admin now. Reload and try again. | Этот аккаунт сейчас нельзя назначить администратором. Обновите страницу и попробуйте снова. | routes/_app/admin.admins.tsx |
| 209 | That is this server's own address. | Это собственный адрес этого сервера. | routes/_app/admin.settings.tsx |
| 210 | That name is already listed. | Это имя уже есть в списке. | routes/_app/admin.settings.tsx |
| 211 | The backup disk is {used}% full. | Диск резервных копий заполнен на {used}%. | routes/_app/admin.alerts.tsx |
| 212 | The checklist is back on Home | Список снова на главной | routes/_app/help.tsx |
| 213 | The data disk is {used}% full. | Диск с данными заполнен на {used}%. | routes/_app/admin.alerts.tsx |
| 214 | The databases ask each app for a contact. Kept sends this email with each lookup, and nothing else about you. | Эти базы просят у каждого приложения контакт. С каждым запросом Kept отправляет эту почту и больше ничего о вас. | routes/_app/admin.settings.tsx |
| 215 | The key was rotated or the backup settings changed, so the kit you have can't restore everything. Download it again and replace the old one. | Ключ сменился или изменились настройки копирования, поэтому ваш набор не восстановит всё. Скачайте его снова и замените старый. | routes/_app/admin.status.tsx |
| 216 | The latest backup looks too small | Последняя копия подозрительно маленькая | routes/_app/admin.alerts.tsx |
| 217 | The link stops working. Anyone who hasn't opened it yet will need a new one. | Ссылка перестанет работать. Тем, кто её ещё не открыл, понадобится новая. | routes/_app/settings.location.$id.members.tsx |
| 218 | The main address, where links, mail and passkeys stay. Also, set by <0/>: | Основной адрес: на нём остаются ссылки, почта и ключи доступа. Кроме того, задано в <0/>: | routes/_app/admin.status.tsx |
| 219 | The main address. <0/> adds more. | Основной адрес. Добавить другие: <0/>. | routes/_app/admin.status.tsx |
| 220 | The nightly backup failed | Ночная копия не удалась | routes/_app/admin.alerts.tsx |
| 221 | The owner is told about every new managed account. | Владелец узнаёт о каждом новом управляемом аккаунте. | routes/_app/settings.location.$id.members.tsx |
| 222 | The people who run this server manage users, sign-up and jobs here. Ask one of them if something needs changing. | Те, кто управляет этим сервером, ведут здесь пользователей, регистрацию и задания. Если нужно что-то изменить, обратитесь к ним. | routes/_app/admin.tsx |
| 223 | The recovery kit changed since you downloaded it | Набор для восстановления изменился после скачивания | routes/_app/admin.status.tsx |
| 224 | The trash is empty | Корзина пуста | routes/_app/trash.tsx |
| 225 | The weekly backup check found a problem | Еженедельная проверка копий нашла проблему | routes/_app/admin.alerts.tsx |
| 226 | Their access, and any tokens they make, stop on this date. | Доступ этого человека и все его токены перестанут действовать в этот день. | routes/_app/settings.location.$id.invite.tsx |
| 227 | Their access, and any tokens they make, stop on this date. It can't be later than your own, {capText}. | Доступ этого человека и все его токены перестанут действовать в этот день. Не позже вашего собственного: {capText}. | routes/_app/settings.location.$id.invite.tsx |
| 228 | Their authenticator and backup codes stop working, and they set two-factor up again at their next sign-in. They get an email about it. | Приложение-аутентификатор и резервные коды перестанут работать, и при следующем входе 2FA нужно будет настроить заново. Об этом придёт письмо. | routes/_app/admin.users.tsx |
| 229 | Then: {after} | Затем: {after} | routes/_app/index.tsx |
| 230 | They add one in Sign-in and security | Добавляется в разделе «Вход и безопасность» | routes/_app/settings.location.$id.invite.tsx |
| 231 | Thing or place | Вещь или место | routes/_app/schedules.tsx |
| 232 | Things captured with no place yet | Добавленные вещи, у которых ещё нет места | routes/_app/p.$id.tsx |
| 233 | This device stays signed in. The others need your password or passkey again. | На этом устройстве вы останетесь в аккаунте. На остальных снова понадобится пароль или ключ доступа. | routes/_app/settings.index.tsx |
| 234 | Time for a restore drill | Пора проверить восстановление | routes/_app/admin.alerts.tsx |
| 235 | Timezone | Часовой пояс | routes/_app/settings.location.$id.general.tsx |
| 236 | Tips | Подсказки | routes/_app/search.tsx |
| 237 | To ask everyone for two-factor, sign in with a passkey or your authenticator app first. | Чтобы требовать 2FA от всех, сначала войдите с ключом доступа или через приложение-аутентификатор. | routes/_app/settings.location.$id.members.tsx |
| 238 | Tokens and connected apps let AI apps like Claude, and your own scripts, find and add your things. Each is limited to the locations you choose, and every change it makes is listed below with undo. | Токены и подключённые приложения позволяют ИИ, например Claude, и вашим скриптам находить и добавлять вещи. Каждому доступны только выбранные вами локации, а все его изменения перечислены ниже, и их можно отменить. | routes/_app/settings.connections.tsx |
| 239 | Transfer is in Location settings | Передача — в настройках локации | routes/_app/settings.location.$id.members.tsx |
| 240 | Trashed {when} | Убрано в корзину {when} | routes/_app/trash.tsx |
| 241 | Trashed {when} by <0>{by}</0> | Убрано в корзину {when}, кто убрал: <0>{by}</0> | routes/_app/trash.tsx |
| 242 | Trashed things and places wait here for 30 days, then go for good. Restore anything trashed by mistake. | Вещи и места лежат в корзине 30 дней, а потом удаляются навсегда. Восстановите то, что попало сюда по ошибке. | routes/_app/trash.tsx |
| 243 | Try other words, another person, kind or date, or clear a filter. | Попробуйте другие слова, другого человека, тип или дату либо сбросьте фильтр. | routes/_app/activity.tsx |
| 244 | Turn it on where you lend or borrow things: who has what, and when it's due back. Nothing else changes. | Включите это там, где вы одалживаете или берёте вещи: у кого что и когда вернуть. Больше ничего не изменится. | routes/_app/lending.tsx |
| 245 | Turn places into boxes… | Преобразовать места в коробки… | routes/_app/p.$id.tsx |
| 246 | Turning something off hides it here. Nothing is deleted. | Выключенное здесь скрывается. Ничего не удаляется. | routes/_app/settings.location.$id.track.tsx |
| 247 | Turns off: {offList}. Hidden, not deleted. | Выключится: {offList}. Скроется, но не удалится. | routes/_app/settings.location.$id.track.tsx |
| 248 | Turns on: {onList}. | Включится: {onList}. | routes/_app/settings.location.$id.track.tsx |
| 249 | Two-factor | 2FA | routes/_app/settings.location.$id.members.tsx |
| 250 | Two-factor is on | 2FA включена | routes/_app/settings.two-factor.tsx |
| 251 | two-factor required | нужна 2FA | routes/_app/settings.location.$id.members.tsx |
| 252 | Two-factor required | Нужна 2FA | routes/_app/loc.$id.tsx |
| 253 | ungrouped | без группировки | routes/_app/assistant.index.tsx |
| 254 | Unknown device | Неизвестное устройство | routes/_app/settings.index.tsx |
| 255 | Use Add here to put the first thing in <0>{name}</0>. | Нажмите «Добавить сюда», чтобы положить первую вещь: <0>{name}</0>. | routes/_app/p.$id.tsx |
| 256 | Use the kind's icon | Использовать значок вида | routes/_app/settings.location.$id.general.tsx |
| 257 | Username | Имя пользователя | routes/_app/settings.location.$id.members.tsx |
| 258 | Users | Пользователи | routes/_app/admin.tsx |
| 259 | Uses the AI provider connected for {name}. | Используется провайдер ИИ, подключённый для локации {name}. | routes/_app/settings.location.$id.track.tsx |
| 260 | Vehicles is off in your locations | Транспорт выключен в ваших локациях | routes/_app/vehicles.tsx |
| 261 | Version | Версия | routes/_app/admin.status.tsx |
| 262 | Version <0>{version}</0>: fixes and small improvements. | Версия <0>{version}</0>: исправления и небольшие улучшения. | routes/_app/help.tsx |
| 263 | Version <0>{version}</0>: its highlights. | Версия <0>{version}</0>: главное. | routes/_app/help.tsx |
| 264 | Versioning is off on the file bucket | В бакете файлов выключены версии | routes/_app/admin.alerts.tsx |
| 265 | viewer in {n} | наблюдатель: {n} | routes/_app/admin.users.tsx |
| 266 | Warranties, documents like the lease or the home insurance, and things with an expiry date show here, soonest first. | Здесь видны гарантии, документы вроде аренды или страховки жилья и вещи со сроком, сначала ближайшие. | routes/_app/expiring.tsx |
| 267 | Was in | Раньше здесь: | routes/_app/trash.tsx |
| 268 | Welcome, {name} | Добро пожаловать, {name} | routes/_app/index.tsx |
| 269 | What reaches you and how, for all your locations or one at a time. | Что и как вам приходит — для всех локаций сразу или для каждой отдельно. | routes/_app/settings.index.tsx |
| 270 | What should {displayName} track? | Что отслеживать в локации {displayName}? | routes/_app/locations.new.tsx |
| 271 | What you trash waits here for 30 days, so a slip of the finger is never final. | Всё удалённое ждёт здесь 30 дней, поэтому случайное нажатие ничего не решает окончательно. | routes/_app/trash.tsx |
| 272 | What your insurer asks for | О чём спросит страховщик | routes/_app/reports.$kind.tsx |
| 273 | What's this place called? | Как называется это место? | routes/_app/locations.new.tsx |
| 274 | When AI fills in a thing here, it adds search words in each of these languages, so anyone can find it in their own. | Когда ИИ заполняет здесь вещь, он добавляет слова для поиска на каждом из этих языков, чтобы каждый мог найти её на своём. | routes/_app/settings.location.$id.general.tsx |
| 275 | When Kept moves to a new address, list the old names here and point them at this server. A label printed under an old address still opens: the request is sent to this one. | Когда Kept переезжает на новый адрес, перечислите здесь старые имена и направьте их на этот сервер. Этикетка со старым адресом всё равно откроется: запрос придёт сюда. | routes/_app/admin.settings.tsx |
| 276 | When two places are really the same one | Когда два места на самом деле одно | routes/_app/p.$id.tsx |
| 277 | When you photograph a room, Kept cuts a picture for each thing it finds. Once you close the room in the inbox, the full photos are deleted, unless this is on: then they stay on the room's page. | Когда вы фотографируете комнату, Kept вырезает снимок каждой найденной вещи. Когда вы закроете комнату во «Входящих», полные фото удалятся, а если это включено — останутся на странице комнаты. | routes/_app/settings.location.$id.general.tsx |
| 278 | When you save | После сохранения | routes/_app/settings.location.$id.track.tsx |
| 279 | Where it was is still in the trash, so it's in the Unplaced area now. | Прежнее место ещё в корзине, поэтому теперь это в разделе «Без места». | routes/_app/trash.tsx |
