# Batch 27 review (src/routes/_app … src/try)

Edit `tr-27.txt` (index|Russian), then `node .tmp/ru/tr2out.mjs 27 && node .tmp/ru/po.mjs merge 27`.

| # | English | Russian | File |
|---|---|---|---|
| 0 | Who can see this location, and what each person can do | Кто видит эту локацию и что каждый может делать | routes/_app/loc.$id.tsx |
| 1 | Whole locations | Локации целиком | routes/_app/paperwork.tsx |
| 2 | You lose this admin area straight away. Your own locations and things stay. Another admin can make you one again. | Вы сразу потеряете доступ к администрированию. Ваши локации и вещи останутся. Другой администратор сможет назначить вас снова. | routes/_app/admin.admins.tsx |
| 3 | Your access ends {until} | Ваш доступ до {until} | routes/_app/loc.$id.tsx |
| 4 | Your data | Ваши данные | routes/_app/settings.index.tsx |
| 5 | {count, plural, one {# blank label} other {# blank labels}} | {count, plural, one {# пустая этикетка} few {# пустые этикетки} many {# пустых этикеток} other {# пустой этикетки}} | routes/_print/labels.$batchId.tsx |
| 6 | {count, plural, one {# label} other {# labels}} | {count, plural, one {# этикетка} few {# этикетки} many {# этикеток} other {# этикетки}} | routes/_print/labels.$batchId.tsx |
| 7 | Back to labels | Назад к этикеткам | routes/_print/labels.$batchId.tsx |
| 8 | Back to sheets and printers | Назад к листам и принтерам | routes/_print/label-test.tsx |
| 9 | Couldn't share the label images. Try again. | Не удалось поделиться изображениями этикеток. Попробуйте снова. | routes/_print/labels.$batchId.tsx |
| 10 | In the print dialog choose your label printer and this label size. | В диалоге печати выберите свой принтер этикеток и этот размер этикетки. | routes/_print/labels.$batchId.tsx |
| 11 | Kept labels | Этикетки Kept | routes/_print/labels.$batchId.tsx |
| 12 | Print it on plain paper at scale 100%, hold it against the label sheet in front of a light, and see how far the crosshairs sit from the middle of the labels. Enter that in the printer's correction, then print the test page again. | Распечатайте её на обычной бумаге в масштабе 100 %, приложите к листу этикеток на просвет и посмотрите, насколько перекрестия смещены от середины этикеток. Введите это в поправку принтера и снова распечатайте тестовую страницу. | routes/_print/label-test.tsx |
| 13 | Printed on {printedOn}. Reprinting prints the same codes. | Распечатано {printedOn}. При повторной печати коды те же. | routes/_print/labels.$batchId.tsx |
| 14 | Saved the label images | Изображения этикеток сохранены | routes/_print/labels.$batchId.tsx |
| 15 | Share as images | Поделиться изображениями | routes/_print/labels.$batchId.tsx |
| 16 | The page is already {stockTitle} with no margins: keep the print dialog's defaults and scale 100%, so each label lands in its cell. | Страница уже {stockTitle} без полей: оставьте в диалоге печати настройки по умолчанию и масштаб 100 %, чтобы каждая этикетка попала в свою ячейку. | routes/_print/labels.$batchId.tsx |
| 17 | The sheet this batch was made for was deleted. It prints on {stockTitle} instead. | Лист, для которого создана эта партия, удалён. Вместо него печать пойдёт на {stockTitle}. | routes/_print/labels.$batchId.tsx |
| 18 | At least 8 characters. | Не меньше 8 символов. | routes/auth/reset.tsx |
| 19 | At least 8 characters. A few unrelated words is easy to remember. | Не меньше 8 символов. Несколько не связанных между собой слов легко запомнить. | routes/auth/reset.tsx |
| 20 | Choose a new password | Придумайте новый пароль | routes/auth/reset.tsx |
| 21 | Confirm the email change | Подтвердите смену почты | routes/auth/email-change.tsx |
| 22 | Email-change links work once, for an hour. <0>Start again from Settings</0>. | Ссылки для смены почты одноразовые и действуют 1 час. <0>Начните снова в настройках</0>. | routes/auth/email-change.tsx |
| 23 | Go to Settings | Перейти в настройки | routes/auth/email-change.tsx |
| 24 | Go to sign in | Перейти ко входу | routes/auth/confirm.tsx |
| 25 | New password | Новый пароль | routes/auth/reset.tsx |
| 26 | Now check your new inbox | Теперь проверьте новую почту | routes/auth/email-change.tsx |
| 27 | Open Kept | Открыть Kept | routes/auth/email-change.tsx |
| 28 | Password changed | Пароль изменён | routes/auth/reset.tsx |
| 29 | Reset links work once, for an hour. Ask for a new one on the sign-in page. | Ссылки для сброса одноразовые и действуют 1 час. Новую можно запросить на странице входа. | routes/auth/reset.tsx |
| 30 | Set password | Задать пароль | routes/auth/reset.tsx |
| 31 | Setting it signs you out on every device. | После этого вы выйдете на всех устройствах. | routes/auth/reset.tsx |
| 32 | Sign in to Kept | Вход в Kept | routes/auth/confirm.tsx |
| 33 | Sign in with the new address from now on. Every other device was signed out, and your old address was told about the change. | Теперь входите с новым адресом. На всех других устройствах вы вышли, а на старый адрес пришло сообщение о смене. | routes/auth/email-change.tsx |
| 34 | Sign-in links work once, for 15 minutes. <0>Ask for a new one</0>. | Ссылки для входа одноразовые и действуют 15 минут. <0>Запросить новую</0>. | routes/auth/confirm.tsx |
| 35 | The email-change link is missing its code. Open it straight from the email, or start again from Settings. | В ссылке для смены почты нет кода. Откройте её прямо из письма или начните снова в настройках. | routes/auth/email-change.tsx |
| 36 | The reset link is missing its code. Open it straight from the email, or ask for a new one on the sign-in page. | В ссылке для сброса нет кода. Откройте её прямо из письма или запросите новую на странице входа. | routes/auth/reset.tsx |
| 37 | The sign-in link is missing its code. Open it straight from the email, or ask for a new one. | В ссылке для входа нет кода. Откройте её прямо из письма или запросите новую. | routes/auth/confirm.tsx |
| 38 | This link is incomplete | Ссылка неполная | routes/auth/confirm.tsx |
| 39 | This link no longer works | Эта ссылка больше не работает | routes/auth/confirm.tsx |
| 40 | You opened a link to change the email address you sign in with. Confirm it here. | Вы открыли ссылку для смены почты, с которой входите. Подтвердите это здесь. | routes/auth/email-change.tsx |
| 41 | You opened a sign-in link. Continue to sign in on this device. | Вы открыли ссылку для входа. Продолжите, чтобы войти на этом устройстве. | routes/auth/confirm.tsx |
| 42 | Your current address confirmed the change. We sent a link to the new address: open it to finish. It works once, for an hour. Until then, you sign in with your current address. | Смена подтверждена с вашего текущего адреса. Мы отправили ссылку на новый: откройте её, чтобы завершить. Ссылка одноразовая и действует 1 час. До тех пор входите с текущим адресом. | routes/auth/email-change.tsx |
| 43 | Your email address changed | Адрес почты изменён | routes/auth/email-change.tsx |
| 44 | Your new password works now. Every device that was signed in has been signed out. | Новый пароль уже действует. На всех устройствах, где был выполнен вход, сеансы завершены. | routes/auth/reset.tsx |
| 45 | <0>{name}</0> wants to use your Kept | <0>{name}</0> запрашивает доступ к вашему Kept | routes/oauth/consent.tsx |
| 46 | Deny | Отклонить | routes/oauth/consent.tsx |
| 47 | It stays signed in after you sign out of this browser; anything that signs out all your other devices makes it sign in again. | Доступ сохранится и после выхода в этом браузере; но если вы выйдете на всех других устройствах, приложению придётся войти снова. | routes/oauth/consent.tsx |
| 48 | More than one location | Больше одной локации | routes/oauth/consent.tsx |
| 49 | Pick only what it needs. You can disconnect it in Settings → Connections. | Выберите только то, что нужно приложению. Отключить его можно в «Настройки → Подключения». | routes/oauth/consent.tsx |
| 50 | Read only for you | Вам доступно только чтение | routes/oauth/consent.tsx |
| 51 | Read only: you can't change things in <0>{0}</0>, so neither can the app. | Только чтение: вы не можете ничего менять здесь: <0>{0}</0>, поэтому и приложение не сможет. | routes/oauth/consent.tsx |
| 52 | Start connecting again from the app. | Начните подключение в приложении заново. | routes/oauth/consent.tsx |
| 53 | That's the name the app gives itself. Kept can't confirm who made it. | Так приложение называет себя само. Kept не может подтвердить, кто его сделал. | routes/oauth/consent.tsx |
| 54 | The app could move what it finds in one into another, so people in one could see what came from the other. Connect it to one location unless you mean that. | Приложение может перенести найденное в одной локации в другую, и люди в одной увидят то, что пришло из другой. Если вы этого не хотите, подключите его к одной локации. | routes/oauth/consent.tsx |
| 55 | The app reads all of them together, and could repeat what it reads in one to someone who uses another. Connect it to one location unless you mean that. | Приложение читает их все вместе и может пересказать прочитанное в одной локации тому, кто пользуется другой. Если вы этого не хотите, подключите его к одной локации. | routes/oauth/consent.tsx |
| 56 | This request isn't valid any more | Этот запрос больше не действует | routes/oauth/consent.tsx |
| 57 | Back to sign in | Назад ко входу | routes/signin/code.tsx |
| 58 | Backup code | Резервный код | routes/signin/two-factor.tsx |
| 59 | Check your email | Проверьте почту | routes/signin/index.tsx |
| 60 | Confirm it's you | Подтвердите, что это вы | routes/signin/two-factor.tsx |
| 61 | Email or username | Почта или имя пользователя | routes/signin/index.tsx |
| 62 | Enter a backup code. | Введите резервный код. | routes/signin/two-factor.tsx |
| 63 | Enter one of the backup codes you saved when you turned on two-factor. | Введите один из резервных кодов, которые вы сохранили, когда включали 2FA. | routes/signin/two-factor.tsx |
| 64 | Enter the 6-digit code from your authenticator app. | Введите 6-значный код из приложения-аутентификатора. | routes/signin/two-factor.tsx |
| 65 | Enter your email address to get a sign-in link. | Введите адрес почты, чтобы получить ссылку для входа. | routes/signin/index.tsx |
| 66 | Enter your email address to reset your password. | Введите адрес почты, чтобы сбросить пароль. | routes/signin/index.tsx |
| 67 | Enter your email or username. | Введите почту или имя пользователя. | routes/signin/index.tsx |
| 68 | Enter your username. | Введите имя пользователя. | routes/signin/code.tsx |
| 69 | For an account someone made for you. Enter your username and the code they gave you, then choose your password. The code works once. | Для аккаунта, который вам создали. Введите имя пользователя и код, который вам дали, затем придумайте пароль. Код работает один раз. | routes/signin/code.tsx |
| 70 | Forgot your password? | Забыли пароль? | routes/signin/index.tsx |
| 71 | I have a one-time code | У меня есть одноразовый код | routes/signin/index.tsx |
| 72 | If <0>{to}</0> has an account here, a link to set a new password is on its way. It works once, for an hour. | Если для <0>{to}</0> здесь есть аккаунт, туда уже идёт ссылка для нового пароля. Ссылка одноразовая и действует 1 час. | routes/signin/index.tsx |
| 73 | If <0>{to}</0> has an account here, a sign-in link is on its way. It works once, for 15 minutes. | Если для <0>{to}</0> здесь есть аккаунт, туда уже идёт ссылка для входа. Ссылка одноразовая и действует 15 минут. | routes/signin/index.tsx |
| 74 | No account yet? Ask someone who uses this Kept to invite you. The invite link creates your account. | Ещё нет аккаунта? Попросите того, кто пользуется этим Kept, пригласить вас. Аккаунт создаётся по ссылке-приглашению. | routes/signin/index.tsx |
| 75 | Open the link on this device. Nothing arrived? Check spam, or ask your admin whether email is set up. | Откройте ссылку на этом устройстве. Ничего не пришло? Проверьте спам или спросите администратора, настроена ли почта. | routes/signin/index.tsx |
| 76 | or | или | routes/signin/index.tsx |
| 77 | Passkey sign-in was cancelled. | Вход с ключом доступа отменён. | routes/signin/index.tsx |
| 78 | Passkeys work only at <0/>, because browsers tie a passkey to one address. Here, use your password or an email link. | Ключи доступа работают только на <0/>, потому что браузеры привязывают ключ к одному адресу. Здесь войдите с паролем или по ссылке из письма. | routes/signin/index.tsx |
| 79 | Set password and sign in | Задать пароль и войти | routes/signin/code.tsx |
| 80 | Sign in | Войти | routes/signin/index.tsx |
| 81 | Sign in as someone else | Войти с другим аккаунтом | routes/signin/two-factor.tsx |
| 82 | Sign in with a one-time code | Вход с одноразовым кодом | routes/signin/code.tsx |
| 83 | Sign in with a passkey | Войти с ключом доступа | routes/signin/index.tsx |
| 84 | That backup code didn't work. Each one works only once. | Этот резервный код не подошёл. Каждый работает только один раз. | routes/signin/two-factor.tsx |
| 85 | That code didn't match. Try the newest one your app shows. | Код не подошёл. Попробуйте самый новый из приложения. | routes/signin/two-factor.tsx |
| 86 | That email or username and password don't match. | Неверная почта, имя пользователя или пароль. | routes/signin/index.tsx |
| 87 | That passkey couldn't confirm it's you. Use a code instead. | Этот ключ доступа не подтвердил, что это вы. Введите код. | routes/signin/two-factor.tsx |
| 88 | That passkey isn't one this account signs in with. A device's app lock can't sign you in. Sign in another way, then add a passkey in Settings → Sign-in and security. | Этот ключ доступа не подходит для входа в аккаунт. Блокировка приложения на устройстве для входа не годится. Войдите другим способом, затем добавьте ключ доступа: «Настройки → Вход и безопасность». | routes/signin/index.tsx |
| 89 | That username and code don't match, or the code has expired. Ask for a new one. | Имя пользователя и код не совпадают, или срок кода истёк. Попросите новый. | routes/signin/code.tsx |
| 90 | The code is 8 characters. | В коде 8 символов. | routes/signin/code.tsx |
| 91 | The link opens at <0/> and signs you in there, not on this address. Can't reach it from here? Use your password. | Ссылка откроется на <0/>, и вы войдёте там, а не по этому адресу. Отсюда он недоступен? Войдите с паролем. | routes/signin/index.tsx |
| 92 | The link opens at <0/>. Set the new password there, then sign in here with it. | Ссылка откроется на <0/>. Задайте там новый пароль, затем войдите с ним здесь. | routes/signin/index.tsx |
| 93 | This sign-in timed out. Start again from the sign-in page. | Время входа истекло. Начните снова на странице входа. | routes/signin/two-factor.tsx |
| 94 | Too many attempts. Try again in {wait} seconds. | Слишком много попыток. Повторите через {wait} с. | routes/signin/index.tsx |
| 95 | Use a backup code instead | Ввести резервный код | routes/signin/two-factor.tsx |
| 96 | Use a different way | Выбрать другой способ | routes/signin/index.tsx |
| 97 | Use a passkey | Использовать ключ доступа | routes/signin/two-factor.tsx |
| 98 | Use my authenticator app instead | Ввести код из приложения | routes/signin/two-factor.tsx |
| 99 | A sample household in your browser. Nothing is saved. | Пример дома в вашем браузере. Ничего не сохраняется. | try/banner.tsx |
| 100 | Downloads are off in this demo. | В этом демо скачивание выключено. | try/files.ts |
| 101 | Off in this demo: this would open another site. | В этом демо выключено: здесь открылся бы другой сайт. | try/off.ts |
