# Russian glossary for Kept's web app

Status: **APPROVED 2026-12-10**, every open choice settled. New terms from batch reviews are
added at the end, under "Added in review".

Sources: word counts over the 7331 English msgids (`node .tmp/ru/terms.mjs`), the Ukrainian
catalogue for how each concept was handled (`node .tmp/ru/pair.mjs <word>`), and the screens
the strings come from. Translated from English, not from Ukrainian.

## Style (decided)

- **вы**, lowercase. Buttons and menu items: infinitive («Сохранить», «Добавить вещь»).
  Instructions inside a sentence: imperative («Выберите место»).
- «Ёлочки», an em dash with spaces ( — ), Russian's comma `", "`. Numbers, dates, money from
  the formatter only.
- `{name}` stays in the nominative: «Владелец: {name}», «Удалить {name}?», never «Вещь {name}а».
  When a sentence would decline it, use a colon or a noun before it: «Одолжено: {name}».
- Short: nothing cut with "…" at 375 px. Prefer the shorter natural wording.
- **ё always** where it belongs: ещё, всё, счёт, удалён, перемещён, сохранён, учёт, отчёт,
  её, своё, приём, объём, расчёт, найдёт, пойдёт.
- Units (#509): кВт-ч (a hyphen: Kept's tests allow no middle dot), мм, см, м, л, кг, дюйм(а/ов), миля/мили/миль, «миль на галлон».
- Plurals: `one` / `few` / `many` / `other`, all four, always. `one` also covers 21, 31, 101,
  so it carries `#`; exactly one as a word goes in `=1`. `other` is the fraction form, same as
  `few` for nouns: «1,5 вещи», «2,5 раза».
- **Kept** stays in Latin letters and is never declined: «в Kept», «Kept сохраняет».
  Product names stay as they are: Home Assistant, Paperless-ngx, Homebox, Telegram.

## Things and where they are

| English | Russian | Notes |
|---|---|---|
| thing | **вещь** (вещи, вещей) | The core noun. «1 вещь, 2 вещи, 5 вещей, 21 вещь». Never «предмет» or «объект». |
| item | **позиция** (a line on a receipt or list); **элемент** (a generic UI item) | Kept says "thing" for what it stores, so "item" is rare. |
| location | **локация** | Home, Garage, Personal: a shared space with its own members. Feminine: «Личная», «новая локация». Short, matches what people see in apps; «место» is taken by place. |
| place | **место** (места, мест) | A room, shelf or box inside a location (the place tree). |
| room | комната | |
| box | коробка | |
| container | контейнер | |
| shelf | полка | |
| rack (equipment, 19-inch, U positions) | **стойка** | «В стойке», «Ширина стойки», «Юниты». Batch 01. |
| rack (shelving unit) | стеллаж | |
| drawer | ящик | |
| floor | этаж | |
| Personal (the location) | **Личная** | Agrees with «локация». |
| household | **дом**; **домохозяйство** where «дом» would read as the building | Not «семья». The label preset "Household" (lib/labels.ts) → «Дом». |
| inside / in it | внутри / в нём | |
| contents | содержимое | |
| quantity | количество | Short form «Кол-во» only if a column would cut. |

## Describing a thing

| English | Russian | Notes |
|---|---|---|
| type | **тип** | A thing's type (Phone, Furniture). |
| kind | **вид** | "changed kind" etc., kept apart from type. |
| field | **поле** | A type's field. «# поле, # поля, # полей». |
| field label / name | название поля | The printed label is «этикетка», never mix. |
| types & fields (the registry) | **типы и поля** | The registry screens; no separate word for "registry". |
| secret (field) | секретное поле / секрет | "is secret now" → «теперь секретное». |
| template | шаблон | |
| tag | тег (теги) | |
| note(s) | **заметки** (the Notes field on a thing); **примечание** (a remark on something) | «Сохранено в заметках», but «Импортировано с примечанием». Batch 11. |
| photo | фото (не склоняется) | |
| file | файл | |
| document | документ | |
| condition | состояние | "Condition report" → «Отчёт о состоянии». |
| brand | бренд; **марка** for vehicles | |
| model | модель | |
| serial number | серийный номер | Short «S/N» only where it would cut. |
| short ID | короткий ID | Stays Latin and LTR inside `.ltr`. |
| code | код | QR code → QR-код. |
| value | **стоимость** | What it is worth now. |
| price | **цена** | What was paid. |
| cost | **затраты** | Service cost, AI call cost; keeps «стоимость» for value. |
| currency | валюта | |
| kit | набор | |
| consumables | **расходники** | Stock that runs out: batteries, filters. |
| stock (consumable level) | запас | |

## Buying and protecting

| English | Russian | Notes |
|---|---|---|
| purchase | покупка | |
| receipt | чек | |
| warranty | гарантия | |
| insurance | **страховка** | Shorter than «страхование»; "insurance cover" → «страховое покрытие». |
| claim (against a warranty or insurer) | **обращение** | Neutral for both warranty and insurance. Not «претензия». |
| claim pack | **пакет для страховой** | The report + originals sent to an insurer. |
| claim (a label code, "Claim it") | **привязать** | Scan and capture: attach the code to a thing. Different word on purpose. |
| incident | **происшествие** | Burglary, fire, flood. More natural than «инцидент». |
| stolen / destroyed / lost | украдено / уничтожено / потеряно | |
| sold / given away / thrown away | продано / отдано / выброшено | |
| ended (a thing's life) | **списано** | A thing that is gone (списать, списанные вещи). Not «завершено». |
| report | отчёт | |
| export / import | экспорт / импорт (nouns); экспортировать / импортировать | |
| readable copy | **читаемая копия** | The HTML copy inside an export. |

## People and access

| English | Russian | Notes |
|---|---|---|
| account | **аккаунт** | Shorter than «учётная запись». |
| managed account | **управляемый аккаунт** | Peter, Alfred's son. |
| owner | владелец | Role and owner of a location. |
| admin | **администратор**; «админ» only where a chip would cut | Role in a location. |
| instance admin | администратор сервера | |
| instance | сервер | "Instance options" → «Параметры сервера». |
| member | участник | Role. |
| viewer | **наблюдатель** | Role: can see, not change. |
| person / people | человек / люди | |
| contact | контакт | Murdock. |
| invite | приглашение (noun); пригласить (button) | |
| sign in / sign out | войти / выйти (buttons); вход (noun) | "Sign-in link" → «ссылка для входа». |
| password | пароль | |
| passkey | **ключ доступа** | As Apple and Google say it in Russian. |
| two-factor | двухфакторная аутентификация; «2FA» where it would cut | |
| authenticator (app) | приложение-аутентификатор | |
| recovery kit | набор для восстановления | |
| backup code | резервный код | |
| token | токен | API token → API-токен. |
| share link | ссылка для доступа | |
| private | личное / закрытое by context | |

## Moving, labels and printing

| English | Russian | Notes |
|---|---|---|
| move (verb) | **переместить** | Move a thing to a place. |
| move (noun: moving house) | **переезд** | "Moves" → «Переезды». |
| moving box | коробка для переезда | |
| contents sheet | **опись** | What Russian movers call it; much shorter than «лист содержимого». |
| label (printed) | **этикетка** | |
| label maker / printer | принтер этикеток | |
| tape | **лента** | «Лента 12 мм». |
| print (button) | **распечатать**; печать (noun, menu heading) | The adjective stays «напечатанная этикетка». Batch 13 review. |
| scan | сканировать (button); сканирование (noun) | |
| capture | **добавление** | The quick-add flow. Kept apart from scan, as the uk catalogue test does: never «скан» in a Capture string. |
| map | **план** | The home's floor plan with racks and shapes. Not «карта». "Graph & 3D map" → «Граф и 3D-план». |
| shape | **фигура** | Map shapes (guitar, sofa). Not «форма», which reads as a UI form. |
| graph (view) | граф | "List, Grid, Graph or Map" → «Список, Сетка, Граф или План». |

## Lending

| English | Russian | Notes |
|---|---|---|
| lend | одолжить | |
| lent to {name} | **одолжено: {name}** | Keeps the name in the nominative. |
| on loan | одолжено | |
| loan(s), lending (section) | **одолженное** | «Займы» means money; avoid. |
| return(ed) | вернуть / возвращено | |

## Vehicles, meters, schedules

| English | Russian | Notes |
|---|---|---|
| vehicle | **транспорт** (headings); транспортное средство (in sentences, when needed) | |
| odometer | одометр | |
| reading | **показание** (показания) | Meter and odometer readings. |
| meter | счётчик | |
| fuel / fill | топливо / заправка | |
| service (vehicle) | **обслуживание**; «ТО» where it would cut | "Log service" → «Записать обслуживание». |
| schedule | график | |
| reminder | напоминание | |
| due / overdue | к сроку, срок / **просрочено** | "Due in 3 days" → «Через 3 дня» where it fits. |

## The app

| English | Russian | Notes |
|---|---|---|
| assistant | **помощник**; AI assistant → ИИ-помощник | |
| AI | ИИ | |
| AI provider | провайдер ИИ | |
| inbox | входящие | |
| search | поиск (field, heading); найти (button) | |
| filter | фильтр | |
| history | история | |
| settings | настройки | |
| trash | корзина | |
| archive / archived | архивировать / в архиве | |
| backup | резервная копия | |
| webhook | вебхук | |
| notification | уведомление | |
| offline / online | офлайн / онлайн | |
| device | устройство | |
| server | сервер | |
| region | регион | |
| digits | цифры | |

## Buttons and actions (infinitive)

| English | Russian | Notes |
|---|---|---|
| Add | Добавить | |
| Save | Сохранить | |
| Edit / Change | Изменить | |
| Delete | **Удалить** | Destroys it or sends it to the Trash. |
| Remove | **Убрать** | Takes it off a list, filter, place or group; nothing is destroyed. Uses «Удалить» only where English "Remove" really deletes. |
| Cancel | **Отмена** | The one noun-button, the standard dialog button; keeps «Отменить» for Undo. |
| Undo | Отменить | |
| Restore | Восстановить | |
| Open / Close | Открыть / Закрыть | |
| Copy | Скопировать | |
| Share | Поделиться | |
| Choose / Pick | Выбрать | |
| Confirm | Подтвердить | |
| Try again | Повторить | |
| Back / Next / Done | Назад / Далее / Готово | |
| Keep | Оставить (keep as is) / Сохранить (keep a record) | By context. |
| Download | Скачать | |
| Upload | Загрузить | |
| Turn on / off | Включить / Выключить; on / off (state) → вкл. / выкл. | |

## Messages

- "Couldn't …" (124×) → «Не удалось …»: «Не удалось сохранить план».
- "… saved / deleted / moved" toasts: short participles agreeing with the noun:
  «Вещь сохранена», «Место удалено», «Перемещено». With no noun: neuter «Сохранено».
- "Nothing … yet" → «… пока нет»: «Вещей пока нет».
- "Needs a connection" → «Нужно подключение».
- Loading states: «Загрузка…» (the ellipsis character, as in English).

## Added in review

| English | Russian | Notes |
|---|---|---|
| Needs a connection (offline) | **нужен интернет** | The device is offline. Not «подключение» (reads as linking an account or device), never «связать». Batch 01. |
| thread (assistant conversation) | **беседа** | «Новая беседа», «Ваши беседы». Batch 01. |
| Activity (the undo/audit feed) | **журнал** | «Отменить можно в журнале». Batch 01. |
| Counts / Box checks | **подсчёты** / **проверка коробок** | Batch 01. |
| email (address) | **почта**, «адрес почты» | «Изменить почту». Batch 01. |
| Name (shared label) | **название** | One msgid across 39 files; «Имя» only where a msgid is about a person alone. Batch 01. |
| From / To (ranges) | **от / до** | Dates, times, currencies. Batch 01. |
| provider | провайдер | AI and warranty provider share the msgid. Batch 01. |
| width in inches | `{width}″` | Avoids дюйм/дюйма/дюймов after a bare number. Batch 01. |
| a person in a past-tense sentence | no gendered verb | Use a label or passive: «Кто одолжил», «Кому одолжено», «Изменено: {name}», «… уже перемещено ({by})», «Включить может {who}». Batch 01. |
| N days without a plural argument | «{days} дн.» | Batch 01. |
| two-factor (short UI) | **2FA** in buttons, headings, states; full term in sentences | «Включить 2FA», «2FA выключена». Batch 02. |
| link / unlink (a sign-in method) | **привязать / отвязать** | «Не привязано». Batch 02. |
| Leave {name} | **покинуть локацию {name}** | The noun keeps the name nominative. Batch 02. |
| Paperwork / Insights / Highlights | **документы / аналитика / новинки** | Batch 02. |
| sidebar groups Main / Tools / Tracking | **главное / инструменты / учёт** | Batch 02. |
| Email-in | **приём почты** | Batch 02. |
| presets Essentials / Household | **«Основное» / «Дом»** | Batch 02. |
| Suggest where I am (setting) | **«Подсказывать, где я»** | Batch 02; check the setting's own msgid. |
| theme Light / Dark / System | **светлая / тёмная / как в системе** | Batch 02. |
| units Metric / Imperial | **метрические / имперские** | Batch 02. |
| position (GPS) | **координаты** | Batch 02. |
| embeddings | **эмбеддинги** | Batch 02. |
| Settings → AI → Advanced | **Настройки → ИИ → Дополнительно** | Paths quoted in text; check the tabs' msgids. Batch 02. |
| AI call / request | **вызов** / **запрос** | «# вызов ИИ»; one request can hold several call attempts. Batch 03. |
| cap, limit | **лимит** | «лимит расходов» (money), «лимит токенов». Batch 03. |
| budget | **бюджет** | Batch 03. |
| provider's price listing / price table | **прайс-лист** / **таблица цен** | Batch 03. |
| AI usage | **расход ИИ** | «Мой расход ИИ». Batch 03. |
| warranty kinds | гарантия производителя / магазина, расширенная гарантия, **защита по карте**, страховое покрытие | Batch 03. |
| reasoning effort | высокий / средний / низкий / минимальный | Batch 03. |
| nameplate | **табличка** | Batch 03. |
| call outcomes | OK → «Успешно»; Cut off (truncated) → **«Ответ неполный»**; Invalid answer → «Неверный ответ» | Batch 03 review. |
| Kept as a sentence subject | masculine | «Kept придержал вызов». Confirmed in batch 03 review. |
| Test connection (button) | «Проверить подключение» | Quoted in batch 03; keep the button identical. |
| box check statuses | not here → **нет на месте**; seen → **на месте**; ticked → **отмечено** | Counts after a colon: «Нет на месте: #». Batch 04. |
| capture counts | «Добавлено: #», «Синхронизировано: #»; into {where} → «(место: {where})» | Batch 04. |
| capture batch / draft / Discard | **серия** / **черновик** / **отбросить** | Batch 04. |
| One fewer / One more (stepper) | убавить / прибавить | Batch 04. |
| paid by {payer} | платит {payer} | Batch 04. |
| call outcomes (more) | Rate-limited → «Ограничение частоты»; Timed out → «Время истекло»; Refused → «Отклонено» | Batch 04. |
| Try again | **Повторить** | Shared msgid. Batch 04. |
| reasoning effort / re-run extraction | глубина рассуждений / распознать заново | Batch 04. |
| capture modes | **Вещь · Чек · Этикетка · Показание · Комната**; in text: режим «Вещь» | Tab strip like a camera app's. Confirmed in batch 04 review. |
| Admin (nav) in paths | «Администрирование → ИИ» | Quoted in batch 04; keep the nav item identical. |
| Meters (section) / Inbox | «Счётчики» / «Входящие» | Batch 04. |
| condition report | **акт осмотра** | walk-through → обход; Move-in / Move-out → Заезд / Выезд. Batch 05. |
| condition grades | Хорошо / **Средне** / Плохо / Повреждено | Batch 05. |
| Started by / Finished by {name} | «Кто начал:» / «Кто завершил:» | No gendered verb. Batch 05. |
| claim statuses | Открыто / В ремонте / Решено / Отклонено | Batch 05. |
| item whereabouts in a claim | Still here → «Пока у меня»; Gone for repair → «Отдано в ремонт» | Batch 05. |
| claim vendor row "At" / job card | «Куда» / акт | Batch 05. |
| Try Kept (demo) | **демо Kept** | Check the "Try Kept" button. Batch 05. |
| Keep / Keep as (received files) | Сохранить / Сохранить как | Batch 05. |
| shutter aria "Take photo: …" | «Снять: …» | Batch 05. |
| codes | format rule → правило формата; pattern → шаблон; asset ID → ID актива; asset sticker → инвентарная наклейка | Batch 05. |
| Capture (section, quoted) | «Добавление» | Matches the msgid "Capture". Fixed in batch 08. |
| Revoke / Revoked | **отозвать** / отозван | Tokens and apps. Batch 06. |
| Read only / Read and change | только чтение / чтение и изменение | Token scopes. Batch 06. |
| Connected apps | подключённые приложения | Batch 06. |
| iOS Shortcuts | app «Быстрые команды», a shortcut «быстрая команда»; actions «Получить содержимое URL», «Запросить ввод»; fields «Тело запроса», «Заголовки», «Текущая дата» | Russian iOS names. Batch 06. |
| PIN | **PIN-код** | Batch 06. |
| app lock / Keep offline | блокировка приложения / хранить офлайн | Batch 06. |
| count labels | «Не хватает: #», «Нашлось снова: #», «Новых пропаж: #»; Counted by → «Кто считал:»; "by {name}" → «автор: {name}» | Batch 06. |
| planned count | плановый подсчёт | Batch 06. |
| consumable levels | «Осталось: #»; Low / Enough → мало / достаточно; Keep at least → «Держать не меньше» | Batch 06. |
| Things you run out of (toggle) | «Расходники» | Same as the page. Batch 06. |
| document kinds | Договор / Осмотр / Страховка / Аренда / Лицензия; expiring document → документ со сроком; term → срок | Batch 06. |
| sections quoted in text | What to track → «Что отслеживать»; Scan → «Сканировать»; Settings → Connections → «Настройки → Подключения» | Check the nav items. Batch 06. |
| saved view | **подборка** | «Сохранить подборку», «Сохранённые подборки». Batch 07. |
| Display options / Layout / Group | параметры вида / раскладка / группировать | Batch 07. |
| filter operators | is any of → «любое из»; is none of → «ни одно из»; has all of → «содержит все» | Batch 07. |
| vendor | **продавец** | Store, online shop, service centre, station. Not «производитель» (that's a brand). Confirmed in batch 07 review. |
| filters | Borrowed → «Взятое»; Not sure where → «Неясно где»; Waiting for a place → «Ждут места»; Not seen for a long time → «Давно не видели» | Batch 07. |
| passphrase | **фраза-пароль** | «фразу-пароль», «фразой-паролем», «Фразы-пароли». Batch 07 review. |
| fill (fuel log entry) / charge / station | **заправка** / зарядка / **АЗС** | Station is АЗС so «заправка» stays the event. Confirmed in batch 07 review. |
| consumption / Full / Partial | расход / «Полный бак» / «Неполная» | Batch 07. |
| fuel units | л, гал, кВт-ч, л/100 км, миль/гал, миль/кВт-ч | Batch 07. |
| the tour / tip / chapter | **экскурсия** / подсказка / глава | Got it → «Понятно»; Show me → «Показать». Batch 08. |
| Needs you (home group) | «Ждёт вас» | Batch 08. |
| map Pins / Arrange / Floors | метки / расстановка / этажи | Batch 08. |
| buttons named in hints | Accept → «Принять»; Complete (schedule) → «Готово»; Mark returned → «Отметить возврат»; Start a session → «Начать сеанс»; scan modes «Подсчёт», «Упаковать в», «Переместить в» | Keep the buttons identical. Batch 08. |
| history rows | passive, no subject («Бренд изменён»); names after a colon; «Взято у: {person}», «Кто вернул: {person}», «Одолжено: {name}, кому: {person}»; Can't undo … → «с тех пор это меняли ({who})» | Batch 08. |
| incident kinds | Сломано / Кража со взломом / Уничтожено / Утилизировано; Appraisal → оценка; Covered → покрыто | Batch 08. |
| template | шаблон | Batch 08. |
| gear (rack) | оборудование | Batch 08. |
| loan (a log row) | **одалживание** | «Одалживание добавлено»; returned → «Одолженное возвращено». Never «займ». Batch 09. |
| incident kinds (more) | Fire → пожар; Flood → затопление; Loss → утрата; Other → другое | Batch 09. |
| Police / Insurer reference | номер дела в полиции / у страховщика | Batch 09. |
| valuations | Estimate → примерная оценка; Insurer's value → оценка страховщика; Appraisal → оценка | Batch 09. |
| Lifetime (warranty) / Offset (meter) / compartment | пожизненная / смещение / отсек | Batch 09. |
| Snooze | отложить | «График отложен», «Отложено до». Batch 09. |
| msgid "Kept" | «Kept» | One msgid for the app as actor and the "accepted" review state; upstream note for the PR. Batch 09. |
| Homebox item / location | **предмет** / локация Homebox | Apart from Kept's «вещь». Batch 10. |
| first home (checklist) | первая локация | «Создать первую локацию». Batch 10. |
| Get started / Shortcuts / Recent activity / All activity | С чего начать / Быстрые действия / Недавнее / Весь журнал | Home. Batch 10. |
| home tiles | due → «На подходе»; expiring → «Истекает»; low → «Мало»; Uncertain → «Неясно где»; Long unseen → «Давно не видели»; Borrowed in → «Взятое» | Batch 10. |
| install steps | «На экран «Домой»», «Установить приложение», «Добавить на главный экран», «Файл › Добавить в Dock» | OS menu names, not checked on a device. Batch 10. |
| import tiles | to add → новая вещь / новые вещи / новых вещей; in it → внутри | The number stands apart from the noun. Batch 10. |
| "Quantity in Homebox: 0" | stays English | The server writes it into the notes. Batch 10. |
| msgid "Value" | стоимость | Also a header value's placeholder in the label webhook form; upstream note for the PR. Batch 10. |
| Money / Contents (tab) / Sending (status) | «Деньги» / «Содержимое» / «Отправляется» | Quoted; keep their msgids identical. Batch 10. |
| map, mapping / Mapped (import columns) | **сопоставить, сопоставление** / «Сопоставлено» | Not «план», which is the home's map. Batch 11. |
| Leave out / Skip | **Пропустить** (both) | On a switch: «Не импортировать». Batch 11. |
| Needs a look | «Стоит проверить» | Batch 11. |
| labels over a list | Prices are in → «Валюта цен»; Dates are written as → «Формат дат»; Sign in with → «Способ входа» | Batch 11. |
| Manual link | **«Ссылка на инструкцию»** | For the ru row in `catalogue-words.test.ts`. Batch 11. |
| Homebox words | collection → коллекция; notifiers → каналы уведомлений; preset → шаблон; its menus stay in English | Batch 11. |
| Unplaced (area) | раздел «Без места» | Batch 11. |
| ended sold | списано как проданное | «Вещь … будет списана как проданная». Batch 11. |
| Admin → Currencies | «Администрирование → Валюты» | Quoted; keep the tab identical. Batch 11. |
| {shop} receipt | «Чек: {shop}» | Batch 12. |
| link a receipt line / a link | **привязать строку** / **привязка** | «Строк к привязке: 2». Batch 12. |
| label claims | **привязки этикеток**; already claimed → «уже привязана»; pending ID → временный ID | Batch 12. |
| Merge / Split | **Объединить** / **Разделить** | «Объединить с «{name}»». Batch 12. |
| doesn't fit (a reading) / couldn't apply (a change) | «не сходится» / «не применилось» | Batch 12. |
| Reject / Discard / Dismiss | **Отклонить / Отбросить / Скрыть** | Batch 12. |
| Mark # seen / Seen | «Отметить # вещь увиденной», «# вещей увиденными» / «Видели» | Batch 12 review. |
| Mine / Everyone's | «Мои» / «Все» | Batch 12. |
| number plate / expiry date / cover (photo) | **госномер** / дата окончания / обложка | Batch 12. |
| example amounts | decimal comma: «5800,00» | As the reader types them. Batch 12. |
| msgid "Set the type of {names}" | «Выбор типа: {names}» | A title and a done message in one msgid; upstream note for the PR. Batch 12. |
| Settings → Import | «Настройки → Импорт» | Quoted. Batch 12. |
| incidents | insurance report → **отчёт для страховой**; Mark these stolen → «Отметить украденными»; What it affected → «Что пострадало»; Take out → «Убрать» | An incident's name: «Пожар, 6 ноября 2026 г.». Batch 13. |
| kits | part → **часть**; Complete → **«Всё на месте»**; Put back → «Вернуть на место»; Elsewhere → «В другом месте»; With someone → «У кого-то» | Batch 13. |
| msgid "with <0>{0}</0>" | «({name})» | Two meanings in one msgid; upstream note for the PR. Batch 13. |
| insights | Under warranty → **на гарантии**; running cost → **затраты на содержание**; {year} so far → «{year} на сегодня»; valued → оценено | Batch 13. |
| label webhook | **вебхук этикеток**; receiver → **получатель**; sample → образец; header → заголовок; signature → подпись | Batch 13. |
| labels and printing | roll → рулон; sheet template → **шаблон листа**; correction → **поправка**; calibration → калибровка; batch → **партия**; blank label → **пустая этикетка**; copies → копии; margin → поле; gap → промежуток | Batch 13. |
| quoted in text | «Добавить в происшествие», «Выбрать», «Деньги» | Keep the buttons identical. Batch 13. |
| printing, confirming | Printed OK? → **«Всё распечаталось?»**; Yes, printed OK → «Да, распечаталось»; No, print again → «Нет, распечатать снова»; pending labels → **ожидающие этикетки**; unclaimed → неприсвоенные | Batch 14. |
| label types | label maker → **ленточный принтер**; label printer → принтер этикеток; label stock → тип этикеток; across / down → по горизонтали / по вертикали | Check the long ones at 375 px. Batch 14. |
| lending lines | With {who} → **«У кого: {who}»**; From {who} → **«Взято у: {who}»**; Lent to → «Кому одолжено: {who}»; due → **вернуть до**; came back → возвращено; Has from us → «Взято у нас»; Lent to us → «Одолжено нам» | The name stays nominative. Batch 14. |
| overdue / due | «Просрочено на # дней»; «Срок через # дней»; Due today → «Срок сегодня»; due date (loan) → срок возврата | Batch 14. |
| polite reminder | «вы», no gendered verb | A text the user sends to a friend. Batch 14 review. |
| mailbox | **почтовый ящик**; draft receipt → черновик чека; Security (TLS) → «Безопасность»; host → хост | Batch 14. |
| quoted in text | «Всё распечаталось?», «Распечатать ожидающие этикетки», «Входящие», «Безопасность» | Keep the buttons identical. Batch 14. |
| inventory (the report) | **инвентарь** | «опись» is only the moving box's contents sheet. Batch 15 review. |
| value and rates | valuation → **оценка**; exchange rate → **курс**; applies from → действует с | Batch 15. |
| moving, states | «Упаковано» / «В пути» / «Распаковано» (neuter); Packing up → «Откуда переезжаете»; Going to → «Куда переезжаете»; room it goes to → комната назначения | Batch 15. |
| notifications | notification centre → **центр уведомлений**; digest → **сводка**; quiet hours → **тихие часы**; calendar feed → **подписка на календарь**; push → push-уведомления, column «Push»; overdue loan → просроченный возврат; ntfy topic → тема; signing secret → секрет подписи | Batch 15. |
| joined / left a location | «{who} теперь в локации «{where}»» / «{who} больше не в локации «{where}»» | No gendered verb. Batch 15. |
| quoted in text | «Упаковано», «В пути», «В Kept», «Все локации» | Batch 15. |
| snapshot (backup) | **снапшот** | Not «снимок»: that is a small photo (batch 12). User, batch 16. |
| backups | the section Backups → **«Резервные копии»**; the process → резервное копирование; repository → репозиторий; restore drill → **проверка восстановления**; target → **место хранения**; bucket → бакет; endpoint → эндпоинт; worker → фоновый процесс; dump → дамп; run → запуск | Batch 16. |
| Daily / Weekly / Monthly (copies kept) | «Дневные» / «Недельные» / «Месячные» | Three narrow fields. Batch 16. |
| Failed jobs | **неудачные задания** | Batch 16. |
| Home Assistant's backup menu | «Настройки → Система → Резервное копирование» | From Home Assistant's own Russian. Batch 16. |
| msgid "Set" | «Задать» | A button, and a password's state; upstream note for the PR. Batch 16. |
| Paperless | link → привязать; unlink → отвязать; copy into Kept → скопировать в Kept | Batch 16. |
| quoted in text | «Резервные копии», «Проверить» (Test) | Batch 16. |
| furniture | shelving unit → **стеллаж**; cube shelf → стеллаж с ячейками; cube → **ячейка**; chest of drawers → комод; bookcase → книжный шкаф; closet → шкаф; compartment → **отсек** | Batch 17. |
| Spot (kind of place) | **место** | Same word as "place"; «Комната или место». Batch 17 review. |
| rack parts | rails → **направляющие**; front / rear → **спереди / сзади**; full / half depth → на всю глубину / на полглубины; place it, put down → «Поставить»; take off → снять с юнита | Batch 17. |
| Keep mine / Keep theirs | «Оставить моё» / «Оставить чужое» | Batch 17. |
| Sort Unplaced | «Разобрать «Без места»» | Batch 17. |
| move to trash | **убрать в корзину** | Things and places. Batch 17. |
| tile sizes | «Мелкий» / «Средний» / «Крупный» | Batch 17. |
| Fold all / Open all | «Свернуть все» / «Развернуть все» | Batch 17. |
| kind (of a field) | **тип поля** | Text, number, date… A place's kind is «тип места». Batch 18. |
| msgid "Number" | **«Число»** | A field's kind, and a moving box's number; upstream note for the PR. User, batch 18. |
| types | capabilities → **свойства**; inherit → наследовать; Customise → **«Настроить»**; built in → **встроенный**; metered → со счётчиком; serialized → с серийным номером; consumable → расходник; choices → варианты; field group → группа полей | Batch 18. |
| Make secret / Make plain / Policy | «Сделать секретным» / «Сделать обычным» / **«Правило»** | Batch 18. |
| Fits (a reading) / It's right | «Сходится» / «Всё верно» | Batch 18. |
| Untitled, Unnamed | «Без названия» | Batch 18. |
| msgid "Target" | **«Куда»** | The scan session's button and the backup form's field; upstream note for the PR. User, batch 19. |
| msgid "Leave" | **«Пропустить»** | "Leave it as it is" and the button under "Leave without saving?" → «Пропустить сохранение и выйти?»; upstream note. Batch 19. |
| the tray (things you carry) | no noun: **«В руках: #»**; Pick up → **«Взять»**; Take out of the tray → **«Отложить»**; Scan destination → «Сканировать место»; Scan to pick up → «Сканировать вещи» | Batch 19. |
| asset (Homebox) | **актив** | «Актив 000-123», «ID активов». Batch 19. |
| count summary | Found short → «Нашлось не всё»; Missing → «Не хватает»; Found elsewhere → «Нашлось в другом месте»; Not counted → «Не пересчитано»; I checked it → «Проверено»; found by → «кто нашёл:» | Batch 19. |
| Not in your Kept / lookup | «Нет в вашем Kept» / поиск; product databases → базы товаров | Batch 19. |
| Print inventory / As of / converted total | «Распечатать инвентарь» / «На дату» / пересчитанный итог | Batch 19. |
| Complete / Done (schedule) | button «Готово»; state and message **«Выполнено»**; Completes → «Выполненные графики» | Batch 20. |
| Skip once / Skipping once / Unsnooze | «Пропустить раз» / «Один раз пропускается» / **«Не откладывать»** | The message after: «Откладывание снято». User, batch 20. |
| service lines | line items → **строки**; Labour → работа; Part → **запчасть**; Fluid → жидкость; Cost each → цена за единицу; from stock → из запасов | A kit's part is «часть». Batch 20. |
| read-only link | **ссылка для просмотра**; «Поделиться ссылкой для просмотра» | «Срок действия этой ссылки истёк». Batch 20. |
| matched by meaning / keyword results | «найдено по смыслу» / «результаты по словам» | Batch 20. |
| "{who} changed this since you opened it" | «Изменилось с тех пор, как вы это открыли ({who}).» | No gendered verb. Batch 20. |
| lifecycle (in use, sold, lost…) | **статус** | «Изменить статус»; not «жизненный цикл», which is the whole path. end details → данные о списании; Back in use → «Снова используется». Batch 21 review. |
| Re-type / Change type | **«Изменить тип»** | Batch 21. |
| convert to a room or spot | **преобразовать в комнату или место** | Batch 21. |
| links (between things) | **связи**, «Связать с вещью» | «Аксессуар для» / «Аксессуар», «Запчасть» (for "Has …"), «В комплекте с»; «ссылка» is a web link. User, batch 21. |
| templates | Place templates → **шаблоны мест**; share with a location → **открыть доступ**; Shared with # → «Доступен в # локациях»; Across / Up → «В ширину» / «В высоту» | Batch 21. |
| tag colours | Amber → янтарный; Cyan → голубой; Teal → бирюзовый; Violet → фиолетовый; Indigo → индиго | Batch 21. |
| conflict: {who}'s / Yours | «Вариант: {who}» / **«Ваш вариант»** | Batch 21. |
| Fits / Fits turned (size) | «Помещается» / «Помещается, если повернуть» | A reading's Fits is «Сходится». Batch 21. |
| links between things, the rest | «Запчасть для», «Расходник для» / «Расходник», «Замена для» / «Замена», «Связано с» | Batch 22. |
| too wide / deep / high by {by} | «Не помещается: ширина / глубина / высота больше на {by}» | Batch 22. |
| estimate (from usage) | **прогноз**; estimated ~{day} → «ожидается ~{day}» | A valuation's Estimate is «примерная оценка». Batch 22. |
| "from a photo by {name}" | «по фото, {name}»; typed by → «вручную, {name}» | No gendered verb. Batch 22. |
| registration card / licence | **свидетельство о регистрации** / лицензия | Batch 22. |
| convert the readings / relabel only | **преобразовать показания** / изменить только обозначение | Batch 22. |
| Put them back / Unarchive | «Вернуть на место» / **«Вернуть из архива»** | Batch 22. |
| usual vehicle jobs | замена масла, перестановка шин, тормозная жидкость, воздушный фильтр | Batch 22. |
| costs | the Costs tab → затраты; a document's or a call's cost → стоимость | Batch 22. |
| location kinds | дом, квартира, гараж, **склад** (storage unit), офис, **дача** (vacation home) | Storage room → кладовая; hallway → коридор. Batch 23. |
| presets | «Основное» / «Дом» / **«Полный»** (Complete) | Batch 23. |
| module names | «Расходники» (Things you run out of), «Добавление с ИИ», «ИИ-ассистент», «Переезд», «Деньги и траты» | Batch 23. |
| floor plan (the uploaded picture) | **план этажа** | Plain «план» is the map. Batch 23. |
| counts on the map and graph | label first: «скоро срок: #», «одолжено: #», «мало осталось: #» | Batch 23. |
| Go in / Add on it | **«Внутрь»** / «Поставить сюда» | Batch 23. |
| webhook delivery | **доставка**; Failing → «Сбой»; Gave up → «Попытки прекращены»; signing secret → секрет подписи | Batch 23. |
| map shapes A to G | cube shelf → стеллаж с ячейками; cube storage → ячейки для хранения; area → зона; basket → корзинка; deck → настил | Batch 23. |
| things standing on things (map) | «Поставить на…», «Куда поставить «{0}»», «Сверху», «на «{host}»»; Take off → «Снять»; Take off the map → «Убрать с плана» | Batch 24. |
| map shapes G to Z | counter → столешница; planter → кашпо; power strip → удлинитель; UPS → ИБП; workbench → верстак; small thing / device → «Мелкая вещь» / «Мелкое устройство» | Batch 24. |
| throw away (changes) | **отбросить**, like Discard | Batch 24. |
| Join {name} | «Присоединиться: {name}»; {inviter} invites you to → «{inviter} приглашает вас в локацию» | Batch 24. |
| setup code / instance options | **код настройки** / настройки сервера | Batch 24. |
| diagnostics | диагностика; Works / Doesn't work → «Работает» / «Не работает»; the checks → проверка | Batch 24. |
| alert (admin) | **оповещение**; {n} open → «Открыто: {n}» | Batch 25. |
| signed out everywhere | «{who}: сеансы завершатся на всех устройствах» | No gendered verb. Batch 25. |
| joined {date} / Active {when} | «в Kept с {date}» / «Активность: {when}» | Batch 25. |
| Delete permanently / Goes for good on | «Удалить навсегда» / «Удалится навсегда» | Batch 25. |
| recovery kit, I've kept it | «Набор сохранён» | Batch 25. |
| Label everything here / unprinted | «Этикетки для всего здесь» / «Этикетки для всего, где их нет» | Batch 25. |
| partition (database) / former addresses | секция / прежние адреса | Batch 25. |
| alert resolved | «закроет это оповещение»; Resolved → **«Закрыто»** | A claim's Resolved stays «Решено». Batch 26. |
| sign someone out everywhere | **«Завершить все сеансы»**; your own → «Выйти на всех других устройствах» | Batch 26. |
| Make admin / Remove as admin | «Назначить администратором» / «Снять с роли администратора» | Batch 26. |
| require two-factor | «Требовать 2FA»; required → «нужна 2FA» | Batch 26. |
| Out now (loan) / Out: lent | «Ещё не возвращено» / «Одолженное другим» | Batch 26. |
| Printed OK / Not printed | «Распечатался» / «Не распечатался» | Answers to «Этот лист распечатался?». Batch 26. |
| Trashed {when} / Was in | «Убрано в корзину {when}» / «Раньше здесь:» | Batch 26. |
| Welcome, {name} | **«Добро пожаловать, {name}»** | User, batch 26. |
| "It works once, for an hour" (a link) | **«Ссылка одноразовая и действует 1 час»** | Not «один раз, в течение часа». User, batch 27. |
| Sign in as a page title | «Вход в Kept»; the button → «Войти» | Batch 27. |
| {app} wants to use your Kept / Deny | «{app} запрашивает доступ к вашему Kept» / «Отклонить» | Batch 27. |
| Use a … instead (sign-in) | «Ввести резервный код», «Ввести код из приложения», «Использовать ключ доступа» | Batch 27. |
| settings paths | always in quotes: «Настройки → Подключения» | Batch 27. |
| compartments / layout / cubes | **отсеки** / **раскладка** / ячейки; {n} across, {n} up → «{n} в ширину, {n} в высоту» | Batch 28. |
| new ones go / taken out | «Новые отсеки» / «Убираются» + «Снизу», «Сверху», «Слева», «Справа» | Batch 28. |
| Write / Preview (Markdown) | «Правка» / «Предпросмотр» | Batch 28. |
| Admin alerts | «Оповещения администратора» | Batch 28. |
| built-in types and fields | Console → игровая приставка; Car → машина; Storage / RAM → **встроенная** / **оперативная память**; Battery platform → **аккумулятор**; Combination → кодовая комбинация | In `builtin-names.ts`. |
| Capture (the screen, tab and button) | **«Съёмка»**; "in Capture" → «в разделе «Съёмка»»; captures (the results) stay «добавления»; AI capture → «Добавление с ИИ» | Changed after the screen check: «Добавление» broke on phones. |
| Overdue / Expiring / Scan a label (tiles) | **«Просрочка»** / **«Истекает»** / **«Скан этикетки»** | Changed after the screen check. |
| Export CSV / Merge into… (header buttons) | «Экспорт CSV» / «Слить с…» | Short, so the page title fits. |
| AI assistant | **«ИИ-помощник»** | Replaces «ИИ-ассистент» (batch 23). |
| floor (covering) | **пол**; floor (storey) → этаж | «Изменён пол: …, Дерево → Плитка». |
| Filters (the button above a list) | **«Фильтр»**, singular | Three buttons share one row at 375 px; the audit spec checks it. |
