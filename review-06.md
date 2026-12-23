# Batch 06 review (src/components/connections … src/components/documents)

Edit `tr-06.txt` (index|Russian), then `node .tmp/ru/tr2out.mjs 06 && node .tmp/ru/po.mjs merge 06`.

| # | English | Russian | File |
|---|---|---|---|
| 0 | {label}: {plain} | {label}: {plain} | components/connections/revoke.tsx |
| 1 | {name} can't reach your Kept any more | {name} больше не может обращаться к вашему Kept | components/connections/revoke.tsx |
| 2 | {scope}, <0>{where}</0>, allowed {granted}, not used yet | {scope}, <0>{where}</0>, разрешено {granted}, ещё не использовалось | components/connections/oauth-apps.tsx |
| 3 | {scope}, <0>{where}</0>, allowed {granted}, used {used} | {scope}, <0>{where}</0>, разрешено {granted}, использовалось {used} | components/connections/oauth-apps.tsx |
| 4 | {scope}, <0>{where}</0>, expires {expires} | {scope}, <0>{where}</0>, истекает {expires} | components/connections/token-create.tsx |
| 5 | {scope}, <0>{where}</0>, no expiry | {scope}, <0>{where}</0>, бессрочно | components/connections/token-create.tsx |
| 6 | {scope}, <0>{where}</0>, not used yet | {scope}, <0>{where}</0>, ещё не использовался | components/connections/tokens.tsx |
| 7 | {scope}, <0>{where}</0>, used {used} | {scope}, <0>{where}</0>, использовался {used} | components/connections/tokens.tsx |
| 8 | A token lets an app such as Claude Desktop, or a Shortcut on your phone, find and add your things. Make one for each app, limited to the locations it needs. | Токен позволяет приложению, например Claude Desktop или быстрой команде на телефоне, находить и добавлять ваши вещи. Сделайте отдельный токен для каждого приложения, только для нужных ему локаций. | components/connections/tokens.tsx |
| 9 | A token starts with one location. Add another only if the app needs both. | Токен начинается с одной локации. Добавляйте другую, только если приложению нужны обе. | components/connections/token-create.tsx |
| 10 | A token that can change things in <0>{picks}</0> lets an app move things between them, so people in one could see what came from the other. Make one token per location unless you mean that. | Токен, который может менять вещи в локациях <0>{picks}</0>, позволяет приложению перемещать вещи между ними, и люди в одной смогут увидеть то, что пришло из другой. Если вы этого не хотите, делайте по токену на локацию. | components/connections/token-create.tsx |
| 11 | Add <0>Get Contents of URL</0> with this address, and set its method to POST: | Добавьте действие <0>Получить содержимое URL</0> с этим адресом и задайте метод POST: | components/connections/shortcut-recipe.tsx |
| 12 | Add your car to Kept with an odometer reading first; its address appears here then. | Сначала добавьте машину в Kept с показанием одометра; тогда здесь появится её адрес. | components/connections/shortcut-recipe.tsx |
| 13 | Allow | Разрешить | components/connections/home-assistant.tsx |
| 14 | Any MCP client | Любой MCP-клиент | components/connections/client-configs.tsx |
| 15 | Anyone who can open the Shortcut on your phone can log readings in that location. If the phone is lost, revoke the token in Settings → Connections. | Любой, кто может открыть быструю команду на вашем телефоне, может записывать показания в этой локации. Если телефон потерян, отзовите токен в «Настройки → Подключения». | components/connections/shortcut-recipe.tsx |
| 16 | Apps using it stop working at once. Changes it made stay, and can still be undone for 7 days. | Приложения, которые его используют, сразу перестанут работать. Сделанные им изменения останутся, и их можно отменить в течение 7 дней. | components/connections/tokens.tsx |
| 17 | At most 80 characters. | Не больше 80 символов. | components/connections/token-create.tsx |
| 18 | Back | Назад | components/connections/token-create.tsx |
| 19 | by kind | по типу | components/connections/tokens.tsx |
| 20 | Car | Машина | components/connections/shortcut-recipe.tsx |
| 21 | Claude Desktop | Claude Desktop | components/connections/client-configs.tsx |
| 22 | Code <0>{code}</0>. Check that Home Assistant shows the same. | Код <0>{code}</0>. Убедитесь, что Home Assistant показывает такой же. | components/connections/home-assistant.tsx |
| 23 | Connect an app | Подключить приложение | components/connections/client-configs.tsx |
| 24 | Connect Home Assistant | Подключить Home Assistant | components/connections/token-create.tsx |
| 25 | Connected apps | Подключённые приложения | components/connections/tokens.tsx |
| 26 | Connected apps (OAuth) | Подключённые приложения (OAuth) | components/connections/tokens.tsx |
| 27 | Copy address | Скопировать адрес | components/connections/client-configs.tsx |
| 28 | Copy header | Скопировать заголовок | components/connections/client-configs.tsx |
| 29 | Copy it now. You won't see this again: Kept keeps only a fingerprint of it. | Скопируйте его сейчас. Больше вы его не увидите: Kept хранит только его отпечаток. | components/connections/token-create.tsx |
| 30 | Couldn't share | Не удалось поделиться | components/connections/token-create.tsx |
| 31 | Decline | Отклонить | components/connections/home-assistant.tsx |
| 32 | Declined. Home Assistant gets nothing. | Отклонено. Home Assistant ничего не получит. | components/connections/home-assistant.tsx |
| 33 | Different people use these locations | Этими локациями пользуются разные люди | components/connections/token-create.tsx |
| 34 | Disconnect {appName}? | Отключить {appName}? | components/connections/oauth-apps.tsx |
| 35 | Disconnected by the app | Отключено приложением | components/connections/words.tsx |
| 36 | Ended: the account was reclaimed | Завершено: аккаунт возвращён владельцу | components/connections/words.tsx |
| 37 | Ended: you left the location | Завершено: вы покинули локацию | components/connections/words.tsx |
| 38 | Ended: your role changed | Завершено: ваша роль изменилась | components/connections/words.tsx |
| 39 | Every token and app | Все токены и приложения | components/connections/recent-changes.tsx |
| 40 | Expired | Истёк | components/connections/words.tsx |
| 41 | Expires {expires} | Истекает {expires} | components/connections/tokens.tsx |
| 42 | Find things and add, move or change them. Never delete or see secret fields. | Находить вещи и добавлять, перемещать или менять их. Никогда не удалять и не видеть секретные поля. | components/connections/words.tsx |
| 43 | Find things and read what's recorded. No changes, no secret fields. | Находить вещи и читать записанное. Без изменений и без секретных полей. | components/connections/words.tsx |
| 44 | Home Assistant | Home Assistant | components/connections/home-assistant.tsx |
| 45 | Home Assistant asks to connect | Home Assistant просит подключиться | components/connections/home-assistant.tsx |
| 46 | Home Assistant finishes setting up on its own. The token is listed here as Home Assistant. | Home Assistant завершит настройку сам. Токен будет указан здесь как Home Assistant. | components/connections/token-create.tsx |
| 47 | Home Assistant is connected | Home Assistant подключён | components/connections/token-create.tsx |
| 48 | Home Assistant reads Kept as you, in the locations you pick, and gets its token by itself: there is nothing to copy. Revoke it here any time. | Home Assistant читает Kept от вашего имени в выбранных вами локациях и получает токен сам: копировать ничего не нужно. Отозвать его можно здесь в любой момент. | components/connections/token-create.tsx |
| 49 | In Settings → Connections, make a token that can read and change, for the car's location only. Copy it. | В «Настройки → Подключения» сделайте токен, который может читать и менять, только для локации машины. Скопируйте его. | components/connections/shortcut-recipe.tsx |
| 50 | In the app, add an MCP server (it may be called a connector or an integration) with this address, and send the token in this header. | В приложении добавьте MCP-сервер (он может называться коннектором или интеграцией) с этим адресом и передавайте токен в этом заголовке. | components/connections/client-configs.tsx |
| 51 | In the Shortcuts app, make a new Shortcut. Add <0>Ask for Input</0>, set to Number, with the prompt "Odometer". | В приложении «Быстрые команды» создайте новую команду. Добавьте <0>Запросить ввод</0> с типом «Число» и подсказкой «Одометр». | components/connections/shortcut-recipe.tsx |
| 52 | It stops reaching your Kept at once. To use it again, connect it again from the app. | Он сразу перестанет обращаться к вашему Kept. Чтобы снова им пользоваться, подключите его заново из приложения. | components/connections/oauth-apps.tsx |
| 53 | Leave empty to keep it until you revoke it. | Оставьте пустым, чтобы токен действовал, пока вы его не отзовёте. | components/connections/token-create.tsx |
| 54 | Loading changes | Загрузка изменений | components/connections/recent-changes.tsx |
| 55 | Log your odometer from an iPhone Shortcut | Записывайте одометр быстрой командой на iPhone | components/connections/shortcut-recipe.tsx |
| 56 | Made by | Кем сделано | components/connections/recent-changes.tsx |
| 57 | Make it for all of them | Сделать для всех | components/connections/token-create.tsx |
| 58 | Make token | Сделать токен | components/connections/token-create.tsx |
| 59 | Name it after where you'll use it. | Назовите по месту, где будете его использовать. | components/connections/token-create.tsx |
| 60 | New token | Новый токен | components/connections/token-create.tsx |
| 61 | No changes by connections | Подключения ничего не меняли | components/connections/recent-changes.tsx |
| 62 | No tokens yet | Токенов пока нет | components/connections/tokens.tsx |
| 63 | On a home network without HTTPS, the person who runs this Kept can make one on the server: kept admin token create. | В домашней сети без HTTPS тот, кто управляет этим Kept, может сделать токен на сервере: kept admin token create. | components/connections/token-create.tsx |
| 64 | Open Connections | Открыть «Подключения» | components/connections/shortcut-recipe.tsx |
| 65 | Open the thing | Открыть вещь | components/connections/recent-changes.tsx |
| 66 | Paste your token in place of the angle brackets and what's between them. | Вставьте свой токен вместо угловых скобок и того, что между ними. | components/connections/shortcut-recipe.tsx |
| 67 | Personal tokens | Личные токены | components/connections/tokens.tsx |
| 68 | Pick at least one location. | Выберите хотя бы одну локацию. | components/connections/token-create.tsx |
| 69 | Read and change | Чтение и изменение | components/connections/words.tsx |
| 70 | Read only | Только чтение | components/connections/words.tsx |
| 71 | Read only: you're a viewer in <0>{0}</0>, and a token can't do more than you can. | Только чтение: вы наблюдатель в локации <0>{0}</0>, а токен не может больше, чем вы. | components/connections/token-create.tsx |
| 72 | Recent changes by connections | Последние изменения через подключения | components/connections/recent-changes.tsx |
| 73 | Revoke | Отозвать | components/connections/oauth-apps.tsx |
| 74 | Revoke {name}? | Отозвать {name}? | components/connections/tokens.tsx |
| 75 | Revoked | Отозван | components/connections/words.tsx |
| 76 | Revoked by an admin | Отозван администратором | components/connections/words.tsx |
| 77 | Revoked or expired | Отозванные или истёкшие | components/connections/tokens.tsx |
| 78 | Search by name | Поиск по названию | components/connections/tokens.tsx |
| 79 | Search tokens and apps | Поиск токенов и приложений | components/connections/tokens.tsx |
| 80 | Server address | Адрес сервера | components/connections/client-configs.tsx |
| 81 | Set Request Body to JSON with two text fields: <0>value</0>, the number you typed, and <1>takenAt</1>, the Current Date formatted as ISO 8601 with the time. | В поле «Тело запроса» выберите JSON с двумя текстовыми полями: <0>value</0> — введённое число и <1>takenAt</1> — «Текущая дата» в формате ISO 8601 со временем. | components/connections/shortcut-recipe.tsx |
| 82 | Tap the Shortcut at the pump or in the car park, type the odometer, and the reading is in Kept, with undo, as if you'd logged it here. | Нажмите быструю команду на заправке или на парковке, введите одометр — и показание уже в Kept, с возможностью отмены, как если бы вы записали его здесь. | components/connections/shortcut-recipe.tsx |
| 83 | The token lives in the Shortcut | Токен хранится в быстрой команде | components/connections/shortcut-recipe.tsx |
| 84 | This request has ended. Start again from Home Assistant. | Этот запрос завершён. Начните заново из Home Assistant. | components/connections/home-assistant.tsx |
| 85 | Tokens and connected apps | Токены и подключённые приложения | components/connections/tokens.tsx |
| 86 | Under Headers, add these two: | В разделе «Заголовки» добавьте эти два: | components/connections/shortcut-recipe.tsx |
| 87 | Undo for 7 days | Отменить можно в течение 7 дней | components/connections/recent-changes.tsx |
| 88 | What it can do | Что он может | components/connections/token-create.tsx |
| 89 | When an app changes something with one of your tokens, it's listed here. | Когда приложение меняет что-то с помощью одного из ваших токенов, это появляется здесь. | components/connections/recent-changes.tsx |
| 90 | Where you'll use it: "Claude Desktop, my laptop", "Shortcuts on my iPhone". | Где вы будете его использовать: «Claude Desktop, мой ноутбук», «Быстрые команды на iPhone». | components/connections/token-create.tsx |
| 91 | Working | Работает | components/connections/tokens.tsx |
| 92 | You're a viewer here | Здесь вы наблюдатель | components/connections/token-create.tsx |
| 93 | Your new token | Ваш новый токен | components/connections/token-create.tsx |
| 94 | {quantity, plural, one {# left} other {# left}} | {quantity, plural, one {Осталось: #} few {Осталось: #} many {Осталось: #} other {Осталось: #}} | components/consumables/stock.household.tsx |
| 95 | A number above 0, or empty for no minimum. | Число больше 0 или пусто, если минимума нет. | components/consumables/stock.household.tsx |
| 96 | A number, 0 or more. | Число, 0 или больше. | components/consumables/stock.household.tsx |
| 97 | Adjust | Изменить | components/consumables/stock-list.tsx |
| 98 | Adjust {0} | Изменить: {0} | components/consumables/stock.household.tsx |
| 99 | Adjust {name} | Изменить: {name} | components/consumables/stock-list.tsx |
| 100 | Adjusted {0} | Изменено: {0} | components/consumables/stock.household.tsx |
| 101 | An owner or admin turns it on in the location's settings, under What to track. | Владелец или администратор включает это в настройках локации, в разделе «Что отслеживать». | components/consumables/stock-list.tsx |
| 102 | Ask an owner or admin of this location to turn it on. | Попросите владельца или администратора этой локации включить это. | components/consumables/stock-list.tsx |
| 103 | Below this it's listed as low. Empty for no minimum. | Ниже этого значения запас считается низким. Пусто — без минимума. | components/consumables/stock.household.tsx |
| 104 | by stock | по запасу | components/consumables/stock-list.tsx |
| 105 | Enough | Достаточно | components/consumables/stock-list.tsx |
| 106 | How many are left | Сколько осталось | components/consumables/stock.household.tsx |
| 107 | keep at least {minText} | держать не меньше {minText} | components/consumables/stock.household.tsx |
| 108 | Low | Мало | components/consumables/stock-list.tsx |
| 109 | Low or enough | Мало или достаточно | components/consumables/stock-list.tsx |
| 110 | No minimum. Set one and Kept lists it as low when fewer are left. | Минимума нет. Задайте его, и Kept покажет запас как низкий, когда останется меньше. | components/consumables/stock.household.tsx |
| 111 | Nothing to keep stocked yet | Пока нечего пополнять | components/consumables/stock-list.tsx |
| 112 | On a thing you run out of, such as batteries or filters, set "Keep at least", and it shows here, low first. | У вещи, которая заканчивается, например батареек или фильтров, задайте «Держать не меньше», и она появится здесь, сначала те, которых мало. | components/consumables/stock-list.tsx |
| 113 | Search consumables | Поиск расходников | components/consumables/stock-list.tsx |
| 114 | Set a minimum | Задать минимум | components/consumables/stock.household.tsx |
| 115 | Things you run out of is off in this location | Расходники выключены в этой локации | components/consumables/stock-list.tsx |
| 116 | Things you run out of is off in your locations | Расходники выключены в ваших локациях | components/consumables/stock-list.tsx |
| 117 | Turn it on under What to track to keep a minimum of things you use up. | Включите их в разделе «Что отслеживать», чтобы держать минимальный запас того, что расходуется. | components/consumables/stock-list.tsx |
| 118 | Turn on | Включить | components/consumables/stock-list.tsx |
| 119 | {0, plural, one {# found again} other {# found again}} | {0, plural, one {Нашлось снова: #} few {Нашлось снова: #} many {Нашлось снова: #} other {Нашлось снова: #}} | components/counts/count-page.tsx |
| 120 | {0, plural, one {# new thing} other {# new things}} | {0, plural, one {# новая вещь} few {# новые вещи} many {# новых вещей} other {# новой вещи}} | components/counts/count-page.tsx |
| 121 | {0, plural, one {# newly missing} other {# newly missing}} | {0, plural, one {Новых пропаж: #} few {Новых пропаж: #} many {Новых пропаж: #} other {Новых пропаж: #}} | components/counts/count-page.tsx |
| 122 | {a} of {b} found | Найдено {a} из {b} | components/counts/box-check-page.tsx |
| 123 | {found} of {of} | {found} из {of} | components/counts/box-check-page.tsx |
| 124 | {minutes, plural, one {# minute} other {# minutes}} | {minutes, plural, one {# минута} few {# минуты} many {# минут} other {# минуты}} | components/counts/count-page.tsx |
| 125 | {missing, plural, one {# missing} other {# missing}} | {missing, plural, one {Не хватает: #} few {Не хватает: #} many {Не хватает: #} other {Не хватает: #}} | components/counts/counts-list.tsx |
| 126 | {months, plural, one {Counted every month} other {Counted every # months}} | {months, plural, =1 {Подсчёт каждый месяц} one {Подсчёт каждый # месяц} few {Подсчёт каждые # месяца} many {Подсчёт каждые # месяцев} other {Подсчёт каждые # месяца}} | components/counts/count-regularly.tsx |
| 127 | A reminder to count {name} every few months | Напоминание пересчитывать {name} раз в несколько месяцев | components/counts/count-regularly.tsx |
| 128 | A whole number of months, {min} to {max}. | Целое число месяцев, от {min} до {max}. | components/counts/count-regularly.tsx |
| 129 | An owner or admin turns them on in a location's What to track. | Владелец или администратор включает их в разделе «Что отслеживать» локации. | components/counts/count-page.tsx |
| 130 | Box check | Проверка коробки | components/counts/box-check-page.tsx |
| 131 | Box check of {name} | Проверка коробки: {name} | components/counts/box-check-page.tsx |
| 132 | by <0>{0}</0> | автор: <0>{0}</0> | components/counts/box-check-page.tsx |
| 133 | by month | по месяцам | components/counts/counts-list.tsx |
| 134 | by person | по людям | components/counts/counts-list.tsx |
| 135 | by place | по местам | components/counts/counts-list.tsx |
| 136 | Couldn't save it | Не удалось сохранить | components/counts/count-regularly.tsx |
| 137 | Couldn't stop it | Не удалось остановить | components/counts/count-regularly.tsx |
| 138 | Count | Подсчёт | components/counts/count-page.tsx |
| 139 | Count {name} | Пересчитать: {name} | components/counts/count-regularly.tsx |
| 140 | Count a place or a box from Scan: every count and box check is kept here, with what was found and what was missing. | Пересчитайте место или коробку из раздела «Сканировать»: каждый подсчёт и каждая проверка коробки хранятся здесь — что нашлось и чего не хватало. | components/counts/counts-list.tsx |
| 141 | Count of {name} | Подсчёт: {name} | components/counts/count-page.tsx |
| 142 | Count regularly | Пересчитывать регулярно | components/counts/count-regularly.tsx |
| 143 | Counted | Пересчитано | components/counts/counts-list.tsx |
| 144 | Counted by <0>{readers}</0> | Кто считал: <0>{readers}</0> | components/counts/count-page.tsx |
| 145 | Counting <0>{name}</0> (and the places inside it) marks it done; you get a reminder a week before it's due. | Подсчёт места <0>{name}</0> (и мест внутри него) отмечает его выполненным; за неделю до срока придёт напоминание. | components/counts/count-regularly.tsx |
| 146 | Counts are off | Подсчёты выключены | components/counts/count-page.tsx |
| 147 | Counts are off here: this lists the box checks. | Подсчёты здесь выключены: показаны проверки коробок. | components/counts/counts-list.tsx |
| 148 | Counts saved before Kept 1.14 didn't record what was missing or elsewhere. | Подсчёты до Kept 1.14 не записывали, чего не хватало и что нашлось в другом месте. | components/counts/count-page.tsx |
| 149 | Done for the planned count <0>{0}</0> | Выполнено для планового подсчёта <0>{0}</0> | components/counts/count-page.tsx |
| 150 | Every how many months | Раз во сколько месяцев | components/counts/count-regularly.tsx |
| 151 | finished by <0>{0}</0> | кто завершил: <0>{0}</0> | components/counts/count-page.tsx |
| 152 | Found elsewhere | Нашлось в другом месте | components/counts/count-page.tsx |
| 153 | Found in it from elsewhere ({0}) | Нашлось в ней из других мест ({0}) | components/counts/box-check-page.tsx |
| 154 | Had missing | С пропажами | components/counts/counts-list.tsx |
| 155 | In the Trash | В корзине | components/counts/count-page.tsx |
| 156 | Lent out | Одолжено | components/counts/count-page.tsx |
| 157 | Marked not here | Отмечено «нет на месте» | components/counts/count-page.tsx |
| 158 | Missing | Не хватает | components/counts/count-page.tsx |
| 159 | Month | Месяц | components/counts/counts-list.tsx |
| 160 | Moved here | Перемещено сюда | components/counts/count-page.tsx |
| 161 | Next count due {next} | Следующий подсчёт: {next} | components/counts/count-regularly.tsx |
| 162 | No counts yet | Подсчётов пока нет | components/counts/counts-list.tsx |
| 163 | Not counted: {0} | Не пересчитано: {0} | components/counts/count-page.tsx |
| 164 | Not here | Нет на месте | components/counts/box-check-page.tsx |
| 165 | now in <0>{now}</0> | теперь в <0>{now}</0> | components/counts/count-page.tsx |
| 166 | Open the box | Открыть коробку | components/counts/box-check-page.tsx |
| 167 | Open the previous count ({0}) | Открыть предыдущий подсчёт ({0}) | components/counts/count-page.tsx |
| 168 | Planned count | Плановый подсчёт | components/counts/count-regularly.tsx |
| 169 | Planned: count {name} regularly | План: регулярно пересчитывать {name} | components/counts/count-regularly.tsx |
| 170 | read by <0>{0}</0> | кто считал: <0>{0}</0> | components/counts/count-page.tsx |
| 171 | Search by what was counted | Поиск по тому, что пересчитывали | components/counts/counts-list.tsx |
| 172 | Search counts | Поиск подсчётов | components/counts/counts-list.tsx |
| 173 | Since the previous count | С предыдущего подсчёта | components/counts/count-page.tsx |
| 174 | Still open | Ещё не закрыто | components/counts/count-page.tsx |
| 175 | Stop counting regularly | Больше не пересчитывать регулярно | components/counts/count-regularly.tsx |
| 176 | Stopped the planned count | Плановый подсчёт остановлен | components/counts/count-regularly.tsx |
| 177 | The next count is overdue | Следующий подсчёт просрочен | components/counts/count-regularly.tsx |
| 178 | Trashed | В корзине | components/counts/box-check-page.tsx |
| 179 | was in <0>{was}</0> | было в <0>{was}</0> | components/counts/count-page.tsx |
| 180 | What it should hold ({0}) | Что должно быть внутри ({0}) | components/counts/box-check-page.tsx |
| 181 | {0, plural, one {# document is too large to keep offline:} other {# documents are too large to keep offline:}} | {0, plural, one {# документ слишком велик, чтобы хранить его офлайн:} few {# документа слишком велики, чтобы хранить их офлайн:} many {# документов слишком велики, чтобы хранить их офлайн:} other {# документа слишком велики, чтобы хранить их офлайн:}} | components/device/keep-offline.tsx |
| 182 | {0, plural, one {# document is too large to keep offline.} other {# documents are too large to keep offline.}} | {0, plural, one {# документ слишком велик, чтобы хранить его офлайн.} few {# документа слишком велики, чтобы хранить их офлайн.} many {# документов слишком велики, чтобы хранить их офлайн.} other {# документа слишком велики, чтобы хранить их офлайн.}} | components/device/keep-offline.tsx |
| 183 | {0, plural, one {# document} other {# documents}} | {0, plural, one {# документ} few {# документа} many {# документов} other {# документа}} | components/device/keep-offline.tsx |
| 184 | {0, plural, one {# thing} other {# things}} | {0, plural, one {# вещь} few {# вещи} many {# вещей} other {# вещи}} | components/device/keep-offline.tsx |
| 185 | {0, plural, one {locks after # minute away} other {locks after # minutes away}} | {0, plural, one {блокируется через # минуту отсутствия} few {блокируется через # минуты отсутствия} many {блокируется через # минут отсутствия} other {блокируется через # минуты отсутствия}} | components/device/app-lock-settings.tsx |
| 186 | {0} is kept offline on this device | {0}: хранится офлайн на этом устройстве | components/device/keep-offline.tsx |
| 187 | {0} of {1} on this device | {0} из {1} на этом устройстве | components/device/keep-offline.tsx |
| 188 | {0} of {dots} digits | {0} из {dots} цифр | components/device/pin-pad.tsx |
| 189 | {keptCount, plural, one {The # location kept offline is removed from this device too.} other {The # locations kept offline are removed from this device too.}} | {keptCount, plural, one {# локация, сохранённая офлайн, тоже удаляется с этого устройства.} few {# локации, сохранённые офлайн, тоже удаляются с этого устройства.} many {# локаций, сохранённых офлайн, тоже удаляются с этого устройства.} other {# локации, сохранённые офлайн, тоже удаляются с этого устройства.}} | components/device/app-lock-settings.tsx |
| 190 | {left, plural, one {Wrong PIN. # try left before this device’s copy is removed.} other {Wrong PIN. # tries left before this device’s copy is removed.}} | {left, plural, one {Неверный PIN-код. Осталась # попытка, затем копия на этом устройстве будет удалена.} few {Неверный PIN-код. Осталось # попытки, затем копия на этом устройстве будет удалена.} many {Неверный PIN-код. Осталось # попыток, затем копия на этом устройстве будет удалена.} other {Неверный PIN-код. Осталось # попытки, затем копия на этом устройстве будет удалена.}} | components/device/app-lock-settings.tsx |
| 191 | About {0} to download | Загрузить около {0} | components/device/keep-offline.tsx |
| 192 | Ask for a PIN when Kept opens and after five minutes away. Keeping a location offline needs it. | Запрашивать PIN-код при открытии Kept и после пяти минут отсутствия. Он нужен, чтобы хранить локацию офлайн. | components/device/app-lock-settings.tsx |
| 193 | Calculating the download size… | Подсчёт объёма загрузки… | components/device/keep-offline.tsx |
| 194 | Change PIN | Изменить PIN-код | components/device/app-lock-settings.tsx |
| 195 | Choose a PIN of 6 to 12 digits. | Придумайте PIN-код из 6–12 цифр. | components/device/app-lock-settings.tsx |
| 196 | Continue | Продолжить | components/device/pin-sheet.tsx |
| 197 | Current value | Текущее значение | components/device/kept-extras.tsx |
| 198 | Didn’t finish. Update to try again. | Не завершено. Обновите, чтобы попробовать снова. | components/device/keep-offline.tsx |
| 199 | Downloading {0} of {1} | Загружено {0} из {1} | components/device/keep-offline.tsx |
| 200 | Enter PIN | Введите PIN-код | components/device/kept-extras.tsx |
| 201 | Enter your current PIN. | Введите текущий PIN-код. | components/device/app-lock-settings.tsx |
| 202 | Enter your PIN | Введите свой PIN-код | components/device/keep-offline.tsx |
| 203 | Enter your PIN to open the prices and documents kept on this device. | Введите PIN-код, чтобы открыть цены и документы, сохранённые на этом устройстве. | components/device/kept-extras.tsx |
| 204 | Face ID | Face ID | components/device/lock-screen.tsx |
| 205 | Face ID or fingerprint can unlock Kept now | Теперь Kept можно разблокировать по Face ID или отпечатку пальца | components/device/app-lock-settings.tsx |
| 206 | Face ID or fingerprint didn’t work. Enter your PIN. | Face ID или отпечаток пальца не сработал. Введите PIN-код. | components/device/lock-screen.tsx |
| 207 | Face ID or fingerprint wasn’t set up | Face ID или отпечаток пальца не настроен | components/device/app-lock-settings.tsx |
| 208 | Forgot it? Sign out and sign in again. | Забыли? Выйдите и войдите снова. | components/device/lock-screen.tsx |
| 209 | If this phone is lost | Если телефон потерян | components/device/keep-offline.tsx |
| 210 | Keep {0} available offline | Хранить {0} офлайн | components/device/keep-offline.tsx |
| 211 | Keep {0} available offline? | Хранить {0} офлайн? | components/device/keep-offline.tsx |
| 212 | Keep offline | Хранить офлайн | components/device/keep-offline.tsx |
| 213 | Keeping {0} offline didn’t finish | Сохранение {0} офлайн не завершилось | components/device/keep-offline.tsx |
| 214 | Kept app lock | Блокировка Kept | components/device/app-lock-settings.tsx |
| 215 | Kept locks on this device now | Kept теперь блокируется на этом устройстве | components/device/app-lock-settings.tsx |
| 216 | Kept offline is locked behind your PIN. | Сохранённое офлайн защищено вашим PIN-кодом. | components/device/keep-offline.tsx |
| 217 | Kept on this device | Сохранено на этом устройстве | components/device/kept-extras.tsx |
| 218 | Lock Kept on this device | Блокировать Kept на этом устройстве | components/device/app-lock-settings.tsx |
| 219 | No documents to download | Нет документов для загрузки | components/device/keep-offline.tsx |
| 220 | Not available in this browser | Недоступно в этом браузере | components/device/app-lock-settings.tsx |
| 221 | Not recorded | Не записано | components/device/kept-extras.tsx |
| 222 | Nothing to download | Нечего загружать | components/device/keep-offline.tsx |
| 223 | Now turn on Face ID or fingerprint again | Теперь снова включите Face ID или отпечаток пальца | components/device/app-lock-settings.tsx |
| 224 | On this phone Face ID or fingerprint opens Kept, but prices and documents kept offline still ask for the PIN. | На этом телефоне Face ID или отпечаток пальца открывает Kept, но цены и документы, сохранённые офлайн, всё равно запрашивают PIN-код. | components/device/app-lock-settings.tsx |
| 225 | PIN | PIN-код | components/device/lock-screen.tsx |
| 226 | PIN changed | PIN-код изменён | components/device/app-lock-settings.tsx |
| 227 | PIN set | PIN-код задан | components/device/app-lock-settings.tsx |
| 228 | Sign out and sign in again? | Выйти и войти снова? | components/device/lock-screen.tsx |
| 229 | That didn’t work. Try again. | Не получилось. Попробуйте снова. | components/device/pin-sheet.tsx |
| 230 | That is more than this device can keep offline. | Это больше, чем это устройство может хранить офлайн. | components/device/keep-offline.tsx |
| 231 | The app lock is off in this demo. | В этом демо блокировка приложения выключена. | components/device/app-lock-settings.tsx |
| 232 | The app lock needs storage this browser doesn’t give Kept. | Для блокировки приложения нужно хранилище, которое этот браузер не даёт Kept. | components/device/app-lock-settings.tsx |
| 233 | The PIN keeps out someone holding this phone. Forgot it? Sign out and sign in again. | PIN-код не пустит того, кто держит этот телефон в руках. Забыли? Выйдите и войдите снова. | components/device/app-lock-settings.tsx |
| 234 | The PINs don’t match. Type the new PIN again. | PIN-коды не совпадают. Введите новый PIN-код ещё раз. | components/device/pin-sheet.tsx |
| 235 | This device’s copy and what you kept offline are removed. Captures you haven’t sent yet stay on this phone and go once you sign in again. | Копия на этом устройстве и сохранённое офлайн удаляются. Ещё не отправленные добавления остаются на телефоне и отправятся, когда вы снова войдёте. | components/device/lock-screen.tsx |
| 236 | This document isn’t on this device | Этого документа нет на этом устройстве | components/device/kept-extras.tsx |
| 237 | Too large to keep offline ({0}) | Слишком велик, чтобы хранить офлайн ({0}) | components/device/kept-extras.tsx |
| 238 | Turn off one of these first: {list} | Сначала выключите одно из этого: {list} | components/device/keep-offline.tsx |
| 239 | Turn on the app lock first: what you keep offline is locked behind it. | Сначала включите блокировку приложения: сохранённое офлайн защищено ею. | components/device/keep-offline.tsx |
| 240 | Turn the app lock off | Выключить блокировку приложения | components/device/app-lock-settings.tsx |
| 241 | Type it again. | Введите ещё раз. | components/device/app-lock-settings.tsx |
| 242 | Unlock with Face ID or fingerprint | Разблокировка по Face ID или отпечатку пальца | components/device/app-lock-settings.tsx |
| 243 | Unlocks Kept on this device only. To sign in with a passkey, add one in <0>Sign-in and security</0>. | Разблокирует Kept только на этом устройстве. Чтобы входить с ключом доступа, добавьте его в разделе <0>Вход и безопасность</0>. | components/device/app-lock-settings.tsx |
| 244 | updated {0} | обновлено {0} | components/device/keep-offline.tsx |
| 245 | Whoever unlocks Kept on this phone sees prices and documents for this location. | Тот, кто разблокирует Kept на этом телефоне, видит цены и документы этой локации. | components/device/keep-offline.tsx |
| 246 | Whoever unlocks Kept on this phone sees prices and documents for this location. About {0} to download. | Тот, кто разблокирует Kept на этом телефоне, видит цены и документы этой локации. Загрузить нужно около {0}. | components/device/keep-offline.tsx |
| 247 | Whoever unlocks Kept sees prices and documents for these locations. The PIN keeps out someone holding the phone, not someone who has copied the browser’s storage. | Тот, кто разблокирует Kept, видит цены и документы этих локаций. PIN-код не пустит того, кто держит телефон в руках, но не защитит от того, кто скопировал хранилище браузера. | components/device/keep-offline.tsx |
| 248 | Wrong PIN. | Неверный PIN-код. | components/device/keep-offline.tsx |
| 249 | {earlier, plural, one {# earlier term} other {# earlier terms}} | {earlier, plural, one {# прежний срок} few {# прежних срока} many {# прежних сроков} other {# прежнего срока}} | components/documents/subject-paperwork.tsx |
| 250 | {name}, file {0} | {name}, файл {0} | components/documents/subject-paperwork.tsx |
| 251 | A price needs a currency. | Для цены нужна валюта. | components/documents/document-sheets.tsx |
| 252 | A whole number of days, from 0 to {max}. | Целое число дней, от 0 до {max}. | components/documents/document-sheets.tsx |
| 253 | Add document | Добавить документ | components/documents/subject-paperwork.tsx |
| 254 | Add expiring document | Добавить документ со сроком | components/documents/subject-paperwork.tsx |
| 255 | All of it in Paperwork | Всё в «Документах» | components/documents/subject-paperwork.tsx |
| 256 | Contract | Договор | components/documents/labels.ts |
| 257 | Cost (optional) | Стоимость (необязательно) | components/documents/document-sheets.tsx |
| 258 | Expiring document for {subjectName} | Документ со сроком: {subjectName} | components/documents/document-sheets.tsx |
| 259 | File {0} | Файл {0} | components/documents/subject-paperwork.tsx |
| 260 | First term | Первый срок | components/documents/subject-paperwork.tsx |
| 261 | Inspection | Осмотр | components/documents/labels.ts |
| 262 | Insurance | Страховка | components/documents/labels.ts |
| 263 | Issued on (optional) | Дата выдачи (необязательно) | components/documents/document-sheets.tsx |
| 264 | Issued on or before the day it runs out. | Выдан не позже даты окончания. | components/documents/document-sheets.tsx |
| 265 | Its reminders stop. You can undo this for 7 days. | Его напоминания прекратятся. Отменить можно в течение 7 дней. | components/documents/subject-paperwork.tsx |
| 266 | Keep the name under {0} characters. | Название должно быть короче {0} символов. | components/documents/document-sheets.tsx |
| 267 | Lease | Аренда | components/documents/labels.ts |
| 268 | Licence | Лицензия | components/documents/labels.ts |
| 269 | Like Home insurance, or the flat's lease | Например, страховка дома или договор аренды квартиры | components/documents/document-sheets.tsx |
| 270 | Name {title} | Назвать {title} | components/documents/subject-paperwork.tsx |
| 271 | Name it, like Building inspection. | Дайте название, например «Осмотр здания». | components/documents/document-sheets.tsx |
| 272 | New term runs out on | Новый срок заканчивается | components/documents/document-sheets.tsx |
| 273 | No documents for <0>{0}</0> yet: the lease or the deed, the home insurance, utility contracts. | Документов для <0>{0}</0> пока нет: договор аренды или право собственности, страховка дома, договоры с коммунальными службами. | components/documents/subject-paperwork.tsx |
| 274 | No documents in <0>{0}</0> yet: the manual of a built-in oven, the boiler's certificate. | Документов в <0>{0}</0> пока нет: инструкция к встроенной духовке, сертификат на котёл. | components/documents/subject-paperwork.tsx |
| 275 | Not in the future. | Не в будущем. | components/documents/document-sheets.tsx |
| 276 | Other | Другое | components/documents/labels.ts |
| 277 | Paperwork of {0} | Документы: {0} | components/documents/subject-paperwork.tsx |
| 278 | Pick the day it runs out. | Выберите дату окончания. | components/documents/document-sheets.tsx |
| 279 | Pick the day the new term runs out. | Выберите дату окончания нового срока. | components/documents/document-sheets.tsx |
