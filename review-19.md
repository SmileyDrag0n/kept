# Batch 19 review (src/components/registries … src/components/scan/session)

Edit `tr-19.txt` (index|Russian), then `node .tmp/ru/tr2out.mjs 19 && node .tmp/ru/po.mjs merge 19`.

| # | English | Russian | File |
|---|---|---|---|
| 0 | Used by {0}. | Используют: {0}. | components/registries/type-editor.tsx |
| 1 | Used by imports and the API. Made from the label; English letters, digits and _. | Используется в импорте и API. Составляется из названия: английские буквы, цифры и _. | components/registries/field-sheet.tsx |
| 2 | Used up and restocked, like batteries. | Заканчивается и пополняется, как батарейки. | components/registries/labels.ts |
| 3 | Usual warranty | Обычная гарантия | components/registries/registry-page.tsx |
| 4 | Usual warranty, in months | Обычная гарантия, в месяцах | components/registries/registry-edit-sheet.tsx |
| 5 | vendor | продавец | components/registries/labels.ts |
| 6 | Vendor | Продавец | components/registries/registry-page.tsx |
| 7 | Warranty claim page | Страница для гарантийных обращений | components/registries/registry-edit-sheet.tsx |
| 8 | Warranty claims | Гарантийные обращения | components/registries/registry-page.tsx |
| 9 | Web link | Веб-ссылка | components/registries/labels.ts |
| 10 | What changes, by location | Что изменится, по локациям | components/registries/convert-field-sheet.household.tsx |
| 11 | Who can reveal {name} | Кто может видеть: {name} | components/registries/secret-policy-sheet.tsx |
| 12 | Working out what this changes | Выясняем, что это изменит | components/registries/impact-preview.tsx |
| 13 | Yes or no | Да или нет | components/registries/labels.ts |
| 14 | You can look, not change | Можно смотреть, но не менять | components/registries/account-switcher.tsx |
| 15 | You, the owner, can always reveal it. Each reveal is recorded in the history. | Вы, владелец, можете показать его всегда. Каждый показ записывается в историю. | components/registries/secret-policy-sheet.tsx |
| 16 | Your account's own kind | Собственный тип вашего аккаунта | components/registries/place-kinds.tsx |
| 17 | Your account's own type | Собственный тип вашего аккаунта | components/registries/type-editor.tsx |
| 18 | Your own | Собственный | components/registries/place-kinds.tsx |
| 19 | Your things of this type use the copy, and you can change it. | Ваши вещи этого типа используют копию, и вы можете её менять. | components/registries/type-editor.tsx |
| 20 | {0, plural, one {# thing in {where}} other {# things in {where}}} | {0, plural, one {# вещь, {where}} few {# вещи, {where}} many {# вещей, {where}} other {# вещи, {where}}} | components/reports/claim-pack.tsx |
| 21 | {0, plural, one {Downloaded # time} other {Downloaded # times}} | {0, plural, one {Скачано # раз} few {Скачано # раза} many {Скачано # раз} other {Скачано # раза}} | components/reports/claim-pack.tsx |
| 22 | {d, plural, one {# day} other {# days}} | {d, plural, one {# день} few {# дня} many {# дней} other {# дня}} | components/reports/claim-pack.tsx |
| 23 | {size}, kept until {keptUntil}. | {size}, хранится до {keptUntil}. | components/reports/claim-pack.tsx |
| 24 | A claim pack carries prices and documents, so only owners and admins make it. | В пакете для страховой есть цены и документы, поэтому создают его только владельцы и администраторы. | components/reports/claim-pack.tsx |
| 25 | A new link stops the old one working. | Новая ссылка отключит старую. | components/reports/claim-pack.tsx |
| 26 | A PDF for your insurer: each thing with its photo, brand, model, serial, purchase date and price, current value and receipts, with totals per room and per currency. | PDF для страховой: каждая вещь с фото, брендом, моделью, серийным номером, датой и ценой покупки, текущей стоимостью и чеками, с итогами по комнатам и валютам. | components/reports/insurance-report.tsx |
| 27 | A PDF of the things here, grouped by place, with their photos and short IDs. Prices are in it only where you can see them. | PDF со всеми вещами здесь, по местам, с фото и короткими ID. Цены есть только там, где вы их видите. | components/reports/print-sheet.tsx |
| 28 | A rate is missing, so there's no converted total | Не хватает курса, поэтому пересчитанного итога нет | components/reports/insurance-report.tsx |
| 29 | A report holds at most {max} things. Choose some places, types or tags to make it smaller. | В отчёт помещается не больше {max} вещей. Чтобы его уменьшить, выберите некоторые места, типы или теги. | components/reports/progress.tsx |
| 30 | A ZIP for your insurer: the insurance report, every receipt and invoice as you uploaded it, the photos, and a list of serial numbers. You share it with a link that expires. | ZIP для страховой: отчёт для страховой, все чеки и счета в том виде, в каком вы их загрузили, фото и список серийных номеров. Вы делитесь им по ссылке с ограниченным сроком. | components/reports/claim-pack.tsx |
| 31 | Add an email address to your account. | Добавьте в аккаунт адрес почты. | components/reports/print-sheet.tsx |
| 32 | Add exchange rates | Добавить курсы валют | components/reports/insurance-report.tsx |
| 33 | Also total in (optional) | Общий итог в валюте (необязательно) | components/reports/insurance-report.tsx |
| 34 | Anyone with the link can download what you paid, your receipts and the serial numbers, without signing in, until it expires or you revoke it. Passwords and codes are never in it. | Любой, у кого есть ссылка, может без входа скачать данные о том, сколько вы заплатили, ваши чеки и серийные номера, пока она не истечёт или вы её не отзовёте. Паролей и кодов там никогда нет. | components/reports/claim-pack.tsx |
| 35 | As of | На дату | components/reports/insurance-report.tsx |
| 36 | Ask the owner to set up email. | Попросите владельца настроить почту. | components/reports/print-sheet.tsx |
| 37 | Choose what goes in it | Выберите, что в него войдёт | components/reports/claim-pack.tsx |
| 38 | Copy it now: Kept shows it only this once. | Скопируйте её сейчас: Kept показывает её только один раз. | components/reports/claim-pack.tsx |
| 39 | Copy link | Скопировать ссылку | components/reports/claim-pack.tsx |
| 40 | Couldn't check on the claim pack | Не удалось проверить пакет для страховой | components/reports/claim-pack.tsx |
| 41 | Couldn't check on the PDF | Не удалось проверить PDF | components/reports/progress.tsx |
| 42 | Couldn't make the claim pack | Не удалось создать пакет для страховой | components/reports/claim-pack.tsx |
| 43 | Couldn't make the PDF | Не удалось создать PDF | components/reports/progress.tsx |
| 44 | Couldn't share the file. Try again. | Не удалось поделиться файлом. Попробуйте снова. | components/reports/claim-pack.tsx |
| 45 | Couldn't share the PDF. Try again. | Не удалось поделиться PDF. Попробуйте снова. | components/reports/progress.tsx |
| 46 | Create link | Создать ссылку | components/reports/claim-pack.tsx |
| 47 | Email isn't set up on this server. | На этом сервере не настроена почта. | components/reports/print-sheet.tsx |
| 48 | Email it to me | Прислать мне на почту | components/reports/print-sheet.tsx |
| 49 | Emailed to you: the whole location, with photos, as it is that day. Stop it in Settings → Me → Notifications. | На почту приходит вся локация с фото, какой она будет в тот день. Отключить: «Настройки → Я → Уведомления». | components/reports/print-sheet.tsx |
| 50 | Every month | Каждый месяц | components/reports/print-sheet.tsx |
| 51 | Every week | Каждую неделю | components/reports/print-sheet.tsx |
| 52 | For <0>{0}</0> | Локация: <0>{0}</0> | components/reports/insurance-report.tsx |
| 53 | For <0>{incidentName}</0> | Происшествие: <0>{incidentName}</0> | components/reports/insurance-report.tsx |
| 54 | For <0>{what}</0> | Для чего: <0>{what}</0> | components/reports/claim-pack.tsx |
| 55 | Gathering the files… | Собираем файлы… | components/reports/claim-pack.tsx |
| 56 | Get the ZIP | Получить ZIP | components/reports/claim-pack.tsx |
| 57 | I understand the link shares prices and documents | Я понимаю, что по ссылке доступны цены и документы | components/reports/claim-pack.tsx |
| 58 | Include ended things | Включить списанные вещи | components/reports/print-sheet.tsx |
| 59 | Include photos | Включить фото | components/reports/insurance-report.tsx |
| 60 | Include things in the Trash | Включить вещи из корзины | components/reports/print-sheet.tsx |
| 61 | It stops working at once, for everyone who has it. You can make a new one. | Она сразу перестанет работать у всех, у кого есть. Вы сможете создать новую. | components/reports/claim-pack.tsx |
| 62 | It was kept for {hours} hours and has been removed. Make it again. | Он хранился {hours} ч и уже удалён. Создайте его снова. | components/reports/progress.tsx |
| 63 | It was too big to finish. Choose some places, types or tags to make it smaller. | Он слишком большой и не был завершён. Чтобы его уменьшить, выберите некоторые места, типы или теги. | components/reports/progress.tsx |
| 64 | It's also on its way to your email. | Он также отправлен вам на почту. | components/reports/print-sheet.tsx |
| 65 | It's kept for {hours} hours. | Он хранится {hours} ч. | components/reports/progress.tsx |
| 66 | It's kept for 7 days. Make a new one from the incident or the selection. | Он хранится 7 дней. Создайте новый из происшествия или выбранных вещей. | components/reports/claim-pack.tsx |
| 67 | Kept converts only with a rate you entered, never an estimate. Add one dated on or before the report's day, or make the report without a converted total. | Kept пересчитывает только по курсу, который ввели вы, и никогда по приблизительному. Добавьте курс на дату отчёта или раньше либо создайте отчёт без пересчитанного итога. | components/reports/insurance-report.tsx |
| 68 | Kept emails this location's inventory every Monday morning. | Kept присылает инвентарь этой локации на почту каждый понедельник утром. | components/reports/print-sheet.tsx |
| 69 | Kept emails this location's inventory on the 1st of every month. | Kept присылает инвентарь этой локации на почту 1-го числа каждого месяца. | components/reports/print-sheet.tsx |
| 70 | Kept until {keptUntil}. | Хранится до {keptUntil}. | components/reports/claim-pack.tsx |
| 71 | last {lastDownload} | последний раз {lastDownload} | components/reports/claim-pack.tsx |
| 72 | Link expires {linkExpires} | Ссылка истекает {linkExpires} | components/reports/claim-pack.tsx |
| 73 | Link lasts | Срок ссылки | components/reports/claim-pack.tsx |
| 74 | Link revoked | Ссылка отозвана | components/reports/claim-pack.tsx |
| 75 | Make a claim pack from an incident's page, or select things in a location's list and choose Claim pack. | Создайте пакет для страховой на странице происшествия или выберите вещи в списке локации и нажмите «Пакет для страховой». | components/reports/claim-pack.tsx |
| 76 | Make another | Создать ещё один | components/reports/insurance-report.tsx |
| 77 | Make the claim pack | Создать пакет для страховой | components/reports/claim-pack.tsx |
| 78 | Making the claim pack | Создаётся пакет для страховой | components/reports/claim-pack.tsx |
| 79 | Making the PDF | Создаётся PDF | components/reports/progress.tsx |
| 80 | Making the PDF… | Создаётся PDF… | components/reports/progress.tsx |
| 81 | Missing rates | Недостающие курсы | components/reports/insurance-report.tsx |
| 82 | Never | Никогда | components/reports/print-sheet.tsx |
| 83 | New link | Новая ссылка | components/reports/claim-pack.tsx |
| 84 | No link yet. Nobody can download it until you make one. | Ссылки пока нет. Пока вы её не создадите, никто не сможет скачать пакет. | components/reports/claim-pack.tsx |
| 85 | No location to report on | Нет локации для отчёта | components/reports/insurance-report.tsx |
| 86 | No report for this incident | Для этого происшествия нет отчёта | components/reports/insurance-report.tsx |
| 87 | Not downloaded yet | Ещё не скачивали | components/reports/claim-pack.tsx |
| 88 | Only an owner or admin makes one | Создать его может только владелец или администратор | components/reports/claim-pack.tsx |
| 89 | Open PDF | Открыть PDF | components/reports/progress.tsx |
| 90 | Print inventory | Распечатать инвентарь | components/reports/print-sheet.tsx |
| 91 | QR codes | QR-коды | components/reports/print-sheet.tsx |
| 92 | Revoke the link? | Отозвать ссылку? | components/reports/claim-pack.tsx |
| 93 | Send it again | Отправить снова | components/reports/print-sheet.tsx |
| 94 | Share the ZIP | Поделиться ZIP | components/reports/claim-pack.tsx |
| 95 | Something went wrong on the server. Try again. | На сервере что-то пошло не так. Попробуйте снова. | components/reports/claim-pack.tsx |
| 96 | The insurance report needs Money on in a location, and a role that sees prices there. | Отчёту для страховой нужны локация с включённым разделом «Деньги» и роль, которой видны в ней цены. | components/reports/insurance-report.tsx |
| 97 | The insurance report needs Money on in its location, and a role that sees prices. | Отчёту для страховой нужны включённый раздел «Деньги» в его локации и роль, которой видны цены. | components/reports/insurance-report.tsx |
| 98 | This browser can't save files here. Open Kept in Safari to download it. | Этот браузер не может сохранять здесь файлы. Чтобы скачать, откройте Kept в Safari. | components/reports/claim-pack.tsx |
| 99 | This claim pack has expired | Срок хранения этого пакета истёк | components/reports/claim-pack.tsx |
| 100 | This includes prices and documents | Здесь есть цены и документы | components/reports/claim-pack.tsx |
| 101 | This PDF has expired | Срок хранения этого PDF истёк | components/reports/progress.tsx |
| 102 | Totals stay per currency; this adds one converted with your exchange rates. | Итоги остаются по каждой валюте; это добавит один общий, пересчитанный по вашим курсам. | components/reports/insurance-report.tsx |
| 103 | Values are the latest on or before this day. | Берётся последняя оценка на этот день или раньше. | components/reports/insurance-report.tsx |
| 104 | Waiting to start… | Ожидает запуска… | components/reports/claim-pack.tsx |
| 105 | What to include | Что включить | components/reports/print-sheet.tsx |
| 106 | Your link | Ваша ссылка | components/reports/claim-pack.tsx |
| 107 | Your own Kept makes the PDF here. This demo has no files. | PDF создаётся здесь в вашем собственном Kept. В этом демо файлов нет. | components/reports/progress.tsx |
| 108 | Your PDF is ready | Ваш PDF готов | components/reports/progress.tsx |
| 109 | {0, plural, one {# scan from while you were offline} other {# scans from while you were offline}} | {0, plural, one {# сканирование без интернета} few {# сканирования без интернета} many {# сканирований без интернета} other {# сканирования без интернета}} | components/scan/scan-screen.tsx |
| 110 | {0, plural, one {Carrying #} other {Carrying #}} | {0, plural, one {В руках: #} few {В руках: #} many {В руках: #} other {В руках: #}} | components/scan/scan-screen.tsx |
| 111 | {n, plural, one {Move # here} other {Move # here}} | {n, plural, one {Переместить сюда: #} few {Переместить сюда: #} many {Переместить сюда: #} other {Переместить сюда: #}} | components/scan/scan-screen.tsx |
| 112 | {n, plural, one {Put the thing you're carrying here?} other {Put the # things you're carrying here?}} | {n, plural, =1 {Положить сюда вещь, которую вы несёте?} one {Положить сюда # вещь, которую вы несёте?} few {Положить сюда # вещи, которые вы несёте?} many {Положить сюда # вещей, которые вы несёте?} other {Положить сюда # вещи, которые вы несёте?}} | components/scan/scan-screen.tsx |
| 113 | <0>Asset {legacy}</0> is on more than one thing you brought from Homebox. Pick the one in your hands. | <0>Актив {legacy}</0> есть у нескольких вещей, перенесённых из Homebox. Выберите ту, что у вас в руках. | components/scan/legacy-picker.tsx |
| 114 | A Kept code is 6 letters and digits, like 7KQ‑4MZ. | Код Kept — это 6 букв и цифр, например 7KQ‑4MZ. | components/scan/manual-code.tsx |
| 115 | A product | Товар | components/scan/barcode-sheet.tsx |
| 116 | A product barcode | Штрихкод товара | components/scan/barcode-sheet.tsx |
| 117 | A room, shelf or spot | Комната, полка или место | components/scan/claim-sheet.tsx |
| 118 | A serial number | Серийный номер | components/scan/barcode-sheet.tsx |
| 119 | A serial number or a barcode | Серийный номер или штрихкод | components/scan/barcode-sheet.tsx |
| 120 | Add as a new thing | Добавить как новую вещь | components/scan/barcode-sheet.tsx |
| 121 | Added {typed} | Добавлено: {typed} | components/scan/barcode-sheet.tsx |
| 122 | Added a new thing | Добавлена новая вещь | components/scan/barcode-sheet.tsx |
| 123 | Already claimed | Уже привязана | components/scan/claim-sheet.tsx |
| 124 | Asset {0} | Актив {0} | components/scan/outcome-sheet.tsx |
| 125 | Attach to <0>{0}</0> | Привязать: <0>{0}</0> | components/scan/claim-sheet.tsx |
| 126 | Attach to an existing place | Привязать к существующему месту | components/scan/claim-sheet.tsx |
| 127 | Attach to an existing thing | Привязать к существующей вещи | components/scan/claim-sheet.tsx |
| 128 | Camera switched | Камера переключена | components/scan/scanner-view.tsx |
| 129 | Camping box | Коробка для кемпинга | components/scan/claim-sheet.tsx |
| 130 | Check the code | Проверьте код | components/scan/outcome-sheet.tsx |
| 131 | Claim | Привязать | components/scan/claim-sheet.tsx |
| 132 | Claim this label | Привязать эту этикетку | components/scan/claim-sheet.tsx |
| 133 | Close scanner | Закрыть сканер | components/scan/scan-screen.tsx |
| 134 | Code on the label | Код на этикетке | components/scan/manual-code.tsx |
| 135 | Couldn't look that up. Try again. | Не удалось найти. Попробуйте снова. | components/scan/label-link.tsx |
| 136 | Couldn't move them. Try again. | Не удалось их переместить. Попробуйте снова. | components/scan/scan-screen.tsx |
| 137 | Find | Найти | components/scan/manual-code.tsx |
| 138 | Give the box a name. | Дайте коробке название. | components/scan/claim-sheet.tsx |
| 139 | Is this the code? | Код такой? | components/scan/outcome-sheet.tsx |
| 140 | It will check when you're online. | Проверка пройдёт, когда появится интернет. | components/scan/outcome-sheet.tsx |
| 141 | It's pending until it syncs. If another phone claimed it first, you'll be told. | Ожидает синхронизации. Если другой телефон привязал её раньше, вы об этом узнаете. | components/scan/claim-sheet.tsx |
| 142 | Its ID arrives when it syncs. | ID появится после синхронизации. | components/scan/barcode-sheet.tsx |
| 143 | Keep the code as | Сохранить код как | components/scan/barcode-sheet.tsx |
| 144 | Kept can't scan here | Здесь Kept не может сканировать | components/scan/scanner-view.tsx |
| 145 | Kept can't tell what this is from here. | Отсюда Kept не может определить, что это. | components/scan/scan-screen.tsx |
| 146 | Kept stores it as the serial number or the barcode: you pick. | Kept сохранит его как серийный номер или штрихкод: выбирать вам. | components/scan/barcode-sheet.tsx |
| 147 | Kept stores it as the serial number. | Kept сохранит его как серийный номер. | components/scan/barcode-sheet.tsx |
| 148 | Kept stores the barcode and serial number with it. | Kept сохранит вместе с вещью штрихкод и серийный номер. | components/scan/barcode-sheet.tsx |
| 149 | Kept stores the barcode with it. | Kept сохранит вместе с вещью штрихкод. | components/scan/barcode-sheet.tsx |
| 150 | Label claimed for {label} | Этикетка привязана: {label} | components/scan/claim-sheet.tsx |
| 151 | Label claimed for {label} on this phone | Этикетка привязана на этом телефоне: {label} | components/scan/claim-sheet.tsx |
| 152 | Looking it up needs a connection. | Для поиска нужен интернет. | components/scan/barcode-sheet.tsx |
| 153 | Looking it up… | Ищем… | components/scan/barcode-sheet.tsx |
| 154 | New box here | Новая коробка здесь | components/scan/claim-sheet.tsx |
| 155 | None of your labels has this code. | Среди ваших этикеток такого кода нет. | components/scan/outcome-sheet.tsx |
| 156 | Not a Kept label | Это не этикетка Kept | components/scan/outcome-sheet.tsx |
| 157 | Not found in the product databases. | В базах товаров не найдено. | components/scan/barcode-sheet.tsx |
| 158 | Not in your Kept | Нет в вашем Kept | components/scan/outcome-sheet.tsx |
| 159 | Nothing in the locations you belong to has this label. | В ваших локациях ни у чего нет такой этикетки. | components/scan/outcome-sheet.tsx |
| 160 | Open that box | Открыть ту коробку | components/scan/claim-sheet.tsx |
| 161 | Open that place | Открыть то место | components/scan/claim-sheet.tsx |
| 162 | Opening this phone's copy of your Kept… | Открываем копию вашего Kept на этом телефоне… | components/scan/barcode-sheet.tsx |
| 163 | Optional: without one it waits in the Inbox to be named. | Необязательно: без названия вещь будет ждать его во «Входящих». | components/scan/barcode-sheet.tsx |
| 164 | Pick it up | Взять | components/scan/scan-screen.tsx |
| 165 | Pick it up instead | Лучше взять эту вещь | components/scan/scan-screen.tsx |
| 166 | Pick things up first, then scan where they go. | Сначала возьмите вещи, затем отсканируйте, куда их положить. | components/scan/scan-screen.tsx |
| 167 | Point at a box's label, or the code on its contents sheet. | Наведите камеру на этикетку коробки или на код на её описи. | components/scan/scan-screen.tsx |
| 168 | Point at a Kept label, or a product's barcode. | Наведите камеру на этикетку Kept или штрихкод товара. | components/scan/scan-screen.tsx |
| 169 | Point at the label of the place or box they go in. | Наведите камеру на этикетку места или коробки, куда их положить. | components/scan/scan-screen.tsx |
| 170 | Product barcode | Штрихкод товара | components/scan/barcode-sheet.tsx |
| 171 | Read {shown} from the printed code | Прочитано с напечатанного кода: {shown} | components/scan/scan-screen.tsx |
| 172 | Read from the printed text, not a QR code. Check it against the label. | Прочитано с напечатанного текста, а не с QR-кода. Сверьте с этикеткой. | components/scan/outcome-sheet.tsx |
| 173 | Ready to look up | Можно искать | components/scan/manual-code.tsx |
| 174 | Resume session | Возобновить сеанс | components/scan/scan-screen.tsx |
| 175 | Scan again | Сканировать снова | components/scan/claim-sheet.tsx |
| 176 | Scan destination | Сканировать место | components/scan/scan-screen.tsx |
| 177 | Scan something else | Сканировать другое | components/scan/scan-screen.tsx |
| 178 | Scan to pick up | Сканировать вещи | components/scan/scan-screen.tsx |
| 179 | Search for it by name | Найдите по названию | components/scan/claim-sheet.tsx |
| 180 | Seen just now | Только что видели | components/scan/outcome-sheet.tsx |
| 181 | Start a session | Начать сеанс | components/scan/scan-screen.tsx |
| 182 | Switch camera | Переключить камеру | components/scan/scanner-view.tsx |
| 183 | Take it out of the tray | Отложить | components/scan/scan-screen.tsx |
| 184 | That's the code | Код верный | components/scan/outcome-sheet.tsx |
| 185 | The 6 characters printed under the QR code. | 6 символов, напечатанных под QR-кодом. | components/scan/manual-code.tsx |
| 186 | The camera is off in this demo. | В этом демо камера выключена. | components/scan/scanner-view.tsx |
| 187 | The lookup didn't answer. You can still add it. | Поиск не ответил. Вещь всё равно можно добавить. | components/scan/barcode-sheet.tsx |
| 188 | The old label keeps working. | Старая этикетка продолжает работать. | components/scan/outcome-sheet.tsx |
| 189 | The scanner didn't start. | Сканер не запустился. | components/scan/scanner-view.tsx |
| 190 | Things with this label | Вещи с этой этикеткой | components/scan/legacy-picker.tsx |
| 191 | This code isn't one of Kept's labels. It says: | Это код не с этикетки Kept. В нём написано: | components/scan/outcome-sheet.tsx |
| 192 | This label isn't on anything yet. Use it for: | Эта этикетка пока ни к чему не привязана. Что с ней сделать: | components/scan/claim-sheet.tsx |
| 193 | This label was claimed on another phone for “<0>{0}</0>”. | Эту этикетку привязали на другом телефоне: «<0>{0}</0>». | components/scan/claim-sheet.tsx |
| 194 | This phone doesn't have this code. | На этом телефоне такого кода нет. | components/scan/outcome-sheet.tsx |
| 195 | Type the code | Ввести код | components/scan/manual-code.tsx |
| 196 | Type the code printed under the QR code instead. | Введите код, напечатанный под QR-кодом. | components/scan/scanner-view.tsx |
| 197 | Use another label | Взять другую этикетку | components/scan/claim-sheet.tsx |
| 198 | Which one is it? | Какая из них? | components/scan/legacy-picker.tsx |
| 199 | Works offline. The claim stays pending until it syncs; if another phone claimed this label first, you'll be told. | Работает офлайн. Привязка ждёт синхронизации; если другой телефон привязал эту этикетку раньше, вы об этом узнаете. | components/scan/claim-sheet.tsx |
| 200 | You're carrying this one. | Эта вещь у вас в руках. | components/scan/scan-screen.tsx |
| 201 | {0, plural, one {# label read so far.} other {# labels read so far.}} | {0, plural, one {Пока прочитана # этикетка.} few {Пока прочитаны # этикетки.} many {Пока прочитано # этикеток.} other {Пока прочитано # этикетки.}} | components/scan/session/session-screen.tsx |
| 202 | {found} of {all} | {found} из {all} | components/scan/session/session-screen.tsx |
| 203 | {pct}% of things here have labels. | Этикетки есть у {pct}% вещей здесь. | components/scan/session/session-screen.tsx |
| 204 | A box you scan counts what's inside it | Если отсканировать коробку, считается и её содержимое | components/scan/session/session-screen.tsx |
| 205 | A count of <0>{0}</0> is open on this phone. | На этом телефоне открыт подсчёт: <0>{0}</0>. | components/scan/session/session-screen.tsx |
| 206 | A room can't be moved; scan things or boxes | Комнату переместить нельзя; сканируйте вещи или коробки | components/scan/session/session-screen.tsx |
| 207 | A session is open on this phone. | На этом телефоне открыт сеанс. | components/scan/session/session-screen.tsx |
| 208 | All of {0} | Вся локация «{0}» | components/scan/session/session-screen.tsx |
| 209 | Back to scanning | Вернуться к сканированию | components/scan/session/summary.tsx |
| 210 | Blank label {code} | Пустая этикетка {code} | components/scan/session/session-screen.tsx |
| 211 | Check a place or a box: see what's there and what's missing. Viewers' counts aren't saved. | Проверьте место или коробку: что на месте и чего не хватает. Подсчёты наблюдателей не сохраняются. | components/scan/session/session-screen.tsx |
| 212 | Check later ({0}) | Проверить позже ({0}) | components/scan/session/summary.tsx |
| 213 | Check later: {text} | Проверить позже: {text} | components/scan/session/session-screen.tsx |
| 214 | Claimed for <0>{label}</0> on this phone, until it syncs. | Привязана на этом телефоне до синхронизации: <0>{label}</0>. | components/scan/session/summary.tsx |
| 215 | Claimed for <0>{label}</0>. | Привязана: <0>{label}</0>. | components/scan/session/summary.tsx |
| 216 | Couldn't save on this phone. Try again. | Не удалось сохранить на этом телефоне. Попробуйте снова. | components/scan/session/summary.tsx |
| 217 | Couldn't save this session: you can no longer edit there. | Не удалось сохранить сеанс: вы больше не можете вносить там изменения. | components/scan/session/summary.tsx |
| 218 | Couldn't save this session. What it read is still on this phone. | Не удалось сохранить сеанс. Всё прочитанное осталось на этом телефоне. | components/scan/session/summary.tsx |
| 219 | Couldn't save your count of <0>{name}</0>: you can no longer edit there. | Не удалось сохранить ваш подсчёт (<0>{name}</0>): вы больше не можете вносить там изменения. | components/scan/session/summary.tsx |
| 220 | Couldn't undo: something it changed has changed since. | Не удалось отменить: что-то из изменённого с тех пор снова поменялось. | components/scan/session/summary.tsx |
| 221 | Count {0} | Пересчитать: {0} | components/scan/session/session-screen.tsx |
| 222 | Count in progress by <0>{0}</0> | Подсчёт уже идёт, считает <0>{0}</0> | components/scan/session/session-screen.tsx |
| 223 | Counting <0>{0}</0> | Пересчитать: <0>{0}</0> | components/scan/session/session-screen.tsx |
| 224 | Counts are off there | Подсчёты там выключены | components/scan/session/session-screen.tsx |
| 225 | Discard it and start another | Отбросить и начать другой | components/scan/session/session-screen.tsx |
| 226 | Discard this session? | Отбросить этот сеанс? | components/scan/session/session-screen.tsx |
| 227 | Everything you scan goes into a box. Tap Target, then scan the next box. | Всё, что вы сканируете, попадает в коробку. Нажмите «Куда», затем отсканируйте следующую коробку. | components/scan/session/session-screen.tsx |
| 228 | Everything you scan moves to a place or a box. | Всё, что вы сканируете, перемещается в место или коробку. | components/scan/session/session-screen.tsx |
| 229 | Find in this summary | Найти в этой сводке | components/scan/session/summary.tsx |
| 230 | Found ({0}) | Найдено ({0}) | components/scan/session/summary.tsx |
| 231 | found by <0>{0}</0> | кто нашёл: <0>{0}</0> | components/scan/session/summary.tsx |
| 232 | Found by others ({0}) | Найдено другими ({0}) | components/scan/session/summary.tsx |
| 233 | Found elsewhere ({0}) | Нашлось в другом месте ({0}) | components/scan/session/summary.tsx |
| 234 | Found short ({0}) | Нашлось не всё ({0}) | components/scan/session/summary.tsx |
| 235 | Going into {0} | Сейчас складываем в: {0} | components/scan/session/session-screen.tsx |
| 236 | I checked it | Проверено | components/scan/session/summary.tsx |
| 237 | in <0>{where}</0> | место: <0>{where}</0> | components/scan/session/session-screen.tsx |
| 238 | In another location ({0}) | В другой локации ({0}) | components/scan/session/summary.tsx |
| 239 | In repair ({0}) | В ремонте ({0}) | components/scan/session/summary.tsx |
| 240 | Include the places inside it | Включая места внутри | components/scan/session/session-screen.tsx |
| 241 | Join | Присоединиться | components/scan/session/session-screen.tsx |
| 242 | Last reads | Последние сканирования | components/scan/session/session-screen.tsx |
| 243 | Leave | Пропустить | components/scan/session/summary.tsx |
| 244 | Left out: {skipped} (trashed or no longer yours to change since). | Пропущено: {skipped} (уже в корзине или больше недоступно вам для изменения). | components/scan/session/summary.tsx |
| 245 | Lent out ({0}) | Одолжено ({0}) | components/scan/session/summary.tsx |
| 246 | Mark all not here | Отметить все: «нет на месте» | components/scan/session/summary.tsx |
| 247 | Mark not here | Нет на месте | components/scan/session/summary.tsx |
| 248 | Mark the rest not here | Остальное — «нет на месте» | components/scan/session/summary.tsx |
| 249 | Missing ({0}) | Не хватает ({0}) | components/scan/session/summary.tsx |
| 250 | Move all here | Переместить все сюда | components/scan/session/summary.tsx |
| 251 | Move to | Переместить в | components/scan/session/session-screen.tsx |
| 252 | Move to {0} | Переместить в: {0} | components/scan/session/session-screen.tsx |
| 253 | Moved: {moved}. | Перемещено: {moved}. | components/scan/session/summary.tsx |
| 254 | Moving to <0>{0}</0> | Переместить в: <0>{0}</0> | components/scan/session/session-screen.tsx |
| 255 | Nearly full: a session holds 5,000 labels. | Почти заполнено: в сеанс помещается 5000 этикеток. | components/scan/session/session-screen.tsx |
| 256 | No label ({0}) | Без этикетки ({0}) | components/scan/session/summary.tsx |
| 257 | Not counted: {area} ({0}) | Не пересчитано: {area} ({0}) | components/scan/session/summary.tsx |
| 258 | Not in your Kept ({0}) | Нет в вашем Kept ({0}) | components/scan/session/summary.tsx |
| 259 | Not matched: {text} | Не опознано: {text} | components/scan/session/session-screen.tsx |
| 260 | Nothing changes until you finish: the summary shows what was found, what's missing and what's elsewhere, and you choose what to save. | Ничего не меняется, пока вы не завершите: сводка покажет, что нашлось, чего не хватает и что лежит в другом месте, а вы выберете, что сохранить. | components/scan/session/session-screen.tsx |
| 261 | Now moving to {0} | Сейчас перемещаем в: {0} | components/scan/session/session-screen.tsx |
| 262 | Opening the session | Открываем сеанс | components/scan/session/session-screen.tsx |
| 263 | Others are counting here too: finishing needs a connection. | Здесь считают и другие: чтобы завершить, нужен интернет. | components/scan/session/summary.tsx |
| 264 | Pack into | Упаковать в | components/scan/session/session-screen.tsx |
| 265 | Pack into boxes | Упаковать по коробкам | components/scan/session/session-screen.tsx |
| 266 | Packing into <0>{0}</0> | Упаковать в: <0>{0}</0> | components/scan/session/session-screen.tsx |
| 267 | Pause | Пауза | components/scan/session/session-screen.tsx |
| 268 | Play a sample walk | Показать пример обхода | components/scan/session/camera.tsx |
| 269 | Print labels for the rest | Распечатать этикетки для остальных | components/scan/session/session-screen.tsx |
| 270 | Saved. | Сохранено. | components/scan/session/summary.tsx |
| 271 | Saving… | Сохраняем… | components/scan/session/summary.tsx |
| 272 | Scan a box's label | Отсканируйте этикетку коробки | components/scan/session/session-screen.tsx |
| 273 | Scan a place or a box | Отсканируйте место или коробку | components/scan/session/session-screen.tsx |
| 274 | Scan the box's label | Сканировать этикетку коробки | components/scan/session/session-screen.tsx |
| 275 | Scan the next box | Отсканируйте следующую коробку | components/scan/session/session-screen.tsx |
| 276 | Scan where things go next | Отсканируйте, куда складывать дальше | components/scan/session/session-screen.tsx |
| 277 | See this count | Посмотреть этот подсчёт | components/scan/session/summary.tsx |
| 278 | Seen: {seen}. Not here: {notHere}. Moved here: {moved}. | На месте: {seen}. Нет на месте: {notHere}. Перемещено сюда: {moved}. | components/scan/session/summary.tsx |
| 279 | Show more | Показать ещё | components/scan/session/summary.tsx |
