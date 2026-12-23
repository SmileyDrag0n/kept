# Batch 02 review (src/components … src/components/admin)

Edit `tr-02.txt` (index|Russian), then `node .tmp/ru/tr2out.mjs 02 && node .tmp/ru/po.mjs merge 02`.

| # | English | Russian | File |
|---|---|---|---|
| 0 | Email me a sign-in link | Прислать ссылку для входа на почту | components/confirm-address-first.tsx |
| 1 | Email-in | Приём почты | components/location-settings.tsx |
| 2 | Enter a number from {from} to {to}. | Введите число от {from} до {to}. | components/location-position.tsx |
| 3 | Enter an email address. | Введите адрес почты. | components/change-email.tsx |
| 4 | Enter the 6 digits. | Введите 6 цифр. | components/totp-setup.tsx |
| 5 | Enter this key in the app instead: | Или введите в приложении этот ключ: | components/totp-setup.tsx |
| 6 | Enter your password to confirm it's you. | Введите пароль, чтобы подтвердить, что это вы. | components/page.tsx |
| 7 | Enter your password. | Введите пароль. | components/change-email.tsx |
| 8 | Everything else | Всё остальное | components/app-shell.tsx |
| 9 | Everything in Essentials | Всё из набора «Основное» | components/preset-picker.tsx |
| 10 | Everything in Household | Всё из набора «Дом» | components/preset-picker.tsx |
| 11 | Expand places | Развернуть места | components/page-aside.tsx |
| 12 | Expand sidebar | Развернуть боковую панель | components/app-shell.tsx |
| 13 | Export my data | Экспортировать мои данные | components/delete-account.tsx |
| 14 | Find a language | Найти язык | components/languages.tsx |
| 15 | Fixes and small improvements | Исправления и небольшие улучшения | components/whats-new-card.tsx |
| 16 | Follows this device’s light or dark setting. | Как на этом устройстве: светлая или тёмная. | components/display-prefs.tsx |
| 17 | For a new phone or another authenticator app. Your current app keeps working until the new one is set up; then it stops, your backup codes are replaced, and every other device is signed out. | Для нового телефона или другого приложения-аутентификатора. Текущее приложение работает, пока не настроено новое; затем оно перестаёт работать, резервные коды заменяются, а все остальные устройства выходят из аккаунта. | components/sign-in-security.household.tsx |
| 18 | from <0>{from}</0> | с <0>{from}</0> | components/whats-new-card.tsx |
| 19 | Full release notes | Все примечания к выпуску | components/whats-new-card.tsx |
| 20 | Full width | Во всю ширину | components/display-prefs.tsx |
| 21 | Full width gives lists and tables the whole screen. Text and forms keep a readable width. | Во всю ширину — списки и таблицы занимают весь экран. Текст и формы сохраняют удобную ширину. | components/display-prefs.tsx |
| 22 | General | Общие | components/location-settings.tsx |
| 23 | Go to Home | На главную | components/not-found.tsx |
| 24 | helm install printed this command with your names. The code is printed once: after a container restart add <0>--previous</0>; if the pod has been replaced, issue a new code. | helm install вывела эту команду с вашими названиями. Код выводится один раз: после перезапуска контейнера добавьте <0>--previous</0>; если под заменён, выпустите новый код. | components/setup-code-help.tsx |
| 25 | Help | Справка | components/app-shell.tsx |
| 26 | Hide <0>{personal}</0> | Скрыть локацию «<0>{personal}</0>» | components/hide-personal.tsx |
| 27 | Highlights | Новинки | components/whats-new-card.tsx |
| 28 | Home | Главная | components/app-shell.tsx |
| 29 | How dates, numbers and money are written. The words stay in your language. | Как записываются даты, числа и деньги. Слова остаются на вашем языке. | components/display-prefs.tsx |
| 30 | How this server runs | Как запущен этот сервер | components/setup-code-help.tsx |
| 31 | I've saved them | Коды сохранены | components/sign-in-security.household.tsx |
| 32 | ID pending | ID ещё не присвоен | components/id-chip.tsx |
| 33 | If you lose your phone, each of these signs you in once. Keep them somewhere other than this phone: a password manager or a printed page. | Если вы потеряете телефон, каждый из этих кодов позволит войти один раз. Храните их не на этом телефоне: в менеджере паролей или на распечатке. | components/totp-setup.tsx |
| 34 | Imperial | Имперские | components/display-prefs.tsx |
| 35 | Insights | Аналитика | components/app-shell.tsx |
| 36 | Install guide | Руководство по установке | components/setup-code-help.tsx |
| 37 | Instance admin | Администратор сервера | components/on-demand-route-error.tsx |
| 38 | It leaves the menu, Home, lists and search, for you only. Nothing in it changes, a link to it still opens it, and its reminders still reach you. Show it again here any time. | Она пропадёт из меню, с главной, из списков и поиска — только для вас. В ней ничего не меняется, ссылка на неё по-прежнему её открывает, а её напоминания продолжают приходить. Показать её снова можно здесь в любой момент. | components/hide-personal.tsx |
| 39 | It stops signing you in, and every other device is signed out. The passkey itself stays on the device until you delete it there. | Им больше нельзя будет войти, а все остальные устройства выйдут из аккаунта. Сам ключ доступа останется на устройстве, пока вы не удалите его там. | components/sign-in-security.household.tsx |
| 40 | Keep a copy first? | Сначала сохранить копию? | components/delete-account.tsx |
| 41 | Keep my account | Оставить аккаунт | components/delete-account.tsx |
| 42 | Keep your backup codes | Сохраните резервные коды | components/totp-setup.tsx |
| 43 | Kept can't reach its database right now. Try again in a minute. | Kept сейчас не может связаться с базой данных. Попробуйте через минуту. | components/page.tsx |
| 44 | Kept emails you a sign-in link. Open it in this same browser, while you're signed in here: that confirms the address and keeps your password. Opened anywhere else, it also removes this account's password, passkeys and other sessions, so nobody who set them up before you keeps a way in. Then come back here. | Kept отправляет вам ссылку для входа. Откройте её в этом же браузере, пока вы здесь вошли: так адрес подтвердится, а пароль сохранится. Если открыть её где-то ещё, она также удалит пароль, ключи доступа и другие сеансы этого аккаунта, чтобы ни у кого, кто настроил их до вас, не осталось способа войти. Затем вернитесь сюда. | components/confirm-address-first.tsx |
| 45 | Kept needs an address that can receive mail for an account. | Kept нужен адрес, на который аккаунту может приходить почта. | components/oidc-sign-in.tsx |
| 46 | Kept never matches accounts by their email. If you're new here, open the invite someone sent you and join with <0>{who}</0> from there. If you already have an account, sign in another way. | Kept никогда не сопоставляет аккаунты по почте. Если вы здесь впервые, откройте приглашение, которое вам прислали, и присоединитесь оттуда через <0>{who}</0>. Если у вас уже есть аккаунт, войдите другим способом. | components/oidc-sign-in.tsx |
| 47 | Kept on the server is older than this app; ask your admin. | Kept на сервере старше этого приложения — обратитесь к администратору. | components/sync-status.tsx |
| 48 | Kubernetes | Kubernetes | components/setup-code-help.tsx |
| 49 | Labels | Этикетки | components/app-shell.tsx |
| 50 | Latitude | Широта | components/location-position.tsx |
| 51 | Leave {name} | Покинуть локацию {name} | components/leave-location.tsx |
| 52 | Leave {name}? | Покинуть локацию {name}? | components/leave-location.tsx |
| 53 | Leave this location | Покинуть эту локацию | components/leave-location.tsx |
| 54 | Lending | Одолженное | components/app-shell.tsx |
| 55 | Light | Светлая | components/display-prefs.tsx |
| 56 | Link | Привязать | components/sign-in-methods.tsx |
| 57 | Link sent | Ссылка отправлена | components/confirm-address-first.tsx |
| 58 | Linking or unlinking a sign-in needs a sign-in in the last ten minutes. | Чтобы привязать или отвязать способ входа, нужен вход за последние десять минут. | components/sign-in-methods.tsx |
| 59 | Loading | Загрузка | components/page.tsx |
| 60 | Loading {label} | Загрузка: {label} | components/list-surface.tsx |
| 61 | Loading your sign-in methods | Загрузка способов входа | components/sign-in-methods.tsx |
| 62 | Loading your sign-in settings | Загрузка настроек входа | components/sign-in-security.household.tsx |
| 63 | Location settings | Настройки локации | components/location-settings.tsx |
| 64 | Locations | Локации | components/app-shell.tsx |
| 65 | Longitude | Долгота | components/location-position.tsx |
| 66 | Main | Главное | components/app-shell.tsx |
| 67 | Make new codes | Создать новые коды | components/sign-in-security.household.tsx |
| 68 | Members | Участники | components/location-settings.tsx |
| 69 | Metric | Метрические | components/display-prefs.tsx |
| 70 | More | Ещё | components/app-shell.tsx |
| 71 | Moving | Переезд | components/app-shell.tsx |
| 72 | Needs a connection. Try again when you're back online. | Нужен интернет. Попробуйте снова, когда появится сеть. | components/page.tsx |
| 73 | New backup codes | Новые резервные коды | components/sign-in-security.household.tsx |
| 74 | New code | Новый код | components/setup-code-help.tsx |
| 75 | New email address | Новый адрес почты | components/change-email.tsx |
| 76 | New location | Новая локация | components/app-shell.tsx |
| 77 | No Kept account uses that sign-in yet | Этот способ входа пока не привязан ни к одному аккаунту Kept | components/oidc-sign-in.tsx |
| 78 | No passkeys yet | Ключей доступа пока нет | components/sign-in-security.household.tsx |
| 79 | Not linked | Не привязано | components/sign-in-methods.tsx |
| 80 | Nothing here | Здесь ничего нет | components/not-found.tsx |
| 81 | Nothing matches. Try fewer words or clear a filter. | Ничего не найдено. Попробуйте меньше слов или сбросьте фильтр. | components/list-surface.tsx |
| 82 | Notifications | Уведомления | components/app-shell.tsx |
| 83 | Off. Some locations ask for it; until you turn it on, or sign in with a passkey, they stay hidden for you. | Выключено. Некоторые локации её требуют: пока вы не включите её или не войдёте с ключом доступа, они для вас скрыты. | components/sign-in-security.household.tsx |
| 84 | Offline, as of last sync, {time} | Офлайн, последняя синхронизация: {time} | components/sync-status.tsx |
| 85 | On a NAS or an app store, search its logs page for <0>KEPT SETUP CODE</0>. | На NAS или в магазине приложений найдите на странице журналов <0>KEPT SETUP CODE</0>. | components/setup-code-help.tsx |
| 86 | On wide screens | На широких экранах | components/display-prefs.tsx |
| 87 | On. Signing in asks for a code from your authenticator app. | Включено. При входе запрашивается код из приложения-аутентификатора. | components/sign-in-security.household.tsx |
| 88 | Once linked, that account signs you in here. Kept never links one because the email matches. | После привязки через этот аккаунт можно входить сюда. Kept никогда не привязывает аккаунт только потому, что совпадает почта. | components/sign-in-methods.tsx |
| 89 | Only part of your Kept is on this phone. | На этом телефоне только часть вашего Kept. | components/sync-status.tsx |
| 90 | Only the owner and admins change this | Изменять это могут только владелец и администраторы | components/location-settings.tsx |
| 91 | Open {expected} | Открыть {expected} | components/origin-mismatch.tsx |
| 92 | Open in maps | Открыть на карте | components/location-position.tsx |
| 93 | Open to finish syncing ({waiting}) | Откройте, чтобы завершить синхронизацию ({waiting}) | components/sync-status.tsx |
| 94 | Paperless | Paperless | components/location-settings.tsx |
| 95 | Paperwork | Документы | components/app-shell.tsx |
| 96 | Passkey | Ключ доступа | components/sign-in-security.household.tsx |
| 97 | Passkey added | Ключ доступа добавлен | components/sign-in-security.household.tsx |
| 98 | Passkey removed | Ключ доступа удалён | components/sign-in-security.household.tsx |
| 99 | Passkey renamed | Ключ доступа переименован | components/sign-in-security.household.tsx |
| 100 | Passkeys | Ключи доступа | components/sign-in-security.household.tsx |
| 101 | Passkeys need HTTPS. On a plain-HTTP address browsers don't offer them; put Kept on HTTPS to add one. | Ключам доступа нужен HTTPS. На адресе с обычным HTTP браузеры их не предлагают — переведите Kept на HTTPS, чтобы добавить ключ. | components/sign-in-security.household.tsx |
| 102 | Passkeys work only at <0/>, because browsers tie a passkey to one address. Add one there. | Ключи доступа работают только на <0/>, потому что браузеры привязывают ключ к одному адресу. Добавьте его там. | components/sign-in-security.household.tsx |
| 103 | Place tree | Дерево мест | components/display-prefs.tsx |
| 104 | Play | Воспроизвести | components/whats-new-card.tsx |
| 105 | Position removed | Координаты удалены | components/location-position.tsx |
| 106 | QR code for your authenticator app | QR-код для приложения-аутентификатора | components/totp-setup.tsx |
| 107 | Refreshing… | Обновление… | components/pull-to-refresh.tsx |
| 108 | Region | Регион | components/display-prefs.tsx |
| 109 | Release notes | Примечания к выпуску | components/whats-new-card.tsx |
| 110 | Releases before <0>{version}</0> are on <1>the releases page</1>. | Выпуски до <0>{version}</0> — на <1>странице выпусков</1>. | components/whats-new-card.tsx |
| 111 | Remove <0>{name}</0>? | Удалить <0>{name}</0>? | components/sign-in-security.household.tsx |
| 112 | Remove position | Удалить координаты | components/location-position.tsx |
| 113 | Rename passkey | Переименовать ключ доступа | components/sign-in-security.household.tsx |
| 114 | Replace the highlighted parts with your own names. | Замените выделенные части своими названиями. | components/setup-code-help.tsx |
| 115 | Resize places | Ширина панели мест | components/page-aside.tsx |
| 116 | Scan session | Сеанс сканирования | components/on-demand-route-error.tsx |
| 117 | Scan this with your authenticator app, then type the code it shows. | Отсканируйте это приложением-аутентификатором и введите показанный код. | components/totp-setup.tsx |
| 118 | Schedules | Графики | components/app-shell.tsx |
| 119 | Search {label} | Поиск: {label} | components/list-surface.tsx |
| 120 | Search or jump to… | Поиск или переход… | components/page.tsx |
| 121 | Sections | Разделы | components/link-tabs.tsx |
| 122 | Send confirmation link | Отправить ссылку для подтверждения | components/change-email.tsx |
| 123 | Set up again | Настроить заново | components/sign-in-security.household.tsx |
| 124 | Set up two-factor | Настроить 2FA | components/two-factor-hidden.tsx |
| 125 | Settings | Настройки | components/app-shell.tsx |
| 126 | Share links | Ссылки для доступа | components/location-settings.tsx |
| 127 | Sign in again first | Сначала войдите снова | components/sign-in-methods.tsx |
| 128 | Sign in with <0>{name}</0> | Войти через <0>{name}</0> | components/oidc-sign-in.tsx |
| 129 | Sign in with Face ID, a fingerprint or your phone's screen lock instead of typing a password. A passkey counts as two-factor on its own. | Входите с Face ID, отпечатком пальца или блокировкой экрана телефона вместо пароля. Ключ доступа сам по себе считается двухфакторной защитой. | components/sign-in-security.household.tsx |
| 130 | Sign out | Выйти | components/delete-account.tsx |
| 131 | Sign out anyway | Всё равно выйти | components/sign-out.tsx |
| 132 | Sign-in and security | Вход и безопасность | components/sign-in-security.tsx |
| 133 | Sign-in link sent. It works once, for 15 minutes. | Ссылка для входа отправлена. Она одноразовая и действует 15 минут. | components/confirm-address-first.tsx |
| 134 | Sign-in methods | Способы входа | components/sign-in-methods.tsx |
| 135 | Signing in stops asking for a code, your backup codes stop working, and every other device is signed out. Locations that ask for two-factor stay hidden until you sign in with a passkey or turn it on again. | Вход перестанет запрашивать код, резервные коды перестанут работать, а все остальные устройства выйдут из аккаунта. Локации, требующие двухфакторную аутентификацию, останутся скрытыми, пока вы не войдёте с ключом доступа или не включите её снова. | components/sign-in-security.household.tsx |
| 136 | Signing in with <0>{who}</0> didn't work | Не удалось войти через <0>{who}</0> | components/oidc-sign-in.tsx |
| 137 | Sizes on the map, label sizes, fuel use and a new vehicle’s odometer. What you’ve saved stays as it is. | Размеры на плане, размеры этикеток, расход топлива и одометр нового транспорта. Уже сохранённое не меняется. | components/display-prefs.tsx |
| 138 | Slide {n} of {total} | Слайд {n} из {total} | components/whats-new-card.tsx |
| 139 | Slide {n} of {total}: {title} | Слайд {n} из {total}: {title} | components/whats-new-card.tsx |
| 140 | So you can tell your passkeys apart. | Чтобы различать ключи доступа. | components/sign-in-security.household.tsx |
| 141 | Some of that isn't valid. Check the fields and try again. | Что-то указано неверно. Проверьте поля и попробуйте снова. | components/page.tsx |
| 142 | Something went wrong on the server. Try again in a moment. | На сервере что-то пошло не так. Попробуйте чуть позже. | components/page.tsx |
| 143 | Something went wrong. Try again. | Что-то пошло не так. Попробуйте снова. | components/page.tsx |
| 144 | Source code | Исходный код | components/app-shell.tsx |
| 145 | Stay signed in and open Kept with a connection to finish syncing first. | Не выходите: сначала откройте Kept с интернетом, чтобы завершить синхронизацию. | components/sign-out.tsx |
| 146 | Step {step} of {steps} | Шаг {step} из {steps} | components/auth-frame.tsx |
| 147 | System | Как в системе | components/display-prefs.tsx |
| 148 | Ten new codes, shown once. Your old backup codes stop working, and every other device is signed out. | Десять новых кодов, показываются один раз. Старые резервные коды перестанут работать, а все остальные устройства выйдут из аккаунта. | components/sign-in-security.household.tsx |
| 149 | That code didn't match. Check the time on your phone, then try the newest code. | Код не подошёл. Проверьте время на телефоне и введите самый новый код. | components/totp-setup.tsx |
| 150 | That conflicts with a change someone else made. Reload and try again. | Это противоречит чужому изменению. Обновите страницу и попробуйте снова. | components/page.tsx |
| 151 | That didn't work. Try again. | Не получилось. Попробуйте снова. | components/sign-in-methods.tsx |
| 152 | That email address can't be used | Этот адрес почты нельзя использовать | components/oidc-sign-in.tsx |
| 153 | That password isn't right. | Неверный пароль. | components/change-email.tsx |
| 154 | That setup code isn't right. Check the server's logs. | Неверный код настройки. Проверьте журналы сервера. | components/page.tsx |
| 155 | That's already your email address. | Это уже ваш адрес почты. | components/change-email.tsx |
| 156 | That's turned off in this location. | Это выключено в этой локации. | components/page.tsx |
| 157 | That's your only way to sign in. Add another passkey or link another sign-in first. | Это ваш единственный способ входа. Сначала добавьте ещё один ключ доступа или привяжите другой способ входа. | components/page.tsx |
| 158 | The code is printed once, on the first start. If the container has been recreated since, issue a new code. | Код выводится один раз, при первом запуске. Если контейнер с тех пор пересоздан, выпустите новый код. | components/setup-code-help.tsx |
| 159 | The email addresses don't match | Адреса почты не совпадают | components/oidc-sign-in.tsx |
| 160 | The email on your <0>{who}</0> account isn't the one this invite or account is for. | Почта в вашем аккаунте <0>{who}</0> не та, для которой это приглашение или аккаунт. | components/oidc-sign-in.tsx |
| 161 | The new app is set up. Codes from the old one no longer work. | Новое приложение настроено. Коды из старого больше не работают. | components/sign-in-security.household.tsx |
| 162 | The release notes are in English. | Примечания к выпуску — на английском. | components/whats-new-card.tsx |
| 163 | Theme | Тема | components/display-prefs.tsx |
| 164 | There's no account for you here yet | Для вас здесь пока нет аккаунта | components/oidc-sign-in.tsx |
| 165 | This account was made for you by someone who runs a location. Ask them to remove it. | Этот аккаунт для вас создал тот, кто управляет локацией. Попросите его удалить аккаунт. | components/delete-account.tsx |
| 166 | This address doesn't lead to a page in Kept. The link may be old. | Этот адрес не ведёт ни на одну страницу Kept. Возможно, ссылка устарела. | components/not-found.tsx |
| 167 | This browser can't add a passkey. Try another browser or device. | Этот браузер не может добавить ключ доступа. Попробуйте другой браузер или устройство. | components/sign-in-security.household.tsx |
| 168 | This browser may clear Kept's offline copy after weeks unused. Open Kept to sync soon. | Этот браузер может удалить офлайн-копию Kept, если ею не пользоваться несколько недель. Откройте Kept, чтобы скоро синхронизироваться. | components/sync-status.tsx |
| 169 | This changed since you opened it. Reload and try again. | Это изменилось с тех пор, как вы открыли. Обновите страницу и попробуйте снова. | components/page.tsx |
| 170 | This device already has a passkey for your account. | На этом устройстве уже есть ключ доступа для вашего аккаунта. | components/sign-in-security.household.tsx |
| 171 | This device only | Только это устройство | components/sign-in-security.household.tsx |
| 172 | This invite no longer works. | Это приглашение больше не действует. | components/page.tsx |
| 173 | This isn't here any more, or you can't see it. | Этого здесь больше нет, или у вас нет доступа. | components/page.tsx |
| 174 | This Kept is set up for {address}. Open it there. | Этот Kept настроен на {address}. Откройте его там. | components/page.tsx |
| 175 | This Kept is set up for <0>{expected}</0>. Open it there. | Этот Kept настроен на <0>{expected}</0>. Откройте его там. | components/origin-mismatch.tsx |
| 176 | This Kept is set up for a different address. Open it at the address you were given. | Этот Kept настроен на другой адрес. Откройте его по адресу, который вам дали. | components/page.tsx |
| 177 | This Kept lets people in by invite. Ask someone who uses it to invite you, then join from the invite link. | В этот Kept попадают по приглашению. Попросите кого-нибудь из пользователей пригласить вас и присоединитесь по ссылке из приглашения. | components/oidc-sign-in.tsx |
| 178 | This link no longer works. Links work once, and only for a while. | Эта ссылка больше не работает. Ссылки работают один раз и недолго. | components/page.tsx |
| 179 | This phone is out of space for Kept. Free some space to keep capturing offline. | На этом телефоне закончилось место для Kept. Освободите место, чтобы и дальше добавлять вещи офлайн. | components/sync-status.tsx |
| 180 | To come back, someone in {name} has to invite you again. | Чтобы вернуться, кто-то из локации {name} должен снова вас пригласить. | components/leave-location.tsx |
| 181 | To link one, go to <0/>: outside sign-ins come back to that address. | Чтобы привязать способ входа, перейдите на <0/>: внешние входы возвращаются на этот адрес. | components/sign-in-methods.tsx |
| 182 | Too many attempts. Wait a minute and try again. | Слишком много попыток. Подождите минуту и попробуйте снова. | components/page.tsx |
| 183 | [sidebar group] Tools | Инструменты | components/app-shell.tsx |
| 184 | [sidebar group] Tracking | Учёт | components/app-shell.tsx |
| 185 | Trash | Корзина | components/app-shell.tsx |
| 186 | Try again, or sign in another way. The reason it gave: <0>{code}</0> | Попробуйте снова или войдите другим способом. Указанная причина: <0>{code}</0> | components/oidc-sign-in.tsx |
| 187 | Turn off two-factor? | Выключить 2FA? | components/sign-in-security.household.tsx |
| 188 | Turn on {label} here | Включить здесь: {label} | components/module-turn-on.tsx |
| 189 | Turn on an authenticator app to open it, or add a passkey and sign in with it. | Включите приложение-аутентификатор, чтобы открыть её, или добавьте ключ доступа и войдите с ним. | components/two-factor-hidden.tsx |
| 190 | Turn on two-factor | Включить 2FA | components/on-demand-route-error.tsx |
| 191 | Two-factor is off | 2FA выключена | components/sign-in-security.household.tsx |
| 192 | Two-factor with an authenticator app | Двухфакторная аутентификация через приложение | components/sign-in-security.household.tsx |
| 193 | [measurement] Units | Единицы | components/display-prefs.tsx |
| 194 | Unlink {name}? | Отвязать {name}? | components/sign-in-methods.tsx |
| 195 | Unlinked | Отвязано | components/sign-in-methods.tsx |
| 196 | Until you enter a code from the new app, your current app keeps working. Close this and nothing changes. | Пока вы не введёте код из нового приложения, текущее продолжает работать. Закройте это окно — и ничего не изменится. | components/sign-in-security.household.tsx |
| 197 | Update Kept to finish syncing. | Обновите Kept, чтобы завершить синхронизацию. | components/sync-status.tsx |
| 198 | Updated | Обновлено | components/pull-to-refresh.tsx |
| 199 | Updated to <0>{version}</0> | Обновлено до <0>{version}</0> | components/whats-new-card.tsx |
| 200 | Use the new app | Перейти на новое приложение | components/sign-in-security.household.tsx |
| 201 | Use where I am now | Определить, где я | components/location-position.tsx |
| 202 | Used when Kept is in Arabic, for amounts, dates and counts. Short IDs, codes and serials always stay 0–9. | Для сумм, дат и количеств, когда Kept на арабском. Короткие ID, коды и серийные номера всегда остаются 0–9. | components/display-prefs.tsx |
| 203 | Vehicles | Транспорт | components/app-shell.tsx |
| 204 | Version <0>{version}</0> | Версия <0>{version}</0> | components/whats-new-card.tsx |
| 205 | We sent a link to <0>{current}</0>. Open it to confirm the change; then a second link goes to <1>{next}</1>. Each link works once, for an hour. Until the second one is opened, you sign in with your current address. | Мы отправили ссылку на <0>{current}</0>. Откройте её, чтобы подтвердить изменение; затем вторая ссылка придёт на <1>{next}</1>. Каждая ссылка одноразовая и действует 1 час. Пока вторая не открыта, вы входите с текущим адресом. | components/change-email.tsx |
| 206 | Webhooks | Вебхуки | components/location-settings.tsx |
| 207 | Webhooks, share links and exports you made for {name} stop working. | Вебхуки, ссылки для доступа и экспорты, которые вы сделали для локации {name}, перестанут работать. | components/leave-location.tsx |
| 208 | What you added to other people's locations stays there. Your other devices are signed out now. | Добавленное вами в чужие локации остаётся там. Ваши другие устройства уже вышли из аккаунта. | components/delete-account.tsx |
| 209 | What's new in Kept | Что нового в Kept | components/whats-new-card.tsx |
| 210 | Where to find it | Где его найти | components/setup-code-help.tsx |
| 211 | With Suggest where I am on, Capture picks this location when you're here. Your phone's position is compared on the phone and never sent. Only owners and admins see this. | Когда включено «Подсказывать, где я», при добавлении здесь будет выбираться эта локация. Положение телефона сравнивается на самом телефоне и никуда не отправляется. Это видят только владельцы и администраторы. | components/location-position.tsx |
| 212 | Works only until setup is finished. It replaces the old code and lifts the lockout on wrong codes. It needs the database owner's login: Compose's migrate service has it, and under Helm the pod that runs backups. | Работает только до завершения настройки. Заменяет старый код и снимает блокировку после неверных кодов. Нужен логин владельца базы данных: он есть у сервиса migrate в Compose, а в Helm — у пода, который делает резервные копии. | components/setup-code-help.tsx |
| 213 | You asked for it, with your own location and everything in it. Until then nothing else in Kept opens. Keep the account to go back to it as it was. | Вы сами это запросили, вместе с вашей собственной локацией и всем, что в ней. До тех пор в Kept больше ничего не открывается. Оставьте аккаунт, чтобы вернуть всё как было. | components/delete-account.tsx |
| 214 | You don't have permission to do that. | У вас нет прав на это. | components/page.tsx |
| 215 | You left {name} | Вы покинули локацию {name} | components/leave-location.tsx |
| 216 | You lose access to {name}. What you added stays in {name}. | Вы потеряете доступ к локации {name}. Добавленное вами останется в ней. | components/leave-location.tsx |
| 217 | You own these locations. Hand each one to someone else, or delete it, first. | Эти локации принадлежат вам. Сначала передайте каждую кому-то другому или удалите её. | components/delete-account.tsx |
| 218 | You sign in with <0>{current}</0>. To change it, we send a link to that address first, then one to the new address. | Вы входите как <0>{current}</0>. Чтобы изменить адрес, мы сначала отправим ссылку на него, затем — на новый адрес. | components/change-email.tsx |
| 219 | You won't be able to sign in with {name} until you link it again. Your password and passkeys still work. | Вы не сможете войти через {name}, пока снова его не привяжете. Пароль и ключи доступа продолжат работать. | components/sign-in-methods.tsx |
| 220 | You're the only person who runs this Kept. Make someone else an instance admin first. | Кроме вас, этим Kept никто не управляет. Сначала сделайте кого-то ещё администратором сервера. | components/delete-account.tsx |
| 221 | Your account can't be deleted yet | Аккаунт пока нельзя удалить | components/delete-account.tsx |
| 222 | Your account can't be deleted yet. | Аккаунт пока нельзя удалить. | components/page.tsx |
| 223 | Your account is going to be deleted. Keep it to use Kept again. | Ваш аккаунт будет удалён. Оставьте его, чтобы снова пользоваться Kept. | components/page.tsx |
| 224 | Your account stays | Аккаунт остаётся | components/delete-account.tsx |
| 225 | Your account will be deleted on {day} | Аккаунт будет удалён {day} | components/delete-account.tsx |
| 226 | Your account, your own location <0>{personal}</0> and everything in it are deleted 30 days from now. Until then you can sign in and keep the account; nothing else opens. | Ваш аккаунт, ваша собственная локация <0>{personal}</0> и всё в ней будут удалены через 30 дней. До тех пор вы можете войти и оставить аккаунт; больше ничего не открывается. | components/delete-account.tsx |
| 227 | Your browser asks for Face ID, a fingerprint or your screen lock. The passkey is kept by this device or your password manager; Kept never sees it. | Браузер запросит Face ID, отпечаток пальца или блокировку экрана. Ключ доступа хранится на этом устройстве или в менеджере паролей; Kept его никогда не видит. | components/sign-in-security.household.tsx |
| 228 | Your email isn't confirmed | Ваша почта не подтверждена | components/oidc-sign-in.tsx |
| 229 | Your password | Ваш пароль | components/change-email.tsx |
| 230 | Your session ended. Sign in again. | Сеанс завершён. Войдите снова. | components/page.tsx |
| 231 | {0, plural, one {# location searches by name only} other {# locations search by name only}} | {0, plural, one {# локация ищет только по названию} few {# локации ищут только по названию} many {# локаций ищут только по названию} other {# локации ищут только по названию}} | components/admin/embeddings-source.tsx |
| 232 | {got} of {size} | {got} из {size} | components/admin/embeddings-source.tsx |
| 233 | {mb} MB | {mb} МБ | components/admin/embeddings-source.tsx |
| 234 | Apps like claude.ai connect over OAuth only to an https address they can reach. Set <0>KEPT_PUBLIC_URL</0> to one. Until then, people connect apps with a personal token. | Приложения вроде claude.ai подключаются по OAuth только к https-адресу, который им доступен. Укажите такой в <0>KEPT_PUBLIC_URL</0>. До тех пор приложения подключают по личному токену. | components/admin/oidc-status.tsx |
| 235 | Available | Доступно | components/admin/oidc-status.tsx |
| 236 | Callback URL to register at the provider | Callback URL для регистрации у провайдера | components/admin/oidc-status.tsx |
| 237 | Configured, not working | Настроено, но не работает | components/admin/oidc-status.tsx |
| 238 | Connections from other apps | Подключения из других приложений | components/admin/oidc-status.tsx |
| 239 | Connectors (OAuth) | Коннекторы (OAuth) | components/admin/oidc-status.tsx |
| 240 | Copy | Скопировать | components/admin/oidc-status.tsx |
| 241 | Downloading the local model | Загрузка локальной модели | components/admin/embeddings-source.tsx |
| 242 | Each location's AI | ИИ каждой локации | components/admin/embeddings-source.tsx |
| 243 | Each location's AI provider indexes its things and each search, and that location pays. A location whose provider has no embeddings model searches by words only. | ИИ-провайдер каждой локации индексирует её вещи и каждый поиск, и платит эта локация. Локация, у провайдера которой нет модели эмбеддингов, ищет только по словам. | components/admin/embeddings-source.tsx |
| 244 | Fix it, then restart Kept. Everything else works meanwhile. | Исправьте и перезапустите Kept. Всё остальное пока работает. | components/admin/oidc-status.tsx |
| 245 | Google sign-in reaches only an account already linked to it, or someone invited here. Nobody gets in on their own. | Вход через Google открывает только аккаунт, уже привязанный к нему, или того, кого сюда пригласили. Сам по себе никто не попадёт. | components/admin/oidc-status.tsx |
| 246 | Indexed {indexed} of {total} things | Проиндексировано вещей: {indexed} из {total} | components/admin/embeddings-source.tsx |
| 247 | Issuer | Издатель (issuer) | components/admin/oidc-status.tsx |
| 248 | Kept downloads the model once ({size}) and runs it on this server: no key, no per-call cost. Everything is indexed again with it. | Kept скачивает модель один раз ({size}) и запускает её на этом сервере: без ключа и без оплаты за запрос. Всё индексируется заново с ней. | components/admin/embeddings-source.tsx |
| 249 | Kept runs the model on this server: no key, no per-call cost. Everything is indexed again with it. | Kept запускает модель на этом сервере: без ключа и без оплаты за запрос. Всё индексируется заново с ней. | components/admin/embeddings-source.tsx |
| 250 | Make an OAuth client in Google Cloud, set <0>KEPT_GOOGLE_CLIENT_ID</0> and <1>KEPT_GOOGLE_CLIENT_SECRET</1>, then restart Kept. | Создайте OAuth-клиент в Google Cloud, задайте <0>KEPT_GOOGLE_CLIENT_ID</0> и <1>KEPT_GOOGLE_CLIENT_SECRET</1>, затем перезапустите Kept. | components/admin/oidc-status.tsx |
| 251 | MCP endpoint | Адрес MCP | components/admin/oidc-status.tsx |
| 252 | Needs an https public URL | Нужен публичный https-адрес | components/admin/oidc-status.tsx |
| 253 | Not configured | Не настроено | components/admin/oidc-status.tsx |
| 254 | Off | Выкл. | components/admin/embeddings-source.tsx |
| 255 | OIDC sign-in is off | Вход через OIDC выключен | components/admin/oidc-status.tsx |
| 256 | On | Вкл. | components/admin/oidc-status.tsx |
| 257 | One of the provider's addresses isn't https. | Один из адресов провайдера не https. | components/admin/oidc-status.tsx |
| 258 | People see "Sign in with <0>{name}</0>" | Люди видят «Войти через <0>{name}</0>» | components/admin/oidc-status.tsx |
| 259 | Redirect URI to register with Google | Redirect URI для регистрации в Google | components/admin/oidc-status.tsx |
| 260 | Runs on this server; no key; no per-call cost. | Работает на этом сервере; без ключа; без оплаты за запрос. | components/admin/embeddings-source.tsx |
| 261 | Search embeddings | Эмбеддинги для поиска | components/admin/embeddings-source.tsx |
| 262 | Search embeddings updated | Эмбеддинги для поиска обновлены | components/admin/embeddings-source.tsx |
| 263 | Search finds things by their words only. | Поиск находит вещи только по словам. | components/admin/embeddings-source.tsx |
| 264 | Search finds things by their words only. Nothing more is sent for indexing. | Поиск находит вещи только по словам. Больше ничего не отправляется на индексацию. | components/admin/embeddings-source.tsx |
| 265 | Search finds things by their words until then. Indexing carries on after. | До тех пор поиск находит вещи по словам. Потом индексация продолжится. | components/admin/embeddings-source.tsx |
| 266 | Set <0>KEPT_OIDC_ISSUER</0>, <1>KEPT_OIDC_CLIENT_ID</1> and <2>KEPT_OIDC_CLIENT_SECRET</2>, then restart Kept. | Задайте <0>KEPT_OIDC_ISSUER</0>, <1>KEPT_OIDC_CLIENT_ID</1> и <2>KEPT_OIDC_CLIENT_SECRET</2>, затем перезапустите Kept. | components/admin/oidc-status.tsx |
| 267 | Sign-in with Google | Вход через Google | components/admin/oidc-status.tsx |
| 268 | Sign-in with OIDC | Вход через OIDC | components/admin/oidc-status.tsx |
| 269 | Signing in this way reaches only an account already linked to it, or someone invited here. Kept never joins accounts because their emails match. | Такой вход открывает только аккаунт, уже привязанный к нему, или того, кого сюда пригласили. Kept никогда не объединяет аккаунты из-за совпадающей почты. | components/admin/oidc-status.tsx |
| 270 | State | Состояние | components/admin/oidc-status.tsx |
| 271 | The local model isn't installed on this server, so it can't be chosen. | Локальная модель не установлена на этом сервере, поэтому её нельзя выбрать. | components/admin/embeddings-source.tsx |
| 272 | The provider couldn't be reached when Kept started. | Провайдер был недоступен при запуске Kept. | components/admin/oidc-status.tsx |
| 273 | The provider says it's a different issuer from KEPT_OIDC_ISSUER. | Провайдер сообщает другой issuer, чем KEPT_OIDC_ISSUER. | components/admin/oidc-status.tsx |
| 274 | The provider's address is on a private network, which this server doesn't allow. | Адрес провайдера в частной сети, а этот сервер такое не разрешает. | components/admin/oidc-status.tsx |
| 275 | The provider's discovery document didn't load. | Документ discovery провайдера не загрузился. | components/admin/oidc-status.tsx |
| 276 | Their AI has no embeddings model, so "laptop" won't find a MacBook Pro. Each owner chooses a Search model in Settings → AI → Advanced; a Search model on this server's key covers every location without one. | У их ИИ нет модели эмбеддингов, поэтому по слову «ноутбук» не найдётся MacBook Pro. Каждый владелец выбирает модель поиска в «Настройки → ИИ → Дополнительно»; модель поиска на ключе этого сервера покрывает все локации без своей. | components/admin/embeddings-source.tsx |
| 277 | Things indexed for search | Вещи, проиндексированные для поиска | components/admin/embeddings-source.tsx |
| 278 | This server | Этот сервер | components/admin/embeddings-source.tsx |
| 279 | This server: a {size} download, once. Runs here; no key; no per-call cost. | Этот сервер: загрузка {size} один раз. Работает здесь; без ключа; без оплаты за запрос. | components/admin/embeddings-source.tsx |
