# Batch 11 review (src/components/import … src/components/import)

Edit `tr-11.txt` (index|Russian), then `node .tmp/ru/tr2out.mjs 11 && node .tmp/ru/po.mjs merge 11`.

| # | English | Russian | File |
|---|---|---|---|
| 0 | Adding search words | Добавление слов для поиска | components/import/enrich-offer.tsx |
| 1 | Adjust mapping | Изменить сопоставление | components/import/stepper.tsx |
| 2 | All {rows} rows are done. Rows that were skipped in the check were left out; cells kept as text are in each thing's notes. | Готово, обработано строк: {rows}. Строки, пропущенные при проверке, не импортированы; ячейки, сохранённые как текст, — в заметках каждой вещи. | components/import/progress-step.tsx |
| 3 | Already imported by an earlier import, so it's skipped. | Уже импортировано раньше, поэтому пропущено. | components/import/labels.ts |
| 4 | Also for <0>{personal}</0> | Также для локации <0>{personal}</0> | components/import/track-step.tsx |
| 5 | Also where a row goes when its place isn't made. | Сюда же попадёт строка, если её место не создаётся. | components/import/choices-step.tsx |
| 6 | An import takes at most {limit} rows. Split the file and import each part. | За один импорт — не больше {limit} строк. Разделите файл и импортируйте по частям. | components/import/stepper.tsx |
| 7 | An old label's code (from another app) | Код со старой этикетки (из другого приложения) | components/import/labels.ts |
| 8 | And what the backup uses | И то, что есть в резервной копии | components/import/track-step.tsx |
| 9 | API key | API-ключ | components/import/inspect-step.tsx |
| 10 | Archived in Homebox, left out. | В архиве Homebox, пропущено. | components/import/labels.ts |
| 11 | Archived items | Предметы из архива | components/import/choices-step.tsx |
| 12 | Archived items aren't imported, sold ones included. | Предметы из архива не импортируются, в том числе проданные. | components/import/choices-step.tsx |
| 13 | As boxes | Как коробки | components/import/homebox-choices.tsx |
| 14 | As places | Как места | components/import/homebox-choices.tsx |
| 15 | As the type's field is written in Settings → Account → Types, like warranty_months. | Так, как поле типа записано в «Настройки → Аккаунт → Типы», например warranty_months. | components/import/mapping-step.tsx |
| 16 | At most {max} characters. | Не больше {max} символов. | components/import/target-step.tsx |
| 17 | by status | по статусу | components/import/entity-report.tsx |
| 18 | Cancel the import | Отменить импорт | components/import/archive-run.tsx |
| 19 | Cancel the import? | Отменить импорт? | components/import/archive-run.tsx |
| 20 | Changed | Изменено | components/import/entity-report.tsx |
| 21 | Check the address: it starts with http:// or https://. | Проверьте адрес: он начинается с http:// или https://. | components/import/inspect-step.tsx |
| 22 | Check the import | Проверить импорт | components/import/archive-run.tsx |
| 23 | Check the import first, then import. | Сначала проверьте импорт, затем импортируйте. | components/import/stepper.tsx |
| 24 | Checking it on this device{0}{percent}% | Проверка на этом устройстве{0}{percent}% | components/import/archive-step.tsx |
| 25 | Checking the file | Проверка файла | components/import/archive-step.tsx |
| 26 | Choose a CSV file | Выбрать CSV-файл | components/import/upload-step.tsx |
| 27 | Choose a CSV file, or drop one here. It's read on this device first; nothing is imported until you've checked it. | Выберите CSV-файл или перетащите его сюда. Сначала он читается на этом устройстве; ничего не импортируется, пока вы его не проверите. | components/import/upload-step.tsx |
| 28 | Choose all | Выбрать все | components/import/homebox-choices.tsx |
| 29 | Choose another file | Выбрать другой файл | components/import/archive-run.tsx |
| 30 | Choose none | Снять выбор | components/import/homebox-choices.tsx |
| 31 | Choose the .zip file | Выбрать файл .zip | components/import/archive-step.tsx |
| 32 | Choose the .zip file the export made. | Выберите файл .zip, созданный при экспорте. | components/import/archive-step.tsx |
| 33 | Choose the file | Выберите файл | components/import/stepper.tsx |
| 34 | Choose the file again | Выбрать файл снова | components/import/archive-run.tsx |
| 35 | Choose the location first. | Сначала выберите локацию. | components/import/upload-step.tsx |
| 36 | Choose where to import it first. | Сначала выберите, куда импортировать. | components/import/archive-run.tsx |
| 37 | Choose which column is the name: every thing needs one. | Укажите, в каком столбце название: оно нужно каждой вещи. | components/import/mapping-step.tsx |
| 38 | Chosen | Выбрано | components/import/homebox-choices.tsx |
| 39 | Column | Столбец | components/import/report-step.tsx |
| 40 | Column {n} | Столбец {n} | components/import/upload-step.tsx |
| 41 | Columns | Столбцы | components/import/mapping-step.tsx |
| 42 | Comes in, with a note | Импортируется с примечанием | components/import/entity-report.tsx |
| 43 | Coming from an older Homebox | Переход со старой версии Homebox | components/import/mapping-step.tsx |
| 44 | Connect | Подключить | components/import/inspect-step.tsx |
| 45 | Connect to Homebox (optional) | Подключиться к Homebox (необязательно) | components/import/inspect-step.tsx |
| 46 | Couldn't connect | Не удалось подключиться | components/import/inspect-step.tsx |
| 47 | Counted one by one in Kept; Homebox's quantity is kept in the notes. | В Kept учитывается поштучно; количество из Homebox сохранено в заметках. | components/import/labels.ts |
| 48 | Custom fields | Пользовательские поля | components/import/homebox-choices.tsx |
| 49 | date | дата | components/import/homebox-choices.tsx |
| 50 | Dates are written as | Формат дат | components/import/choices-step.tsx |
| 51 | Dates: written the same way all through the file, like 2026-10-29 or 29/10/2026. | Даты: в одном формате во всём файле, например 2026-10-29 или 29/10/2026. | components/import/csv-help.tsx |
| 52 | Doesn't match this location's format rule ({rule}); kept in the notes. | Не подходит под правило формата этой локации ({rule}); сохранено в заметках. | components/import/labels.ts |
| 53 | Don't import | Не импортировать | components/import/labels.ts |
| 54 | Download a sample CSV | Скачать образец CSV | components/import/csv-help.tsx |
| 55 | Email | Почта | components/import/inspect-step.tsx |
| 56 | Email and password | Почта и пароль | components/import/inspect-step.tsx |
| 57 | Empty in every row | Пусто во всех строках | components/import/mapping-step.tsx |
| 58 | Enter the passphrase chosen when it was exported to import them too. Without it, everything else is imported. | Введите фразу-пароль, выбранную при экспорте, чтобы импортировать и их. Без неё импортируется всё остальное. | components/import/kept-choices.tsx |
| 59 | Everything maps as it is: nothing needs a look. | Всё сопоставлено как есть: проверять нечего. | components/import/entity-report.tsx |
| 60 | exported {0} | экспортировано {0} | components/import/inspect-step.tsx |
| 61 | Field key | Ключ поля | components/import/mapping-step.tsx |
| 62 | For rows whose currency column is empty. | Для строк, где столбец валюты пуст. | components/import/choices-step.tsx |
| 63 | From the connection to Homebox. Choosing another relabels the amounts; it doesn't convert them. | Из подключения к Homebox. Если выбрать другую, у сумм сменится только обозначение валюты, без пересчёта. | components/import/homebox-choices.tsx |
| 64 | Give the new location a name. | Дайте новой локации название. | components/import/target-step.tsx |
| 65 | Give the new type a name (at most {max} characters). | Дайте новому типу название (не больше {max} символов). | components/import/homebox-choices.tsx |
| 66 | Homebox address | Адрес Homebox | components/import/inspect-step.tsx |
| 67 | Homebox didn't accept that. Check the address and the sign-in details. | Homebox это не принял. Проверьте адрес и данные для входа. | components/import/inspect-step.tsx |
| 68 | Homebox keeps numbers whole, so any decimals were already lost there. | Homebox хранит только целые числа, поэтому дробная часть потерялась ещё там. | components/import/labels.ts |
| 69 | Homebox types | Типы Homebox | components/import/homebox-choices.tsx |
| 70 | Homebox v0.26.1 or newer (v0.27.0 recommended): Collection → Tools → Backup & Restore → Create Backup → Download. Older than v0.26: import its spreadsheet export, or update a copy of Homebox first. | Homebox v0.26.1 или новее (рекомендуется v0.27.0): Collection → Tools → Backup & Restore → Create Backup → Download. Если версия старше v0.26, импортируйте экспорт в виде таблицы или сначала обновите копию Homebox. | components/import/source-step.tsx |
| 71 | Homebox's currency, <0>{fromConnection}</0>, isn't turned on in Kept. An instance admin can turn it on in Admin → Currencies. | Валюта Homebox, <0>{fromConnection}</0>, не включена в Kept. Администратор сервера может включить её в «Администрирование → Валюты». | components/import/homebox-choices.tsx |
| 72 | Homebox's export has no currency. Choosing one relabels the amounts; it doesn't convert them. | В экспорте Homebox валюта не указана. Ваш выбор задаёт обозначение валюты у сумм, без пересчёта. | components/import/homebox-choices.tsx |
| 73 | Homebox's types are matched to Kept's by name, and its custom fields are added to their types. The check shows what that does before anything is imported. | Типы Homebox сопоставляются с типами Kept по названию, а пользовательские поля добавляются к своим типам. Проверка покажет, что получится, ещё до импорта. | components/import/homebox-choices.tsx |
| 74 | How importing works | Как работает импорт | components/import/csv-help.tsx |
| 75 | If Homebox says "Topic has been Shutdown" | Если Homebox пишет «Topic has been Shutdown» | components/import/archive-step.tsx |
| 76 | Import a Homebox export instead | Импортировать экспорт Homebox | components/import/mapping-step.tsx |
| 77 | Import another file | Импортировать другой файл | components/import/progress-step.tsx |
| 78 | Import cancelled | Импорт отменён | components/import/archive-run.tsx |
| 79 | Import from | Откуда импортировать | components/import/source-step.tsx |
| 80 | Import into | Куда импортировать | components/import/upload-step.tsx |
| 81 | Import it as a spreadsheet | Импортировать как таблицу | components/import/archive-step.tsx |
| 82 | Import something else | Импортировать что-то ещё | components/import/archive-run.tsx |
| 83 | Imported | Импортировано | components/import/archive-run.tsx |
| 84 | Imported into {locationName} | Импортировано в локацию {locationName} | components/import/progress-step.tsx |
| 85 | Imported into <0>{name}</0> | Импортировано в локацию <0>{name}</0> | components/import/archive-run.tsx |
| 86 | Imported rows | Импортированные строки | components/import/progress-step.tsx |
| 87 | Imported, with a note | Импортировано с примечанием | components/import/entity-report.tsx |
| 88 | Importing | Импорт идёт | components/import/upload-step.tsx |
| 89 | Importing adds things to a location, so it's for its owners and admins. Ask one of them, or import into a location of your own. | Импорт добавляет вещи в локацию, поэтому он доступен её владельцам и администраторам. Попросите кого-то из них или импортируйте в собственную локацию. | components/import/stepper.tsx |
| 90 | Importing into {locationName} | Импорт в локацию {locationName} | components/import/stepper.tsx |
| 91 | Importing into <0>{name}</0> | Импорт в локацию <0>{name}</0> | components/import/archive-run.tsx |
| 92 | Importing… | Импорт… | components/import/archive-run.tsx |
| 93 | In any of Kept's languages. Off, the type is kept in the notes. | На любом из языков Kept. Если выключено, тип сохраняется в заметках. | components/import/choices-step.tsx |
| 94 | In Homebox, open Collection → Tools → Backup & Restore and choose Create Backup. When the backup is listed, Download it: that .zip is the file. | В Homebox откройте Collection → Tools → Backup & Restore и выберите Create Backup. Когда копия появится в списке, нажмите Download: этот файл .zip и нужен. | components/import/archive-step.tsx |
| 95 | It has no manifest.json, so it isn't an export from Homebox v0.26.1 or newer. A Homebox older than v0.26 can't make one: update a copy of it to v0.27.0 and export again, or import its spreadsheet (CSV) export instead. | В нём нет manifest.json, значит, это не экспорт из Homebox v0.26.1 или новее. Homebox старше v0.26 такой создать не может: обновите его копию до v0.27.0 и экспортируйте снова или импортируйте экспорт в виде таблицы (CSV). | components/import/labels.ts |
| 96 | It hasn't moved for a while. What it already imported stays. | Импорт давно не продвигается. Всё, что уже импортировано, останется. | components/import/progress-step.tsx |
| 97 | It holds a link to somewhere outside the archive. | В нём есть ссылка куда-то за пределы архива. | components/import/labels.ts |
| 98 | It holds encrypted secrets | В нём есть зашифрованные секреты | components/import/kept-choices.tsx |
| 99 | It holds more than {n} files. | В нём больше {n} файлов. | components/import/labels.ts |
| 100 | It holds other items, so it came in as a box. | Внутри есть другие предметы, поэтому это стало коробкой. | components/import/labels.ts |
| 101 | It holds other items, so it comes in as a box. | Внутри есть другие предметы, поэтому это станет коробкой. | components/import/labels.ts |
| 102 | It isn't an export Kept can read. Export it again and try once more. | Это не экспорт, который Kept может прочитать. Экспортируйте снова и повторите попытку. | components/import/archive-run.tsx |
| 103 | It runs in the background; the things gain their words over the next minutes. | Всё происходит в фоне; слова появятся у вещей в ближайшие минуты. | components/import/enrich-offer.tsx |
| 104 | It stopped after {rows} rows. What it imported before stopping stays in {locationName}. | Импорт остановился, обработано строк: {rows}. Всё, что импортировано до остановки, остаётся в локации {locationName}. | components/import/progress-step.tsx |
| 105 | It stops after the rows it's working on. Things it already imported stay; import the file again later and those rows are skipped. | Импорт остановится после строк, которые обрабатываются сейчас. Уже импортированные вещи останутся; если потом импортировать файл снова, эти строки будут пропущены. | components/import/stepper.tsx |
| 106 | It stops after what it's working on. What it already imported stays; import the same export again later and that is skipped. | Импорт остановится, закончив текущую часть. Всё, что уже импортировано, останется; если потом импортировать тот же экспорт снова, это будет пропущено. | components/import/archive-run.tsx |
| 107 | It was imported before Kept read Homebox the way it does now. Choose what to put right; one Undo takes it all back. | Этот импорт сделан, когда Kept ещё читал Homebox иначе. Выберите, что исправить; одно «Отменить» вернёт всё как было. | components/import/repair.tsx |
| 108 | It's from a newer version than this Kept reads. Update Kept, then import it. | Он из более новой версии, чем умеет читать этот Kept. Обновите Kept и импортируйте снова. | components/import/labels.ts |
| 109 | It's incomplete: the download or the copy stopped before the end. | Он неполный: скачивание или копирование прервалось до конца. | components/import/labels.ts |
| 110 | It's larger than {gb} GB. | Он больше {gb} ГБ. | components/import/labels.ts |
| 111 | It's protected with a ZIP password, which Kept can't open. Export it again without one. | Он защищён паролем ZIP, такие архивы Kept не открывает. Экспортируйте снова без пароля. | components/import/labels.ts |
| 112 | Item | Предмет | components/import/homebox-choices.tsx |
| 113 | Items with quantity 0 | Предметы с количеством 0 | components/import/homebox-choices.tsx |
| 114 | Its description isn't kept: places in Kept have no notes. | Описание не сохраняется: у мест в Kept нет заметок. | components/import/labels.ts |
| 115 | Its tags aren't kept: in Kept only things have tags. | Теги не сохраняются: в Kept теги есть только у вещей. | components/import/labels.ts |
| 116 | Its timezone and currency are this device's; change them later in Location settings. | Часовой пояс и валюта берутся с этого устройства; изменить их можно позже в настройках локации. | components/import/target-step.tsx |
| 117 | Keep 0 or archive | Оставить 0 или в архив | components/import/homebox-choices.tsx |
| 118 | Keep importing | Продолжить импорт | components/import/archive-run.tsx |
| 119 | Keep in notes | Сохранить в заметках | components/import/homebox-choices.tsx |
| 120 | Keep uploading | Продолжить загрузку | components/import/archive-step.tsx |
| 121 | Kept can't hold this record yet; its text is kept in the thing's notes. | Kept пока не умеет хранить такую запись; её текст сохранён в заметках вещи. | components/import/labels.ts |
| 122 | Kept can't read this archive | Kept не может прочитать этот архив | components/import/archive-run.tsx |
| 123 | Kept has no icon like Homebox's; the type's own icon is used. | В Kept нет такого значка, как в Homebox; используется значок типа. | components/import/labels.ts |
| 124 | Kept reads its asset IDs, so old Homebox labels still scan, and its archived and sold items, warranties and insured column. A spreadsheet can't carry photos, files, maintenance or items inside items: for those, update a copy of Homebox to v0.26.1 or newer (v0.27.0 recommended) and import its export ZIP. | Kept читает ID активов, поэтому старые этикетки Homebox продолжат сканироваться, а также архивные и проданные предметы, гарантии и столбец о страховке. В таблице не бывает фото, файлов, обслуживания и предметов внутри предметов: для них обновите копию Homebox до v0.26.1 или новее (рекомендуется v0.27.0) и импортируйте её ZIP-архив экспорта. | components/import/mapping-step.tsx |
| 125 | Kept type for {name} | Тип Kept для «{name}» | components/import/homebox-choices.tsx |
| 126 | Leave out | Пропустить | components/import/choices-step.tsx |
| 127 | Leave out Homebox's starter places and tags | Не импортировать стартовые места и теги Homebox | components/import/homebox-choices.tsx |
| 128 | Left out: no item has a value for it. | Пропущено: ни у одного предмета нет значения. | components/import/homebox-choices.tsx |
| 129 | Locations that look like boxes | Локации, похожие на коробки | components/import/homebox-choices.tsx |
| 130 | Longer than {max} characters; kept in the notes. | Длиннее {max} символов; сохранено в заметках. | components/import/labels.ts |
| 131 | Longer than a brand name can be ({max} characters); kept in the notes. | Длиннее, чем может быть название бренда ({max} символов); сохранено в заметках. | components/import/labels.ts |
| 132 | Longer than a shop name can be ({max} characters); kept in the notes. | Длиннее, чем может быть название магазина ({max} символов); сохранено в заметках. | components/import/labels.ts |
| 133 | Lowercase letters, digits and _, starting with a letter. | Строчные латинские буквы, цифры и _, первой идёт буква. | components/import/mapping-step.tsx |
| 134 | Made in your account, with its own Unplaced area. | Создаётся в вашем аккаунте, со своим разделом «Без места». | components/import/target-step.tsx |
| 135 | Make the places the file names that don't exist yet | Создать места из файла, которых ещё нет | components/import/choices-step.tsx |
| 136 | Manual link | Ссылка на инструкцию | components/import/labels.ts |
| 137 | Mapped | Сопоставлено | components/import/labels.ts |
| 138 | Match the columns | Сопоставьте столбцы | components/import/stepper.tsx |
| 139 | Match the type column to your types by name | Сопоставлять столбец типа с вашими типами по названию | components/import/choices-step.tsx |
| 140 | Money is turned off in this location; kept in the notes. | Деньги в этой локации выключены; сохранено в заметках. | components/import/labels.ts |
| 141 | Name of the new type | Название нового типа | components/import/homebox-choices.tsx |
| 142 | Needs a connection. Choose the file again when you're back online. | Нужен интернет. Выберите файл снова, когда будете онлайн. | components/import/archive-step.tsx |
| 143 | Needs a look | Стоит проверить | components/import/entity-report.tsx |
| 144 | New type "{typeName}" | Новый тип «{typeName}» | components/import/homebox-choices.tsx |
| 145 | New type… | Новый тип… | components/import/homebox-choices.tsx |
| 146 | No column is a currency, so every price is in this one. | Столбца с валютой нет, поэтому все цены — в этой. | components/import/choices-step.tsx |
| 147 | No column is a place, so every row goes here. | Столбца с местом нет, поэтому все строки попадут сюда. | components/import/choices-step.tsx |
| 148 | No name, so it's skipped. | Нет названия, поэтому пропущено. | components/import/labels.ts |
| 149 | No such place, and new places aren't made; it goes to the default place. | Такого места нет, а новые места не создаются; попадёт в место по умолчанию. | components/import/labels.ts |
| 150 | No type | Без типа | components/import/homebox-choices.tsx |
| 151 | No type has this name; kept in the notes. | Типа с таким названием нет; сохранено в заметках. | components/import/labels.ts |
| 152 | No type keeps things as they are, without a type's fields. A new type is made with the name you give it. | «Без типа» оставляет вещи как есть, без полей типа. Новый тип создаётся с названием, которое вы ему дадите. | components/import/homebox-choices.tsx |
| 153 | Nobody is invited by the import: invite each person yourself, with their email. | Импорт никого не приглашает: пригласите каждого сами, по адресу почты. | components/import/kept-choices.tsx |
| 154 | Not a condition Kept knows; kept in the notes. | Такого состояния в Kept нет; сохранено в заметках. | components/import/labels.ts |
| 155 | Not a currency turned on in Kept; the price is kept in the notes. | Эта валюта не включена в Kept; цена сохранена в заметках. | components/import/labels.ts |
| 156 | Not a date written as {format}; kept in the notes. | Не дата в формате {format}; сохранено в заметках. | components/import/labels.ts |
| 157 | Not a field of this row's type; kept in the notes. | У типа этой строки нет такого поля; сохранено в заметках. | components/import/labels.ts |
| 158 | Not a price; kept in the notes. | Не цена; сохранено в заметках. | components/import/labels.ts |
| 159 | Not a quantity; kept in the notes. | Не количество; сохранено в заметках. | components/import/labels.ts |
| 160 | Not a value this field can hold; kept in the notes. | Такое значение в это поле не записать; сохранено в заметках. | components/import/labels.ts |
| 161 | Not a web link (http or https); kept in the notes. | Не веб-ссылка (http или https); сохранено в заметках. | components/import/labels.ts |
| 162 | Not added as a tag (too long, or too many tags); kept in the notes. | Не добавлено как тег (слишком длинный или тегов слишком много); сохранено в заметках. | components/import/labels.ts |
| 163 | Not added as another name (too long, or too many); kept in the notes. | Не добавлено как другое название (слишком длинное или их слишком много); сохранено в заметках. | components/import/labels.ts |
| 164 | Not checked | Не проверено | components/import/upload-step.tsx |
| 165 | Not imported: a file type Kept doesn't keep. | Не импортировано: файлы такого типа Kept не хранит. | components/import/labels.ts |
| 166 | Not something Kept reads from an export; ignored. | Kept не читает это из экспорта; пропущено. | components/import/labels.ts |
| 167 | Nothing has been imported yet. To import this file later, choose it again. | Пока ничего не импортировано. Чтобы импортировать этот файл позже, выберите его снова. | components/import/archive-step.tsx |
| 168 | Nothing to import | Нечего импортировать | components/import/archive-run.tsx |
| 169 | Nothing was imported | Ничего не импортировано | components/import/archive-run.tsx |
| 170 | Nothing was imported, and no location was made. | Ничего не импортировано, и локация не создана. | components/import/archive-run.tsx |
| 171 | Notifiers are never imported: their addresses can hold passwords. | Каналы уведомлений никогда не импортируются: в их адресах могут быть пароли. | components/import/labels.ts |
| 172 | number | число | components/import/homebox-choices.tsx |
| 173 | One Homebox collection | Одна коллекция Homebox | components/import/inspect-step.tsx |
| 174 | One of Homebox's starter places or tags, empty and unused, left out. | Стартовое место или тег Homebox, пустые и без использования; пропущено. | components/import/labels.ts |
| 175 | One of its data files is too large to read. | Один из его файлов данных слишком большой, чтобы его прочитать. | components/import/labels.ts |
| 176 | One of its file names points outside the archive. | Имя одного из его файлов указывает за пределы архива. | components/import/labels.ts |
| 177 | One of its files unpacks to far more than its size, the way a booby-trapped archive does. | Один из его файлов при распаковке становится намного больше своего размера, как в архивах-ловушках. | components/import/labels.ts |
| 178 | One thing per row, with a header row naming the columns. | Одна вещь в строке, первая строка — названия столбцов. | components/import/source-step.tsx |
| 179 | One with a sale still ends sold. | Вещь с данными о продаже всё равно будет списана как проданная. | components/import/choices-step.tsx |
| 180 | Only a consumable can have quantity 0; kept in the notes. | Количество 0 бывает только у расходников; сохранено в заметках. | components/import/labels.ts |
| 181 | Only owners and admins can import | Импортировать могут только владельцы и администраторы | components/import/stepper.tsx |
| 182 | Only owners and admins can import into a location. | Импортировать в локацию могут только владельцы и администраторы. | components/import/upload-step.tsx |
| 183 | Only owners and admins of this location can import into it. | Импортировать в эту локацию могут только её владельцы и администраторы. | components/import/archive-run.tsx |
| 184 | Only the empty ones: <0>{seededList}</0>. | Только пустые: <0>{seededList}</0>. | components/import/homebox-choices.tsx |
| 185 | Open {locationName} | Открыть локацию {locationName} | components/import/progress-step.tsx |
| 186 | Open the location | Открыть локацию | components/import/archive-run.tsx |
| 187 | Open the map | Открыть план | components/import/archive-run.tsx |
| 188 | Open the secrets | Открыть секреты | components/import/kept-choices.tsx |
| 189 | Opening them needs HTTPS. Over plain HTTP everything else is imported without them; to bring them over too, import this file at Kept’s HTTPS address. | Чтобы их открыть, нужен HTTPS. По обычному HTTP импортируется всё остальное, но без них; чтобы перенести и секреты, импортируйте этот файл по HTTPS-адресу Kept. | components/import/kept-choices.tsx |
| 190 | Partly as text | Частично как текст | components/import/labels.ts |
| 191 | Password | Пароль | components/import/inspect-step.tsx |
| 192 | People to invite | Кого пригласить | components/import/kept-choices.tsx |
| 193 | Place (a path like Garage > Shelf A) | Место (путь, например Гараж > Полка А) | components/import/labels.ts |
| 194 | Place: from the top down, separated by >, like Garage > Shelf A. Another separator can be chosen. | Место: сверху вниз, через >, например Гараж > Полка А. Можно выбрать другой разделитель. | components/import/csv-help.tsx |
| 195 | Prices are in | Валюта цен | components/import/choices-step.tsx |
| 196 | prices in <0>{0}</0> | цены в <0>{0}</0> | components/import/inspect-step.tsx |
| 197 | Prices: a number, without the currency sign. | Цены: число без знака валюты. | components/import/csv-help.tsx |
| 198 | Purchase date | Дата покупки | components/import/labels.ts |
| 199 | Quantity 0 in Homebox, kept: its type is one you run out of. | В Homebox количество 0, оставлено: вещи этого типа заканчиваются. | components/import/labels.ts |
| 200 | Quantity 0 in Homebox, left out. | В Homebox количество 0, пропущено. | components/import/labels.ts |
| 201 | Quantity 0 in Homebox; it came in archived. | В Homebox количество 0; импортировано в архив. | components/import/labels.ts |
| 202 | Quantity 0 in Homebox; it came in as 1. | В Homebox количество 0; импортировано с количеством 1. | components/import/labels.ts |
| 203 | Quantity 0 in Homebox; it comes in archived. | В Homebox количество 0; попадёт в архив. | components/import/labels.ts |
| 204 | Quantity 0 in Homebox; it comes in as 1. | В Homebox количество 0; импортируется с количеством 1. | components/import/labels.ts |
| 205 | Read by the Homebox preset | Читается по шаблону Homebox | components/import/mapping-step.tsx |
| 206 | Reading the archive… | Чтение архива… | components/import/archive-run.tsx |
| 207 | Reads the version, the collection's currency and its members. Used once, never stored. | Читает версию, валюту коллекции и её участников. Используется один раз и нигде не хранится. | components/import/inspect-step.tsx |
| 208 | Recent imports here | Недавние импорты сюда | components/import/upload-step.tsx |
| 209 | Rename <0>{0}</0> to <1>{to}</1> | Переименовать: <0>{0}</0> → <1>{to}</1> | components/import/repair.tsx |
| 210 | Repair | Исправить | components/import/repair.tsx |
| 211 | Repair this import | Исправить этот импорт | components/import/repair.tsx |
| 212 | Repaired the import | Импорт исправлен | components/import/repair.tsx |
| 213 | Restart Homebox and export again: v0.26 exports once each time it starts. v0.27.0 doesn't have this limit. | Перезапустите Homebox и экспортируйте снова: v0.26 делает экспорт один раз за запуск. В v0.27.0 такого ограничения нет. | components/import/archive-step.tsx |
| 214 | Resume to carry on from row {done} | Нажмите «Возобновить», чтобы продолжить со строки {done} | components/import/progress-step.tsx |
| 215 | Resume to carry on where it stopped | Нажмите «Возобновить», чтобы продолжить с места остановки | components/import/archive-run.tsx |
| 216 | Row {row}, {column}, is longer than {limitCell} characters. Shorten it and try again. | Строка {row}, {column}: длиннее {limitCell} символов. Сократите и повторите попытку. | components/import/labels.ts |
| 217 | Row {rowNo} | Строка {rowNo} | components/import/report-step.tsx |
| 218 | Row ID (so a re-import skips it) | ID строки (чтобы повторный импорт её пропустил) | components/import/labels.ts |
| 219 | Row number, column or reason | Номер строки, столбец или причина | components/import/report-step.tsx |
| 220 | Rows | Строки | components/import/report-step.tsx |
| 221 | Rows without a place go to | Куда попадут строки без места | components/import/choices-step.tsx |
| 222 | Search {locationName} | Искать в локации {locationName} | components/import/progress-step.tsx |
| 223 | Search Homebox types | Поиск типов Homebox | components/import/homebox-choices.tsx |
| 224 | Search rows | Поиск строк | components/import/report-step.tsx |
| 225 | Search the report | Поиск по отчёту | components/import/entity-report.tsx |
| 226 | Secret fields aren't imported; add it on the thing. | Секретные поля не импортируются; добавьте значение у самой вещи. | components/import/labels.ts |
| 227 | See what was imported | Посмотреть, что импортировано | components/import/archive-run.tsx |
| 228 | Set to 1 | Поставить 1 | components/import/homebox-choices.tsx |
| 229 | Sign in with | Способ входа | components/import/inspect-step.tsx |
| 230 | Skip | Пропустить | components/import/inspect-step.tsx |
| 231 | Skipped | Пропущено | components/import/entity-report.tsx |
| 232 | Someone changed this import in the meantime. It has been reloaded; check it and try again. | Кто-то тем временем изменил этот импорт. Он загружен заново; проверьте его и повторите попытку. | components/import/archive-run.tsx |
| 233 | Start again | Начать заново | components/import/stepper.tsx |
| 234 | Start with what you need; turn anything else on later in Location settings → What to track. Turning something off never deletes anything. | Начните с того, что нужно; остальное можно включить позже в «Настройки локации → Что отслеживать». Выключение никогда ничего не удаляет. | components/import/track-step.tsx |
| 235 | Still yours, put away, as in Homebox's archive. One with a sale ends sold instead. | По-прежнему ваши, но убраны, как в архиве Homebox. Вещь с данными о продаже будет списана как проданная. | components/import/choices-step.tsx |
| 236 | Stop and leave | Остановить и выйти | components/import/archive-step.tsx |
| 237 | Stop the upload? | Остановить загрузку? | components/import/archive-step.tsx |
| 238 | Tags and other names: separated by commas. | Теги и другие названия: через запятую. | components/import/csv-help.tsx |
| 239 | text | текст | components/import/homebox-choices.tsx |
| 240 | That address is on a private network. An instance admin can allow private addresses in Admin → Settings. | Этот адрес в частной сети. Администратор сервера может разрешить частные адреса в «Администрирование → Настройки». | components/import/inspect-step.tsx |
| 241 | That passphrase doesn't open this export's secrets. | Эта фраза-пароль не открывает секреты этого экспорта. | components/import/kept-choices.tsx |
| 242 | The check reads every row the way the import will, and changes nothing. It shows what would be added, what would be kept as text, and what would be skipped. | Проверка читает каждую строку так же, как импорт, и ничего не меняет. Она показывает, что будет добавлено, что сохранится как текст, а что будет пропущено. | components/import/stepper.tsx |
| 243 | The check reads the whole export the way the import will, and changes nothing. It shows what would be added, which printed labels keep their codes, and what can't come across. | Проверка читает весь экспорт так же, как импорт, и ничего не меняет. Она показывает, что будет добавлено, какие напечатанные этикетки сохранят свои коды и что перенести нельзя. | components/import/archive-run.tsx |
| 244 | The columns Kept reads | Столбцы, которые читает Kept | components/import/csv-help.tsx |
| 245 | The date is in the future; kept in the notes. | Дата в будущем; сохранено в заметках. | components/import/labels.ts |
| 246 | The dates in the file read more than one way (is 03/04 the 3rd of April or the 4th of March?). Check this one. | Даты в файле можно прочитать по-разному (03/04 — это 3 апреля или 4 марта?). Проверьте формат. | components/import/choices-step.tsx |
| 247 | The file changed while it was being sent. Choose it again. | Файл изменился во время отправки. Выберите его снова. | components/import/archive-step.tsx |
| 248 | The file didn't arrive whole, so nothing was imported. Choose it again. | Файл дошёл не полностью, поэтому ничего не импортировано. Выберите его снова. | components/import/archive-run.tsx |
| 249 | The file has no rows. | В файле нет строк. | components/import/report-step.tsx |
| 250 | The file is larger than Kept takes, so it's left out. | Файл больше, чем принимает Kept, поэтому пропущен. | components/import/labels.ts |
| 251 | The file isn't in the archive, so it's left out. | Файла нет в архиве, поэтому он пропущен. | components/import/labels.ts |
| 252 | The first row names the columns, in any of Kept's languages. Kept matches the names it knows, and you choose the rest in the next step. Only a name is needed. | Первая строка — названия столбцов, на любом из языков Kept. Знакомые названия Kept сопоставит сам, остальные вы выберете на следующем шаге. Обязательно только название вещи. | components/import/csv-help.tsx |
| 253 | The Homebox collection <0>{0}</0> | Коллекция Homebox <0>{0}</0> | components/import/inspect-step.tsx |
| 254 | The Homebox export | Экспорт из Homebox | components/import/archive-step.tsx |
| 255 | The import stopped | Импорт остановился | components/import/archive-run.tsx |
| 256 | The Kept export | Экспорт из Kept | components/import/archive-step.tsx |
| 257 | The location's currency ({locationCurrency}) | Валюта локации ({locationCurrency}) | components/import/choices-step.tsx |
| 258 | The name is longer than {max} characters, so it's skipped. | Название длиннее {max} символов, поэтому пропущено. | components/import/labels.ts |
| 259 | The notes are cut to {max} characters. | Заметки сокращены до {max} символов. | components/import/labels.ts |
| 260 | The passphrase opened them. They stay encrypted until the import writes them. | Фраза-пароль подошла. Секреты останутся зашифрованными, пока импорт их не запишет. | components/import/kept-choices.tsx |
| 261 | The place column separates places with | Разделитель мест в столбце | components/import/choices-step.tsx |
| 262 | The purchase is incomplete; kept in the notes. | Данные о покупке неполные; сохранено в заметках. | components/import/labels.ts |
| 263 | The row has no type, so it has no fields; kept in the notes. | У строки нет типа, а значит, и полей; сохранено в заметках. | components/import/labels.ts |
| 264 | The same as row {row}, so it's skipped. | То же, что строка {row}, поэтому пропущено. | components/import/labels.ts |
| 265 | The secrets will be imported | Секреты будут импортированы | components/import/kept-choices.tsx |
| 266 | The upload didn't finish | Загрузка не завершилась | components/import/archive-run.tsx |
| 267 | These look like boxes | Похожи на коробки | components/import/homebox-choices.tsx |
| 268 | They aren't imported. What's inside one comes in, in its place. | Сами они не импортируются. Их содержимое попадёт туда, где они были. | components/import/homebox-choices.tsx |
| 269 | They come in as 1, and the notes say "Quantity in Homebox: 0". | Они импортируются с количеством 1, а в заметках будет «Quantity in Homebox: 0». | components/import/homebox-choices.tsx |
| 270 | This archive is too large to import. | Этот архив слишком большой для импорта. | components/import/archive-step.tsx |
| 271 | This code is already on something else, so it isn't added. | Этот код уже занят чем-то другим, поэтому не добавлен. | components/import/labels.ts |
| 272 | This currency isn't turned on in Kept; the prices are kept in the notes. | Эта валюта не включена в Kept; цены сохранены в заметках. | components/import/labels.ts |
| 273 | This file can't be imported | Этот файл нельзя импортировать | components/import/archive-step.tsx |
| 274 | This file can't be read any more. Choose it again. | Этот файл больше не читается. Выберите его снова. | components/import/archive-step.tsx |
| 275 | This file can't be read as CSV. Save it from your spreadsheet as CSV (UTF-8) and try again. | Этот файл не читается как CSV. Сохраните его из таблицы как CSV (UTF-8) и повторите попытку. | components/import/labels.ts |
| 276 | This file has {columns} columns; an import takes at most {limitColumns}. | Столбцов в файле: {columns}; импорт принимает не больше {limitColumns}. | components/import/labels.ts |
| 277 | This file has {rows} rows; an import takes at most {limitRows}. Split it into smaller files. | Строк в файле: {rows}; импорт принимает не больше {limitRows}. Разделите его на файлы поменьше. | components/import/labels.ts |
| 278 | This file has no rows under its header row. | В этом файле нет строк после строки с названиями столбцов. | components/import/labels.ts |
| 279 | This file is {bytes}; an import takes at most {gb} GB. | Размер файла — {bytes}; импорт принимает не больше {gb} ГБ. | components/import/archive-step.tsx |
