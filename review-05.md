# Batch 05 review (src/components/capture … src/components/condition)

Edit `tr-05.txt` (index|Russian), then `node .tmp/ru/tr2out.mjs 05 && node .tmp/ru/po.mjs merge 05`.

| # | English | Russian | File |
|---|---|---|---|
| 0 | Find a place | Найти место | components/capture/place-chip.tsx |
| 1 | Finding things with a meter… | Ищем вещи со счётчиком… | components/capture/reading-target.tsx |
| 2 | Finding where you are… | Определяем, где вы… | components/capture/place-chip.tsx |
| 3 | Five photos at most. Send these, then take the next wall. | Не больше пяти фото. Отправьте эти, затем снимайте следующую стену. | components/capture/capture-screen.tsx |
| 4 | From the label, tap to change | По этикетке, нажмите, чтобы изменить | components/capture/place-chip.tsx |
| 5 | from this phone, as of last sync {asOf} | с этого телефона, на момент последней синхронизации {asOf} | components/capture/recognised.tsx |
| 6 | Gallery | Галерея | components/capture/gallery-import.tsx |
| 7 | Hold steady, fill the frame, original kept | Держите ровно, заполните кадр, оригинал сохранится | components/capture/capture-screen.tsx |
| 8 | How to allow it | Как разрешить | components/capture/file-fallback.tsx |
| 9 | In Try Kept no AI runs: every room photo gives the same sample results. | В демо Kept ИИ не работает: любое фото комнаты даёт одни и те же примерные результаты. | components/capture/room-tray.tsx |
| 10 | In your own Kept, Capture opens the camera here. Photos you pick stay in this tab. | В вашем собственном Kept раздел «Добавление» открывает здесь камеру. Выбранные фото остаются в этой вкладке. | components/capture/file-fallback.tsx |
| 11 | iPhone: Settings › Safari › Camera › Allow, then reopen Kept. | iPhone: Настройки › Safari › Камера › Разрешить, затем снова откройте Kept. | components/capture/file-fallback.tsx |
| 12 | Keep | Сохранить | components/capture/shared-sheet.tsx |
| 13 | Keep as | Сохранить как | components/capture/shared-sheet.tsx |
| 14 | Keep capturing | Продолжить добавление | components/capture/summary.tsx |
| 15 | Kept can't use the camera | Kept не может использовать камеру | components/capture/file-fallback.tsx |
| 16 | Kept label in view | В кадре этикетка Kept | components/capture/recognised.tsx |
| 17 | Kept lists what is in it in your Inbox. | Kept перечислит, что в ней, во «Входящих». | components/capture/capture-screen.tsx |
| 18 | Kept takes photos and PDFs. Share those, or use Gallery. | Kept принимает фото и PDF. Поделитесь ими или выберите из галереи. | components/capture/share-arrival.tsx |
| 19 | Kept wasn't ready to receive files on this device yet. It is now: go back to the other app and share again. | Kept ещё не был готов принимать файлы на этом устройстве. Теперь готов: вернитесь в другое приложение и поделитесь снова. | components/capture/share-arrival.tsx |
| 20 | Label | Этикетка | components/capture/mode-strip.tsx |
| 21 | Label photos go on <0>{0}</0> | Фото этикетки — к вещи <0>{0}</0> | components/capture/capture-screen.tsx |
| 22 | Last place, tap to change | Последнее место, нажмите, чтобы изменить | components/capture/place-chip.tsx |
| 23 | Last saved: {lastName}, ID pending | Последнее сохранённое: {lastName}, ID ещё не присвоен | components/capture/capture-screen.tsx |
| 24 | Location access is off for Kept in this browser's settings. | Доступ к местоположению для Kept выключен в настройках этого браузера. | components/capture/place-chip.tsx |
| 25 | Meters | Счётчики | components/capture/reading-target.tsx |
| 26 | Name (optional) | Название (необязательно) | components/capture/name-field.tsx |
| 27 | Nearby, tap to change | Рядом, нажмите, чтобы изменить | components/capture/place-chip.tsx |
| 28 | Needs a connection. The rest were taken back. | Нужен интернет. Остальные отменены. | components/capture/capture-screen.tsx |
| 29 | No AI provider that reads photos is set up. Ask your instance admin. | Не настроен провайдер ИИ, который читает фото. Обратитесь к администратору сервера. | components/capture/room-tray.tsx |
| 30 | No AI runs in this demo | В этом демо ИИ не работает | components/capture/room-tray.tsx |
| 31 | None of your locations is nearby. | Ни одной вашей локации поблизости. | components/capture/place-chip.tsx |
| 32 | Not available on this device. | Недоступно на этом устройстве. | components/capture/place-chip.tsx |
| 33 | Not now | Не сейчас | components/capture/recognised.tsx |
| 34 | Not on this phone. Kept checks it when you open it online. | Не на этом телефоне. Kept проверит это, когда вы откроете его с интернетом. | components/capture/recognised.tsx |
| 35 | Note (optional) | Примечание (необязательно) | components/capture/name-field.tsx |
| 36 | Nothing here has a meter yet | Здесь пока нет вещей со счётчиком | components/capture/reading-target.tsx |
| 37 | Nothing on this phone yet. Open Kept once while online to bring your places. | На этом телефоне пока ничего нет. Откройте Kept один раз с интернетом, чтобы загрузить ваши места. | components/capture/capture-screen.tsx |
| 38 | Nothing to keep from that share | В этом нечего сохранить | components/capture/share-arrival.tsx |
| 39 | Offline, {queue} | Офлайн, {queue} | components/capture/counter.tsx |
| 40 | On iPhone, Kept uploads only while it's open. Keep it open when you're back in signal. | На iPhone Kept загружает данные, только пока открыт. Не закрывайте его, когда снова появится связь. | components/capture/summary.tsx |
| 41 | Only things with a meter, tap to change | Только вещи со счётчиком, нажмите, чтобы изменить | components/capture/reading-target.tsx |
| 42 | Open | Открыть | components/capture/recognised.tsx |
| 43 | Open {name} | Открыть: {name} | components/capture/recognised.tsx |
| 44 | Open Kept once, then share again | Откройте Kept один раз, затем поделитесь снова | components/capture/share-arrival.tsx |
| 45 | Paused: the AI budget is used up until {0}. | Пауза: бюджет ИИ исчерпан до {0}. | components/capture/room-tray.tsx |
| 46 | Paused: the AI budget is used up. | Пауза: бюджет ИИ исчерпан. | components/capture/room-tray.tsx |
| 47 | Photos of this room | Фото этой комнаты | components/capture/room-tray.tsx |
| 48 | Photos still save; naming waits. | Фото сохраняются; названия подождут. | components/capture/capture-screen.tsx |
| 49 | Reading ({unit}), optional | Показание ({unit}), необязательно | components/capture/reading-target.tsx |
| 50 | Reading {meter} of {name}. Change | Показание: {meter}, {name}. Изменить | components/capture/reading-target.tsx |
| 51 | Reading, optional | Показание, необязательно | components/capture/reading-target.tsx |
| 52 | Remove photo {0} | Убрать фото {0} | components/capture/room-tray.tsx |
| 53 | Room | Комната | components/capture/mode-strip.tsx |
| 54 | Room photos | Фото комнаты | components/capture/room-tray.tsx |
| 55 | Room sent | Комната отправлена | components/capture/capture-screen.tsx |
| 56 | Rooms | Комнаты | components/capture/room-grid.tsx |
| 57 | Share the files into Kept again. | Поделитесь файлами с Kept ещё раз. | components/capture/share-arrival.tsx |
| 58 | Shared files | Полученные файлы | components/capture/shared-sheet.tsx |
| 59 | Shared into Kept | Отправлено в Kept | components/capture/shared-sheet.tsx |
| 60 | Stand in the doorway; one photo per wall. | Встаньте в дверях; одно фото на стену. | components/capture/room-tray.tsx |
| 61 | Start the camera | Включить камеру | components/capture/capture-screen.tsx |
| 62 | Suggest where I am | Подсказывать, где я | components/capture/place-chip.tsx |
| 63 | Synced | Синхронизировано | components/capture/summary.tsx |
| 64 | Take a photo | Сделать фото | components/capture/capture-screen.tsx |
| 65 | Take a photo first | Сначала сделайте фото | components/capture/photo-to-this.tsx |
| 66 | Take photo: add to {name} | Снять: добавить к {name} | components/capture/shutter.tsx |
| 67 | Take photo: add to this thing | Снять: добавить к этой вещи | components/capture/shutter.tsx |
| 68 | Take photo: another page of this receipt | Снять: ещё одна страница этого чека | components/capture/shutter.tsx |
| 69 | Take photo: label | Снять: этикетка | components/capture/shutter.tsx |
| 70 | Take photo: new thing | Снять: новая вещь | components/capture/shutter.tsx |
| 71 | Take photo: reading | Снять: показание | components/capture/shutter.tsx |
| 72 | Take photo: receipt | Снять: чек | components/capture/shutter.tsx |
| 73 | Take photo: room | Снять: комната | components/capture/shutter.tsx |
| 74 | Take up to {0} photos of the room. | Снимите до {0} фото комнаты. | components/capture/room-tray.tsx |
| 75 | Tap to change | Нажмите, чтобы изменить | components/capture/place-chip.tsx |
| 76 | That share has expired | Срок действия этой отправки истёк | components/capture/share-arrival.tsx |
| 77 | The camera is off in this demo | В этом демо камера выключена | components/capture/file-fallback.tsx |
| 78 | The camera needs a secure (HTTPS) address, and this page doesn't have one. Your admin can put Kept on HTTPS. | Камере нужен защищённый адрес (HTTPS), а у этой страницы его нет. Администратор может перевести Kept на HTTPS. | components/capture/file-fallback.tsx |
| 79 | The first things in <0>{home}</0> go where you choose. You can change it any time from the place at the top. | Первые вещи в локации <0>{home}</0> попадут туда, куда вы выберете. Это можно изменить в любой момент через место вверху. | components/capture/room-grid.tsx |
| 80 | This batch | Эта серия | components/capture/summary.tsx |
| 81 | This browser can't open the camera here. | Этот браузер не может открыть здесь камеру. | components/capture/file-fallback.tsx |
| 82 | This device has no camera Kept can use. | На этом устройстве нет камеры, которую может использовать Kept. | components/capture/file-fallback.tsx |
| 83 | This phone may be out of space. | Возможно, на телефоне закончилось место. | components/capture/capture-screen.tsx |
| 84 | Type a name, or take a photo. | Введите название или сделайте фото. | components/capture/capture-screen.tsx |
| 85 | Undo this batch | Отменить эту серию | components/capture/summary.tsx |
| 86 | Undo this batch? | Отменить эту серию? | components/capture/capture-screen.tsx |
| 87 | Unnamed file | Файл без названия | components/capture/shared-sheet.tsx |
| 88 | Unplaced for now | Пока без места | components/capture/room-grid.tsx |
| 89 | up to ~{0} tokens | до ~{0} токенов | components/capture/room-tray.tsx |
| 90 | Use a sample room photo | Взять пример фото комнаты | components/capture/room-tray.tsx |
| 91 | Use the system camera | Использовать системную камеру | components/capture/capture-screen.tsx |
| 92 | Waiting, ID pending | Ожидание, ID ещё не присвоен | components/capture/summary.tsx |
| 93 | What was read? | Что было снято? | components/capture/reading-target.tsx |
| 94 | Which room are you in? | В какой вы комнате? | components/capture/room-grid.tsx |
| 95 | You can still take photos with your phone's camera app, or pick ones you have. | Вы всё равно можете снимать приложением «Камера» на телефоне или выбрать готовые фото. | components/capture/file-fallback.tsx |
| 96 | Show as table | Показать таблицей | components/charts/chart-table.tsx |
| 97 | {0}: a closed claim reopens only with Undo, from its history. | {0}: закрытое обращение можно открыть снова только через «Отменить» в его истории. | components/claims/claim-sheet.tsx |
| 98 | A claim needs the day it was opened. | Для обращения нужна дата открытия. | components/claims/claim-sheet.tsx |
| 99 | At | Куда | components/claims/claims-section.tsx |
| 100 | Attach a job card or photo | Прикрепить акт или фото | components/claims/claim-sheet.tsx |
| 101 | Claim details | Подробности обращения | components/claims/claims-section.tsx |
| 102 | Claim opened | Обращение открыто | components/claims/claim-sheet.tsx |
| 103 | Claim progress | Ход обращения | components/claims/claims-section.tsx |
| 104 | Claim removed | Обращение удалено | components/claims/claim-sheet.tsx |
| 105 | Claim saved | Обращение сохранено | components/claims/claim-sheet.tsx |
| 106 | Claim, closed | Обращение, закрыто | components/claims/claims-section.tsx |
| 107 | Claim, open | Обращение, открыто | components/claims/claims-section.tsx |
| 108 | Claim: {0} | Обращение: {0} | components/claims/claim-sheet.tsx |
| 109 | Claims | Обращения | components/claims/claims-section.tsx |
| 110 | Closed on | Дата закрытия | components/claims/claim-sheet.tsx |
| 111 | Couldn't remove it | Не удалось удалить | components/claims/claim-sheet.tsx |
| 112 | Covered by the warranty | По гарантии | components/claims/claims-section.tsx |
| 113 | Enter an amount, like 1250 or 1250.50. | Введите сумму, например 1250 или 1250,50. | components/claims/claim-sheet.tsx |
| 114 | For a claim recorded by mistake. You can undo this for 7 days. | Для обращения, записанного по ошибке. Отменить можно в течение 7 дней. | components/claims/claim-sheet.tsx |
| 115 | Gone for repair | Отдано в ремонт | components/claims/claim-sheet.tsx |
| 116 | In repair | В ремонте | components/claims/labels.ts |
| 117 | Loading the claims | Загрузка обращений | components/claims/claims-section.tsx |
| 118 | New claim | Новое обращение | components/claims/claim-sheet.tsx |
| 119 | No claims | Обращений нет | components/claims/claims-section.tsx |
| 120 | No warranty | Без гарантии | components/claims/claim-sheet.tsx |
| 121 | [claim status] Open | Открыто | components/claims/labels.ts |
| 122 | Open the claim | Открыть обращение | components/claims/claim-sheet.tsx |
| 123 | Opened | Дата открытия | components/claims/claim-sheet.tsx |
| 124 | Opened {0} | Открыто {0} | components/claims/claims-section.tsx |
| 125 | Optional. Shown as "Warranty saved you" when the repair cost nothing. | Необязательно. Если ремонт ничего не стоил, показывается как «Гарантия сэкономила вам». | components/claims/claim-sheet.tsx |
| 126 | [claim status] Rejected | Отклонено | components/claims/labels.ts |
| 127 | Rejected {0} | Отклонено {0} | components/claims/claims-section.tsx |
| 128 | Remove this claim? | Удалить это обращение? | components/claims/claim-sheet.tsx |
| 129 | [claim status] Resolved | Решено | components/claims/labels.ts |
| 130 | Resolved {0} | Решено {0} | components/claims/claims-section.tsx |
| 131 | Save | Сохранить | components/claims/claim-sheet.tsx |
| 132 | Still here | Пока у меня | components/claims/claim-sheet.tsx |
| 133 | The brand's claim page | Страница обращений бренда | components/claims/claim-sheet.tsx |
| 134 | The one that covers longest. | Та, что действует дольше всех. | components/claims/claim-sheet.tsx |
| 135 | Update | Обновить | components/claims/claims-section.tsx |
| 136 | Update the claim | Обновить обращение | components/claims/claim-sheet.tsx |
| 137 | Warranty | Гарантия | components/claims/claim-sheet.tsx |
| 138 | Warranty contact: | Контакт по гарантии: | components/claims/claim-sheet.tsx |
| 139 | Warranty saved you {saved} | Гарантия сэкономила вам {saved} | components/claims/claims-section.tsx |
| 140 | What it would have cost | Сколько это стоило бы | components/claims/claim-sheet.tsx |
| 141 | What you paid | Сколько вы заплатили | components/claims/claim-sheet.tsx |
| 142 | What's wrong | Что не так | components/claims/claim-sheet.tsx |
| 143 | When it breaks, open a claim: Kept fills in the warranty that covers longest and remembers where it went for repair. | Если вещь сломалась, откройте обращение: Kept подставит гарантию, которая действует дольше всех, и запомнит, куда вещь отдали в ремонт. | components/claims/claims-section.tsx |
| 144 | Where it is now | Где она сейчас | components/claims/claim-sheet.tsx |
| 145 | Where to claim | Куда обращаться | components/claims/claim-sheet.tsx |
| 146 | {0} For example: <0/> | {0} Например: <0/> | components/codes/own-codes.tsx |
| 147 | {codes, plural, one {Remove # Homebox code?} other {Remove # Homebox codes?}} | {codes, plural, one {Удалить # код Homebox?} few {Удалить # кода Homebox?} many {Удалить # кодов Homebox?} other {Удалить # кода Homebox?}} | components/codes/code-settings.tsx |
| 148 | {places, plural, one {# place still has its Homebox asset ID.} other {# places still have their Homebox asset IDs.}} | {places, plural, one {У # места всё ещё есть ID актива Homebox.} few {У # мест всё ещё есть ID активов Homebox.} many {У # мест всё ещё есть ID активов Homebox.} other {У # места всё ещё есть ID активов Homebox.}} | components/codes/code-settings.tsx |
| 149 | {removed, plural, one {Removed # Homebox code} other {Removed # Homebox codes}} | {removed, plural, one {Удалён # код Homebox} few {Удалено # кода Homebox} many {Удалено # кодов Homebox} other {Удалено # кода Homebox}} | components/codes/code-settings.tsx |
| 150 | {things, plural, one {# thing still has its Homebox asset ID.} other {# things still have their Homebox asset IDs.}} | {things, plural, one {У # вещи всё ещё есть ID актива Homebox.} few {У # вещей всё ещё есть ID активов Homebox.} many {У # вещей всё ещё есть ID активов Homebox.} other {У # вещи всё ещё есть ID активов Homebox.}} | components/codes/code-settings.tsx |
| 151 | A code that doesn't match is refused when it's added or imported. Changing the rule never changes the codes you have. | Код, который не подходит, отклоняется при добавлении или импорте. Изменение правила никогда не меняет уже существующие коды. | components/codes/code-settings.tsx |
| 152 | A Homebox import kept them so old Homebox labels still scan. If you don't use those labels, remove them. | Импорт из Homebox сохранил их, чтобы старые этикетки Homebox по-прежнему сканировались. Если вы не пользуетесь этими этикетками, удалите их. | components/codes/code-settings.tsx |
| 153 | A regular expression the whole code must match. Capital and small letters count as the same. | Регулярное выражение, которому должен соответствовать весь код. Заглавные и строчные буквы считаются одинаковыми. | components/codes/code-settings.tsx |
| 154 | Add a code | Добавить код | components/codes/own-codes.tsx |
| 155 | Added {added} | Добавлено {added} | components/codes/own-codes.tsx |
| 156 | Change {code} | Изменить {code} | components/codes/own-codes.tsx |
| 157 | Change {value} | Изменить {value} | components/codes/own-codes.tsx |
| 158 | Changed {code} to {to} | {code} изменён на {to} | components/codes/own-codes.tsx |
| 159 | Check codes against a format rule | Проверять коды по правилу формата | components/codes/code-settings.tsx |
| 160 | Check the code: 1 to 100 characters. | Проверьте код: от 1 до 100 символов. | components/codes/own-codes.tsx |
| 161 | Code | Код | components/codes/own-codes.tsx |
| 162 | Codes that don't match the rule | Коды, не подходящие под правило | components/codes/code-settings.tsx |
| 163 | Codes that don't match the rule ({count}) | Коды, не подходящие под правило ({count}) | components/codes/code-settings.tsx |
| 164 | Digits | Цифры | components/codes/code-settings.tsx |
| 165 | Each new thing here gets the next code, which is never given out again, even after it's removed. Its short ID stays as it is. | Каждая новая вещь здесь получает следующий код, который больше никогда не выдаётся, даже после удаления. Её короткий ID не меняется. | components/codes/code-settings.tsx |
| 166 | Every code here matches the rule | Все коды здесь подходят под правило | components/codes/code-settings.tsx |
| 167 | Example | Пример | components/codes/code-settings.tsx |
| 168 | For example: <0/> | Например: <0/> | components/codes/own-codes.tsx |
| 169 | From an import | Из импорта | components/codes/own-codes.tsx |
| 170 | From Homebox | Из Homebox | components/codes/own-codes.tsx |
| 171 | Homebox codes | Коды Homebox | components/codes/code-settings.tsx |
| 172 | In plain words, for whoever types the code. | Простыми словами, для того, кто вводит код. | components/codes/code-settings.tsx |
| 173 | Kept can't read this pattern. Check its brackets. | Kept не может прочитать этот шаблон. Проверьте скобки. | components/codes/code-settings.tsx |
| 174 | Message when a code doesn't match | Сообщение, если код не подходит | components/codes/code-settings.tsx |
| 175 | Next number: <0/> | Следующий номер: <0/> | components/codes/own-codes.tsx |
| 176 | No Homebox codes left here. | Кодов Homebox здесь не осталось. | components/codes/code-settings.tsx |
| 177 | None yet. Add a code you already use, like the number on an asset sticker, to find this by it too. | Пока нет. Добавьте код, которым вы уже пользуетесь, например номер с инвентарной наклейки, чтобы находить вещь и по нему. | components/codes/own-codes.tsx |
| 178 | Number new things automatically | Нумеровать новые вещи автоматически | components/codes/code-settings.tsx |
| 179 | Old Homebox labels with these codes won't open their things any more. Codes you added stay. | Старые этикетки Homebox с этими кодами больше не будут открывать свои вещи. Добавленные вами коды останутся. | components/codes/code-settings.tsx |
| 180 | Open what has it | Открыть, у чего он есть | components/codes/own-codes.tsx |
| 181 | Pattern | Шаблон | components/codes/code-settings.tsx |
| 182 | Prefix | Префикс | components/codes/code-settings.tsx |
| 183 | Remove {value} | Удалить {value} | components/codes/own-codes.tsx |
| 184 | Remove Homebox codes | Удалить коды Homebox | components/codes/code-settings.tsx |
| 185 | Removed {value} | Удалено: {value} | components/codes/own-codes.tsx |
| 186 | The example doesn't match the pattern. | Пример не подходит под шаблон. | components/codes/code-settings.tsx |
| 187 | The format rule took too long to check this code. | Проверка этого кода по правилу формата заняла слишком много времени. | components/codes/own-codes.tsx |
| 188 | The next numbered code, {0}, doesn't match the format rule. Change the prefix or the rule. | Следующий номер, {0}, не подходит под правило формата. Измените префикс или правило. | components/codes/code-settings.tsx |
| 189 | The next thing gets <0/>. | Следующая вещь получит <0/>. | components/codes/code-settings.tsx |
| 190 | The number changed since you looked. | Номер изменился, пока вы смотрели. | components/codes/code-settings.tsx |
| 191 | This code is already on something else here. | Этот код уже есть у чего-то другого здесь. | components/codes/own-codes.tsx |
| 192 | This location doesn't number its codes. | Эта локация не нумерует свои коды. | components/codes/own-codes.tsx |
| 193 | This pattern takes too long to check on a long code. Make it simpler, for example without a repeat inside a repeat. | Этот шаблон слишком долго проверяется на длинном коде. Упростите его, например уберите повтор внутри повтора. | components/codes/code-settings.tsx |
| 194 | Your codes | Ваши коды | components/codes/own-codes.tsx |
| 195 | Your own codes | Собственные коды | components/codes/code-settings.tsx |
| 196 | {0, plural, one {# photo} other {# photos}} | {0, plural, one {# фото} few {# фото} many {# фото} other {# фото}} | components/condition/reports-screen.tsx |
| 197 | {0, plural, one {# room} other {# rooms}} | {0, plural, one {# комната} few {# комнаты} many {# комнат} other {# комнаты}} | components/condition/reports-screen.tsx |
| 198 | A room holds {MAX_ROOM_PHOTOS} photos. Remove one to add another. | В комнате помещается {MAX_ROOM_PHOTOS} фото. Уберите одно, чтобы добавить другое. | components/condition/report-screen.tsx |
| 199 | Add photos | Добавить фото | components/condition/report-screen.tsx |
| 200 | Add room | Добавить комнату | components/condition/report-screen.tsx |
| 201 | Added {when} | Добавлено {when} | components/condition/report-screen.tsx |
| 202 | Another room | Ещё комната | components/condition/report-screen.tsx |
| 203 | Balcony, hallway, storage | Балкон, коридор, кладовая | components/condition/report-screen.tsx |
| 204 | Both walk-throughs room by room, the earlier one first: each room's condition, note and photos, with the time Kept received each photo. | Оба обхода по комнатам, сначала более ранний: состояние, примечание и фото каждой комнаты со временем, когда Kept получил каждое фото. | components/condition/pdf-sheet.tsx |
| 205 | by location | по локациям | components/condition/reports-screen.tsx |
| 206 | Compare with | Сравнить с | components/condition/report-screen.tsx |
| 207 | Condition not recorded | Состояние не указано | components/condition/report-screen.tsx |
| 208 | Condition report | Акт осмотра | components/condition/report-screen.tsx |
| 209 | Condition report PDF | Акт осмотра в PDF | components/condition/pdf-sheet.tsx |
| 210 | Condition reports | Акты осмотра | components/condition/reports-screen.tsx |
| 211 | Damaged | Повреждено | components/condition/labels.ts |
| 212 | Day of the walk-through | Дата обхода | components/condition/reports-screen.tsx |
| 213 | Delete this report? | Удалить этот акт? | components/condition/report-screen.tsx |
| 214 | Each room's condition, note and photos, with the time Kept received each photo. | Состояние, примечание и фото каждой комнаты со временем, когда Kept получил каждое фото. | components/condition/pdf-sheet.tsx |
| 215 | Fair | Средне | components/condition/labels.ts |
| 216 | Finish | Завершить | components/condition/report-screen.tsx |
| 217 | Finish this report? | Завершить этот акт? | components/condition/report-screen.tsx |
| 218 | Finished | Завершён | components/condition/reports-screen.tsx |
| 219 | Finished by <0>{0}</0>, {1} | Кто завершил: <0>{0}</0>, {1} | components/condition/report-screen.tsx |
| 220 | Good | Хорошо | components/condition/labels.ts |
| 221 | It is locked once finished: nothing in it can change, and its photos stay as they are. | После завершения акт блокируется: ничего в нём не меняется, а фото остаются как есть. | components/condition/report-screen.tsx |
| 222 | It starts with the location's rooms. Add any it missed, and record each one with photos. | В нём сразу есть комнаты локации. Добавьте пропущенные и запишите каждую с фото. | components/condition/reports-screen.tsx |
| 223 | Its note and photos go with it. | Её примечание и фото удаляются вместе с ней. | components/condition/report-screen.tsx |
| 224 | Its rooms, notes and photos go with it. This can't be undone. | Его комнаты, примечания и фото удаляются вместе с ним. Это нельзя отменить. | components/condition/report-screen.tsx |
| 225 | Kept makes at most five reports an hour. Try again later. | Kept делает не больше пяти отчётов в час. Попробуйте позже. | components/condition/pdf-sheet.tsx |
| 226 | Keys handed over, meter readings, who was there | Переданные ключи, показания счётчиков, кто присутствовал | components/condition/report-screen.tsx |
| 227 | Kind, location or notes | Тип, локация или примечания | components/condition/reports-screen.tsx |
| 228 | Language | Язык | components/condition/pdf-sheet.tsx |
| 229 | Make the PDF | Сделать PDF | components/condition/pdf-sheet.tsx |
| 230 | Marks, damage, what works and what doesn't | Следы, повреждения, что работает и что нет | components/condition/report-screen.tsx |
| 231 | Move-in | Заезд | components/condition/labels.ts |
| 232 | Move-out | Выезд | components/condition/labels.ts |
| 233 | Needs a connection: starting a report waits until you're back online. | Нужен интернет: акт можно будет начать, когда появится сеть. | components/condition/reports-screen.tsx |
| 234 | New condition report | Новый акт осмотра | components/condition/reports-screen.tsx |
| 235 | New report | Новый акт | components/condition/reports-screen.tsx |
| 236 | No condition reports | Актов осмотра нет | components/condition/reports-screen.tsx |
| 237 | No rooms yet. Add the first one below. | Комнат пока нет. Добавьте первую ниже. | components/condition/report-screen.tsx |
| 238 | Not finished | Не завершён | components/condition/report-screen.tsx |
| 239 | Not in this report. | Нет в этом акте. | components/condition/report-screen.tsx |
| 240 | Note | Примечание | components/condition/report-screen.tsx |
| 241 | Notes (optional) | Примечания (необязательно) | components/condition/reports-screen.tsx |
| 242 | Pick the day of the walk-through. | Выберите дату обхода. | components/condition/reports-screen.tsx |
| 243 | Poor | Плохо | components/condition/labels.ts |
| 244 | Preview unavailable | Предпросмотр недоступен | components/condition/report-screen.tsx |
| 245 | Remove {0} from this report? | Убрать {0} из этого акта? | components/condition/report-screen.tsx |
| 246 | Remove this photo? | Убрать это фото? | components/condition/report-screen.tsx |
| 247 | Renting? When you move in, walk through each room and record how you found it, with photos. Do the same when you move out, and print both side by side if the deposit is disputed. | Снимаете жильё? При заезде обойдите все комнаты и запишите с фото, в каком состоянии вы их нашли. Сделайте то же при выезде и, если возникнет спор о залоге, распечатайте оба акта рядом. | components/condition/reports-screen.tsx |
| 248 | Room by room | По комнатам | components/condition/report-screen.tsx |
| 249 | Search condition reports | Поиск по актам осмотра | components/condition/reports-screen.tsx |
| 250 | Start | Начать | components/condition/reports-screen.tsx |
| 251 | Started by <0>{0}</0> | Кто начал: <0>{0}</0> | components/condition/report-screen.tsx |
| 252 | This report is finished, so it can't change. | Этот акт завершён, поэтому его нельзя изменить. | components/condition/report-screen.tsx |
| 253 | This report isn't finished, and the PDF says so. | Этот акт не завершён, и в PDF это указано. | components/condition/pdf-sheet.tsx |
