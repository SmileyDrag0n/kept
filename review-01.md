# Batch 01 review (src/assistant … src/components)

Edit `tr-01.txt` (index|Russian), then `node .tmp/ru/tr2out.mjs 01 && node .tmp/ru/po.mjs merge 01`.

| # | English | Russian | File |
|---|---|---|---|
| 0 | “{0}” | «{0}» | assistant/context-chip.tsx |
| 1 | {0, plural, one {Saved # change} other {Saved # changes}} | {0, plural, one {Сохранено # изменение} few {Сохранено # изменения} many {Сохранено # изменений} other {Сохранено # изменения}} | assistant/confirm-card.tsx |
| 2 | {0}× {1} | {0}× {1} | assistant/confirm-card.tsx |
| 3 | {count, plural, one {Confirm #} other {Confirm #}} | {count, plural, one {Подтвердить #} few {Подтвердить #} many {Подтвердить #} other {Подтвердить #}} | assistant/confirm-card.tsx |
| 4 | {count} × | {count} × | assistant/confirm-card.tsx |
| 5 | {count} of {total} × | {count} из {total} × | assistant/confirm-card.tsx |
| 6 | {done, plural, one {Turned # place into a box} other {Turned # places into boxes}} | {done, plural, one {# место стало коробкой} few {# места стали коробками} many {# мест стали коробками} other {# места стали коробками}} | assistant/confirm-card.tsx |
| 7 | {n, plural, one {Confirm # change} other {Confirm # changes}} | {n, plural, one {Подтвердить # изменение} few {Подтвердить # изменения} many {Подтвердить # изменений} other {Подтвердить # изменения}} | assistant/confirm-card.tsx |
| 8 | {w} × {d} | {w} × {d} | assistant/confirm-card.tsx |
| 9 | {w} × {d} m | {w} × {d} м | assistant/confirm-card.tsx |
| 10 | {width}-inch | {width}″ | assistant/confirm-card.tsx |
| 11 | <0>{0}</0> changed it since | Изменено с тех пор: <0>{0}</0> | assistant/confirm-card.tsx |
| 12 | A to Z | От А до Я | assistant/confirm-card.tsx |
| 13 | About | О помощнике | assistant/panel.tsx |
| 14 | Add | Добавить | assistant/confirm-card.tsx |
| 15 | Add a photo or document | Добавить фото или документ | assistant/confirm-card.tsx |
| 16 | Add warranty | Добавить гарантию | assistant/confirm-card.tsx |
| 17 | Added {0} | Добавлено: {0} | assistant/confirm-card.tsx |
| 18 | Adjust stock | Изменить запас | assistant/confirm-card.tsx |
| 19 | AI isn't set up here | ИИ здесь не настроен | assistant/conversation.tsx |
| 20 | AI paused | ИИ приостановлен | assistant/conversation.tsx |
| 21 | All threads | Все беседы | assistant/threads-list.tsx |
| 22 | Allow it in the browser's settings, or type instead. | Разрешите доступ в настройках браузера или введите текст. | assistant/composer.tsx |
| 23 | Also called | Другие названия | assistant/confirm-card.tsx |
| 24 | Amount | Сумма | assistant/confirm-card.tsx |
| 25 | Ask about your things | Спросите о своих вещах | assistant/composer.tsx |
| 26 | Ask again | Спросить снова | assistant/confirm-card.tsx |
| 27 | Ask again to try once more | Спросите ещё раз | assistant/confirm-card.tsx |
| 28 | Ask where something is or what's due, or ask for a change. Nothing changes until you confirm the card Kept shows you. | Спросите, где что лежит или что пора сделать, или попросите что-то изменить. Ничего не изменится, пока вы не подтвердите карточку, которую покажет Kept. | assistant/conversation.tsx |
| 29 | Assistant | Помощник | assistant/button.tsx |
| 30 | Assistant, needs a connection | Помощник, нужен интернет | assistant/button.tsx |
| 31 | Back to the conversation | Назад к беседе | assistant/panel.tsx |
| 32 | Barcode | Штрихкод | assistant/confirm-card.tsx |
| 33 | Belongs to | Принадлежит | assistant/confirm-card.tsx |
| 34 | Borrow | Взять на время | assistant/confirm-card.tsx |
| 35 | Borrowed from | Кто одолжил | assistant/confirm-card.tsx |
| 36 | Bought | Куплено | assistant/confirm-card.tsx |
| 37 | Brand | Бренд | assistant/confirm-card.tsx |
| 38 | Came back damaged | С повреждениями | assistant/confirm-card.tsx |
| 39 | Came from | Откуда | assistant/confirm-card.tsx |
| 40 | Cancel | Отмена | assistant/confirm-card.tsx |
| 41 | Cancelled | Отменено | assistant/confirm-card.tsx |
| 42 | Change | Изменить | assistant/confirm-card.tsx |
| 43 | Change in stock | Изменение запаса | assistant/confirm-card.tsx |
| 44 | Changed since you asked | Изменилось после вашего вопроса | assistant/confirm-card.tsx |
| 45 | Changes for you to confirm, drawn by Kept | Изменения на подтверждение, подготовленные Kept | assistant/confirm-card.tsx |
| 46 | Checked what's due | Проверены сроки | assistant/answer.tsx |
| 47 | Checked what's due in {where} | Проверены сроки: {where} | assistant/answer.tsx |
| 48 | Checked your locations | Проверены ваши локации | assistant/answer.tsx |
| 49 | Close | Закрыть | assistant/sheet.tsx |
| 50 | Close panel | Закрыть панель | assistant/panel.tsx |
| 51 | Colour | Цвет | assistant/confirm-card.tsx |
| 52 | Condition | Состояние | assistant/confirm-card.tsx |
| 53 | Connect AI in Settings | Подключить ИИ в настройках | assistant/conversation.tsx |
| 54 | Cost | Затраты | assistant/confirm-card.tsx |
| 55 | Currency | Валюта | assistant/confirm-card.tsx |
| 56 | Custom order | Свой порядок | assistant/confirm-card.tsx |
| 57 | Date | Дата | assistant/confirm-card.tsx |
| 58 | Delete | Удалить | assistant/threads-list.tsx |
| 59 | Delete “{0}” | Удалить «{0}» | assistant/threads-list.tsx |
| 60 | Delete “{0}”? | Удалить «{0}»? | assistant/threads-list.tsx |
| 61 | Dictate | Диктовать | assistant/composer.tsx |
| 62 | Done | Готово | assistant/confirm-card.tsx |
| 63 | Done by | Исполнитель | assistant/confirm-card.tsx |
| 64 | Due back | Вернуть до | assistant/confirm-card.tsx |
| 65 | Edit | Изменить | assistant/confirm-card.tsx |
| 66 | Ends | Окончание | assistant/confirm-card.tsx |
| 67 | Enter to send, this thread is private to you | Enter — отправить, беседа видна только вам | assistant/conversation.tsx |
| 68 | Expired, ask again | Срок истёк, спросите снова | assistant/confirm-card.tsx |
| 69 | Expires | Истекает | assistant/confirm-card.tsx |
| 70 | Field | Поле | assistant/confirm-card.tsx |
| 71 | From | От | assistant/confirm-card.tsx |
| 72 | From stock | Из запаса | assistant/confirm-card.tsx |
| 73 | Front, half depth | Спереди, на полглубины | assistant/confirm-card.tsx |
| 74 | Full depth | На всю глубину | assistant/confirm-card.tsx |
| 75 | Full tank | Полный бак | assistant/confirm-card.tsx |
| 76 | How many | Сколько | assistant/confirm-card.tsx |
| 77 | In the rack | В стойке | assistant/confirm-card.tsx |
| 78 | Inbox | Входящие | assistant/context.ts |
| 79 | Include: {0} {1} | Включить: {0} {1} | assistant/confirm-card.tsx |
| 80 | Inside | Внутри | assistant/confirm-card.tsx |
| 81 | [size] Inside | Внутри | assistant/confirm-card.tsx |
| 82 | It's deleted now, for good. Nothing else changes. | Удалено навсегда. Больше ничего не меняется. | assistant/threads-list.tsx |
| 83 | Keep at least | Держать не меньше | assistant/confirm-card.tsx |
| 84 | Keep the codes | Сохранить коды | assistant/confirm-card.tsx |
| 85 | Kept can't use the microphone | Kept не может использовать микрофон | assistant/composer.tsx |
| 86 | Kind | Вид | assistant/confirm-card.tsx |
| 87 | Lend | Одолжить | assistant/confirm-card.tsx |
| 88 | Lent to | Кому одолжено | assistant/confirm-card.tsx |
| 89 | Listening… tap the mic again to stop. | Слушаю… Нажмите на микрофон ещё раз, чтобы остановить. | assistant/composer.tsx |
| 90 | Load more | Загрузить ещё | assistant/threads-list.tsx |
| 91 | Loading your threads | Загрузка бесед | assistant/threads-list.tsx |
| 92 | Location | Локация | assistant/confirm-card.tsx |
| 93 | Log fill-up | Записать заправку | assistant/confirm-card.tsx |
| 94 | Log reading | Записать показание | assistant/confirm-card.tsx |
| 95 | Log service | Записать обслуживание | assistant/confirm-card.tsx |
| 96 | Looked in {where} | Просмотрено: {where} | assistant/answer.tsx |
| 97 | Looked it up | Найдено | assistant/answer.tsx |
| 98 | Looked through the paperwork | Просмотрены документы | assistant/answer.tsx |
| 99 | Looked through the paperwork in {where} | Просмотрены документы: {where} | assistant/answer.tsx |
| 100 | Looking… | Ищу… | assistant/answer.tsx |
| 101 | Manual | Инструкция | assistant/confirm-card.tsx |
| 102 | Mark done | Отметить выполненным | assistant/confirm-card.tsx |
| 103 | Model | Модель | assistant/confirm-card.tsx |
| 104 | Months | Срок (мес.) | assistant/confirm-card.tsx |
| 105 | Mounted | Крепление | assistant/confirm-card.tsx |
| 106 | Move | Переместить | assistant/confirm-card.tsx |
| 107 | Moved {0} | Перемещено: {0} | assistant/confirm-card.tsx |
| 108 | Moved {0} to {where} | Перемещено: {0} → {where} | assistant/confirm-card.tsx |
| 109 | Name | Название | assistant/confirm-card.tsx |
| 110 | Needs a connection | Нужен интернет | assistant/confirm-card.tsx |
| 111 | New place | Новое место | assistant/confirm-card.tsx |
| 112 | New thread | Новая беседа | assistant/panel.tsx |
| 113 | No | Нет | assistant/confirm-card.tsx |
| 114 | No threads yet | Бесед пока нет | assistant/threads-list.tsx |
| 115 | None | Нет | assistant/confirm-card.tsx |
| 116 | Not placed yet | Пока без места | assistant/confirm-card.tsx |
| 117 | Not saved | Не сохранено | assistant/confirm-card.tsx |
| 118 | not set | не задано | assistant/confirm-card.tsx |
| 119 | Notes | Заметки | assistant/confirm-card.tsx |
| 120 | Nothing | Ничего | assistant/confirm-card.tsx |
| 121 | Nothing matches. Try fewer words. | Ничего не найдено. Попробуйте меньше слов. | assistant/threads-list.tsx |
| 122 | Nothing was changed | Ничего не изменено | assistant/confirm-card.tsx |
| 123 | Now | Сейчас | assistant/confirm-card.tsx |
| 124 | Numbered from | Нумерация | assistant/confirm-card.tsx |
| 125 | Off in this location | Выключено в этой локации | assistant/conversation.tsx |
| 126 | On the floor | На полу | assistant/confirm-card.tsx |
| 127 | On the receipt | В чеке | assistant/confirm-card.tsx |
| 128 | On the wall | На стене | assistant/confirm-card.tsx |
| 129 | One down | На шаг ниже | assistant/confirm-card.tsx |
| 130 | One up | На шаг выше | assistant/confirm-card.tsx |
| 131 | Only ticked rows are saved | Сохраняются только отмеченные строки | assistant/confirm-card.tsx |
| 132 | Open claim | Открыть обращение | assistant/confirm-card.tsx |
| 133 | Order | Порядок | assistant/confirm-card.tsx |
| 134 | Outside | Снаружи | assistant/confirm-card.tsx |
| 135 | Page context: | Контекст страницы: | assistant/context-chip.tsx |
| 136 | Place | Место | assistant/confirm-card.tsx |
| 137 | Places | Места | assistant/confirm-card.tsx |
| 138 | Price | Цена | assistant/confirm-card.tsx |
| 139 | Private to you. Deleted after {days} days without a new question. | Видно только вам. Удаляется, если {days} дн. нет новых вопросов. | assistant/threads-list.tsx |
| 140 | Provider | Провайдер | assistant/confirm-card.tsx |
| 141 | Purchase notes | Заметки о покупке | assistant/confirm-card.tsx |
| 142 | Put all in… | Положить всё в… | assistant/confirm-card.tsx |
| 143 | Rack units | Юниты | assistant/confirm-card.tsx |
| 144 | Rack width | Ширина стойки | assistant/confirm-card.tsx |
| 145 | Reading | Показание | assistant/confirm-card.tsx |
| 146 | Rear, half depth | Сзади, на полглубины | assistant/confirm-card.tsx |
| 147 | Reference | Номер | assistant/confirm-card.tsx |
| 148 | Remove page context | Убрать контекст страницы | assistant/context-chip.tsx |
| 149 | Removed: you no longer have access to this | Убрано: у вас больше нет доступа | assistant/answer.tsx |
| 150 | Renumber | Перенумеровать | assistant/confirm-card.tsx |
| 151 | Return | Вернуть | assistant/confirm-card.tsx |
| 152 | Sample answers in this demo: no AI is asked. | В демо ответы примерные: ИИ не используется. | assistant/conversation.tsx |
| 153 | Saved | Сохранено | assistant/confirm-card.tsx |
| 154 | Say or type a list, like “in the garage I have a drill, a ladder and two paint cans”, and add them all with one Confirm. | Продиктуйте или введите список, например «в гараже у меня дрель, лестница и две банки краски», и добавьте всё одним нажатием «Подтвердить». | assistant/conversation.tsx |
| 155 | Search your threads | Поиск по беседам | assistant/threads-list.tsx |
| 156 | Seen it | Видели | assistant/confirm-card.tsx |
| 157 | Send | Отправить | assistant/composer.tsx |
| 158 | Serial number | Серийный номер | assistant/confirm-card.tsx |
| 159 | Shop | Магазин | assistant/confirm-card.tsx |
| 160 | Size | Размер | assistant/confirm-card.tsx |
| 161 | Size on the map | Размер на плане | assistant/confirm-card.tsx |
| 162 | Snooze | Отложить | assistant/confirm-card.tsx |
| 163 | Some changes couldn't be saved. Ask again. | Некоторые изменения не удалось сохранить. Спросите снова. | assistant/confirm-card.tsx |
| 164 | Something Kept can't name | Что-то, что Kept не может назвать | assistant/confirm-card.tsx |
| 165 | Status | Статус | assistant/confirm-card.tsx |
| 166 | Stop dictation | Остановить диктовку | assistant/composer.tsx |
| 167 | Stopped | Остановлено | assistant/thread.tsx |
| 168 | Tags | Теги | assistant/confirm-card.tsx |
| 169 | Taken back by | Кто забрал | assistant/confirm-card.tsx |
| 170 | The assistant couldn't finish this answer. Ask again. | Помощник не смог закончить ответ. Спросите снова. | assistant/thread.tsx |
| 171 | The assistant is still answering here. Wait for it, or cancel it. | Помощник ещё отвечает. Дождитесь ответа или отмените его. | assistant/conversation.tsx |
| 172 | The bottom | Снизу | assistant/confirm-card.tsx |
| 173 | The top | Сверху | assistant/confirm-card.tsx |
| 174 | Things in this answer | Вещи в этом ответе | assistant/answer.tsx |
| 175 | Thinking… | Думаю… | assistant/thread.tsx |
| 176 | This question is more than your AI plan allows in one minute. Choose a model with a higher limit in Settings → AI, or a paid plan. | Этот вопрос больше, чем ваш тариф ИИ позволяет за минуту. Выберите модель с более высоким лимитом в «Настройки → ИИ» или платный тариф. | assistant/thread.tsx |
| 177 | This thread is private to you | Эту беседу видите только вы | assistant/conversation.tsx |
| 178 | Thread deleted | Беседа удалена | assistant/threads-list.tsx |
| 179 | Threads | Беседы | assistant/panel.tsx |
| 180 | Time left to confirm | Время на подтверждение | assistant/confirm-card.tsx |
| 181 | to | на | assistant/confirm-card.tsx |
| 182 | To | До | assistant/confirm-card.tsx |
| 183 | Top to the left | Верх влево | assistant/confirm-card.tsx |
| 184 | Top to the right | Верх вправо | assistant/confirm-card.tsx |
| 185 | Total | Итого | assistant/confirm-card.tsx |
| 186 | Turn | Повернуть | assistant/confirm-card.tsx |
| 187 | Turn into a box | Сделать коробкой | assistant/confirm-card.tsx |
| 188 | Turn places into boxes | Сделать места коробками | assistant/confirm-card.tsx |
| 189 | Type | Тип | assistant/confirm-card.tsx |
| 190 | Undo it from Activity for 7 days | Отменить можно в журнале в течение 7 дней | assistant/confirm-card.tsx |
| 191 | Unplaced | Без места | assistant/confirm-card.tsx |
| 192 | Until | До | assistant/confirm-card.tsx |
| 193 | Untitled draft | Черновик без названия | assistant/answer.tsx |
| 194 | Update claim | Обновить обращение | assistant/confirm-card.tsx |
| 195 | Viewers can ask; changes need an admin | Наблюдатели могут спрашивать, а для изменений нужен администратор | assistant/conversation.tsx |
| 196 | Waiting for <0>{provider}</0> | Ждём ответа: <0>{provider}</0> | assistant/thread.tsx |
| 197 | Waiting for <0>{provider}</0>, about {secs} s | Ждём ответа: <0>{provider}</0>, около {secs} с | assistant/thread.tsx |
| 198 | When you asked | Когда вы спросили | assistant/confirm-card.tsx |
| 199 | Where | Где | assistant/confirm-card.tsx |
| 200 | Work | Работы | assistant/confirm-card.tsx |
| 201 | Yes | Да | assistant/confirm-card.tsx |
| 202 | You have no AI of your own to answer here. Ask from a location's page, where its AI answers. | У вас нет своего ИИ, чтобы отвечать здесь. Спросите со страницы локации — там ответит её ИИ. | assistant/conversation.tsx |
| 203 | Your questions and their answers are kept here, private to you. | Ваши вопросы и ответы хранятся здесь, и видите их только вы. | assistant/threads-list.tsx |
| 204 | Your threads | Ваши беседы | assistant/threads-list.tsx |
| 205 | {0} of {1} backup codes left | Осталось резервных кодов: {0} из {1} | components/sign-in-security.household.tsx |
| 206 | {0}, asks for two-factor | {0}, нужна 2FA | components/app-shell.tsx |
| 207 | {0}: asks for two-factor | {0}: нужна 2FA | components/app-shell.tsx |
| 208 | {label} is on in {0} | {label} включено в локации {0} | components/module-turn-on.tsx |
| 209 | {n, plural, one {# person} other {# people}} | {n, plural, one {# человек} few {# человека} many {# человек} other {# человека}} | components/counts.tsx |
| 210 | {n, plural, one {# thing} other {# things}} | {n, plural, one {# вещь} few {# вещи} many {# вещей} other {# вещи}} | components/counts.tsx |
| 211 | {name}, Location settings | {name}, настройки локации | components/location-settings.tsx |
| 212 | {unexplained, plural, one {# change needs a look} other {# changes need a look}} | {unexplained, plural, one {# изменение требует внимания} few {# изменения требуют внимания} many {# изменений требуют внимания} other {# изменения требуют внимания}} | components/sync-status.tsx |
| 213 | {unread, plural, one {# unread notification} other {# unread notifications}} | {unread, plural, one {# непрочитанное уведомление} few {# непрочитанных уведомления} many {# непрочитанных уведомлений} other {# непрочитанного уведомления}} | components/notification-bell.tsx |
| 214 | {unsynced, plural, one {# capture hasn't synced. Signing out deletes it.} other {# captures haven't synced. Signing out deletes them.}} | {unsynced, plural, one {# добавление не синхронизировано. Выход удалит его.} few {# добавления не синхронизированы. Выход удалит их.} many {# добавлений не синхронизировано. Выход удалит их.} other {# добавления не синхронизированы. Выход удалит их.}} | components/sign-out.tsx |
| 215 | {where} already has the code {code}, on {holder}. Change or remove it on one of them, then move again. | {where}: код {code} уже занят ({holder}). Измените или уберите его у одного из них и переместите снова. | components/page.tsx |
| 216 | {where} already has the code {code}. Change or remove it on one of them, then move again. | {where}: код {code} уже занят. Измените или уберите его у одного из них и переместите снова. | components/page.tsx |
| 217 | <0>{name}</0> asks for two-factor | <0>{name}</0>: нужна двухфакторная аутентификация | components/two-factor-hidden.tsx |
| 218 | <0>{personal}</0> is showing because it's your only location. It hides again when you have another. | <0>{personal}</0> показана, потому что это ваша единственная локация. Она снова скроется, когда появится другая. | components/hide-personal.tsx |
| 219 | <0>{personal}</0> is your only location, so it stays. Add or join another first. | <0>{personal}</0> — ваша единственная локация, поэтому она остаётся. Сначала добавьте другую или присоединитесь к ней. | components/hide-personal.tsx |
| 220 | <0>{personal}</0>, your profile and preferences, as one file. | <0>{personal}</0>, ваш профиль и настройки — одним файлом. | components/delete-account.tsx |
| 221 | <0>{who}</0> hasn't confirmed your email address, so Kept can't use it. Confirm it there, then try again. | <0>{who}</0> не подтверждает ваш адрес почты, поэтому Kept не может его использовать. Подтвердите его там и попробуйте снова. | components/oidc-sign-in.tsx |
| 222 | 6-digit code | 6-значный код | components/totp-setup.tsx |
| 223 | A change couldn't apply: <0>{name}</0> was moved by <1>{by}</1>. | Изменение не применено: <0>{name}</0> уже перемещено (<1>{by}</1>). | components/sync-status.tsx |
| 224 | A change couldn't apply: <0>{name}</0> was removed by <1>{by}</1>. | Изменение не применено: <0>{name}</0> уже удалено (<1>{by}</1>). | components/sync-status.tsx |
| 225 | A change couldn't apply: <0>{name}</0> was trashed by <1>{by}</1>. | Изменение не применено: <0>{name}</0> уже в корзине (<1>{by}</1>). | components/sync-status.tsx |
| 226 | A location always needs an owner. Transfer it first. | У локации всегда должен быть владелец. Сначала передайте её. | components/page.tsx |
| 227 | A location you belong to asks for two-factor. Add a passkey first, then turn the authenticator app off. | Одна из ваших локаций требует двухфакторную аутентификацию. Сначала добавьте ключ доступа, затем выключите приложение-аутентификатор. | components/page.tsx |
| 228 | A location you belong to asks for two-factor. Turn on the authenticator app before removing your last passkey. | Одна из ваших локаций требует двухфакторную аутентификацию. Включите приложение-аутентификатор, прежде чем удалять последний ключ доступа. | components/sign-in-security.household.tsx |
| 229 | Activity | Журнал | components/app-shell.tsx |
| 230 | Add a passkey | Добавить ключ доступа | components/sign-in-security.household.tsx |
| 231 | Adding a passkey needs a sign-in in the last ten minutes. | Для ключа доступа нужен вход за последние десять минут. | components/sign-in-security.household.tsx |
| 232 | [settings section] Admin | Администрирование | components/settings-tabs.tsx |
| 233 | All highlights | Все новинки | components/whats-new-card.tsx |
| 234 | Allow private addresses in Admin → Settings | Разрешить частные адреса: «Администрирование → Настройки» | components/private-address-link.tsx |
| 235 | Also since <0>{from}</0>: | Также с <0>{from}</0>: | components/whats-new-card.tsx |
| 236 | Always beside | Всегда сбоку | components/display-prefs.tsx |
| 237 | Ask {who} to turn it on. | Включить может {who}. | components/module-turn-on.tsx |
| 238 | Ask an admin of {name} if something here should change. | Если здесь что-то нужно изменить, обратитесь к администратору локации {name}. | components/location-settings.tsx |
| 239 | Ask an admin of this location to turn it on. | Попросите администратора этой локации включить это. | components/module-turn-on.tsx |
| 240 | Asks for two-factor: set it up to open it | Нужна 2FA: настройте её, чтобы открыть | components/two-factor-hidden.tsx |
| 241 | Authenticator app | Приложение-аутентификатор | components/sign-in-security.household.tsx |
| 242 | Automatic ({name}) | Автоматически ({name}) | components/regions.tsx |
| 243 | Back to Home | На главную | components/coming-later.tsx |
| 244 | Backup codes | Резервные коды | components/totp-setup.tsx |
| 245 | Beside the page from 1280 px, inside it on a narrower window. Phones always show it inside the page. | Сбоку от страницы от 1280 px, внутри неё — в более узком окне. На телефонах всегда внутри страницы. | components/display-prefs.tsx |
| 246 | Box checks | Проверка коробок | components/app-shell.tsx |
| 247 | Can't scan it? | Не сканируется? | components/totp-setup.tsx |
| 248 | Capture | Добавление | components/app-shell.tsx |
| 249 | Centered | По центру | components/display-prefs.tsx |
| 250 | Change email | Изменить почту | components/change-email.tsx |
| 251 | Change your email | Изменить почту | components/change-email.tsx |
| 252 | Checking your account… | Проверяем аккаунт… | components/delete-account.tsx |
| 253 | CLI guide | Справка по CLI | components/setup-code-help.tsx |
| 254 | Collapse places | Свернуть места | components/page-aside.tsx |
| 255 | Collapse sidebar | Свернуть боковую панель | components/app-shell.tsx |
| 256 | Coming soon | Скоро | components/app-shell.tsx |
| 257 | Confirm it's you. Signed in with a passkey only? Sign out and back in, then change your email within 10 minutes. | Подтвердите, что это вы. Вошли только с ключом доступа? Выйдите и войдите снова, затем измените почту в течение 10 минут. | components/change-email.tsx |
| 258 | Confirm your email address first | Сначала подтвердите адрес почты | components/confirm-address-first.tsx |
| 259 | Confirm your second factor to continue. | Подтвердите второй фактор, чтобы продолжить. | components/page.tsx |
| 260 | Connections | Подключения | components/settings-tabs.tsx |
| 261 | Consumables | Расходники | components/app-shell.tsx |
| 262 | Content width | Ширина содержимого | components/display-prefs.tsx |
| 263 | Copy all codes | Скопировать все коды | components/totp-setup.tsx |
| 264 | Copy key | Скопировать ключ | components/totp-setup.tsx |
| 265 | Couldn't change the region | Не удалось изменить регион | components/display-prefs.tsx |
| 266 | Couldn't change the units | Не удалось изменить единицы | components/display-prefs.tsx |
| 267 | Couldn't load this | Не удалось загрузить | components/page.tsx |
| 268 | Couldn't read where you are. Try again, or type it. | Не удалось определить, где вы. Попробуйте снова или введите вручную. | components/location-position.tsx |
| 269 | Counts | Подсчёты | components/app-shell.tsx |
| 270 | Dark | Тёмная | components/display-prefs.tsx |
| 271 | Date format | Формат даты | components/display-prefs.tsx |
| 272 | [date format] Default | По умолчанию | components/display-prefs.tsx |
| 273 | Default leaves the year off this year’s dates. Purchase and warranty dates always show it. | По умолчанию у дат этого года год не показывается. В датах покупки и гарантии он виден всегда. | components/display-prefs.tsx |
| 274 | Delete my account | Удалить мой аккаунт | components/delete-account.tsx |
| 275 | Delete your account | Удалить аккаунт | components/delete-account.tsx |
| 276 | Delete… | Удалить… | components/delete-account.tsx |
| 277 | Digits in Arabic | Цифры в арабском | components/display-prefs.tsx |
| 278 | Docker | Docker | components/setup-code-help.tsx |
| 279 | Docker Compose | Docker Compose | components/setup-code-help.tsx |
