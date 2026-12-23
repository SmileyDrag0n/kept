# Batch 04 review (src/components/ai … src/components/capture)

Edit `tr-04.txt` (index|Russian), then `node .tmp/ru/tr2out.mjs 04 && node .tmp/ru/po.mjs merge 04`.

| # | English | Russian | File |
|---|---|---|---|
| 0 | Only a copy of the photo with location and camera data removed, never the original. The fixed instructions and your location's languages. For the assistant, your question and the inventory it looks up, within your role. Never secret fields. | Только копия фото без данных о местоположении и камере, никогда не оригинал. Неизменные инструкции и языки вашей локации. Для помощника — ваш вопрос и данные инвентаря, которые он просматривает, в пределах вашей роли. Секретные поля — никогда. | components/ai/data-use-note.tsx |
| 1 | Only a copy with the location and camera data removed. Kept never keeps it. | Только копия без данных о местоположении и камере. Kept её никогда не хранит. | components/ai/call-detail.tsx |
| 2 | Only where the provider bills images apart from tokens. | Только если провайдер выставляет счёт за изображения отдельно от токенов. | components/ai/prices.tsx |
| 3 | Open the status page | Открыть страницу состояния | components/ai/paste-key.tsx |
| 4 | Open the thing it read | Открыть распознанную вещь | components/ai/call-detail.tsx |
| 5 | OpenAI says data sent to its API isn't used to train its models unless you opt in, and it keeps abuse-monitoring logs for up to 30 days. | OpenAI сообщает, что данные, отправленные в его API, не используются для обучения моделей, если вы на это не согласились, а журналы для отслеживания злоупотреблений хранятся до 30 дней. | components/ai/data-use-note.tsx |
| 6 | OpenAI-compatible | Совместимый с OpenAI | components/ai/call-filters.tsx |
| 7 | OpenAI-compatible (Ollama, LM Studio, …) | Совместимый с OpenAI (Ollama, LM Studio, …) | components/ai/advanced.tsx |
| 8 | OpenRouter says it logs only the time, the model and token counts, not prompts or responses unless you opt in, and sends requests to providers that log or train on them only if you allow it in its privacy settings. | OpenRouter сообщает, что записывает только время, модель и количество токенов, но не запросы и ответы, если вы на это не согласились, и отправляет запросы провайдерам, которые их записывают или обучаются на них, только если вы разрешите это в его настройках конфиденциальности. | components/ai/data-use-note.tsx |
| 9 | Optional. A token cap also counts calls whose cost is unknown. | Необязательно. Лимит токенов учитывает и вызовы с неизвестной стоимостью. | components/ai/caps.tsx |
| 10 | Other attempts of this request | Другие попытки этого запроса | components/ai/call-detail.tsx |
| 11 | Other providers work as well: OpenAI, Anthropic, Google, OpenRouter, or your own OpenAI-compatible server. Paste their key, or choose one under Advanced. | Подойдут и другие провайдеры: OpenAI, Anthropic, Google, OpenRouter или ваш собственный сервер, совместимый с OpenAI. Вставьте их ключ или выберите провайдера в разделе «Дополнительно». | components/ai/settings-page.tsx |
| 12 | Outcome | Результат | components/ai/call-filters.tsx |
| 13 | Outcomes | Результаты | components/ai/usage-totals.tsx |
| 14 | Output, per million tokens | Выход, за миллион токенов | components/ai/prices.tsx |
| 15 | Over budget | Бюджет превышен | components/ai/labels.ts |
| 16 | Paid by | Платит | components/ai/call-detail.tsx |
| 17 | paid by <0>{payer}</0> | платит <0>{payer}</0> | components/ai/ai-line.tsx |
| 18 | paid by this server | платит этот сервер | components/ai/ai-line.tsx |
| 19 | paid by you | платите вы | components/ai/ai-line.tsx |
| 20 | Paste the new key | Вставьте новый ключ | components/ai/paste-key.tsx |
| 21 | Paste your key | Вставьте свой ключ | components/ai/paste-key.tsx |
| 22 | Pause AI | Приостановить ИИ | components/ai/caps.tsx |
| 23 | Pause AI? | Приостановить ИИ? | components/ai/caps.tsx |
| 24 | Paused | На паузе | components/ai/cap-bars.tsx |
| 25 | Paused by hand | Приостановлено вручную | components/ai/paused-banner.tsx |
| 26 | Per image (optional) | За изображение (необязательно) | components/ai/prices.tsx |
| 27 | Period | Период | components/ai/usage-page.tsx |
| 28 | Person | Человек | components/ai/call-filters.tsx |
| 29 | Personal AI key | Личный ключ ИИ | components/ai/settings-page.tsx |
| 30 | Photo | Фото | components/ai/labels.ts |
| 31 | Photos | Фото | components/ai/paste-key.tsx |
| 32 | photos and receipts | фото и чеки | components/ai/cap-bars.tsx |
| 33 | Photos and receipts | Фото и чеки | components/ai/caps.tsx |
| 34 | Photos: not read | Фото: не прочитаны | components/ai/paste-key.tsx |
| 35 | Photos: not sent | Фото: не отправлены | components/ai/paste-key.tsx |
| 36 | Pick another | Выбрать другую | components/ai/settings-page.tsx |
| 37 | Price saved | Цена сохранена | components/ai/prices.tsx |
| 38 | Price saved as version {0} | Цена сохранена как версия {0} | components/ai/prices.tsx |
| 39 | Prices | Цены | components/ai/prices.tsx |
| 40 | Provider error | Ошибка провайдера | components/ai/labels.ts |
| 41 | Raise and resume | Повысить и возобновить | components/ai/resume-sheet.tsx |
| 42 | Raise the cap to ({0}) | Повысить лимит до ({0}) | components/ai/resume-sheet.tsx |
| 43 | Raise the limit to (tokens) | Повысить лимит до (токенов) | components/ai/resume-sheet.tsx |
| 44 | Rate-limited | Ограничение частоты | components/ai/labels.ts |
| 45 | Re-run extraction | Распознать заново | components/ai/extraction-status.tsx |
| 46 | reasoning {0} | рассуждения {0} | components/ai/prices.tsx |
| 47 | Reasoning effort | Глубина рассуждений | components/ai/advanced.tsx |
| 48 | Reasoning, per million (optional) | Рассуждения, за миллион (необязательно) | components/ai/prices.tsx |
| 49 | Receipt | Чек | components/ai/labels.ts |
| 50 | Recommended | Рекомендуемые | components/ai/model-picker.tsx |
| 51 | Recommended: Groq | Рекомендуем: Groq | components/ai/recommended.tsx |
| 52 | Refresh list | Обновить список | components/ai/model-picker.tsx |
| 53 | Refused | Отклонено | components/ai/labels.ts |
| 54 | Remove | Убрать | components/ai/caps.tsx |
| 55 | Remove the cap | Снять лимит | components/ai/resume-sheet.tsx |
| 56 | Remove this limit? | Снять этот лимит? | components/ai/caps.tsx |
| 57 | Replace key | Заменить ключ | components/ai/paste-key.tsx |
| 58 | Replaced | Заменена | components/ai/prices.tsx |
| 59 | Resume | Возобновить | components/ai/ai-attention.tsx |
| 60 | Resume AI | Возобновить ИИ | components/ai/resume-sheet.tsx |
| 61 | Resume now | Возобновить сейчас | components/ai/paused-banner.tsx |
| 62 | Review and save | Проверить и сохранить | components/ai/prices.tsx |
| 63 | Room photo | Фото комнаты | components/ai/labels.ts |
| 64 | Room photos merged | Фото комнаты объединены | components/ai/labels.ts |
| 65 | Run Test to check photos | Чтобы проверить фото, нажмите «Проверить» | components/ai/model-picker.tsx |
| 66 | Save a key first: Kept then loads the provider's models to choose from. | Сначала сохраните ключ: тогда Kept загрузит модели провайдера на выбор. | components/ai/advanced.tsx |
| 67 | Save and test | Сохранить и проверить | components/ai/paste-key.tsx |
| 68 | Save limit | Сохранить лимит | components/ai/caps.tsx |
| 69 | Save models | Сохранить модели | components/ai/advanced.tsx |
| 70 | Save price | Сохранить цену | components/ai/prices.tsx |
| 71 | Saving adds a new version from now. Calls already costed keep their price. | Сохранение добавляет новую версию с этого момента. Уже оценённые вызовы сохраняют свою цену. | components/ai/prices.tsx |
| 72 | search | поиск | components/ai/cap-bars.tsx |
| 73 | Search | Поиск | components/ai/caps.tsx |
| 74 | Search AI calls | Поиск вызовов ИИ | components/ai/call-list.tsx |
| 75 | Search index | Поисковый индекс | components/ai/labels.ts |
| 76 | Search matches names only | Поиск только по названиям | components/ai/search-by-name.tsx |
| 77 | Semantic search | Семантический поиск | components/ai/labels.ts |
| 78 | Set {0} a month | Задать лимит {0} в месяц | components/ai/cap-suggest.tsx |
| 79 | Set {0} tokens a month | Задать лимит токенов в месяц: {0} | components/ai/cap-suggest.tsx |
| 80 | Set a limit | Задать лимит | components/ai/caps.tsx |
| 81 | Set a limit for {0} | Задать лимит: {0} | components/ai/caps.tsx |
| 82 | Set a monthly limit? | Задать месячный лимит? | components/ai/cap-suggest.tsx |
| 83 | Set a price in Admin → AI | Задайте цену в разделе «Администрирование → ИИ» | components/ai/prices.tsx |
| 84 | Share | Поделиться | components/ai/call-list.tsx |
| 85 | Share it to save it to Files or send it on. | Поделитесь им, чтобы сохранить в «Файлы» или отправить дальше. | components/ai/call-list.tsx |
| 86 | Show as a table | Показать таблицей | components/ai/usage-charts.tsx |
| 87 | Show earlier versions | Показать прежние версии | components/ai/prices.tsx |
| 88 | Since {0} | С {0} | components/ai/prices.tsx |
| 89 | so far | пока | components/ai/usage-charts.tsx |
| 90 | Stop pricing | Прекратить оценку | components/ai/prices.tsx |
| 91 | Stop pricing {0}? | Прекратить оценку {0}? | components/ai/prices.tsx |
| 92 | Structured answers | Структурированные ответы | components/ai/paste-key.tsx |
| 93 | Structured answers: not given | Структурированные ответы: не получены | components/ai/paste-key.tsx |
| 94 | Task | Задача | components/ai/call-filters.tsx |
| 95 | Test | Проверить | components/ai/paste-key.tsx |
| 96 | Test connection | Проверить подключение | components/ai/labels.ts |
| 97 | Test needs a connection | Для проверки нужен интернет | components/ai/paste-key.tsx |
| 98 | Test used {0} tokens with <0>{1}</0> | Проверка: токенов {0}, модель <0>{1}</0> | components/ai/paste-key.tsx |
| 99 | Tests | Проверки | components/ai/usage-charts.tsx |
| 100 | That address is on a private network. On a self-hosted server, an instance admin can allow private addresses in Admin → Settings. | Этот адрес в частной сети. На своём сервере администратор сервера может разрешить частные адреса в разделе «Администрирование → Настройки». | components/ai/paste-key.tsx |
| 101 | That currency isn't turned on. An instance admin can add it. | Эта валюта не включена. Её может добавить администратор сервера. | components/ai/caps.tsx |
| 102 | That was a test with made-up photos; Kept's evaluation with real photos checks it again. Groq has no embeddings model, so semantic search needs another provider or stays keyword only. On the key tier Kept measured, Groq reads {low}–{high} photos a minute; Kept paces to it, so a {photos}-photo session is named over {fromMin}–{toMin} minutes while you carry on. | Это был тест на придуманных фото; оценка Kept на реальных фото проверит его ещё раз. У Groq нет модели эмбеддингов, поэтому для семантического поиска нужен другой провайдер, иначе поиск будет только по словам. На тарифе ключа, который измерял Kept, Groq читает {low}–{high} фото в минуту; Kept подстраивается под этот темп, поэтому сеанс из {photos} фото получает названия за {fromMin}–{toMin} мин, пока вы продолжаете работу. | components/ai/recommended.tsx |
| 103 | The account | Аккаунт | components/ai/cap-bars.tsx |
| 104 | the account's key | ключ аккаунта | components/ai/labels.ts |
| 105 | The account's lower cap applies first. | Сначала действует более низкий лимит аккаунта. | components/ai/cap-bars.tsx |
| 106 | the answer was cut off | ответ пришёл не полностью | components/ai/labels.ts |
| 107 | the answer wasn't in the shape Kept asked for | ответ был не в том формате, который запросил Kept | components/ai/labels.ts |
| 108 | The cheapest reliable result in Kept's test: about USD {perReceipt} a receipt, with <0>{0}</0>. On the key tier Kept measured, Groq reads {low}–{high} photos a minute; Kept paces to it. | Самый дешёвый надёжный результат в тесте Kept: около USD {perReceipt} за чек, с <0>{0}</0>. На тарифе ключа, который измерял Kept, Groq читает {low}–{high} фото в минуту; Kept подстраивается под этот темп. | components/ai/recommended.tsx |
| 109 | The first AI key is a secret Kept must be able to recover. Save the recovery kit on the status page, then paste the key again. | Первый ключ ИИ — это секрет, который Kept должен уметь восстановить. Сохраните набор для восстановления на странице состояния, затем вставьте ключ снова. | components/ai/paste-key.tsx |
| 110 | The listing has no prices Kept can use. | В прайс-листе нет цен, которые Kept может использовать. | components/ai/prices.tsx |
| 111 | The monthly cap is reached | Достигнут месячный лимит расходов | components/ai/paused-banner.tsx |
| 112 | the monthly cap was reached | достигнут месячный лимит расходов | components/ai/labels.ts |
| 113 | The monthly token limit is reached | Достигнут месячный лимит токенов | components/ai/paused-banner.tsx |
| 114 | the monthly token limit was reached | достигнут месячный лимит токенов | components/ai/labels.ts |
| 115 | The person who runs this server needs to save the recovery kit before the first AI key. Ask them, then paste the key again. | Перед первым ключом ИИ тот, кто управляет этим сервером, должен сохранить набор для восстановления. Попросите его об этом, затем вставьте ключ снова. | components/ai/paste-key.tsx |
| 116 | The photo request wasn't sent: AI may be paused, or the provider refused the key. | Запрос с фото не отправлен: возможно, ИИ на паузе или провайдер отклонил ключ. | components/ai/paste-key.tsx |
| 117 | the provider asked Kept to slow down | провайдер попросил Kept замедлиться | components/ai/labels.ts |
| 118 | the provider couldn't be reached | не удалось связаться с провайдером | components/ai/labels.ts |
| 119 | the provider declined it | провайдер отказался это обрабатывать | components/ai/labels.ts |
| 120 | the provider had an error | у провайдера произошла ошибка | components/ai/labels.ts |
| 121 | the provider refused the request | провайдер отклонил запрос | components/ai/labels.ts |
| 122 | the provider rejected the key | провайдер отклонил ключ | components/ai/labels.ts |
| 123 | the provider timed out | провайдер не ответил вовремя | components/ai/labels.ts |
| 124 | the provider's content filter declined it | контент-фильтр провайдера отказался это обрабатывать | components/ai/labels.ts |
| 125 | the provider's quota is used up | квота провайдера исчерпана | components/ai/labels.ts |
| 126 | the provider's rate limit was reached | достигнут лимит частоты запросов провайдера | components/ai/labels.ts |
| 127 | the request was more than the plan allows in one minute | запрос превысил то, что тариф разрешает за одну минуту | components/ai/labels.ts |
| 128 | The test didn't run | Проверка не запустилась | components/ai/paste-key.tsx |
| 129 | The whole account | Весь аккаунт | components/ai/caps.tsx |
| 130 | Thing | Вещь | components/ai/call-filters.tsx |
| 131 | This browser can't save files here. Open Kept in Safari to export it. | Этот браузер не может сохранять здесь файлы. Откройте Kept в Safari, чтобы экспортировать. | components/ai/call-list.tsx |
| 132 | This key pays for all of <0>{ownerName}</0>'s homes: <1>{list}</1>. | Этот ключ оплачивает все локации владельца <0>{ownerName}</0>: <1>{list}</1>. | components/ai/key-scope.tsx |
| 133 | This key pays for all of <0>{ownerName}</0>'s homes: <1>{list}</1>. <2>{personal}</2> uses your personal key if you add one. | Этот ключ оплачивает все локации владельца <0>{ownerName}</0>: <1>{list}</1>. <2>{personal}</2> использует ваш личный ключ, если вы его добавите. | components/ai/key-scope.tsx |
| 134 | This key pays for the homes your account owns. | Этот ключ оплачивает локации, которыми владеет ваш аккаунт. | components/ai/key-scope.tsx |
| 135 | This model can't read photos here. Pick another under Advanced. | Эта модель здесь не читает фото. Выберите другую в разделе «Дополнительно». | components/ai/paste-key.tsx |
| 136 | This month | Этот месяц | components/ai/settings-page.tsx |
| 137 | This provider has no embeddings model: search stays keyword only. | У этого провайдера нет модели эмбеддингов: поиск будет только по словам. | components/ai/model-picker.tsx |
| 138 | This provider lists no chat model. | У этого провайдера нет чат-моделей. | components/ai/model-picker.tsx |
| 139 | This provider lists no model that reads photos. | У этого провайдера нет моделей, которые читают фото. | components/ai/model-picker.tsx |
| 140 | This server, overall | Этот сервер в целом | components/ai/cap-bars.tsx |
| 141 | this server's key | ключ этого сервера | components/ai/labels.ts |
| 142 | This server's key pays for every location and person with no closer key. Limit what each account may spend below. | Ключ этого сервера оплачивает все локации и всех людей без более близкого ключа. Ниже можно ограничить, сколько тратит каждый аккаунт. | components/ai/key-scope.tsx |
| 143 | Time | Время | components/ai/call-list.tsx |
| 144 | Timed out | Время истекло | components/ai/labels.ts |
| 145 | Today's AI budget is used up | Дневной бюджет ИИ исчерпан | components/ai/paused-banner.tsx |
| 146 | today's AI budget was used up | дневной бюджет ИИ исчерпан | components/ai/labels.ts |
| 147 | Tokens | Токены | components/ai/call-detail.tsx |
| 148 | Tokens a day | Токенов в день | components/ai/caps.tsx |
| 149 | Tokens a minute | Токенов в минуту | components/ai/caps.tsx |
| 150 | Tokens a month | Токенов в месяц | components/ai/caps.tsx |
| 151 | Tokens are counted; the cost shows once an instance admin sets a price. | Токены считаются; стоимость появится, когда администратор сервера задаст цену. | components/ai/prices.tsx |
| 152 | Tokens are counted; the cost shows once the model has a price. | Токены считаются; стоимость появится, когда у модели будет цена. | components/ai/prices.tsx |
| 153 | Tokens by day | Токены по дням | components/ai/usage-charts.tsx |
| 154 | Tokens by day, stacked by task | Токены по дням, по задачам | components/ai/usage-charts.tsx |
| 155 | tokens vary | расход токенов разный | components/ai/what-uses-ai.tsx |
| 156 | Try again | Повторить | components/ai/model-picker.tsx |
| 157 | Type a model id instead. | Введите ID модели вручную. | components/ai/model-picker.tsx |
| 158 | Use Groq's listed price | Взять цену из прайс-листа Groq | components/ai/prices.tsx |
| 159 | Used for <0>{personal}</0>, your private threads, and questions that span owners. | Используется для <0>{personal}</0>, ваших личных бесед и вопросов, затрагивающих нескольких владельцев. | components/ai/key-scope.tsx |
| 160 | Used for your private threads, questions that span owners, <0>{personal}</0>, and a location you own and use alone that has no account key. | Используется для ваших личных бесед, вопросов, затрагивающих нескольких владельцев, <0>{personal}</0> и локации, которой вы владеете и пользуетесь сами, без ключа аккаунта. | components/ai/key-scope.tsx |
| 161 | Using | Используется | components/ai/key-scope.tsx |
| 162 | Version {0} | Версия {0} | components/ai/prices.tsx |
| 163 | Waiting for {provider}, about {secs} s | Ждём {provider}, около {secs} с | components/ai/status-line.tsx |
| 164 | Waiting for an AI provider, ask an admin to connect one | Ждём провайдера ИИ — попросите администратора подключить его | components/ai/status-line.tsx |
| 165 | Waiting for an AI provider. <0>Connect one in Settings → AI</0> | Ждём провайдера ИИ. <0>Подключите его в «Настройки → ИИ»</0> | components/ai/status-line.tsx |
| 166 | Waiting for the AI provider | Ждём провайдера ИИ | components/ai/extraction-status.tsx |
| 167 | Waiting: {0} | Ожидание: {0} | components/ai/extraction-status.tsx |
| 168 | Waiting: AI is paused | Ожидание: ИИ на паузе | components/ai/extraction-status.tsx |
| 169 | What for | Для чего | components/ai/call-detail.tsx |
| 170 | What is sent to {name} | Что получает {name} | components/ai/data-use-note.tsx |
| 171 | What is sent to the provider | Что отправляется провайдеру | components/ai/data-use-note.tsx |
| 172 | What uses AI in Kept | Что в Kept использует ИИ | components/ai/what-uses-ai.tsx |
| 173 | When | Когда | components/ai/call-detail.tsx |
| 174 | Where and who | Где и кто | components/ai/call-detail.tsx |
| 175 | Where your key lives | Где хранится ваш ключ | components/ai/settings-page.tsx |
| 176 | Who pays for AI | Кто платит за ИИ | components/ai/settings-page.tsx |
| 177 | Whose usage | Чей расход | components/ai/usage-page.tsx |
| 178 | Why: {0} | Причина: {0} | components/ai/call-detail.tsx |
| 179 | Why? | Почему? | components/ai/recommended.tsx |
| 180 | your AI provider | ваш провайдер ИИ | components/ai/labels.ts |
| 181 | Your CSV is ready | CSV готов | components/ai/call-list.tsx |
| 182 | Your key | Ваш ключ | components/ai/settings-page.tsx |
| 183 | Your limit in <0>{0}</0>'s account | Ваш лимит в аккаунте <0>{0}</0> | components/ai/caps.tsx |
| 184 | Your own key is for <0>{personal}</0>, your private threads, and questions that span owners. | Ваш собственный ключ — для <0>{personal}</0>, ваших личных бесед и вопросов, затрагивающих нескольких владельцев. | components/ai/settings-page.tsx |
| 185 | Your own key is for your private threads and questions that span owners. | Ваш собственный ключ — для ваших личных бесед и вопросов, затрагивающих нескольких владельцев. | components/ai/settings-page.tsx |
| 186 | Your personal key | Ваш личный ключ | components/ai/cap-bars.tsx |
| 187 | {0, plural, one {# moved in} other {# moved in}} | {0, plural, one {Перемещено сюда: #} few {Перемещено сюда: #} many {Перемещено сюда: #} other {Перемещено сюда: #}} | components/boxcheck/box-check-screen.tsx |
| 188 | {0, plural, one {# not here} other {# not here}} | {0, plural, one {Нет на месте: #} few {Нет на месте: #} many {Нет на месте: #} other {Нет на месте: #}} | components/boxcheck/box-check-screen.tsx |
| 189 | {0, plural, one {# of them} other {# of them}} | {0, plural, one {# из них} few {# из них} many {# из них} other {# из них}} | components/boxcheck/checklist.tsx |
| 190 | {0, plural, one {# partly here: the rest is marked not here} other {# partly here: the rest is marked not here}} | {0, plural, one {Частично на месте: #, остальное — нет на месте} few {Частично на месте: #, остальное — нет на месте} many {Частично на месте: #, остальное — нет на месте} other {Частично на месте: #, остальное — нет на месте}} | components/boxcheck/box-check-screen.tsx |
| 191 | {0, plural, one {# seen} other {# seen}} | {0, plural, one {На месте: #} few {На месте: #} many {На месте: #} other {На месте: #}} | components/boxcheck/box-check-screen.tsx |
| 192 | {0, plural, one {Box inside, # thing, not opened} other {Box inside, # things, not opened}} | {0, plural, one {Коробка внутри: # вещь, не открыта} few {Коробка внутри: # вещи, не открыта} many {Коробка внутри: # вещей, не открыта} other {Коробка внутри: # вещи, не открыта}} | components/boxcheck/checklist.tsx |
| 193 | {0} of {1} ticked | Отмечено {0} из {1} | components/boxcheck/box-check-screen.tsx |
| 194 | {missing, plural, one {# will be marked not here} other {# will be marked not here}} | {missing, plural, one {Будет отмечено «нет на месте»: #} few {Будет отмечено «нет на месте»: #} many {Будет отмечено «нет на месте»: #} other {Будет отмечено «нет на месте»: #}} | components/boxcheck/checklist.tsx |
| 195 | {name}: how many you found, out of {total} | {name}: сколько найдено из {total} | components/boxcheck/count-stepper.tsx |
| 196 | Box check done | Проверка коробки завершена | components/boxcheck/box-check-screen.tsx |
| 197 | Box check, in progress | Проверка коробки идёт | components/boxcheck/box-check-screen.tsx |
| 198 | Box inside, not opened | Коробка внутри, не открыта | components/boxcheck/checklist.tsx |
| 199 | Close box check | Закрыть проверку коробки | components/boxcheck/box-check-screen.tsx |
| 200 | Couldn't finish the check | Не удалось завершить проверку | components/boxcheck/box-check-screen.tsx |
| 201 | Couldn't undo that | Не удалось отменить | components/boxcheck/box-check-screen.tsx |
| 202 | Finish check | Завершить проверку | components/boxcheck/box-check-screen.tsx |
| 203 | Found | Найдено | components/boxcheck/count-stepper.tsx |
| 204 | Found here, from elsewhere | Найдено здесь, из другого места | components/boxcheck/checklist.tsx |
| 205 | Found here, moves into this box | Найдено здесь, переместится в эту коробку | components/boxcheck/checklist.tsx |
| 206 | Found something else | Нашлось что-то ещё | components/boxcheck/box-check-screen.tsx |
| 207 | From this phone, as of last sync {0} | С этого телефона, на момент последней синхронизации {0} | components/boxcheck/box-check-screen.tsx |
| 208 | It moves into this box when you finish. | Когда вы завершите, вещь переместится в эту коробку. | components/boxcheck/box-check-screen.tsx |
| 209 | Leave {0} out | Исключить: {0} | components/boxcheck/checklist.tsx |
| 210 | Loading the box | Загрузка коробки | components/boxcheck/box-check-screen.tsx |
| 211 | Name, or its code | Название или код | components/boxcheck/box-check-screen.tsx |
| 212 | Not on this phone | Нет на этом телефоне | components/boxcheck/box-check-screen.tsx |
| 213 | Nothing is recorded in this box. Add what you find in it. | В этой коробке ничего не записано. Добавьте то, что в ней найдёте. | components/boxcheck/box-check-screen.tsx |
| 214 | of {total} | из {total} | components/boxcheck/count-stepper.tsx |
| 215 | One fewer | Убавить | components/boxcheck/count-stepper.tsx |
| 216 | One more | Прибавить | components/boxcheck/count-stepper.tsx |
| 217 | Open this box once while online, then you can check it offline too. | Откройте эту коробку один раз с интернетом, и тогда её можно будет проверять и офлайн. | components/boxcheck/box-check-screen.tsx |
| 218 | Or search | Или найдите | components/boxcheck/box-check-screen.tsx |
| 219 | Results | Результаты | components/boxcheck/box-check-screen.tsx |
| 220 | Saved on this phone. It syncs when you're online. | Сохранено на этом телефоне. Синхронизируется, когда появится интернет. | components/boxcheck/box-check-screen.tsx |
| 221 | Scan its label | Отсканируйте её этикетку | components/boxcheck/box-check-screen.tsx |
| 222 | That label isn't on a thing in your Kept. | Эта этикетка не привязана ни к одной вещи в вашем Kept. | components/boxcheck/box-check-screen.tsx |
| 223 | That's already on the list. | Это уже в списке. | components/boxcheck/box-check-screen.tsx |
| 224 | That's in another location. Move it from its own page. | Это в другой локации. Переместите со страницы этой вещи. | components/boxcheck/box-check-screen.tsx |
| 225 | this box | эта коробка | components/boxcheck/box-check-screen.tsx |
| 226 | Ticked | Отмечено | components/boxcheck/box-check-screen.tsx |
| 227 | Undo | Отменить | components/boxcheck/box-check-screen.tsx |
| 228 | Undone | Отменено | components/boxcheck/box-check-screen.tsx |
| 229 | Unnamed | Без названия | components/boxcheck/box-check-screen.tsx |
| 230 | Unticked become <0>not here</0> when you finish. | Всё неотмеченное при завершении будет помечено как <0>нет на месте</0>. | components/boxcheck/box-check-screen.tsx |
| 231 | Viewers can't check boxes. Ask a member or an admin of this location. | Наблюдатели не могут проверять коробки. Попросите участника или администратора этой локации. | components/boxcheck/box-check-screen.tsx |
| 232 | What the box should hold | Что должно быть в коробке | components/boxcheck/checklist.tsx |
| 233 | {0, plural, one {Kept # file} other {Kept # files}} | {0, plural, one {Kept сохранил # файл} few {Kept сохранил # файла} many {Kept сохранил # файлов} other {Kept сохранил # файла}} | components/capture/capture-screen.tsx |
| 234 | {captured, plural, one {# captured} other {# captured}} | {captured, plural, one {Добавлено: #} few {Добавлено: #} many {Добавлено: #} other {Добавлено: #}} | components/capture/counter.tsx |
| 235 | {count, plural, one {# file arrived.} other {# files arrived.}} | {count, plural, one {Пришёл # файл.} few {Пришли # файла.} many {Пришло # файлов.} other {Пришло # файла.}} | components/capture/shared-sheet.tsx |
| 236 | {n, plural, one {# captured into {where}} other {# captured into {where}}} | {n, plural, one {Добавлено: # (место: {where})} few {Добавлено: # (место: {where})} many {Добавлено: # (место: {where})} other {Добавлено: # (место: {where})}} | components/capture/summary.tsx |
| 237 | {n, plural, one {# captured} other {# captured}} | {n, plural, one {Добавлено: #} few {Добавлено: #} many {Добавлено: #} other {Добавлено: #}} | components/capture/capture-screen.tsx |
| 238 | {n, plural, one {# photo} other {# photos}} | {n, plural, one {# фото} few {# фото} many {# фото} other {# фото}} | components/capture/room-tray.tsx |
| 239 | {n, plural, one {About # photo} other {About # photos}} | {n, plural, one {Около # фото} few {Около # фото} many {Около # фото} other {Около # фото}} | components/capture/room-tray.tsx |
| 240 | {n, plural, one {Send # photo} other {Send # photos}} | {n, plural, one {Отправить # фото} few {Отправить # фото} many {Отправить # фото} other {Отправить # фото}} | components/capture/room-tray.tsx |
| 241 | {synced, plural, one {# synced} other {# synced}} | {synced, plural, one {Синхронизировано: #} few {Синхронизировано: #} many {Синхронизировано: #} other {Синхронизировано: #}} | components/capture/summary.tsx |
| 242 | {waiting, plural, one {# waiting to sync} other {# waiting to sync}} | {waiting, plural, one {# ждёт синхронизации} few {# ждут синхронизации} many {# ждут синхронизации} other {# ждут синхронизации}} | components/capture/counter.tsx |
| 243 | {waiting, plural, one {Open to finish syncing (#).} other {Open to finish syncing (#).}} | {waiting, plural, one {Откройте, чтобы завершить синхронизацию (#).} few {Откройте, чтобы завершить синхронизацию (#).} many {Откройте, чтобы завершить синхронизацию (#).} other {Откройте, чтобы завершить синхронизацию (#).}} | components/capture/summary.tsx |
| 244 | + page to this receipt | + страница к этому чеку | components/capture/photo-to-this.tsx |
| 245 | + photo to this thing | + фото к этой вещи | components/capture/photo-to-this.tsx |
| 246 | <0>{name}</0>, <1>{meter}</1> | <0>{name}</0>, <1>{meter}</1> | components/capture/reading-target.tsx |
| 247 | <0>{name}</0>, <1>{meterLabel}</1> (<2>{unit}</2>) | <0>{name}</0>, <1>{meterLabel}</1> (<2>{unit}</2>) | components/capture/reading-target.tsx |
| 248 | a box | коробка | components/capture/place-chip.tsx |
| 249 | A computer: the camera icon in the address bar, then Allow. | Компьютер: значок камеры в адресной строке, затем «Разрешить». | components/capture/file-fallback.tsx |
| 250 | A reading goes on the thing whose meter it is, with the photo as proof. Only things with a meter are listed. | Показание сохраняется у вещи, которой принадлежит счётчик, а фото служит подтверждением. В списке только вещи со счётчиком. | components/capture/reading-target.tsx |
| 251 | A reading needs a meter: a car's odometer, a generator's hours. Add one on the thing's page, under Meters, then read it here. Until then, take the photo in Thing mode. | Для показания нужен счётчик: одометр машины, моточасы генератора. Добавьте его на странице вещи в разделе «Счётчики», а затем снимайте показание здесь. Пока его нет, снимайте фото в режиме «Вещь». | components/capture/reading-target.tsx |
| 252 | AI capture is off in <0>{0}</0>. An owner or admin can turn it on. | Добавление с ИИ выключено в локации <0>{0}</0>. Включить его может владелец или администратор. | components/capture/room-tray.tsx |
| 253 | Android: tap the icon beside the address, then Permissions › Camera › Allow. | Android: нажмите на значок рядом с адресом, затем Разрешения › Камера › Разрешить. | components/capture/file-fallback.tsx |
| 254 | Another app is using the camera. Close it, then come back. | Камеру использует другое приложение. Закройте его и вернитесь. | components/capture/file-fallback.tsx |
| 255 | Another place | Другое место | components/capture/room-grid.tsx |
| 256 | As of last sync, {asOf} | На момент последней синхронизации: {asOf} | components/capture/summary.tsx |
| 257 | Batch undone | Серия отменена | components/capture/capture-screen.tsx |
| 258 | Blank label | Пустая этикетка | components/capture/recognised.tsx |
| 259 | Camera access is off for Kept. | Доступ к камере для Kept выключен. | components/capture/file-fallback.tsx |
| 260 | Camera view | Камера | components/capture/capture-screen.tsx |
| 261 | Capture done | Добавление завершено | components/capture/summary.tsx |
| 262 | Capture into | Добавлять в | components/capture/place-chip.tsx |
| 263 | Capture into {name} | Добавлять в: {name} | components/capture/recognised.tsx |
| 264 | Capture mode | Режим добавления | components/capture/mode-strip.tsx |
| 265 | Captured. | Добавлено. | components/capture/counter.tsx |
| 266 | Captures that haven't synced are deleted from this phone. Synced drafts from this batch go to the trash. | Несинхронизированные добавления удаляются с этого телефона. Синхронизированные черновики из этой серии отправляются в корзину. | components/capture/capture-screen.tsx |
| 267 | Capturing into {path}. Change place | Добавляется в: {path}. Сменить место | components/capture/place-chip.tsx |
| 268 | Choose photos | Выбрать фото | components/capture/file-fallback.tsx |
| 269 | Choose the room or the box these photos are of, above. | Выберите выше комнату или коробку, где сделаны эти фото. | components/capture/room-tray.tsx |
| 270 | Choose what was read | Выберите, что было снято | components/capture/reading-target.tsx |
| 271 | Claim it | Привязать | components/capture/recognised.tsx |
| 272 | Compares your position with your locations on this phone. It is never sent or kept. | Сравнивает ваше положение с вашими локациями на этом телефоне. Никуда не отправляется и не хранится. | components/capture/place-chip.tsx |
| 273 | Couldn't check which things have a meter | Не удалось проверить, у каких вещей есть счётчик | components/capture/reading-target.tsx |
| 274 | Couldn't save that capture | Не удалось сохранить это добавление | components/capture/capture-screen.tsx |
| 275 | Couldn't undo the synced ones | Не удалось отменить синхронизированные | components/capture/capture-screen.tsx |
| 276 | Discard | Отбросить | components/capture/shared-sheet.tsx |
| 277 | Each one is saved and findable on this phone now. AI fills in details after sync; anything that needs you lands in the Inbox. | Каждое уже сохранено, и его можно найти на этом телефоне. ИИ дополнит детали после синхронизации; всё, что требует вашего участия, попадёт во «Входящие». | components/capture/summary.tsx |
| 278 | Each one is saved and findable on this phone now. Unnamed ones wait in the Inbox for a name. | Каждое уже сохранено, и его можно найти на этом телефоне. Безымянные ждут названия во «Входящих». | components/capture/summary.tsx |
| 279 | Enter the number on the meter, like 53000, or leave it empty. | Введите число со счётчика, например 53000, или оставьте пустым. | components/capture/capture-screen.tsx |
