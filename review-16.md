# Batch 16 review (src/components/notifications/settings … src/components/paperless)

Edit `tr-16.txt` (index|Russian), then `node .tmp/ru/tr2out.mjs 16 && node .tmp/ru/po.mjs merge 16`.

| # | English | Russian | File |
|---|---|---|---|
| 0 | Push on since {added} | Push-уведомления включены с {added} | components/notifications/settings/channels.tsx |
| 1 | Push on since {added}, last delivered {last} | Push-уведомления включены с {added}, последнее доставлено {last} | components/notifications/settings/channels.tsx |
| 2 | Quiet hours | Тихие часы | components/notifications/settings/notification-settings.tsx |
| 3 | Quiet hours can't start and end at the same time. | Тихие часы не могут начинаться и заканчиваться в одно время. | components/notifications/settings/notification-settings.tsx |
| 4 | Reminders in a Telegram chat, sent by a bot you make. | Напоминания в чате Telegram от бота, которого создадите вы. | components/notifications/settings/channels.tsx |
| 5 | Reminders on your phone through ntfy.sh or your own ntfy server. | Напоминания на телефоне через ntfy.sh или ваш сервер ntfy. | components/notifications/settings/channels.tsx |
| 6 | Reminders pop up here even when Kept is closed. Your browser asks first. | Напоминания появляются здесь, даже когда Kept закрыт. Сначала браузер спросит разрешение. | components/notifications/settings/channels.tsx |
| 7 | Reminders to Discord, Slack, Matrix, Signal and over 100 other services, through this server's Apprise. | Напоминания в Discord, Slack, Matrix, Signal и ещё более 100 сервисов через Apprise на этом сервере. | components/notifications/settings/channels.tsx |
| 8 | Remove {name} | Убрать: {name} | components/notifications/settings/channels.tsx |
| 9 | Remove the webhook {name}? | Убрать вебхук {name}? | components/notifications/settings/channels.tsx |
| 10 | Reset this location to all locations | Вернуть эту локацию к общим настройкам | components/notifications/settings/kinds.tsx |
| 11 | Revoke the link made {made} | Отозвать ссылку, созданную {made} | components/notifications/settings/calendar.tsx |
| 12 | Revoke this calendar link? | Отозвать эту ссылку на календарь? | components/notifications/settings/calendar.tsx |
| 13 | Scheduled reports | Отчёты по расписанию | components/notifications/settings/scheduled-reports.tsx |
| 14 | Schedules due | Сроки графиков | components/notifications/settings/kinds.tsx |
| 15 | Send a test email | Отправить проверочное письмо | components/notifications/settings/channels.tsx |
| 16 | Send a test notification to {name} | Отправить проверочное уведомление: {name} | components/notifications/settings/channels.tsx |
| 17 | Send a test notification to this device | Отправить проверочное уведомление на это устройство | components/notifications/settings/channels.tsx |
| 18 | Send a test to {name} | Отправить проверку: {name} | components/notifications/settings/channels.tsx |
| 19 | Server | Сервер | components/notifications/settings/channels.tsx |
| 20 | Set for this location only | Задано только для этой локации | components/notifications/settings/kinds.tsx |
| 21 | Skipped: that part of Kept is off in this location. | Пропущено: этот раздел Kept в локации выключен. | components/notifications/settings/scheduled-reports.tsx |
| 22 | Skipped: you can't make this report there any more. | Пропущено: вы больше не можете создавать там этот отчёт. | components/notifications/settings/scheduled-reports.tsx |
| 23 | Skipped: you'd made five reports that hour. | Пропущено: в тот час вы уже создали пять отчётов. | components/notifications/settings/scheduled-reports.tsx |
| 24 | Stock | Запасы | components/notifications/settings/kinds.tsx |
| 25 | Stop | Остановить | components/notifications/settings/scheduled-reports.tsx |
| 26 | Stop notifications on {name}? | Остановить уведомления: {name}? | components/notifications/settings/channels.tsx |
| 27 | Stop this report? | Остановить этот отчёт? | components/notifications/settings/scheduled-reports.tsx |
| 28 | Test sent | Проверка отправлена | components/notifications/settings/channels.tsx |
| 29 | That device stops receiving push from Kept. Turn it on again from the device itself. | Это устройство перестанет получать push-уведомления от Kept. Включить их снова можно на самом устройстве. | components/notifications/settings/channels.tsx |
| 30 | That server is on a private network, which this Kept doesn't allow. An instance admin can allow it. | Этот сервер в частной сети, а этот Kept такое не разрешает. Разрешить может администратор сервера. | components/notifications/settings/channels.tsx |
| 31 | The mail server didn't take it. Try again later. | Почтовый сервер не принял письмо. Попробуйте позже. | components/notifications/settings/channels.tsx |
| 32 | The test didn't arrive | Проверка не дошла | components/notifications/settings/channels.tsx |
| 33 | Things that expire | Вещи с истекающим сроком | components/notifications/settings/kinds.tsx |
| 34 | This browser can't receive notifications from Kept. Email still reaches you. | Этот браузер не может получать уведомления от Kept. Они по-прежнему приходят по почте. | components/notifications/settings/channels.tsx |
| 35 | This device | Это устройство | components/notifications/settings/channels.tsx |
| 36 | Times are in <0>{zone}</0>, your time zone. | Время указано в вашем часовом поясе: <0>{zone}</0>. | components/notifications/settings/notification-settings.tsx |
| 37 | Topic | Тема | components/notifications/settings/channels.tsx |
| 38 | Turn off notifications on this device? | Выключить уведомления на этом устройстве? | components/notifications/settings/channels.tsx |
| 39 | Viewers hear only about members. | Наблюдателям приходят только новости об участниках. | components/notifications/settings/kinds.tsx |
| 40 | Warranties running out | Истекающие гарантии | components/notifications/settings/kinds.tsx |
| 41 | Warranty registration deadlines | Сроки регистрации гарантии | components/notifications/settings/kinds.tsx |
| 42 | Webhook | Вебхук | components/notifications/settings/channels.tsx |
| 43 | What | Что | components/notifications/settings/kinds.tsx |
| 44 | What reaches you | Что к вам приходит | components/notifications/settings/notification-settings.tsx |
| 45 | What's coming up arrives together, once a day. | Всё предстоящее приходит вместе, раз в день. | components/notifications/settings/notification-settings.tsx |
| 46 | Where Kept posts. Only its host is shown after this. | Куда Kept отправляет сообщения. Потом будет виден только хост. | components/notifications/settings/channels.tsx |
| 47 | You're a member here: Kept starts with only the loans you record. | Здесь вы участник: сначала Kept сообщает только об одалживаниях, которые записали вы. | components/notifications/settings/kinds.tsx |
| 48 | You're a viewer here: only members joining and leaving. | Здесь вы наблюдатель: только приход и уход участников. | components/notifications/settings/kinds.tsx |
| 49 | Your account has no email address, so Kept tells you here, in the app. | У вашего аккаунта нет адреса почты, поэтому Kept сообщает вам здесь, в приложении. | components/notifications/settings/channels.tsx |
| 50 | Your account has no email address. | У вашего аккаунта нет адреса почты. | components/notifications/settings/channels.tsx |
| 51 | Your chat with the bot, a group's number, or a channel's @name. Send the bot a message first. | Ваш чат с ботом, номер группы или @имя канала. Сначала отправьте боту сообщение. | components/notifications/settings/channels.tsx |
| 52 | {added} added | добавлено {added} | components/ops/backup-runs.tsx |
| 53 | {free} free | свободно {free} | components/ops/status-tiles.tsx |
| 54 | {n} in the last day | За последние сутки: {n} | components/ops/status-tiles.tsx |
| 55 | {pct}% full | занято {pct} % | components/ops/status-tiles.tsx |
| 56 | {repo} in the repository | В репозитории {repo} | components/ops/status-tiles.tsx |
| 57 | A backup is already running. Wait for it to finish. | Резервное копирование уже идёт. Дождитесь его окончания. | components/ops/backup-target-form.tsx |
| 58 | A backup is only as good as the keys that open it. Download the recovery kit and keep it off this server, then save again. | Резервная копия полезна, только если есть ключи, которые её открывают. Скачайте набор для восстановления, храните его не на этом сервере и сохраните снова. | components/ops/backup-target-form.tsx |
| 59 | A folder inside the bucket, ending in a slash. | Папка внутри бакета, с косой чертой в конце. | components/ops/backup-target-form.tsx |
| 60 | Absolute, or relative to the user's home folder. | Абсолютный путь или путь относительно домашней папки пользователя. | components/ops/backup-target-form.tsx |
| 61 | Access key ID | ID ключа доступа | components/ops/backup-target-form.tsx |
| 62 | An absolute path as the server sees it: another disk, or a NAS mount. Not the disk Kept's data is on. | Абсолютный путь, каким его видит сервер: другой диск или подключённый NAS. Не тот диск, где лежат данные Kept. | components/ops/backup-target-form.tsx |
| 63 | An OpenSSH private key. It replaces the saved key when you save. | Закрытый ключ OpenSSH. При сохранении он заменит прежний. | components/ops/backup-target-form.tsx |
| 64 | Another run holds the repository. Try again when it finishes. | Репозиторий занят другим запуском. Попробуйте снова, когда он закончится. | components/ops/ops-words.ts |
| 65 | At least 12 characters. | Не меньше 12 символов. | components/ops/backup-target-form.tsx |
| 66 | At least 12 characters. Without it nobody can read the backups, Kept included. | Не меньше 12 символов. Без него никто не прочитает резервные копии, даже Kept. | components/ops/backup-target-form.tsx |
| 67 | Backup password | Пароль резервных копий | components/ops/backup-target-form.tsx |
| 68 | Backup runs | Запуски копирования | components/ops/backup-runs.tsx |
| 69 | Backup settings and the recovery kit can only be changed over HTTPS. | Настройки резервного копирования и набор для восстановления можно менять только по HTTPS. | components/ops/backup-target-form.tsx |
| 70 | Backup settings saved | Настройки резервного копирования сохранены | components/ops/backup-target-form.tsx |
| 71 | Backup started. It shows in the runs below. | Резервное копирование началось. Оно видно в списке запусков ниже. | components/ops/backup-target-form.tsx |
| 72 | Backups | Резервные копии | components/ops/status-tiles.tsx |
| 73 | [disk] Backups | Резервные копии | components/ops/status-tiles.tsx |
| 74 | Backups are on the same disk as your data | Резервные копии на том же диске, что и данные | components/ops/status-tiles.tsx |
| 75 | Backups can’t run yet: Kept’s worker has no database owner login. | Резервное копирование пока невозможно: у фонового процесса Kept нет логина владельца базы данных. | components/ops/backup-target-form.tsx |
| 76 | Backups need a password: no password, no backup. | Резервным копиям нужен пароль: без пароля копий не будет. | components/ops/backup-target-form.tsx |
| 77 | Backups should run every night. Check the runs in Backups, and that Kept's worker is running. | Копии должны создаваться каждую ночь. Проверьте запуски в разделе «Резервные копии» и то, что фоновый процесс Kept работает. | components/ops/status-tiles.tsx |
| 78 | Before upgrade | Перед обновлением | components/ops/ops-words.ts |
| 79 | Bucket | Бакет | components/ops/backup-target-form.tsx |
| 80 | Can't check this build | Эту сборку нельзя проверить | components/ops/status-tiles.tsx |
| 81 | Change the locked settings in the server's configuration (<0>{0}</0>) and restart Kept. | Измените закреплённые настройки в конфигурации сервера (<0>{0}</0>) и перезапустите Kept. | components/ops/backup-target-form.tsx |
| 82 | Check this. | Проверьте это поле. | components/ops/backup-target-form.tsx |
| 83 | Checked {checkedAt} | Проверено {checkedAt} | components/ops/status-tiles.tsx |
| 84 | Checked for new versions | Новые версии проверены | components/ops/status-tiles.tsx |
| 85 | Choose where backups go and set their password first. | Сначала выберите, куда сохранять копии, и задайте пароль. | components/ops/backup-target-form.tsx |
| 86 | Couldn't reach GitHub | Не удалось связаться с GitHub | components/ops/status-tiles.tsx |
| 87 | Couldn't reach it | Не удалось связаться | components/ops/ops-words.ts |
| 88 | Couldn't reach the backup storage. The next run tries again tonight. | Не удалось связаться с хранилищем копий. Следующая попытка — этой ночью. | components/ops/ops-words.ts |
| 89 | Couldn't read the answer | Не удалось прочитать ответ | components/ops/status-tiles.tsx |
| 90 | Create one now, or the first backup creates it. | Создайте его сейчас, или это сделает первое копирование. | components/ops/ops-words.ts |
| 91 | Create the repository | Создать репозиторий | components/ops/backup-target-form.tsx |
| 92 | Daily | Дневные | components/ops/backup-target-form.tsx |
| 93 | Data | Данные | components/ops/status-tiles.tsx |
| 94 | Database at migration <0>{migration}</0> | База данных на миграции <0>{migration}</0> | components/ops/status-tiles.tsx |
| 95 | Directory | Папка | components/ops/backup-target-form.tsx |
| 96 | Disk | Диск | components/ops/status-tiles.tsx |
| 97 | Download recovery kit | Скачать набор для восстановления | components/ops/kit-download.tsx |
| 98 | Download the recovery kit | Скачать набор для восстановления | components/ops/kit-download.tsx |
| 99 | Download the recovery kit first. | Сначала скачайте набор для восстановления. | components/ops/backup-target-form.tsx |
| 100 | Each night's backup, and every Run now, shows here. | Здесь видны копия каждой ночи и каждый запуск вручную. | components/ops/backup-runs.tsx |
| 101 | Empty for AWS. B2 and R2 through their S3 endpoints. | Для AWS оставьте пустым. B2 и R2 — через их эндпоинты S3. | components/ops/backup-target-form.tsx |
| 102 | Endpoint | Эндпоинт | components/ops/backup-target-form.tsx |
| 103 | Every night at (UTC) | Каждую ночь в (UTC) | components/ops/backup-target-form.tsx |
| 104 | Every week, Kept checks that every snapshot can be read. | Каждую неделю Kept проверяет, что все снапшоты читаются. | components/ops/status-tiles.tsx |
| 105 | Everything needed to bring Kept back on a new server: the secret keys, the backup's location, its password and storage keys, and the restore steps. | Всё, что нужно, чтобы вернуть Kept на новом сервере: секретные ключи, место резервной копии, её пароль и ключи хранилища, а также шаги восстановления. | components/ops/kit-download.tsx |
| 106 | Failed jobs | Неудачные задания | components/ops/status-tiles.tsx |
| 107 | File bucket versioning | Версии файлов в бакете | components/ops/status-tiles.tsx |
| 108 | Folder on the server | Папка на сервере | components/ops/backup-target-form.tsx |
| 109 | Format | Формат | components/ops/kit-download.tsx |
| 110 | From the repository, {cached} | Из репозитория, {cached} | components/ops/snapshots-list.tsx |
| 111 | GitHub shows no published release for this server's source repository. It may be private, or have none yet. | GitHub не показывает опубликованных выпусков в репозитории исходного кода этого сервера. Возможно, он закрытый или выпусков ещё нет. | components/ops/status-tiles.tsx |
| 112 | GitHub's answer wasn't what Kept expected. Kept asks again tomorrow. | GitHub ответил не так, как ожидал Kept. Kept спросит снова завтра. | components/ops/status-tiles.tsx |
| 113 | GitHub's limit reached | Достигнут лимит GitHub | components/ops/status-tiles.tsx |
| 114 | Home Assistant backs up Kept | Резервные копии Kept делает Home Assistant | components/ops/status-tiles.tsx |
| 115 | Home Assistant backs up Kept here: take or schedule backups in Home Assistant. | Здесь резервные копии Kept делает Home Assistant: создавайте их или настройте расписание там. | components/ops/backup-target-form.tsx |
| 116 | Host key | Ключ хоста | components/ops/backup-target-form.tsx |
| 117 | If that disk fails, the backups go with it. Point the backup at another disk. | Если этот диск откажет, копии пропадут вместе с ним. Сохраняйте их на другой диск. | components/ops/status-tiles.tsx |
| 118 | Keep it off this server | Храните его не на этом сервере | components/ops/kit-download.tsx |
| 119 | Keep the saved one | Оставить сохранённый | components/ops/backup-target-form.tsx |
| 120 | Kept {v} is available | Доступен Kept {v} | components/ops/status-tiles.tsx |
| 121 | Kept <0>{version}</0> is available | Доступен Kept <0>{version}</0> | components/ops/update-line.tsx |
| 122 | Kept allows one release back. Upgrade again when the problem that made you roll back is fixed. | Kept позволяет вернуться только на одну версию назад. Обновитесь снова, когда проблема, из-за которой вы откатились, будет исправлена. | components/ops/status-tiles.tsx |
| 123 | Kept checks it with each backup. | Kept проверяет это при каждом копировании. | components/ops/status-tiles.tsx |
| 124 | Kept got no answer from the backup storage. Check the address, the credentials and the network. | Хранилище копий не ответило Kept. Проверьте адрес, учётные данные и сеть. | components/ops/ops-words.ts |
| 125 | Kept warns at {warnAt}%. | Kept предупредит при {warnAt} %. | components/ops/status-tiles.tsx |
| 126 | Last checked {checked} | Последняя проверка {checked} | components/ops/status-tiles.tsx |
| 127 | Last drill {lastDrill} | Последняя проверка {lastDrill} | components/ops/status-tiles.tsx |
| 128 | Last good backup {lastGood} | Последняя успешная копия {lastGood} | components/ops/status-tiles.tsx |
| 129 | Loading snapshots | Загрузка снапшотов | components/ops/snapshots-list.tsx |
| 130 | Locked | Заблокировано | components/ops/ops-words.ts |
| 131 | Monthly | Месячные | components/ops/backup-target-form.tsx |
| 132 | Nightly | Ночная копия | components/ops/ops-words.ts |
| 133 | No backup configured | Резервное копирование не настроено | components/ops/status-tiles.tsx |
| 134 | No backups yet | Резервных копий пока нет | components/ops/backup-runs.tsx |
| 135 | No drill yet | Проверок пока не было | components/ops/status-tiles.tsx |
| 136 | No good backup yet | Успешных копий пока нет | components/ops/status-tiles.tsx |
| 137 | No password on your account? Leave this empty: a sign-in in the last ten minutes is enough. | У аккаунта нет пароля? Оставьте поле пустым: достаточно входа за последние десять минут. | components/ops/reauth-sheet.tsx |
| 138 | No releases found | Выпуски не найдены | components/ops/status-tiles.tsx |
| 139 | No repository there yet | Репозитория там пока нет | components/ops/ops-words.ts |
| 140 | No snapshot was taken before the upgrade. The next good backup clears this. | Перед обновлением снапшот не был сделан. Следующая успешная копия снимет это предупреждение. | components/ops/status-tiles.tsx |
| 141 | No snapshots yet. The first backup makes one. | Снапшотов пока нет. Первый появится с первой резервной копией. | components/ops/snapshots-list.tsx |
| 142 | None in the last day | За последние сутки нет | components/ops/status-tiles.tsx |
| 143 | Not checked yet | Ещё не проверялось | components/ops/status-tiles.tsx |
| 144 | Not known yet | Пока неизвестно | components/ops/status-tiles.tsx |
| 145 | Not made by Kept | Создан не в Kept | components/ops/snapshots-list.tsx |
| 146 | Not measured yet | Ещё не измерено | components/ops/status-tiles.tsx |
| 147 | Nothing on this server is backed up. Choose where backups go (another disk, an S3 bucket or an SFTP server) and a password in Backups. | На этом сервере нет резервных копий. В разделе «Резервные копии» выберите, куда их сохранять (другой диск, бакет S3 или сервер SFTP), и задайте пароль. | components/ops/status-tiles.tsx |
| 148 | Once a month, restore into a scratch database and compare: <0>{command}</0> | Раз в месяц восстановите данные во временную базу и сравните: <0>{command}</0> | components/ops/status-tiles.tsx |
| 149 | Open Backups | Открыть «Резервные копии» | components/ops/status-tiles.tsx |
| 150 | Opened the repository with the saved password just now. | Репозиторий только что открылся с сохранённым паролем. | components/ops/backup-target-form.tsx |
| 151 | Path-style addresses (most self-hosted stores need this) | Адреса в формате path-style (нужны большинству собственных хранилищ) | components/ops/backup-target-form.tsx |
| 152 | Print it or store it in a password manager. Anyone with it can read your backups. | Распечатайте его или сохраните в менеджере паролей. Любой, у кого он есть, может прочитать ваши резервные копии. | components/ops/kit-download.tsx |
| 153 | Printable page | Страница для печати | components/ops/kit-download.tsx |
| 154 | Private key | Закрытый ключ | components/ops/backup-target-form.tsx |
| 155 | Reached | Подключение есть | components/ops/backup-target-form.tsx |
| 156 | Recovery kit downloaded. Keep it off this server. | Набор для восстановления скачан. Храните его не на этом сервере. | components/ops/kit-download.tsx |
| 157 | Release | Версия | components/ops/status-tiles.tsx |
| 158 | Replace | Заменить | components/ops/backup-target-form.tsx |
| 159 | Repository check | Проверка репозитория | components/ops/ops-words.ts |
| 160 | Restore drill | Проверка восстановления | components/ops/ops-words.ts |
| 161 | Restoring is a command, not a button: <0>{command}</0> (the backup runbook has the steps). | Восстановление запускается командой, а не кнопкой: <0>{command}</0> (шаги описаны в инструкции по резервным копиям). | components/ops/snapshots-list.tsx |
| 162 | Revision <0>{revision}</0> | Ревизия <0>{revision}</0> | components/ops/status-tiles.tsx |
| 163 | Run now | Запустить сейчас | components/ops/backup-target-form.tsx |
| 164 | Running | Выполняется | components/ops/ops-words.ts |
| 165 | Running an older release on a database from <0>{newer}</0> | Старая версия работает с базой данных от <0>{newer}</0> | components/ops/status-tiles.tsx |
| 166 | S3-compatible | S3-хранилище | components/ops/backup-target-form.tsx |
| 167 | Saved, never shown again | Сохранён, больше не показывается | components/ops/backup-target-form.tsx |
| 168 | Search by error or target | Искать по ошибке или месту хранения | components/ops/backup-runs.tsx |
| 169 | Search runs | Поиск запусков | components/ops/backup-runs.tsx |
| 170 | Secret access key | Секретный ключ доступа | components/ops/backup-target-form.tsx |
| 171 | Set | Задать | components/ops/backup-target-form.tsx |
| 172 | Set by the server's environment | Задано в окружении сервера | components/ops/backup-target-form.tsx |
| 173 | Set up backups | Настроить копирование | components/ops/status-tiles.tsx |
| 174 | Set, and in the recovery kit | Задан и есть в наборе для восстановления | components/ops/backup-target-form.tsx |
| 175 | Settings → System → Backups | Настройки → Система → Резервное копирование | components/ops/home-assistant-backups.tsx |
| 176 | SFTP | SFTP | components/ops/backup-target-form.tsx |
| 177 | Sign in again | Войти снова | components/ops/reauth-sheet.tsx |
| 178 | Snapshots | Снапшоты | components/ops/snapshots-list.tsx |
| 179 | Snapshots taken before an upgrade: the last {preUpgrade} are kept. | Снапшоты перед обновлением: хранится последних {preUpgrade}. | components/ops/backup-target-form.tsx |
| 180 | Some files are missing from the file storage, so no backup holds them. The server's log names them. | Некоторых файлов нет в хранилище, поэтому их нет ни в одной копии. Их имена — в журнале сервера. | components/ops/ops-words.ts |
| 181 | Some files couldn't be read. The rest are in the snapshot. | Некоторые файлы не удалось прочитать. Остальные есть в снапшоте. | components/ops/ops-words.ts |
| 182 | Some files don't match their checksums. They were backed up as they are. | У некоторых файлов не совпадают контрольные суммы. Они скопированы как есть. | components/ops/ops-words.ts |
| 183 | Some locations were left out of the readable copy. The database and files are in the snapshot. | Некоторые локации не попали в читаемую копию. База данных и файлы есть в снапшоте. | components/ops/ops-words.ts |
| 184 | Take or schedule them in Home Assistant → {place}. | Создавайте их или настройте расписание в Home Assistant → {place}. | components/ops/status-tiles.tsx |
| 185 | Target | Место хранения | components/ops/backup-target-form.tsx |
| 186 | Text file | Текстовый файл | components/ops/kit-download.tsx |
| 187 | The backup failed. The server's log has the details. | Резервное копирование не удалось. Подробности — в журнале сервера. | components/ops/ops-words.ts |
| 188 | The backup stopped before it finished: the server restarted or ran out of memory. The next backup runs as usual. | Копирование прервалось: сервер перезапустился или ему не хватило памяти. Следующее пройдёт как обычно. | components/ops/ops-words.ts |
| 189 | The backup tool couldn't open the repository. Test says why. | Программа копирования не смогла открыть репозиторий. Нажмите «Проверить», чтобы узнать почему. | components/ops/backup-target-form.tsx |
| 190 | The backup tool failed. The server's log has the details. | Сбой программы копирования. Подробности — в журнале сервера. | components/ops/ops-words.ts |
| 191 | The bucket keeps earlier versions of every file. | Бакет хранит прежние версии всех файлов. | components/ops/status-tiles.tsx |
| 192 | The database dump failed. The server's log has the details. | Не удалось сделать дамп базы данных. Подробности — в журнале сервера. | components/ops/ops-words.ts |
| 193 | The database dump tool doesn't match the database's version. Use Kept's own image. | Программа для дампа не подходит к версии базы данных. Используйте собственный образ Kept. | components/ops/ops-words.ts |
| 194 | The dump was much smaller than the last good one. Older snapshots were kept. | Дамп оказался намного меньше последнего успешного. Прежние снапшоты сохранены. | components/ops/ops-words.ts |
| 195 | The last check got no answer. Kept asks again tomorrow. | На последнюю проверку ответа не было. Kept спросит снова завтра. | components/ops/status-tiles.tsx |
| 196 | The repository is locked by another run. If none is running, {unlock} removes the lock. | Репозиторий заблокирован другим запуском. Если ничего не запущено, блокировку снимет {unlock}. | components/ops/ops-words.ts |
| 197 | The repository there was made with another password. Enter that one, or choose an empty folder. | Этот репозиторий создан с другим паролем. Введите его или выберите пустую папку. | components/ops/ops-words.ts |
| 198 | The repository was made with another password. Set that one in Backups. | Репозиторий создан с другим паролем. Укажите его в разделе «Резервные копии». | components/ops/ops-words.ts |
| 199 | The server's environment sets that, so it can't be changed here. | Это задано в окружении сервера, поэтому здесь не меняется. | components/ops/backup-target-form.tsx |
| 200 | The server's own key, as ssh-keyscan prints it without the host name. Kept connects to no other. | Собственный ключ сервера, как его выводит ssh-keyscan, без имени хоста. К другим Kept не подключается. | components/ops/backup-target-form.tsx |
| 201 | The snapshot was taken, but something needs a look. The server's log has the details. | Снапшот сделан, но кое-что стоит проверить. Подробности — в журнале сервера. | components/ops/ops-words.ts |
| 202 | There is no good backup yet | Успешной резервной копии пока нет | components/ops/status-tiles.tsx |
| 203 | There is no repository at the target yet. Test creates one. | В месте хранения пока нет репозитория. Его создаст кнопка «Проверить». | components/ops/ops-words.ts |
| 204 | They need a decision: retry or discard. | Нужно решить: повторить или отбросить. | components/ops/status-tiles.tsx |
| 205 | This needs a secure (HTTPS) connection to Kept. | Для этого нужно защищённое подключение к Kept (HTTPS). | components/ops/backup-target-form.tsx |
| 206 | This page is on plain HTTP | Эта страница открыта по обычному HTTP | components/ops/backup-target-form.tsx |
| 207 | This server runs <0>{current}</0>. Upgrading is the release notes' steps; Kept never updates itself. | На этом сервере <0>{current}</0>. Для обновления выполните шаги из примечаний к выпуску: сам себя Kept не обновляет. | components/ops/update-line.tsx |
| 208 | This server's source code address isn't a GitHub repository, so Kept doesn't ask. | Адрес исходного кода этого сервера — не репозиторий GitHub, поэтому Kept не проверяет обновления. | components/ops/status-tiles.tsx |
| 209 | Too many requests came from this server's address. Kept asks again tomorrow. | С адреса этого сервера пришло слишком много запросов. Kept спросит снова завтра. | components/ops/status-tiles.tsx |
| 210 | Up to date | Последняя версия | components/ops/status-tiles.tsx |
| 211 | Updates | Обновления | components/ops/status-tiles.tsx |
| 212 | Upgraded from <0>{from}</0> to <1>{to}</1> without a backup | Обновлено с <0>{from}</0> до <1>{to}</1> без резервной копии | components/ops/status-tiles.tsx |
| 213 | Use a backup password of at least 12 characters. A few words are easiest. | Задайте пароль резервных копий не короче 12 символов. Проще всего взять несколько слов. | components/ops/backup-target-form.tsx |
| 214 | User | Пользователь | components/ops/backup-target-form.tsx |
| 215 | Weekly | Недельные | components/ops/backup-target-form.tsx |
| 216 | What's new | Что нового | components/ops/update-line.tsx |
| 217 | When, and what is kept | Когда копировать и что хранить | components/ops/backup-target-form.tsx |
| 218 | Where backups go | Куда сохранять копии | components/ops/backup-target-form.tsx |
| 219 | With S3 file storage, a deleted or overwritten file can only come back if the bucket keeps versions. Turn versioning on in the bucket's settings. | Если файлы хранятся в S3, удалённый или перезаписанный файл можно вернуть, только когда бакет хранит версии. Включите версии в настройках бакета. | components/ops/status-tiles.tsx |
| 220 | Wrong password | Неверный пароль | components/ops/ops-words.ts |
| 221 | Your account has no password, and you signed in over ten minutes ago. Sign in again, then come back here. | У вашего аккаунта нет пароля, а вошли вы больше десяти минут назад. Войдите снова и вернитесь сюда. | components/ops/reauth-sheet.tsx |
| 222 | {0, plural, =0 {Link} one {Link # document} other {Link # documents}} | {0, plural, =0 {Привязать} one {Привязать # документ} few {Привязать # документа} many {Привязать # документов} other {Привязать # документа}} | components/paperless/picker.tsx |
| 223 | {0, plural, one {# linked document} other {# linked documents}} | {0, plural, one {# привязанный документ} few {# привязанных документа} many {# привязанных документов} other {# привязанного документа}} | components/paperless/connection-settings.tsx |
| 224 | API token | Токен API | components/paperless/connection-settings.tsx |
| 225 | Change the connection | Изменить подключение | components/paperless/connection-settings.tsx |
| 226 | Connect Paperless-ngx | Подключить Paperless-ngx | components/paperless/connection-settings.tsx |
| 227 | Connected by {0}, changed {1} | Кто подключил: {0}, изменено {1} | components/paperless/connection-settings.tsx |
| 228 | Copied into Kept | Скопировано в Kept | components/paperless/documents.tsx |
| 229 | Copy into Kept | Скопировать в Kept | components/paperless/documents.tsx |
| 230 | Couldn't change its kind | Не удалось изменить вид | components/paperless/documents.tsx |
| 231 | Couldn't copy it | Не удалось скопировать | components/paperless/documents.tsx |
| 232 | Couldn't link them | Не удалось привязать | components/paperless/picker.tsx |
| 233 | Couldn't unlink it | Не удалось отвязать | components/paperless/documents.tsx |
| 234 | Disconnect | Отключить | components/paperless/connection-settings.tsx |
| 235 | Disconnect Paperless? | Отключить Paperless? | components/paperless/connection-settings.tsx |
| 236 | In Paperless, open My Profile and press the circular arrow by the API token. Kept sees what that user sees. | В Paperless откройте «Мой профиль» (My Profile) и нажмите круговую стрелку рядом с токеном API. Kept видит то же, что и этот пользователь. | components/paperless/connection-settings.tsx |
| 237 | It comes off {name}. Paperless keeps it, and the copy in Kept stays. | Документ будет отвязан: {name}. Он останется в Paperless, а копия — в Kept. | components/paperless/documents.tsx |
| 238 | It comes off {name}. Paperless keeps it. | Документ будет отвязан: {name}. В Paperless он останется. | components/paperless/documents.tsx |
| 239 | Kept accepts http only for an address on your own network, and only when an instance admin allows private addresses. The token travels unencrypted there. | Kept принимает http только для адреса в вашей сети и только если администратор сервера разрешил частные адреса. Токен там передаётся без шифрования. | components/paperless/connection-settings.tsx |
| 240 | Kept couldn't reach Paperless at that address. | Kept не смог связаться с Paperless по этому адресу. | components/paperless/words.ts |
| 241 | Kept needs Paperless-ngx 2.16 or later. | Для Kept нужен Paperless-ngx 2.16 или новее. | components/paperless/words.ts |
| 242 | Kind of {title} | Вид: {title} | components/paperless/documents.tsx |
| 243 | Link from Paperless | Привязать из Paperless | components/paperless/documents.tsx |
| 244 | Link from Paperless to {name} | Привязать из Paperless: {name} | components/paperless/picker.tsx |
| 245 | Linked | Привязано | components/paperless/picker.tsx |
| 246 | Linked {n} from Paperless | Привязано из Paperless: {n} | components/paperless/picker.tsx |
| 247 | Members can no longer link its documents. | Участники больше не смогут привязывать его документы. | components/paperless/connection-settings.tsx |
| 248 | Members can then link a thing or a place to its receipts, manuals and warranty cards in Paperless, without uploading them twice. Kept stores the document's number and title, not the file, unless someone copies it into Kept. | Участники смогут привязывать вещь или место к чекам, инструкциям и гарантийным талонам в Paperless, не загружая их дважды. Kept хранит номер и название документа, а не файл, если только кто-то не скопирует его в Kept. | components/paperless/connection-settings.tsx |
| 249 | No documents found | Документов не найдено | components/paperless/picker.tsx |
| 250 | Not encrypted | Без шифрования | components/paperless/connection-settings.tsx |
| 251 | Open in Paperless | Открыть в Paperless | components/paperless/documents.tsx |
| 252 | Page {page} of {pages} | Страница {page} из {pages} | components/paperless/picker.tsx |
| 253 | Paperless address | Адрес Paperless | components/paperless/connection-settings.tsx |
| 254 | Paperless answers: version {0} | Paperless отвечает: версия {0} | components/paperless/connection-settings.tsx |
| 255 | Paperless can't be reached | Нет связи с Paperless | components/paperless/documents.tsx |
| 256 | Paperless connected: version {0} | Paperless подключён: версия {0} | components/paperless/connection-settings.tsx |
| 257 | Paperless couldn't answer. | Paperless не смог ответить. | components/paperless/connection-settings.tsx |
| 258 | Paperless didn't answer within 10 seconds. | Paperless не ответил за 10 секунд. | components/paperless/words.ts |
| 259 | Paperless documents | Документы Paperless | components/paperless/picker.tsx |
| 260 | Paperless no longer has this document, or the token's user can't see it. | Этого документа в Paperless больше нет, или его не видит пользователь токена. | components/paperless/words.ts |
| 261 | Paperless refused the token. | Paperless не принял токен. | components/paperless/words.ts |
| 262 | Paperless saved | Paperless сохранён | components/paperless/connection-settings.tsx |
| 263 | Paperless-ngx | Paperless-ngx | components/paperless/connection-settings.tsx |
| 264 | Plain http | Обычный http | components/paperless/connection-settings.tsx |
| 265 | Search Paperless | Искать в Paperless | components/paperless/picker.tsx |
| 266 | Searching Paperless | Поиск в Paperless | components/paperless/picker.tsx |
| 267 | That address answered with a redirect. Use the address it leads to. | Этот адрес ответил перенаправлением. Используйте адрес, на который он ведёт. | components/paperless/words.ts |
| 268 | That address doesn't answer like Paperless-ngx. | По этому адресу отвечает не Paperless-ngx. | components/paperless/words.ts |
| 269 | That document is larger than Kept takes. | Этот документ больше, чем принимает Kept. | components/paperless/words.ts |
| 270 | The {links} links to its documents go too. Documents copied into Kept stay. | Привязки к его документам ({links}) тоже удалятся. Документы, скопированные в Kept, останутся. | components/paperless/connection-settings.tsx |
| 271 | The address you open Paperless at, for example https://paperless.example.com. | Адрес, по которому вы открываете Paperless, например https://paperless.example.com. | components/paperless/connection-settings.tsx |
| 272 | The titles below are as Kept last saw them. | Названия ниже — такие, какими Kept видел их в последний раз. | components/paperless/documents.tsx |
| 273 | This address is plain http, so the token travels unencrypted on your network. Use https if Paperless has it. | Это адрес на обычном http, поэтому токен передаётся по вашей сети без шифрования. Используйте https, если он есть у Paperless. | components/paperless/connection-settings.tsx |
| 274 | This Paperless has no documents yet. | В этом Paperless пока нет документов. | components/paperless/picker.tsx |
| 275 | Try other words. | Попробуйте другие слова. | components/paperless/picker.tsx |
| 276 | Unlink | Отвязать | components/paperless/documents.tsx |
| 277 | Unlink {0} | Отвязать: {0} | components/paperless/documents.tsx |
