# Batch 21 review (src/components/tags … src/components/things)

Edit `tr-21.txt` (index|Russian), then `node .tmp/ru/tr2out.mjs 21 && node .tmp/ru/po.mjs merge 21`.

| # | English | Russian | File |
|---|---|---|---|
| 0 | <0>{0}</0> selected | Выбрано: <0>{0}</0> | components/tags/tag-page.tsx |
| 1 | Add tag | Добавить тег | components/tags/editors.tsx |
| 2 | Amber | Янтарный | components/tags/palette.ts |
| 3 | Blue | Синий | components/tags/palette.ts |
| 4 | Brown | Коричневый | components/tags/palette.ts |
| 5 | Choose things | Выбрать вещи | components/tags/tag-page.tsx |
| 6 | Couldn't change the tags | Не удалось изменить теги | components/tags/api.ts |
| 7 | Create “<0>{typed}</0>” | Создать «<0>{typed}</0>» | components/tags/picker.tsx |
| 8 | Cyan | Голубой | components/tags/palette.ts |
| 9 | Green | Зелёный | components/tags/palette.ts |
| 10 | Grey | Серый | components/tags/palette.ts |
| 11 | Indigo | Индиго | components/tags/palette.ts |
| 12 | No colour | Без цвета | components/tags/colour-choice.tsx |
| 13 | No tag | Без тега | components/tags/chip.tsx |
| 14 | No tags yet. | Тегов пока нет. | components/tags/picker.tsx |
| 15 | Orange | Оранжевый | components/tags/palette.ts |
| 16 | Pink | Розовый | components/tags/palette.ts |
| 17 | Red | Красный | components/tags/palette.ts |
| 18 | Remove tags… | Убрать теги… | components/tags/bulk-tags.tsx |
| 19 | Selection | Выбранное | components/tags/tag-page.tsx |
| 20 | Tagged {shown} | Тег добавлен: {shown} | components/tags/editors.tsx |
| 21 | Tags changed | Теги изменены | components/tags/bulk-tags.tsx |
| 22 | Tags: <0>{names}</0> | Теги: <0>{names}</0> | components/tags/capture-tags.tsx |
| 23 | Take {0} off | Убрать тег: {0} | components/tags/editors.tsx |
| 24 | Teal | Бирюзовый | components/tags/palette.ts |
| 25 | Things tagged {0} | Вещи с тегом «{0}» | components/tags/tag-page.tsx |
| 26 | Took off {shown} | Тег убран: {shown} | components/tags/editors.tsx |
| 27 | Violet | Фиолетовый | components/tags/palette.ts |
| 28 | {0, plural, one {Shared with 1 location} other {Shared with # locations}} | {0, plural, one {Доступен в # локации} few {Доступен в # локациях} many {Доступен в # локациях} other {Доступен в # локации}} | components/templates/place-template-list.tsx |
| 29 | {across} × {up} cubes | Ячейки: {across} × {up} | components/templates/place-template-list.tsx |
| 30 | {count, plural, one {# drawer} other {# drawers}} | {count, plural, one {# ящик} few {# ящика} many {# ящиков} other {# ящика}} | components/templates/place-template-list.tsx |
| 31 | {count, plural, one {# shelf} other {# shelves}} | {count, plural, one {# полка} few {# полки} many {# полок} other {# полки}} | components/templates/place-template-list.tsx |
| 32 | {N} is the number, {ROW} and {COL} where it sits, {PARENT} the furniture’s code and {PARENT_NAME} its name. | {N} — номер, {ROW} и {COL} — ряд и столбец, {PARENT} — код мебели, {PARENT_NAME} — её название. | components/templates/place-template-list.tsx |
| 33 | {name} (copy) | {name} (копия) | components/templates/place-template-list.tsx |
| 34 | A grid is 1 to {side} across and up, at most {most} cubes; shelves and drawers 1 to {count}. | Сетка — от 1 до {side} в ширину и в высоту, не больше {most} ячеек; полок и ящиков — от 1 до {count}. | components/templates/place-template-list.tsx |
| 35 | A product link is a web page, starting with https:// | Ссылка на товар — это веб-страница, она начинается с https:// | components/templates/place-template-list.tsx |
| 36 | A product photo or a drawing. Furniture made from it shows it until it has a photo of its own. | Фото товара или рисунок. Мебель, созданная по шаблону, показывает его, пока у неё нет своего фото. | components/templates/place-template-list.tsx |
| 37 | Across | В ширину | components/templates/place-template-list.tsx |
| 38 | Add a picture | Добавить картинку | components/templates/place-template-list.tsx |
| 39 | Also the new thing's name, until you type one. | И название новой вещи, пока вы не введёте другое. | components/templates/template-sheet.tsx |
| 40 | Built in: {builtins}. | Встроенные: {builtins}. | components/templates/place-template-list.tsx |
| 41 | Change the picture | Изменить картинку | components/templates/place-template-list.tsx |
| 42 | Copy {0} | Копировать: {0} | components/templates/place-template-list.tsx |
| 43 | Couldn't add the picture | Не удалось добавить картинку | components/templates/place-template-list.tsx |
| 44 | Cubes | Ячейки | components/templates/place-template-list.tsx |
| 45 | Edit place template | Изменить шаблон места | components/templates/place-template-list.tsx |
| 46 | Edit template | Изменить шаблон | components/templates/template-sheet.tsx |
| 47 | Fills the form with a built-in template or one of yours. | Заполняет форму по встроенному шаблону или по одному из ваших. | components/templates/place-template-list.tsx |
| 48 | From a template | Из шаблона | components/templates/quick-add.tsx |
| 49 | Furniture already made from it stays as it is. | Мебель, уже созданная по нему, не изменится. | components/templates/place-template-list.tsx |
| 50 | Give it a name, like Wide cube shelf. | Дайте название, например «Широкий стеллаж с ячейками». | components/templates/place-template-list.tsx |
| 51 | Kind of each compartment | Тип каждого отсека | components/templates/place-template-list.tsx |
| 52 | Kind of the furniture | Тип мебели | components/templates/place-template-list.tsx |
| 53 | Make one for furniture you have more than one of, with its compartments, their names and their codes. | Создайте шаблон для мебели, которой у вас несколько: с отсеками, их названиями и кодами. | components/templates/place-template-list.tsx |
| 54 | Members of these locations can make furniture from it. | Участники этих локаций могут создавать по нему мебель. | components/templates/place-template-list.tsx |
| 55 | Members of these locations can start new things from it. | Участники этих локаций могут создавать по нему новые вещи. | components/templates/template-sheet.tsx |
| 56 | New place template | Новый шаблон места | components/templates/place-template-list.tsx |
| 57 | New template | Новый шаблон | components/templates/template-list.tsx |
| 58 | New things can start from this one's details. Prices and secret fields stay behind. | Новые вещи смогут начинаться с данных этой. Цены и секретные поля в шаблон не попадут. | components/templates/template-sheet.tsx |
| 59 | No place templates of your own yet | Своих шаблонов мест пока нет | components/templates/place-template-list.tsx |
| 60 | No templates are shared with this location yet. Owners and admins make them in Settings → Account → Templates. | Этой локации пока не доступен ни один шаблон. Их создают владельцы и администраторы: «Настройки → Аккаунт → Шаблоны». | components/templates/quick-add.tsx |
| 61 | No templates yet | Шаблонов пока нет | components/templates/template-list.tsx |
| 62 | Not saved with it: this picture is kept in a location it isn’t shared with. Add it again, or share it there too. | Не сохранена с шаблоном: эта картинка хранится в локации, где он не доступен. Добавьте её снова или откройте доступ и там. | components/templates/place-template-list.tsx |
| 63 | Outer size in cm (optional) | Внешний размер в см (необязательно) | components/templates/place-template-list.tsx |
| 64 | Picture (optional) | Картинка (необязательно) | components/templates/place-template-list.tsx |
| 65 | Place templates | Шаблоны мест | components/templates/place-template-list.tsx |
| 66 | Prices and secret fields are never part of a template. | Цены и секретные поля никогда не входят в шаблон. | components/templates/template-sheet.tsx |
| 67 | Product link (optional) | Ссылка на товар (необязательно) | components/templates/place-template-list.tsx |
| 68 | Remove the picture | Убрать картинку | components/templates/place-template-list.tsx |
| 69 | Save as template | Сохранить как шаблон | components/templates/template-sheet.tsx |
| 70 | Save the details you type again and again, and share them with your locations. Start one here, or use Save as template on a thing. | Сохраните данные, которые вводите снова и снова, и откройте к ним доступ своим локациям. Начните здесь или нажмите «Сохранить как шаблон» у вещи. | components/templates/template-list.tsx |
| 71 | Saved {n} as a template | Сохранено как шаблон: {n} | components/templates/template-sheet.tsx |
| 72 | Search place templates | Поиск шаблонов мест | components/templates/place-template-list.tsx |
| 73 | Search templates | Поиск шаблонов | components/templates/template-list.tsx |
| 74 | Share it with a location first: the picture is kept there. | Сначала откройте доступ хотя бы одной локации: картинка хранится там. | components/templates/place-template-list.tsx |
| 75 | Share it with at least one location. | Откройте доступ хотя бы одной локации. | components/templates/place-template-list.tsx |
| 76 | Share with | Кому доступен | components/templates/place-template-list.tsx |
| 77 | Start from (optional) | На основе (необязательно) | components/templates/place-template-list.tsx |
| 78 | Start from a template | Начать с шаблона | components/templates/quick-add.tsx |
| 79 | Template name | Название шаблона | components/templates/template-sheet.tsx |
| 80 | Templates | Шаблоны | components/templates/quick-add.tsx |
| 81 | The template, as it looks | Как выглядит шаблон | components/templates/place-template-list.tsx |
| 82 | The type's fields | Поля типа | components/templates/template-sheet.tsx |
| 83 | Things already started from it keep their details. | Вещи, уже созданные по нему, сохранят свои данные. | components/templates/template-list.tsx |
| 84 | Up, standing upright | В высоту, стоймя | components/templates/place-template-list.tsx |
| 85 | Whole centimetres, 1 to {max}. | Целые сантиметры, от 1 до {max}. | components/templates/place-template-list.tsx |
| 86 | …this one | Другая вещь | components/things/links.tsx |
| 87 | {0} × {price} | {0} × {price} | components/things/purchase-section.tsx |
| 88 | {0} and {1} others will lose sight of it. | {0} и ещё {1} чел. больше не увидят эту вещь. | components/things/move-sheet.tsx |
| 89 | {0} has things in it | {0}: внутри есть вещи | components/things/trash.tsx |
| 90 | {0} is in Trash | В корзине: {0} | components/things/trash.tsx |
| 91 | {0} things are inside. What should happen to them? | Вещей внутри: {0}. Что с ними сделать? | components/things/trash.tsx |
| 92 | {0} to review | На проверку: {0} | components/things/meters-section.tsx |
| 93 | {0} will lose sight of it. | {0} больше не увидит эту вещь. | components/things/move-sheet.tsx |
| 94 | {0}, change the type | {0}, изменить тип | components/things/header.tsx |
| 95 | {addedFiles, plural, one {# file added to Paperwork} other {# files added to Paperwork}} | {addedFiles, plural, one {В «Документы» добавлен # файл} few {В «Документы» добавлены # файла} many {В «Документы» добавлено # файлов} other {В «Документы» добавлено # файла}} | components/things/drop-files.tsx |
| 96 | {addedPhotos, plural, one {# photo added} other {# photos added}} | {addedPhotos, plural, one {Добавлено # фото} few {Добавлено # фото} many {Добавлено # фото} other {Добавлено # фото}} | components/things/drop-files.tsx |
| 97 | {count, plural, one {Send # thing to the Trash?} other {Send # things to the Trash?}} | {count, plural, one {Убрать # вещь в корзину?} few {Убрать # вещи в корзину?} many {Убрать # вещей в корзину?} other {Убрать # вещи в корзину?}} | components/things/bulk-trash.tsx |
| 98 | {label} saved | Сохранено: {label} | components/things/secrets.tsx |
| 99 | {line}{separator}overdue | {line}{separator}просрочено | components/things/header.tsx |
| 100 | {mergedFrom}'s other changes were kept too. | Остальные изменения ({mergedFrom}) тоже сохранены. | components/things/edit-form.tsx |
| 101 | {n, plural, one {Picked up # thing} other {Picked up # things}} | {n, plural, one {Взята # вещь} few {Взяты # вещи} many {Взято # вещей} other {Взято # вещи}} | components/things/selection-bar.tsx |
| 102 | {name} is empty | {name}: внутри пусто | components/things/contents.tsx |
| 103 | {others, plural, one {This receipt has # other thing on it: the date and shop change for it too.} other {This receipt has # other things on it: the date and shop change for them too.}} | {others, plural, one {В этом чеке есть ещё # вещь: дата и магазин изменятся и у неё.} few {В этом чеке есть ещё # вещи: дата и магазин изменятся и у них.} many {В этом чеке есть ещё # вещей: дата и магазин изменятся и у них.} other {В этом чеке есть ещё # вещи: дата и магазин изменятся и у них.}} | components/things/purchase-sheet.tsx |
| 104 | {position} of {total} | {position} из {total} | components/things/stepper.tsx |
| 105 | {who} changed these since you opened them | Изменились с тех пор, как вы их открыли ({who}) | components/things/conflict-sheet.tsx |
| 106 | {who} changed this since you opened it | Изменилось с тех пор, как вы это открыли ({who}) | components/things/conflict-sheet.tsx |
| 107 | {who}'s | Вариант: {who} | components/things/conflict-sheet.tsx |
| 108 | A bigger jump than it could make | Слишком большой скачок | components/things/labels.ts |
| 109 | A copy without the serial or purchase. | Копия без серийного номера и покупки. | components/things/action-menu.tsx |
| 110 | A few uploads are already on their way. Try this one again in a moment. | Несколько загрузок уже идёт. Повторите эту через минуту. | components/things/upload.tsx |
| 111 | A place can't keep meter readings. Remove its meters first. | Место не может хранить показания счётчиков. Сначала уберите счётчики. | components/things/action-menu.tsx |
| 112 | A service or a check that comes round: Kept reminds you before it's due. | Регулярное обслуживание или проверка: Kept напомнит заранее. | components/things/schedules-section.tsx |
| 113 | A thing can't go inside itself. | Вещь нельзя положить в саму себя. | components/things/move-scan.tsx |
| 114 | Accessory of | Аксессуар для | components/things/labels.ts |
| 115 | Add “{typed}” | Добавить «{typed}» | components/things/pickers.tsx |
| 116 | Add a receipt | Добавить чек | components/things/purchase-section.tsx |
| 117 | Add as | Добавить как | components/things/paperwork.tsx |
| 118 | Add the first photo | Добавить первое фото | components/things/photos.tsx |
| 119 | Add the first reading | Добавить первое показание | components/things/create-sheet.tsx |
| 120 | Add the purchase | Добавить покупку | components/things/purchase-section.tsx |
| 121 | Add the purchase of {0} | Добавить покупку: {0} | components/things/purchase-sheet.tsx |
| 122 | Add to incident | Добавить в происшествие | components/things/selection-bar.tsx |
| 123 | Add what's inside, so you can find it without opening it. | Добавьте содержимое, чтобы находить его, не открывая. | components/things/contents.tsx |
| 124 | Also in Paperwork | Есть и в «Документах» | components/things/purchase-section.tsx |
| 125 | Archived fields | Поля в архиве | components/things/overview.tsx |
| 126 | Archived fields, {0} | Поля в архиве, {0} | components/things/overview.tsx |
| 127 | As a room or spot it can't keep its {lost}. They are removed; its history stays. | У комнаты или места этого быть не может: {lost}. Это будет удалено; история останется. | components/things/action-menu.tsx |
| 128 | Ask your instance admin to download the recovery kit first. | Попросите администратора сервера сначала скачать набор для восстановления. | components/things/secrets.tsx |
| 129 | At <0>{0}</0> | Где: <0>{0}</0> | components/things/header.tsx |
| 130 | At most 300 characters. | Не больше 300 символов. | components/things/purchase-sheet.tsx |
| 131 | Back in use | Снова используется | components/things/archive.ts |
| 132 | Back to {0} | Назад: {0} | components/things/thing-screen.tsx |
| 133 | Back to editing | Вернуться к правке | components/things/conflict-sheet.tsx |
| 134 | Bundled with | В комплекте с | components/things/labels.ts |
| 135 | carousel | карусель | components/things/photos.tsx |
| 136 | Change lifecycle | Изменить статус | components/things/lifecycle-sheet.tsx |
| 137 | Change lifecycle… | Изменить статус… | components/things/action-menu.tsx |
| 138 | Change photo | Изменить фото | components/things/create-sheet.tsx |
| 139 | Change the type | Изменить тип | components/things/retype-sheet.tsx |
| 140 | Change type | Изменить тип | components/things/retype-sheet.tsx |
| 141 | Change unit | Изменить единицу | components/things/meters-section.tsx |
| 142 | Choose a type | Выберите тип | components/things/retype-sheet.tsx |
| 143 | Choose the day it was bought. | Выберите день покупки. | components/things/purchase-sheet.tsx |
| 144 | Claims, {0} | Обращения, {0} | components/things/thing-screen.tsx |
| 145 | Clear the location | Сбросить локацию | components/things/pickers.tsx |
| 146 | Clear the place | Сбросить место | components/things/pickers.tsx |
| 147 | Condition when lent | Состояние при передаче | components/things/labels.ts |
| 148 | Condition when returned | Состояние при возврате | components/things/labels.ts |
| 149 | Contents | Содержимое | components/things/contents.tsx |
| 150 | Convert | Преобразовать | components/things/action-menu.tsx |
| 151 | Convert and lose these? | Преобразовать и потерять это? | components/things/action-menu.tsx |
| 152 | Convert anyway | Всё равно преобразовать | components/things/action-menu.tsx |
| 153 | Convert to a room or spot | Преобразовать в комнату или место | components/things/action-menu.tsx |
| 154 | Copied, logged | Скопировано, записано в журнал | components/things/secrets.tsx |
| 155 | Copy the address from the address bar. | Скопируйте адрес из адресной строки. | components/things/action-menu.tsx |
| 156 | Copy the code | Скопировать код | components/things/label-sheet.tsx |
| 157 | Couldn't add it | Не удалось добавить | components/things/create-sheet.tsx |
| 158 | Couldn't change the reading | Не удалось изменить показание | components/things/meters-section.tsx |
| 159 | Couldn't change the receipt | Не удалось изменить чек | components/things/purchase-sheet.tsx |
| 160 | Couldn't change the type | Не удалось изменить тип | components/things/retype-sheet.tsx |
| 161 | Couldn't copy | Не удалось скопировать | components/things/action-menu.tsx |
| 162 | Couldn't get the file ready. Try again. | Не удалось подготовить файл. Попробуйте снова. | components/things/original-file.ts |
| 163 | Couldn't move it | Не удалось переместить | components/things/move-sheet.tsx |
| 164 | Couldn't pick them up on this phone. | Не удалось взять их на этом телефоне. | components/things/selection-bar.tsx |
| 165 | Couldn't remove the link | Не удалось убрать связь | components/things/links.tsx |
| 166 | Couldn't reveal {label} | Не удалось показать: {label} | components/things/secrets.tsx |
| 167 | Couldn't save | Не удалось сохранить | components/things/edit-form.tsx |
| 168 | Couldn't save {label} | Не удалось сохранить: {label} | components/things/secrets.tsx |
| 169 | Couldn't save the label image. Try again. | Не удалось сохранить изображение этикетки. Попробуйте снова. | components/things/label-preview.tsx |
| 170 | Couldn't trash it | Не удалось убрать в корзину | components/things/trash.tsx |
| 171 | Count this box | Пересчитать эту коробку | components/things/action-menu.tsx |
| 172 | Cover | Обложка | components/things/photo-edit.tsx |
| 173 | Discard this reading? | Отбросить это показание? | components/things/meters-section.tsx |
| 174 | Document | Документ | components/things/labels.ts |
| 175 | Drop to add to <0>{name}</0> | Отпустите, чтобы добавить сюда: <0>{name}</0> | components/things/drop-files.tsx |
| 176 | Duplicate | Создать копию | components/things/action-menu.tsx |
| 177 | Duplicated | Копия создана | components/things/action-menu.tsx |
| 178 | Edit the purchase | Изменить покупку | components/things/purchase-section.tsx |
| 179 | Edit the reading | Изменить показание | components/things/meters-section.tsx |
| 180 | end details | данные о списании | components/things/action-menu.tsx |
| 181 | Enter a number above 0, up to {max}. | Введите число больше 0 и до {max}. | components/things/size.tsx |
| 182 | Enter a number, 0 or more. | Введите число, 0 или больше. | components/things/meters-section.tsx |
| 183 | Enter a web address starting with https://. | Введите веб-адрес, начиная с https://. | components/things/edit-form.tsx |
| 184 | Every value carries over. | Все значения сохранятся. | components/things/retype-sheet.tsx |
| 185 | Fits | Помещается | components/things/size.tsx |
| 186 | Fits turned | Помещается, если повернуть | components/things/size.tsx |
| 187 | Found it, or got it back: the end details are cleared. | Нашлась или вернулась: данные о списании очищены. | components/things/lifecycle-sheet.tsx |
| 188 | From the template <0>{0}</0> | Из шаблона <0>{0}</0> | components/things/create-sheet.tsx |
| 189 | Give all three, or none. | Укажите все три или ни одного. | components/things/size.tsx |
| 190 | Given to | Кому отдано | components/things/lifecycle-sheet.tsx |
| 191 | Has accessory | Аксессуар | components/things/labels.ts |
| 192 | Has spare part | Запчасть | components/things/labels.ts |
| 193 | Hide now | Скрыть сейчас | components/things/secrets.tsx |
| 194 | Hides in {0} s, and at once if you leave this page. | Скроется через {0} с, а если вы уйдёте с этой страницы — сразу. | components/things/secrets.tsx |
| 195 | Higher than the reading after it | Больше следующего показания | components/things/labels.ts |
| 196 | Hours | Часы | components/things/meters-section.tsx |
| 197 | How many to take off | Сколько отделить | components/things/split-sheet.tsx |
| 198 | How the receipt names it. | Как это названо в чеке. | components/things/purchase-sheet.tsx |
| 199 | In centimetres. | В сантиметрах. | components/things/size.tsx |
| 200 | In inches. | В дюймах. | components/things/size.tsx |
| 201 | It comes off {0}. The file itself stays until it's purged. | Исчезнет отсюда: {0}. Сам файл останется до полного удаления. | components/things/paperwork.tsx |
| 202 | It comes off the purchase. The file itself stays until it's purged. | Исчезнет из покупки. Сам файл останется до полного удаления. | components/things/purchase-sheet.tsx |
| 203 | It has meters | У вещи есть счётчики | components/things/action-menu.tsx |
| 204 | It is removed from the meter's history. | Оно удалится из истории счётчика. | components/things/meters-section.tsx |
| 205 | It leaves this location | Вещь покинет эту локацию | components/things/move-sheet.tsx |
| 206 | It shows as "not sure where" until someone sees it. | Будет показано «Неясно где», пока её кто-нибудь не увидит. | components/things/action-menu.tsx |
| 207 | It's already there. | Вещь уже там. | components/things/move-scan.tsx |
| 208 | Its date, shop, price and receipts go. The thing stays. | Удалятся дата, магазин, цена и чеки. Вещь останется. | components/things/purchase-sheet.tsx |
| 209 | Its type, tags and shop are copied into the other home's lists. | Тип, теги и магазин копируются в списки другого дома. | components/things/move-sheet.tsx |
| 210 | Kept from an earlier type. They're not lost; re-type back to use them again. | Сохранены от прежнего типа. Они не потеряны: верните прежний тип, чтобы снова ими пользоваться. | components/things/overview.tsx |
| 211 | Kept label | Этикетка Kept | components/things/label-preview.tsx |
| 212 | Kept tracks <0>{0}</0> from this reading on: its estimates and the services due by distance start here. You can add it later from its page. | С этого показания Kept начнёт следить за счётчиком «<0>{0}</0>»: прогнозы и обслуживание по пробегу будут отсчитываться отсюда. Его можно добавить и позже на странице вещи. | components/things/create-sheet.tsx |
| 213 | [printed label] Label | Этикетка | components/things/label-sheet.tsx |
| 214 | Labels & QR | Этикетки и QR | components/things/label-sheet.tsx |
| 215 | latest, {0} | последнее, {0} | components/things/meters-section.tsx |
| 216 | Left empty, it is the price times the quantity. | Если оставить пустым, цена умножится на количество. | components/things/purchase-sheet.tsx |
| 217 | Link {0} to another thing | Связать с другой вещью: {0} | components/things/links.tsx |
| 218 | Link a charger to its phone, a spare part to its machine, or a set that belongs together. | Свяжите зарядку с телефоном, запчасть с техникой или вещи из одного комплекта. | components/things/links.tsx |
| 219 | Link a thing | Связать с вещью | components/things/links.tsx |
| 220 | Link copied | Ссылка скопирована | components/things/action-menu.tsx |
| 221 | Link removed | Связь убрана | components/things/links.tsx |
| 222 | links | связи | components/things/action-menu.tsx |
| 223 | Links | Связи | components/things/links.tsx |
| 224 | Loading the label | Загрузка этикетки | components/things/label-preview.tsx |
| 225 | Loading the schedules | Загрузка графиков | components/things/schedules-section.tsx |
| 226 | Loading the thing | Загрузка вещи | components/things/thing-screen.tsx |
| 227 | Loans, {0} open | Одолженное, открыто: {0} | components/things/thing-screen.tsx |
| 228 | Log a reading, {0} | Записать показание, {0} | components/things/meters-section.tsx |
| 229 | Log the first one to start its history. | Запишите первое, чтобы начать историю. | components/things/meters-section.tsx |
| 230 | Lower than the reading before it | Меньше предыдущего показания | components/things/labels.ts |
| 231 | Make cover | Сделать обложкой | components/things/photo-edit.tsx |
| 232 | Make cover, photo {n} | Сделать обложкой, фото {n} | components/things/photo-edit.tsx |
| 233 | Manual (web address) | Инструкция (веб-адрес) | components/things/edit-form.tsx |
| 234 | Mark seen | Отметить увиденной | components/things/action-menu.tsx |
| 235 | Marked as not here | Отмечено: «нет на месте» | components/things/action-menu.tsx |
| 236 | Marked as seen | Отмечено увиденной | components/things/action-menu.tsx |
| 237 | meters | счётчики | components/things/action-menu.tsx |
| 238 | Move {0} to Trash? | Убрать {0} в корзину? | components/things/trash.tsx |
| 239 | Move it anyway | Всё равно переместить | components/things/move-sheet.tsx |
| 240 | Move photo {n} earlier | Передвинуть фото {n} ближе к началу | components/things/photo-edit.tsx |
| 241 | Move photo {n} later | Передвинуть фото {n} ближе к концу | components/things/photo-edit.tsx |
| 242 | Move them to {here}, then trash it | Переместить их в «{here}», а её убрать в корзину | components/things/trash.tsx |
| 243 | Move to Trash anyway | Всё равно убрать в корзину | components/things/bulk-trash.tsx |
| 244 | Move what's inside out, to where each one is | Вынуть содержимое туда, где лежит каждая вещь | components/things/bulk-trash.tsx |
| 245 | New {label} | Новое значение: {label} | components/things/secrets.tsx |
| 246 | Next photo | Следующее фото | components/things/photos.tsx |
| 247 | Next thing | Следующая вещь | components/things/stepper.tsx |
| 248 | No links yet | Связей пока нет | components/things/links.tsx |
| 249 | No paperwork yet | Документов пока нет | components/things/paperwork.tsx |
| 250 | No purchase recorded: when and where it was bought, and what it cost. | Покупка не записана: когда и где вещь куплена и сколько стоила. | components/things/purchase-section.tsx |
| 251 | No receipt yet. | Чека пока нет. | components/things/purchase-sheet.tsx |
| 252 | Not shown to viewers here | Наблюдателям здесь не показывается | components/things/purchase-section.tsx |
| 253 | Nothing scheduled | Ничего не запланировано | components/things/schedules-section.tsx |
| 254 | Odometer | Одометр | components/things/meters-section.tsx |
| 255 | Open Kept in Safari to download it. | Чтобы скачать, откройте Kept в Safari. | components/things/original-file.ts |
| 256 | Pack into this box | Упаковать в эту коробку | components/things/action-menu.tsx |
| 257 | Paperwork and warranties | Документы и гарантии | components/things/paperwork.tsx |
| 258 | Passwords and codes | Пароли и коды | components/things/secrets.tsx |
| 259 | Photo {0} of {1} | Фото {0} из {1} | components/things/photo-viewer.tsx |
| 260 | Photo {n} | Фото {n} | components/things/photo-edit.tsx |
| 261 | Photo moved to {0} of {1} | Фото теперь {0} из {1} | components/things/photo-edit.tsx |
| 262 | Photo removed | Фото убрано | components/things/photo-edit.tsx |
| 263 | Photos go to its photos, other files to Paperwork. | Фото попадут к фото вещи, другие файлы — в «Документы». | components/things/drop-files.tsx |
| 264 | Photos of {0} | Фото: {0} | components/things/photo-edit.tsx |
| 265 | Pick up | Взять | components/things/action-menu.tsx |
| 266 | Picked up {0} | В руках: {0} | components/things/action-menu.tsx |
| 267 | preview unavailable | предпросмотр недоступен | components/things/create-sheet.tsx |
| 268 | Previous photo | Предыдущее фото | components/things/photos.tsx |
| 269 | Previous thing | Предыдущая вещь | components/things/stepper.tsx |
| 270 | Price of one | Цена за штуку | components/things/purchase-sheet.tsx |
| 271 | Proof | Подтверждение | components/things/labels.ts |
| 272 | purchase | покупка | components/things/action-menu.tsx |
| 273 | Purchase | Покупка | components/things/purchase-section.tsx |
| 274 | Purchase (optional) | Покупка (необязательно) | components/things/create-sheet.tsx |
| 275 | Purchase of {0} | Покупка: {0} | components/things/purchase-sheet.tsx |
| 276 | Purchase removed | Покупка удалена | components/things/purchase-sheet.tsx |
| 277 | Purchase saved | Покупка сохранена | components/things/purchase-sheet.tsx |
| 278 | Re-type | Изменить тип | components/things/action-menu.tsx |
