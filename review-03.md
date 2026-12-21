# Batch 03 review (src/components/admin … src/components/ai)

Edit `tr-03.txt` (index|Russian), then `node .tmp/ru/tr2out.mjs 03 && node .tmp/ru/po.mjs merge 03`.

| # | English | Russian | File |
|---|---|---|---|
| 0 | This server's key | Ключ этого сервера | components/admin/embeddings-source.tsx |
| 1 | Turn off | Выключить | components/admin/embeddings-source.tsx |
| 2 | Turn semantic search off? | Выключить семантический поиск? | components/admin/embeddings-source.tsx |
| 3 | Use a local model for search? | Использовать локальную модель для поиска? | components/admin/embeddings-source.tsx |
| 4 | Use the local model | Использовать локальную модель | components/admin/embeddings-source.tsx |
| 5 | Where meaning comes from | Откуда берётся смысл | components/admin/embeddings-source.tsx |
| 6 | {provider} warranty | Гарантия: {provider} | components/agenda/agenda-row.tsx |
| 7 | Card cover | Защита по карте | components/agenda/agenda-row.tsx |
| 8 | Due | Срок | components/agenda/agenda-row.tsx |
| 9 | Due {day} | Срок: {day} | components/agenda/agenda-row.tsx |
| 10 | Due at {value} {unit} | Срок: {value} {unit} | components/agenda/agenda-row.tsx |
| 11 | Due back {day} | Вернуть до {day} | components/agenda/agenda-row.tsx |
| 12 | Expired {day} | Истекло {day} | components/agenda/agenda-row.tsx |
| 13 | Expires {day} | Истекает {day} | components/agenda/agenda-row.tsx |
| 14 | Extended warranty | Расширенная гарантия | components/agenda/agenda-row.tsx |
| 15 | Insurance cover | Страховое покрытие | components/agenda/agenda-row.tsx |
| 16 | Later | Позже | components/agenda/agenda-row.tsx |
| 17 | Low since {day} | Мало с {day} | components/agenda/agenda-row.tsx |
| 18 | Maker's warranty | Гарантия производителя | components/agenda/agenda-row.tsx |
| 19 | Open Lending | Открыть «Одолженное» | components/agenda/agenda-row.tsx |
| 20 | Open Schedules | Открыть «Графики» | components/agenda/agenda-row.tsx |
| 21 | Overdue | Просрочено | components/agenda/agenda-row.tsx |
| 22 | Ran out | Закончилось | components/agenda/agenda-row.tsx |
| 23 | Ran out {day} | Закончилось {day} | components/agenda/agenda-row.tsx |
| 24 | Reading due {day} | Показание до {day} | components/agenda/agenda-row.tsx |
| 25 | Reading needed | Нужно показание | components/agenda/agenda-row.tsx |
| 26 | Register the warranty by {day} | Зарегистрируйте гарантию до {day} | components/agenda/agenda-row.tsx |
| 27 | Renew | Продлить | components/agenda/agenda-row.tsx |
| 28 | Renew {name} | Продлить: {name} | components/agenda/agenda-row.tsx |
| 29 | Runs out {day} | Закончится {day} | components/agenda/agenda-row.tsx |
| 30 | Runs out soon | Скоро закончится | components/agenda/agenda-row.tsx |
| 31 | Store warranty | Гарантия магазина | components/agenda/agenda-row.tsx |
| 32 | Warranty ends {day} | Гарантия до {day} | components/agenda/agenda-row.tsx |
| 33 | , attempt {0} of request <0>{1}</0> | , попытка {0} запроса <0>{1}</0> | components/ai/call-detail.tsx |
| 34 | , from the price table | , по таблице цен | components/ai/call-detail.tsx |
| 35 | , from the price table (version {0}) | , по таблице цен (версия {0}) | components/ai/call-detail.tsx |
| 36 | , from the price table, added later | , по таблице цен, добавлено позже | components/ai/call-detail.tsx |
| 37 | , reported by the provider | , по данным провайдера | components/ai/call-detail.tsx |
| 38 | "Test connection" | «Проверить подключение» | components/ai/labels.ts |
| 39 | ({0} of them reasoning) | (из них {0} на рассуждения) | components/ai/call-detail.tsx |
| 40 | (the default) | (по умолчанию) | components/ai/caps.tsx |
| 41 | {0, plural, one {# AI call} other {# AI calls}} | {0, plural, one {# вызов ИИ} few {# вызова ИИ} many {# вызовов ИИ} other {# вызова ИИ}} | components/ai/what-uses-ai.tsx |
| 42 | {0, plural, one {# call costed} other {# calls costed}} | {0, plural, one {# вызов оценён} few {# вызова оценены} many {# вызовов оценено} other {# вызова оценены}} | components/ai/prices.tsx |
| 43 | {0, plural, one {# call had no price, so it isn't in the estimate.} other {# calls had no price, so they aren't in the estimate.}} | {0, plural, one {# вызов был без цены, поэтому его нет в оценке.} few {# вызова были без цены, поэтому их нет в оценке.} many {# вызовов были без цены, поэтому их нет в оценке.} other {# вызова были без цены, поэтому их нет в оценке.}} | components/ai/what-uses-ai.tsx |
| 44 | {0, plural, one {# call this month has no price and isn't counted. Add prices, or set a token cap too.} other {# calls this month have no price and aren't counted. Add prices, or set a token cap too.}} | {0, plural, one {# вызов в этом месяце без цены и не учитывается. Добавьте цены или также задайте лимит токенов.} few {# вызова в этом месяце без цены и не учитываются. Добавьте цены или также задайте лимит токенов.} many {# вызовов в этом месяце без цены и не учитываются. Добавьте цены или также задайте лимит токенов.} other {# вызова в этом месяце без цены и не учитываются. Добавьте цены или также задайте лимит токенов.}} | components/ai/cap-bars.tsx |
| 45 | {0, plural, one {# call with unknown cost} other {# calls with unknown cost}} | {0, plural, one {# вызов с неизвестной стоимостью} few {# вызова с неизвестной стоимостью} many {# вызовов с неизвестной стоимостью} other {# вызова с неизвестной стоимостью}} | components/ai/usage-totals.tsx |
| 46 | {0, plural, one {# image} other {# images}} | {0, plural, one {# изображение} few {# изображения} many {# изображений} other {# изображения}} | components/ai/call-detail.tsx |
| 47 | {0, plural, one {# location} other {# locations}} | {0, plural, one {# локация} few {# локации} many {# локаций} other {# локации}} | components/ai/caps.tsx |
| 48 | {0, plural, one {# photo is being named} other {# photos are being named}} | {0, plural, one {# фото получает название} few {# фото получают названия} many {# фото получают названия} other {# фото получают названия}} | components/ai/resume-sheet.tsx |
| 49 | {0, plural, one {# price proposed from the listing. Nothing is saved until you save it.} other {# prices proposed from the listing. Nothing is saved until you save them.}} | {0, plural, one {Из прайс-листа предложена # цена. Ничего не сохранится, пока вы её не сохраните.} few {Из прайс-листа предложены # цены. Ничего не сохранится, пока вы их не сохраните.} many {Из прайс-листа предложено # цен. Ничего не сохранится, пока вы их не сохраните.} other {Из прайс-листа предложено # цены. Ничего не сохранится, пока вы их не сохраните.}} | components/ai/prices.tsx |
| 50 | {0} a day | {0} в день | components/ai/caps.tsx |
| 51 | {0} a month | {0} в месяц | components/ai/caps.tsx |
| 52 | {0} an image | {0} за изображение | components/ai/prices.tsx |
| 53 | {0} cached | {0} из кэша | components/ai/call-detail.tsx |
| 54 | {0} in, {1} out | вход {0}, выход {1} | components/ai/call-detail.tsx |
| 55 | {0} of {1} tokens, {2}% so far | {0} из {1} токенов, использовано {2}% | components/ai/cap-bars.tsx |
| 56 | {0} of {1}, {2}% so far | {0} из {1}, использовано {2}% | components/ai/cap-bars.tsx |
| 57 | {0} sent | Отправлено: {0} | components/ai/call-detail.tsx |
| 58 | {0} to {1} | {0} — {1} | components/ai/prices.tsx |
| 59 | {0} tokens | Токенов: {0} | components/ai/call-list.tsx |
| 60 | {0} tokens a minute | Токенов в минуту: {0} | components/ai/caps.tsx |
| 61 | {0} tokens so far | Использовано токенов: {0} | components/ai/cap-bars.tsx |
| 62 | {0} unknown | Неизвестно: {0} | components/ai/usage-charts.tsx |
| 63 | {0}% used | Использовано {0}% | components/ai/cap-bars.tsx |
| 64 | {held, plural, one {# held back by Kept} other {# held back by Kept}} | {held, plural, one {# задержан Kept} few {# задержаны Kept} many {# задержано Kept} other {# задержано Kept}} | components/ai/usage-totals.tsx |
| 65 | {name}'s terms, checked {0} | Условия: {name}, проверены {0} | components/ai/data-use-note.tsx |
| 66 | {provider} isn't answering, retrying at {at} | {provider} не отвечает, повтор в {at} | components/ai/status-line.tsx |
| 67 | {provider} rejected the key. Replace key | {provider}: ключ отклонён. Заменить ключ | components/ai/status-line.tsx |
| 68 | {providerName} has no embeddings model, so search can't match by meaning: "laptop" won't find a MacBook Pro. Search by meaning needs a provider with one, such as OpenAI or Google, chosen under Advanced. | {providerName}: нет модели эмбеддингов, поэтому поиск не может искать по смыслу: по слову «ноутбук» не найдётся MacBook Pro. Для поиска по смыслу нужен провайдер с такой моделью, например OpenAI или Google, — выберите его в разделе «Дополнительно». | components/ai/search-by-name.tsx |
| 69 | {who} in the account | {who} в аккаунте | components/ai/cap-bars.tsx |
| 70 | {who} on this server's key | {who} на ключе этого сервера | components/ai/cap-bars.tsx |
| 71 | {who}'s account | Аккаунт: {who} | components/ai/cap-bars.tsx |
| 72 | {who}'s monthly cap reached | {who}: достигнут месячный лимит расходов | components/ai/paused-banner.tsx |
| 73 | {who}'s monthly token limit reached | {who}: достигнут месячный лимит токенов | components/ai/paused-banner.tsx |
| 74 | <0>{0}</0>, {person} | <0>{0}</0>, {person} | components/ai/call-detail.tsx |
| 75 | <0>{model}</0> is no longer offered by {provName}. Pick another. | <0>{model}</0> больше не предлагается провайдером {provName}. Выберите другую. | components/ai/model-picker.tsx |
| 76 | <0>{payer}</0>'s account (the server's key would have been next) | Аккаунт <0>{payer}</0> (следующим был бы ключ сервера) | components/ai/call-detail.tsx |
| 77 | <0>{payer}</0>'s personal key | Личный ключ: <0>{payer}</0> | components/ai/call-detail.tsx |
| 78 | <0>{payer}</0>'s personal key (their account's key would have been next) | Личный ключ: <0>{payer}</0> (следующим был бы ключ аккаунта) | components/ai/call-detail.tsx |
| 79 | <0>{who}</0> has used {0} of {1} this month. | <0>{who}</0>: израсходовано {0} из {1} в этом месяце. | components/ai/resume-sheet.tsx |
| 80 | <0>{who}</0> has used {0} of {1} tokens this month. | <0>{who}</0>: использовано {0} из {1} токенов в этом месяце. | components/ai/resume-sheet.tsx |
| 81 | ~{0} tokens | Токенов: ~{0} | components/ai/what-uses-ai.tsx |
| 82 | ~{0} tokens each | Токенов на каждое: ~{0} | components/ai/call-detail.tsx |
| 83 | ~{0} tokens, image included | Токенов: ~{0}, с изображением | components/ai/what-uses-ai.tsx |
| 84 | 1 or more calls (each tool it uses adds one) | 1 вызов или больше (каждый используемый инструмент добавляет ещё один) | components/ai/what-uses-ai.tsx |
| 85 | a cap or budget was reached | достигнут лимит или бюджет | components/ai/labels.ts |
| 86 | a deleted person | удалённый пользователь | components/ai/call-detail.tsx |
| 87 | A deleted person | Удалённый пользователь | components/ai/call-filters.tsx |
| 88 | a few tokens | несколько токенов | components/ai/what-uses-ai.tsx |
| 89 | A local model on this server, no per-call cost | Локальная модель на этом сервере, без оплаты за вызов | components/ai/key-scope.tsx |
| 90 | A model you chose is no longer offered by {0} | Выбранная вами модель больше не предлагается провайдером {0} | components/ai/settings-page.tsx |
| 91 | A nameplate: {0} tokens, {1} | Табличка: токенов {0}, {1} | components/ai/recommended.tsx |
| 92 | a personal key | личный ключ | components/ai/labels.ts |
| 93 | A personal key | Личный ключ | components/ai/call-filters.tsx |
| 94 | A receipt: {0} tokens, {1} | Чек: токенов {0}, {1} | components/ai/recommended.tsx |
| 95 | A server on your own network (an address like 192.168.x.x) needs private addresses allowed on this server. | Сервер в вашей сети (адрес вида 192.168.x.x) требует, чтобы на этом сервере были разрешены частные адреса. | components/ai/advanced.tsx |
| 96 | A server you run yourself keeps what you let it keep. | Сервер, который вы запускаете сами, хранит то, что вы ему разрешите. | components/ai/data-use-note.tsx |
| 97 | Account | Аккаунт | components/ai/usage-page.tsx |
| 98 | Add a price | Добавить цену | components/ai/prices.tsx |
| 99 | add a price to see cost | добавьте цену, чтобы видеть стоимость | components/ai/what-uses-ai.tsx |
| 100 | Add a price to see cost. Until then Kept counts tokens only. | Добавьте цену, чтобы видеть стоимость. До тех пор Kept считает только токены. | components/ai/what-uses-ai.tsx |
| 101 | Admin settings | Настройки администратора | components/ai/advanced.tsx |
| 102 | Advanced | Дополнительно | components/ai/advanced.tsx |
| 103 | [history kind] AI | ИИ | components/ai/ai-history-row.tsx |
| 104 | AI call | Вызов ИИ | components/ai/call-detail.tsx |
| 105 | AI calls | Вызовы ИИ | components/ai/call-list.tsx |
| 106 | AI for <0>{who}</0> was paused by hand. Resume it, and the photos waiting are named now, oldest first. | ИИ для <0>{who}</0> приостановлен вручную. Возобновите его, и ожидающие фото сразу получат названия, начиная со старых. | components/ai/resume-sheet.tsx |
| 107 | AI found nothing in this photo | ИИ ничего не нашёл на этом фото | components/ai/extraction-status.tsx |
| 108 | AI here is then limited only by the other caps that apply. | Тогда ИИ здесь ограничен только другими действующими лимитами. | components/ai/caps.tsx |
| 109 | AI in <0>{locationName}</0> is paid by <1>{owner}</1>'s account. | ИИ в локации <0>{locationName}</0> оплачивается с аккаунта владельца (<1>{owner}</1>). | components/ai/status-line.tsx |
| 110 | AI in <0>{locationName}</0> is paid by its owner's account. | ИИ в локации <0>{locationName}</0> оплачивается с аккаунта владельца. | components/ai/status-line.tsx |
| 111 | AI in <0>{locationName}</0> uses a personal key. | ИИ в локации <0>{locationName}</0> использует личный ключ. | components/ai/status-line.tsx |
| 112 | AI in <0>{locationName}</0> uses this server's key. | ИИ в локации <0>{locationName}</0> использует ключ этого сервера. | components/ai/status-line.tsx |
| 113 | AI is off in <0>{locationName}</0>: no AI provider is connected. | ИИ в локации <0>{locationName}</0> выключен: провайдер ИИ не подключён. | components/ai/status-line.tsx |
| 114 | AI is paused | ИИ приостановлен | components/ai/paused-banner.tsx |
| 115 | AI isn't working here | ИИ здесь не работает | components/ai/status-line.tsx |
| 116 | AI isn't working here, ask {who} | ИИ здесь не работает. Поможет: {who} | components/ai/status-line.tsx |
| 117 | AI paused until {when} | ИИ приостановлен до {when} | components/ai/paused-banner.tsx |
| 118 | AI resumed | ИИ возобновлён | components/ai/resume-sheet.tsx |
| 119 | AI settings | Настройки ИИ | components/ai/paused-banner.tsx |
| 120 | AI usage | Расход ИИ | components/ai/settings-page.tsx |
| 121 | AI usage in {name} | Расход ИИ в локации {name} | components/ai/ai-here.tsx |
| 122 | AI was paused by hand | ИИ приостановлен вручную | components/ai/labels.ts |
| 123 | AI will read the photo again | ИИ снова прочитает фото | components/ai/extraction-status.tsx |
| 124 | AI, {provider}, {tokens} tokens | ИИ, {provider}, токенов: {tokens} | components/ai/ai-line.tsx |
| 125 | Aliases for imported things | Другие названия импортированных вещей | components/ai/labels.ts |
| 126 | An account on this server's key | Аккаунт на ключе этого сервера | components/ai/cap-bars.tsx |
| 127 | An account's key | Ключ аккаунта | components/ai/call-filters.tsx |
| 128 | An odometer: {0} tokens, {1} | Одометр: токенов {0}, {1} | components/ai/recommended.tsx |
| 129 | and {0} of {1} tokens | и {0} из {1} токенов | components/ai/cap-bars.tsx |
| 130 | Answered in {0} | Ответ за {0} | components/ai/call-detail.tsx |
| 131 | Anthropic says it doesn't use API inputs or outputs to train its models by default, and deletes them within 30 days unless its usage policy or the law needs them kept longer. | Anthropic сообщает, что по умолчанию не использует входные и выходные данные API для обучения своих моделей и удаляет их в течение 30 дней, если их не нужно хранить дольше по правилам использования или по закону. | components/ai/data-use-note.tsx |
| 132 | Ask <0>{manager}</0> to resume | Возобновить может <0>{manager}</0> | components/ai/paused-banner.tsx |
| 133 | Ask an instance admin. | Обратитесь к администратору сервера. | components/ai/advanced.tsx |
| 134 | assistant | помощник | components/ai/cap-bars.tsx |
| 135 | Assistant follow-up | Уточнение помощнику | components/ai/labels.ts |
| 136 | Assistant question | Вопрос помощнику | components/ai/labels.ts |
| 137 | At your last 30 days' pace: {0} a month ({1, plural, one {# call} other {# calls}}) | В темпе последних 30 дней: {0} в месяц ({1, plural, one {# вызов} few {# вызова} many {# вызовов} other {# вызова}}) | components/ai/what-uses-ai.tsx |
| 138 | At your last 30 days' pace: ~{0} tokens a month ({1, plural, one {# call} other {# calls}}) | В темпе последних 30 дней: ~{0} токенов в месяц ({1, plural, one {# вызов} few {# вызова} many {# вызовов} other {# вызова}}) | components/ai/what-uses-ai.tsx |
| 139 | attempt {0} | попытка {0} | components/ai/call-list.tsx |
| 140 | Attempt {0}, {1}, {2} | Попытка {0}, {1}, {2} | components/ai/call-detail.tsx |
| 141 | Base URL | Базовый URL | components/ai/advanced.tsx |
| 142 | Budget, {0} | Бюджет, {0} | components/ai/caps.tsx |
| 143 | Budgets per task | Бюджеты по задачам | components/ai/caps.tsx |
| 144 | by day | по дням | components/ai/call-list.tsx |
| 145 | cached {0} | кэш {0} | components/ai/prices.tsx |
| 146 | Cached input, per million (optional) | Вход из кэша, за миллион (необязательно) | components/ai/prices.tsx |
| 147 | Calls | Вызовы | components/ai/usage-charts.tsx |
| 148 | Calls from now have cost unknown until a new price is saved. Past calls keep theirs. | У новых вызовов стоимость будет неизвестна, пока не сохранена новая цена. Прошлые вызовы сохраняют свою. | components/ai/prices.tsx |
| 149 | Calls so far | Вызовов пока | components/ai/usage-totals.tsx |
| 150 | Can't be above the account's cap | Не может превышать лимит аккаунта | components/ai/caps.tsx |
| 151 | Captures still save; naming waits. | Добавления сохраняются; названия подождут. | components/ai/caps.tsx |
| 152 | Change the limit | Изменить лимит | components/ai/caps.tsx |
| 153 | Choose a Search model | Выбрать модель поиска | components/ai/search-by-name.tsx |
| 154 | Choose another provider | Выбрать другого провайдера | components/ai/search-by-name.tsx |
| 155 | cost hidden | стоимость скрыта | components/ai/call-list.tsx |
| 156 | Cost this month's unpriced calls | Оценить вызовы месяца без цены | components/ai/prices.tsx |
| 157 | cost unknown | стоимость неизвестна | components/ai/ai-line.tsx |
| 158 | Cost unknown: no price for this model when it ran. | Стоимость неизвестна: на момент вызова для этой модели не было цены. | components/ai/call-detail.tsx |
| 159 | Costed {0} calls with this price | С этой ценой рассчитано вызовов: {0} | components/ai/prices.tsx |
| 160 | Couldn't get the model list from {provName}: it rejected the key or didn't answer. Check the key, or try again in a minute. | Не удалось получить список моделей ({provName}): ключ отклонён или нет ответа. Проверьте ключ или попробуйте через минуту. | components/ai/model-picker.tsx |
| 161 | Couldn't read this photo, {0} | Не удалось прочитать это фото, {0} | components/ai/ai-line.tsx |
| 162 | Couldn't share the CSV. Try again. | Не удалось поделиться CSV. Попробуйте снова. | components/ai/call-list.tsx |
| 163 | Custom | Свой период | components/ai/usage-page.tsx |
| 164 | Custom model id ({label}) | ID своей модели ({label}) | components/ai/model-picker.tsx |
| 165 | Cut off | Ответ неполный | components/ai/labels.ts |
| 166 | Day | День | components/ai/call-list.tsx |
| 167 | Dismiss | Скрыть | components/ai/prices.tsx |
| 168 | Download the recovery kit first | Сначала скачайте набор для восстановления | components/ai/paste-key.tsx |
| 169 | Each account on this server's key | Каждый аккаунт на ключе этого сервера | components/ai/cap-bars.tsx |
| 170 | Each assistant question | Каждый вопрос помощнику | components/ai/labels.ts |
| 171 | Each captured photo | Каждое добавленное фото | components/ai/labels.ts |
| 172 | Each captured photo will appear here with what it cost. | Каждое добавленное фото появится здесь со своей стоимостью. | components/ai/call-list.tsx |
| 173 | Each label or nameplate photo | Каждое фото этикетки или таблички | components/ai/labels.ts |
| 174 | Each meter reading | Каждое показание счётчика | components/ai/labels.ts |
| 175 | Each receipt (up to 4 pages in one call) | Каждый чек (до 4 страниц за один вызов) | components/ai/labels.ts |
| 176 | Each room capture of several photos | Каждое добавление комнаты из нескольких фото | components/ai/labels.ts |
| 177 | Each room photo | Каждое фото комнаты | components/ai/labels.ts |
| 178 | Empty: the input rate. | Пусто: по цене входа. | components/ai/prices.tsx |
| 179 | Empty: the output rate. | Пусто: по цене выхода. | components/ai/prices.tsx |
| 180 | Enter a number. | Введите число. | components/ai/caps.tsx |
| 181 | Enter an amount above zero. | Введите сумму больше нуля. | components/ai/resume-sheet.tsx |
| 182 | Every call | Все вызовы | components/ai/call-list.tsx |
| 183 | Export CSV | Экспортировать CSV | components/ai/call-list.tsx |
| 184 | Fill from {0}'s listing | Заполнить из прайс-листа ({0}) | components/ai/prices.tsx |
| 185 | Find a location | Найти локацию | components/ai/call-filters.tsx |
| 186 | Find a model | Найти модель | components/ai/call-filters.tsx |
| 187 | Find a person | Найти человека | components/ai/call-filters.tsx |
| 188 | Find a thing | Найти вещь | components/ai/call-filters.tsx |
| 189 | Find an account by its owner | Найти аккаунт по владельцу | components/ai/caps.tsx |
| 190 | finish reason <0>{0}</0> | причина завершения <0>{0}</0> | components/ai/call-detail.tsx |
| 191 | Floor plans | Планы этажей | components/ai/labels.ts |
| 192 | For {0}, as chosen under Advanced. | Для провайдера {0}, как выбрано в разделе «Дополнительно». | components/ai/paste-key.tsx |
| 193 | For example, 100 photos and 20 receipts a month ≈ 120 calls. | Например, 100 фото и 20 чеков в месяц ≈ 120 вызовов. | components/ai/what-uses-ai.tsx |
| 194 | free: shared, may be busy | бесплатно: общий, бывает занят | components/ai/model-picker.tsx |
| 195 | From the listing | Из прайс-листа | components/ai/prices.tsx |
| 196 | From the provider's listing of {0}. Check it, then save. | Из прайс-листа провайдера от {0}. Проверьте и сохраните. | components/ai/prices.tsx |
| 197 | from this server | с этого сервера | components/ai/key-scope.tsx |
| 198 | from you | от вас | components/ai/key-scope.tsx |
| 199 | from your account | с вашего аккаунта | components/ai/key-scope.tsx |
| 200 | From your last 30 days, for actions you've used at least 5 times. | За последние 30 дней, для действий, которые вы использовали хотя бы 5 раз. | components/ai/what-uses-ai.tsx |
| 201 | from your own use once you've tried it | по вашему использованию, как только попробуете | components/ai/what-uses-ai.tsx |
| 202 | Get a Groq key | Получить ключ Groq | components/ai/recommended.tsx |
| 203 | Google says that on the Gemini API's paid tier it doesn't use your prompts or responses to improve its products, and logs them for a limited time to catch misuse. On the free tier it uses them to improve its products, and people may read them. | Google сообщает, что на платном тарифе Gemini API не использует ваши запросы и ответы для улучшения своих продуктов и хранит их ограниченное время, чтобы выявлять злоупотребления. На бесплатном тарифе он использует их для улучшения продуктов, и их могут читать люди. | components/ai/data-use-note.tsx |
| 204 | Groq listed it at USD {input} per million input tokens and {output} per million output tokens on {listed}. You can change it in the price table. | Groq указал цену USD {input} за миллион входных токенов и {output} за миллион выходных по состоянию на {listed}. Её можно изменить в таблице цен. | components/ai/prices.tsx |
| 205 | Groq says it doesn't keep inference requests by default, may keep logs for up to 30 days to fix failures or investigate abuse, and isn't permitted to train on them without your permission. | Groq сообщает, что по умолчанию не хранит запросы к модели, может хранить журналы до 30 дней, чтобы исправлять сбои или расследовать злоупотребления, и не вправе обучаться на них без вашего разрешения. | components/ai/data-use-note.tsx |
| 206 | Has an image | С изображением | components/ai/call-filters.tsx |
| 207 | Hidden in this location | Скрыто в этой локации | components/ai/call-detail.tsx |
| 208 | High | Высокий | components/ai/advanced.tsx |
| 209 | How {name} keeps and uses what it receives is set by its own terms for API customers. | Как {name} хранит и использует полученное, определяют его условия для клиентов API. | components/ai/data-use-note.tsx |
| 210 | How it went | Как прошло | components/ai/call-detail.tsx |
| 211 | Images | Изображения | components/ai/call-detail.tsx |
| 212 | In Kept's test on {date}, it read receipts, labels and nameplates correctly for the least money of any model measured: | В тесте Kept {date} она правильно прочитала чеки, этикетки и таблички дешевле всех измеренных моделей: | components/ai/recommended.tsx |
| 213 | Input {0}, output {1} per million tokens | Вход {0}, выход {1} за миллион токенов | components/ai/prices.tsx |
| 214 | Input, per million tokens | Вход, за миллион токенов | components/ai/prices.tsx |
| 215 | Inside the account's {0} | В пределах лимита аккаунта ({0}) | components/ai/caps.tsx |
| 216 | Invalid answer | Неверный ответ | components/ai/labels.ts |
| 217 | Keep paused | Оставить на паузе | components/ai/resume-sheet.tsx |
| 218 | Kept (background) | Kept (в фоне) | components/ai/ai-history-row.tsx |
| 219 | Kept can't tell which provider this key is for. Choose it under Advanced. | Kept не может определить, для какого провайдера этот ключ. Выберите его в разделе «Дополнительно». | components/ai/paste-key.tsx |
| 220 | Kept estimated {0} before sending. | Оценка Kept до отправки: {0}. | components/ai/call-detail.tsx |
| 221 | Kept fills in {0}'s address. | Kept подставит адрес ({0}). | components/ai/advanced.tsx |
| 222 | Kept reads the provider from the key. It sends the key to the server once and never shows it again. | Kept определяет провайдера по ключу. Ключ отправляется на сервер один раз и больше никогда не показывается. | components/ai/paste-key.tsx |
| 223 | Key saved | Ключ сохранён | components/ai/paste-key.tsx |
| 224 | Key saved, <0>••••{0}</0>, never shown again | Ключ сохранён, <0>••••{0}</0>, больше не показывается | components/ai/paste-key.tsx |
| 225 | Keyword only (no embeddings model) | Только по словам (нет модели эмбеддингов) | components/ai/key-scope.tsx |
| 226 | Keyword only (semantic search is off on this server) | Только по словам (семантический поиск на этом сервере выключен) | components/ai/key-scope.tsx |
| 227 | Label or nameplate | Этикетка или табличка | components/ai/labels.ts |
| 228 | Last 3 months | Последние 3 месяца | components/ai/usage-page.tsx |
| 229 | Last month | Прошлый месяц | components/ai/usage-page.tsx |
| 230 | Limit a person | Лимит для человека | components/ai/caps.tsx |
| 231 | Limit an account | Лимит для аккаунта | components/ai/caps.tsx |
| 232 | Limit removed | Лимит снят | components/ai/caps.tsx |
| 233 | Limit saved | Лимит сохранён | components/ai/caps.tsx |
| 234 | Limits | Лимиты | components/ai/caps.tsx |
| 235 | Listed {0} | Прайс-лист от {0} | components/ai/model-picker.tsx |
| 236 | Looks like a {0} key. | Похоже на ключ {0}. | components/ai/paste-key.tsx |
| 237 | Low (the default) | Низкий (по умолчанию) | components/ai/advanced.tsx |
| 238 | Me | Я | components/ai/usage-page.tsx |
| 239 | Measured by Kept on {0} with Groq, <0>{1}</0> | Измерено Kept {0} с Groq, <0>{1}</0> | components/ai/what-uses-ai.tsx |
| 240 | Medium | Средний | components/ai/advanced.tsx |
| 241 | Meter reading | Показание счётчика | components/ai/labels.ts |
| 242 | Minimal | Минимальный | components/ai/advanced.tsx |
| 243 | [ai model] Model | Модель | components/ai/call-detail.tsx |
| 244 | Model or request id | Модель или ID запроса | components/ai/call-list.tsx |
| 245 | Models | Модели | components/ai/advanced.tsx |
| 246 | Models saved | Модели сохранены | components/ai/advanced.tsx |
| 247 | Money a month | Сумма в месяц | components/ai/caps.tsx |
| 248 | Monthly caps | Месячные лимиты | components/ai/caps.tsx |
| 249 | Monthly limit set | Месячный лимит задан | components/ai/cap-suggest.tsx |
| 250 | More reasoning can read harder photos, and costs more output tokens. | Больше рассуждений помогает читать сложные фото, но тратит больше выходных токенов. | components/ai/advanced.tsx |
| 251 | My AI usage | Мой расход ИИ | components/ai/settings-page.tsx |
| 252 | Naming… | Подбор названия… | components/ai/extraction-status.tsx |
| 253 | New price version | Новая версия цены | components/ai/prices.tsx |
| 254 | New version | Новая версия | components/ai/prices.tsx |
| 255 | No AI calls yet | Вызовов ИИ пока нет | components/ai/call-list.tsx |
| 256 | No budget: the monthly caps above apply. | Без бюджета: действуют месячные лимиты выше. | components/ai/caps.tsx |
| 257 | No closer key was set, so it fell back to this one. | Более близкий ключ не задан, поэтому использован этот. | components/ai/call-detail.tsx |
| 258 | no cost | без затрат | components/ai/call-list.tsx |
| 259 | No limit | Без лимита | components/ai/cap-suggest.tsx |
| 260 | No location | Без локации | components/ai/usage-charts.tsx |
| 261 | No location, {person} | Без локации, {person} | components/ai/call-detail.tsx |
| 262 | No model list | Нет списка моделей | components/ai/model-picker.tsx |
| 263 | No monthly limit. Set one under Advanced. | Месячного лимита нет. Задайте его в разделе «Дополнительно». | components/ai/settings-page.tsx |
| 264 | No price for this model, so every call says cost unknown | Для этой модели нет цены, поэтому у каждого вызова стоимость неизвестна | components/ai/prices.tsx |
| 265 | No price from now | Без цены с этого момента | components/ai/prices.tsx |
| 266 | No prices yet: an instance admin adds them. Until then, cost is unknown. | Цен пока нет: их добавляет администратор сервера. До тех пор стоимость неизвестна. | components/ai/prices.tsx |
| 267 | No prices yet. Without one, calls are counted in tokens and their cost is unknown. | Цен пока нет. Без цены вызовы считаются в токенах, а их стоимость неизвестна. | components/ai/prices.tsx |
| 268 | No Search model is chosen, so search can't match by meaning: "laptop" won't find a MacBook Pro. Choose one under Advanced → Models. | Модель поиска не выбрана, поэтому поиск не может искать по смыслу: по слову «ноутбук» не найдётся MacBook Pro. Выберите её в разделе Дополнительно → Модели. | components/ai/search-by-name.tsx |
| 269 | None known | Нет данных | components/ai/usage-totals.tsx |
| 270 | Not sent | Не отправлено | components/ai/call-list.tsx |
| 271 | Not sent: Kept held it back, so nothing was used. | Не отправлено: Kept придержал вызов, поэтому ничего не потрачено. | components/ai/call-detail.tsx |
| 272 | Not set | Не задано | components/ai/key-scope.tsx |
| 273 | Not set: name things by hand | Не задано: названия вручную | components/ai/key-scope.tsx |
| 274 | nothing in the answer could be used | ничего из ответа нельзя использовать | components/ai/labels.ts |
| 275 | Nothing is capped unless you choose. At 80% you get a warning; at the limit AI pauses until the 1st, and captures still save. | Ничего не ограничено, пока вы не решите. При 80% придёт предупреждение; на лимите ИИ встаёт на паузу до 1-го числа, а добавления сохраняются. | components/ai/cap-suggest.tsx |
| 276 | Nothing is paused that you can resume. | Нет ничего на паузе, что можно возобновить. | components/ai/resume-sheet.tsx |
| 277 | Nothing is sent to the provider until you resume. Captures still save, and their naming waits. | Пока вы не возобновите, провайдеру ничего не отправляется. Добавления сохраняются, а названия ждут. | components/ai/caps.tsx |
| 278 | Nothing: it wasn't sent. | Ничего: вызов не отправлен. | components/ai/call-detail.tsx |
| 279 | OK | Успешно | components/ai/labels.ts |
