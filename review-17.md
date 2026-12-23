# Batch 17 review (src/components/paperless … src/components/places)

Edit `tr-17.txt` (index|Russian), then `node .tmp/ru/tr2out.mjs 17 && node .tmp/ru/po.mjs merge 17`.

| # | English | Russian | File |
|---|---|---|---|
| 0 | Unlink this document? | Отвязать этот документ? | components/paperless/documents.tsx |
| 1 | Use https:// for a Paperless outside your network. Over http the token would travel unencrypted. | Для Paperless вне вашей сети используйте https://. По http токен передавался бы без шифрования. | components/paperless/words.ts |
| 2 | Version unknown | Версия неизвестна | components/paperless/connection-settings.tsx |
| 3 | Words from the title or the text, a correspondent, a type or a tag. | Слова из названия или текста, корреспондент, тип или тег. | components/paperless/picker.tsx |
| 4 | {title} for {0} | {title}: {0} | components/paperwork/rows.tsx |
| 5 | Name cleared | Название убрано | components/paperwork/rename-sheet.tsx |
| 6 | Named {0} | Новое название: {0} | components/paperwork/rename-sheet.tsx |
| 7 | Open {what} | Открыть: {what} | components/paperwork/rows.tsx |
| 8 | Share {what} | Поделиться: {what} | components/paperwork/rows.tsx |
| 9 | Use {NAME_MAX} characters or fewer. | Не больше {NAME_MAX} символов. | components/paperwork/rename-sheet.tsx |
| 10 | What it is, e.g. Insurance 2026. Leave it empty to show its kind. | Что это, например «Страховка 2026». Оставьте пустым, чтобы показывался вид. | components/paperwork/rename-sheet.tsx |
| 11 |  and  |  и  | components/places/trash-contents-dialog.tsx |
| 12 | (empty) | (пусто) | components/places/place-fields.tsx |
| 13 | {0, plural, one {# place} other {# places}} | {0, plural, one {# место} few {# места} many {# мест} other {# места}} | components/places/trash-contents-dialog.tsx |
| 14 | {0, plural, one {Move # here} other {Move # here}} | {0, plural, one {Переместить сюда: #} few {Переместить сюда: #} many {Переместить сюда: #} other {Переместить сюда: #}} | components/places/move-picker.tsx |
| 15 | {0, plural, one {Move # thing to…} other {Move # things to…}} | {0, plural, one {Переместить # вещь в…} few {Переместить # вещи в…} many {Переместить # вещей в…} other {Переместить # вещи в…}} | components/places/move-picker.tsx |
| 16 | {0, plural, one {Moved # thing to {where}} other {Moved # things to {where}}} | {0, plural, one {Перемещена # вещь → {where}} few {Перемещены # вещи → {where}} many {Перемещено # вещей → {where}} other {Перемещено # вещи → {where}}} | components/places/move-picker.tsx |
| 17 | {0} is above U{1}: move it lower first. | {0} выше U{1}: сначала переместите ниже. | components/places/rack.tsx |
| 18 | {0} moved to {1} of {2} | {0}: теперь {1} из {2} | components/places/sub-places.tsx |
| 19 | {across} across, {up} up, counted from the top left, row by row | {across} по горизонтали, {up} по вертикали, счёт от левого верхнего угла, ряд за рядом | components/places/compartments.tsx |
| 20 | {code} doesn't follow this location's code rule: {message} | {code} не подходит под правило кодов этой локации: {message} | components/places/furniture.tsx |
| 21 | {code} doesn't follow this location's code rule. | {code} не подходит под правило кодов этой локации. | components/places/furniture.tsx |
| 22 | {code} is already on something else here. | {code} здесь уже занят. | components/places/furniture.tsx |
| 23 | {code} would be on two places. Change the code pattern. | {code} оказался бы у двух мест. Измените шаблон кода. | components/places/furniture.tsx |
| 24 | {compartments, plural, one {Its # compartment goes to the trash with it, and comes back with it on Restore.} other {Its # compartments go to the trash with it, and come back with it on Restore.}} | {compartments, plural, one {Вместе с ним в корзину попадёт его # отсек; при восстановлении он вернётся.} few {Вместе с ним в корзину попадут его # отсека; при восстановлении они вернутся.} many {Вместе с ним в корзину попадут его # отсеков; при восстановлении они вернутся.} other {Вместе с ним в корзину попадут его # отсека; при восстановлении они вернутся.}} | components/places/trash-contents-dialog.tsx |
| 25 | {count, plural, one {# chosen} other {# chosen}} | {count, plural, one {Выбрано: #} few {Выбрано: #} many {Выбрано: #} other {Выбрано: #}} | components/places/sub-places.tsx |
| 26 | {count, plural, one {+# box} other {+# boxes}} | {count, plural, one {+# коробка} few {+# коробки} many {+# коробок} other {+# коробки}} | components/places/tree.tsx |
| 27 | {count, plural, one {Turn # place into a box} other {Turn # places into boxes}} | {count, plural, one {Сделать # место коробкой} few {Сделать # места коробками} many {Сделать # мест коробками} other {Сделать # места коробками}} | components/places/sub-places.tsx |
| 28 | {first} will lose sight of {it}. | {first} больше не увидит {it}. | components/places/move-picker.tsx |
| 29 | {inside, plural, one {With # place inside} other {With # places inside}} | {inside, plural, one {С # местом внутри} few {С # местами внутри} many {С # местами внутри} other {С # места внутри}} | components/places/furniture.tsx |
| 30 | {label}, at the front | {label}, спереди | components/places/rack.tsx |
| 31 | {label}, at the rear | {label}, сзади | components/places/rack.tsx |
| 32 | {label}, full depth | {label}, на всю глубину | components/places/rack.tsx |
| 33 | {moved, plural, one {# thing has a place now.} other {# things have a place now.}} | {moved, plural, one {# вещь теперь на своём месте.} few {# вещи теперь на своих местах.} many {# вещей теперь на своих местах.} other {# вещи теперь на своих местах.}} | components/places/unplaced-sort.tsx |
| 34 | {N} is the number, {ROW} and {COL} where it sits. | {N} — номер, {ROW} и {COL} — ряд и столбец. | components/places/furniture.tsx |
| 35 | {name} in {rackName} | {name}, стойка: {rackName} | components/places/rack.tsx |
| 36 | {name} is a box now | {name}: теперь это коробка | components/places/convert-dialog.tsx |
| 37 | {name} is in the trash | {name}: в корзине | components/places/trash-contents-dialog.tsx |
| 38 | {others, plural, one {{first} and # other will lose sight of {it}.} other {{first} and # others will lose sight of {it}.}} | {others, plural, one {{first} и ещё # человек больше не увидят {it}.} few {{first} и ещё # человека больше не увидят {it}.} many {{first} и ещё # человек больше не увидят {it}.} other {{first} и ещё # человека больше не увидят {it}.}} | components/places/move-picker.tsx |
| 39 | {PARENT} is its own code; {PADDED} pads to two digits. | {PARENT} — код самой мебели; {PADDED} дополняет номер до двух цифр. | components/places/furniture.tsx |
| 40 | {target} belongs to someone else's account: its type, tags and purchase are copied there. | {target} в чужом аккаунте: тип, теги и покупка копируются туда. | components/places/move-picker.tsx |
| 41 | {things, plural, one {# thing} other {# things}} | {things, plural, one {# вещь} few {# вещи} many {# вещей} other {# вещи}} | components/places/rows.tsx |
| 42 | {u} is taken by {name} at the front. | {u} спереди занимает {name}. | components/places/rack.tsx |
| 43 | {u} is taken by {name} at the rear. | {u} сзади занимает {name}. | components/places/rack.tsx |
| 44 | {units, plural, one {# unit, U1 at the bottom} other {# units, U1 at the bottom}} | {units, plural, one {# юнит, U1 внизу} few {# юнита, U1 внизу} many {# юнитов, U1 внизу} other {# юнита, U1 внизу}} | components/places/rack-elevation.tsx |
| 45 | {units, plural, one {# unit, U1 at the top} other {# units, U1 at the top}} | {units, plural, one {# юнит, U1 вверху} few {# юнита, U1 вверху} many {# юнитов, U1 вверху} other {# юнита, U1 вверху}} | components/places/rack-elevation.tsx |
| 46 | {units, plural, one {#U on a wall} other {#U on a wall}} | {units, plural, one {Настенная стойка, #U} few {Настенная стойка, #U} many {Настенная стойка, #U} other {Настенная стойка, #U}} | components/places/furniture.tsx |
| 47 | {units, plural, one {10-inch rack, #U} other {10-inch rack, #U}} | {units, plural, one {Стойка 10 дюймов, #U} few {Стойка 10 дюймов, #U} many {Стойка 10 дюймов, #U} other {Стойка 10 дюймов, #U}} | components/places/furniture.tsx |
| 48 | {units, plural, one {19-inch rack, #U} other {19-inch rack, #U}} | {units, plural, one {Стойка 19 дюймов, #U} few {Стойка 19 дюймов, #U} many {Стойка 19 дюймов, #U} other {Стойка 19 дюймов, #U}} | components/places/furniture.tsx |
| 49 | {units, plural, one {It doesn't fit: the rack is # unit high.} other {It doesn't fit: the rack is # units high.}} | {units, plural, one {Не помещается: высота стойки — # юнит.} few {Не помещается: высота стойки — # юнита.} many {Не помещается: высота стойки — # юнитов.} other {Не помещается: высота стойки — # юнита.}} | components/places/rack.tsx |
| 50 | {who} changed it to <0>{theirs}</0>; you have <1>{mine}</1>. | {who}: новое значение <0>{theirs}</0>; у вас <1>{mine}</1>. | components/places/place-fields.tsx |
| 51 | <0>{0}</0> and its compartments hold {inside}. What should happen to them? | <0>{0}</0> вместе с отсеками, внутри: {inside}. Что с ними сделать? | components/places/trash-contents-dialog.tsx |
| 52 | <0>{0}</0> has {inside} inside. What should happen to them? | <0>{0}</0>, внутри: {inside}. Что с ними сделать? | components/places/trash-contents-dialog.tsx |
| 53 | <0>{0}</0> is empty | <0>{0}</0>: пусто | components/places/contents-list.tsx |
| 54 | 1 to {0}. | От 1 до {0}. | components/places/rack.tsx |
| 55 | A box is a thing: it can be moved, with everything in it, in one step. <0>{name}</0> keeps its ID and label, and what's in it stays in it. | Коробка — это вещь: её можно переместить со всем содержимым за один шаг. <0>{name}</0> сохранит ID и этикетку, а содержимое останется внутри. | components/places/convert-dialog.tsx |
| 56 | A place | Место | components/places/sub-places.tsx |
| 57 | A rack is 1 to {0} units high. | Высота стойки — от 1 до {0} юнитов. | components/places/rack.tsx |
| 58 | A room is at least {min} across. | Сторона комнаты — не меньше {min}. | components/places/room-size.tsx |
| 59 | A room is at least {min} m across. | Сторона комнаты — не меньше {min} м. | components/places/room-size.tsx |
| 60 | A room is at most {max} across. | Сторона комнаты — не больше {max}. | components/places/room-size.tsx |
| 61 | A room is at most {max} m across. | Сторона комнаты — не больше {max} м. | components/places/room-size.tsx |
| 62 | Add a box to {hereName} | Добавить коробку: {hereName} | components/places/add-here-sheet.tsx |
| 63 | Add a cover photo | Добавить обложку | components/places/cover.tsx |
| 64 | Add a room or spot to {hereName} | Добавить комнату или место: {hereName} | components/places/add-here-sheet.tsx |
| 65 | Add a size | Добавить размер | components/places/place-size.tsx |
| 66 | Add a thing to {hereName} | Добавить вещь: {hereName} | components/places/add-here-sheet.tsx |
| 67 | Add furniture to {hereName} | Добавить мебель: {hereName} | components/places/add-here-sheet.tsx |
| 68 | Add it here | Добавить сюда | components/places/rack.tsx |
| 69 | All places | Все места | components/places/tree.tsx |
| 70 | As it stands. | Как стоит сейчас. | components/places/place-size.tsx |
| 71 | As you face it. | Если смотреть спереди. | components/places/compartments.tsx |
| 72 | Back to top | Наверх | components/places/tree.tsx |
| 73 | Beside the rails (0U) | Рядом с направляющими (0U) | components/places/rack.tsx |
| 74 | Between the rails and front to back: gear is checked against them. | Между направляющими и от передней стороны до задней: по этим размерам проверяется оборудование. | components/places/place-size.tsx |
| 75 | Bookcase | Книжный шкаф | components/places/furniture.tsx |
| 76 | Borrowed thing | Взятая на время вещь | components/places/add-here-sheet.tsx |
| 77 | Box / container | Коробка / контейнер | components/places/add-here-sheet.tsx |
| 78 | Box 3 | Коробка 3 | components/places/add-here-sheet.tsx |
| 79 | by tag | по тегам | components/places/contents-list.tsx |
| 80 | by type | по типу | components/places/contents-list.tsx |
| 81 | Captured into <0>{locationName}</0>, no place yet | Добавлено в <0>{locationName}</0>, места пока нет | components/places/unplaced-sort.tsx |
| 82 | Change {name} | Изменить: {name} | components/places/rack.tsx |
| 83 | Change rack | Изменить стойку | components/places/rack.tsx |
| 84 | Change the cover | Изменить обложку | components/places/cover.tsx |
| 85 | Changed {name} | Изменено: {name} | components/places/rack.tsx |
| 86 | Changed since you opened it | Изменилось с тех пор, как вы открыли | components/places/place-fields.tsx |
| 87 | Chest of drawers | Комод | components/places/furniture.tsx |
| 88 | Choose 1 to {max}. | Выберите от 1 до {max}. | components/places/furniture.tsx |
| 89 | Choose a photo | Выбрать фото | components/places/cover.tsx |
| 90 | Choose another place | Выбрать другое место | components/places/trash-contents-dialog.tsx |
| 91 | Choose compartments side by side to merge them, or one merged compartment to split it again. | Выберите соседние отсеки, чтобы объединить их, или один объединённый, чтобы снова его разделить. | components/places/compartments.tsx |
| 92 | Choose places inside <0>{name}</0> to turn into boxes. A box is a thing: it moves with everything in it. Each keeps its ID, its label and what's in it, and one Undo turns them all back. | Выберите места внутри <0>{name}</0>, которые станут коробками. Коробка — это вещь: она перемещается со всем содержимым. ID, этикетка и содержимое сохраняются, а одна отмена вернёт всё как было. | components/places/sub-places.tsx |
| 93 | Closet | Шкаф | components/places/labels.ts |
| 94 | Compartment codes (optional) | Коды отсеков (необязательно) | components/places/furniture.tsx |
| 95 | Compartment names | Названия отсеков | components/places/furniture.tsx |
| 96 | Compartments | Отсеки | components/places/compartments.tsx |
| 97 | Compartments after turning | Отсеки после поворота | components/places/compartments.tsx |
| 98 | Contents of {name} | Содержимое: {name} | components/places/contents-list.tsx |
| 99 | Cover photo | Обложка | components/places/cover.tsx |
| 100 | Cube | Ячейка | components/places/labels.ts |
| 101 | Cube {n} | Ячейка {n} | components/places/furniture.tsx |
| 102 | Cube shelf {across} × {up} | Стеллаж с ячейками {across} × {up} | components/places/furniture.tsx |
| 103 | Decrease {label} | Уменьшить: {label} | components/places/room-size.tsx |
| 104 | Depth | Глубина | components/places/rack.tsx |
| 105 | Details | Подробности | components/places/place-fields.tsx |
| 106 | Details need a connection. | Для подробностей нужен интернет. | components/places/offline-pages.tsx |
| 107 | Drag gear onto free units, or press Move, then the up and down arrows and Enter. | Перетащите оборудование на свободные юниты или нажмите «Переместить», затем стрелки вверх и вниз и Enter. | components/places/rack.tsx |
| 108 | Drawer | Ящик | components/places/labels.ts |
| 109 | Drawer {n} | Ящик {n} | components/places/furniture.tsx |
| 110 | Drawers | Ящики | components/places/furniture.tsx |
| 111 | Drawn as a {size} rack on the map | На плане это стойка {size} | components/places/rack.tsx |
| 112 | Each gets the number and code of where it now stands, top left first. An old code opens the compartment now in its place; printed labels stay with theirs. | Каждый получит номер и код нового положения, начиная с левого верхнего. Старый код откроет отсек, который теперь на этом месте; напечатанные этикетки остаются на своих отсеках. | components/places/compartments.tsx |
| 113 | Edit photos | Изменить фото | components/places/cover.tsx |
| 114 | Empty | Пусто | components/places/rack-elevation.tsx |
| 115 | Enter feet and inches, like {example}. | Введите футы и дюймы, например {example}. | components/places/room-size.tsx |
| 116 | Enter metres, like {example}. | Введите метры, например {example}. | components/places/room-size.tsx |
| 117 | Everything in <0>{name}</0> moves into the place you choose, and <1>{name}</1> goes away. Its history stays with the things. | Всё из места <0>{name}</0> переместится в место, которое вы выберете, а само место <1>{name}</1> исчезнет. Его история останется у вещей. | components/places/merge-dialog.tsx |
| 118 | Everything inside goes with it, and comes back with it on Restore. | Всё содержимое попадёт туда же и вернётся при восстановлении. | components/places/trash-contents-dialog.tsx |
| 119 | Faces | Сторона | components/places/rack.tsx |
| 120 | Floor | Этаж | components/places/labels.ts |
| 121 | Fold all | Свернуть все | components/places/tree.tsx |
| 122 | From {who} | Взято у: {who} | components/places/offline-pages.tsx |
| 123 | From {who}, due back {due} | Взято у: {who}, вернуть до {due} | components/places/offline-pages.tsx |
| 124 | From its photos | Из фото этого места | components/places/cover.tsx |
| 125 | From the size of <0><1>{0}</1></0> | По размеру: <0><1>{0}</1></0> | components/places/place-size.tsx |
| 126 | From the template | Из шаблона | components/places/template-picture.tsx |
| 127 | Front | Спереди | components/places/rack-elevation.tsx |
| 128 | Furniture | Мебель | components/places/labels.ts |
| 129 | Furniture with compartments… | Мебель с отсеками… | components/places/add-here-sheet.tsx |
| 130 | Gear stays where it is; only the numbers on its units change. | Оборудование остаётся на месте; меняются только номера юнитов. | components/places/rack.tsx |
| 131 | Gear with no height sits beside the rails. | Оборудование без высоты стоит рядом с направляющими. | components/places/rack.tsx |
| 132 | Give it a name, like Cube shelf 01. | Введите название, например «Стеллаж 01». | components/places/furniture.tsx |
| 133 | Give it a name, like Shelf A or Balcony. | Введите название, например «Полка А» или «Балкон». | components/places/add-here-sheet.tsx |
| 134 | Give it a size, and Kept says whether a thing fits when you move it here. | Укажите размер, и Kept подскажет, поместится ли сюда вещь при перемещении. | components/places/place-size.tsx |
| 135 | Give the box a name, like Box 3. | Введите название коробки, например «Коробка 3». | components/places/add-here-sheet.tsx |
| 136 | Give the furniture its own code first: these codes start with it. | Сначала задайте код самой мебели: эти коды начинаются с него. | components/places/furniture.tsx |
| 137 | Give the furniture its own code first: these names start with it. | Сначала задайте код самой мебели: эти названия начинаются с него. | components/places/furniture.tsx |
| 138 | Give the width and the length, or neither. | Укажите и ширину, и длину или оставьте оба поля пустыми. | components/places/add-here-sheet.tsx |
| 139 | graph | граф | components/places/contents-list.tsx |
| 140 | Graph | Граф | components/places/contents-list.tsx |
| 141 | grid | сетка | components/places/contents-list.tsx |
| 142 | Grid | Сетка | components/places/contents-list.tsx |
| 143 | Half depth | На полглубины | components/places/rack-elevation.tsx |
| 144 | Half units only: 1, 1.5, 2 … | Только с шагом в пол-юнита: 1, 1,5, 2 … | components/places/rack.tsx |
| 145 | Height | Высота | components/places/rack.tsx |
| 146 | Hidden | Скрыто | components/places/place-fields.tsx |
| 147 | How furniture made from this template looks | Как выглядит мебель из этого шаблона | components/places/template-picture.tsx |
| 148 | How it stands | Как стоит | components/places/furniture.tsx |
| 149 | How many rack units (U) high. | Высота в юнитах стойки (U). | components/places/furniture.tsx |
| 150 | In rack units, halves allowed. 0 sits beside the rails. | В юнитах стойки, можно с половиной. 0 — рядом с направляющими. | components/places/rack.tsx |
| 151 | Increase {label} | Увеличить: {label} | components/places/room-size.tsx |
| 152 | Inside {0} | Внутри: {0} | components/places/offline-pages.tsx |
| 153 | it | эту вещь | components/places/move-picker.tsx |
| 154 | It can still go here. | Сюда всё равно можно поставить. | components/places/rack.tsx |
| 155 | It has places inside | Внутри есть места | components/places/sub-places.tsx |
| 156 | It has places inside: move them out first | Внутри есть места: сначала переместите их | components/places/sub-places.tsx |
| 157 | It is as high as it goes. | Выше некуда. | components/places/rack.tsx |
| 158 | It is as low as it goes. | Ниже некуда. | components/places/rack.tsx |
| 159 | It is no longer in {0} | Уже не здесь: {0} | components/places/sub-places.tsx |
| 160 | It isn't in this phone's copy. It opens when you're back online. | Этого нет в копии на телефоне. Откроется, когда появится интернет. | components/places/offline-pages.tsx |
| 161 | It stays there for 30 days. | Там это хранится 30 дней. | components/places/trash-contents-dialog.tsx |
| 162 | It's empty. You can restore it from Trash for 30 days. | Внутри пусто. Восстановить из корзины можно в течение 30 дней. | components/places/trash-contents-dialog.tsx |
| 163 | Its compartments | Его отсеки | components/places/compartments.tsx |
| 164 | Its first photo of its own replaces this picture. | Первое собственное фото заменит эту картинку. | components/places/template-picture.tsx |
| 165 | Its lowest unit, as the rack numbers them. | Самый нижний юнит, по нумерации стойки. | components/places/rack.tsx |
| 166 | Its own code (optional) | Собственный код (необязательно) | components/places/furniture.tsx |
| 167 | Its top unit, as the rack numbers them. | Самый верхний юнит, по нумерации стойки. | components/places/rack.tsx |
| 168 | Its top went | Куда повернули верх | components/places/compartments.tsx |
| 169 | Keep mine | Оставить моё | components/places/place-fields.tsx |
| 170 | Keep the name under 120 characters. | Название должно быть короче 120 символов. | components/places/add-here-sheet.tsx |
| 171 | Keep the name under 200 characters. | Название должно быть короче 200 символов. | components/places/add-here-sheet.tsx |
| 172 | Keep theirs | Оставить чужое | components/places/place-fields.tsx |
| 173 | Large | Крупный | components/places/contents-list.tsx |
| 174 | [Display button] Last seen | Видели | components/places/contents-list.tsx |
| 175 | Leave it empty: each compartment takes its inside from the outside. | Оставьте пустым: внутренний размер отсеков считается по внешнему. | components/places/place-size.tsx |
| 176 | Length | Длина | components/places/room-size.tsx |
| 177 | List | Список | components/places/contents-list.tsx |
| 178 | Loading places | Загрузка мест | components/places/move-picker.tsx |
| 179 | Make photo {n} the cover | Сделать фото {n} обложкой | components/places/cover.tsx |
| 180 | map | план | components/places/contents-list.tsx |
| 181 | Matches | Совпадения | components/places/move-picker.tsx |
| 182 | Merge {name} into… | Объединить «{name}» с… | components/places/merge-dialog.tsx |
| 183 | Merge into | Объединить с | components/places/merge-dialog.tsx |
| 184 | Merge into {into} | Объединить с «{into}» | components/places/merge-dialog.tsx |
| 185 | Merge or split… | Объединить или разделить… | components/places/compartments.tsx |
| 186 | Merged {from} into {into} | Объединено: {from} → {into} | components/places/merge-dialog.tsx |
| 187 | Merged into {merged} | Объединено: {merged} | components/places/compartments.tsx |
| 188 | Move {0} | Переместить: {0} | components/places/rack.tsx |
| 189 | Move {0} down | Переместить ниже: {0} | components/places/sub-places.tsx |
| 190 | Move {0} up | Переместить выше: {0} | components/places/sub-places.tsx |
| 191 | Move {name} to the trash? | Убрать «{name}» в корзину? | components/places/trash-contents-dialog.tsx |
| 192 | Move here | Переместить сюда | components/places/move-picker.tsx |
| 193 | Move them to | Куда их переместить | components/places/trash-contents-dialog.tsx |
| 194 | Move them to <0>{targetName}</0> | Переместить их: <0>{targetName}</0> | components/places/trash-contents-dialog.tsx |
| 195 | Move to trash | Убрать в корзину | components/places/trash-contents-dialog.tsx |
| 196 | Move to… | Переместить в… | components/places/move-picker.tsx |
| 197 | Moved {what} to {to} | Перемещено: {what} → {to} | components/places/contents-list.tsx |
| 198 | Moved to {where} | Перемещено в «{where}» | components/places/move-picker.tsx |
| 199 | Moving… | Перемещение… | components/places/contents-list.tsx |
| 200 | No place matches that. | Таких мест нет. | components/places/move-picker.tsx |
| 201 | No places match | Мест не найдено | components/places/sub-places.tsx |
| 202 | Not saved yet | Ещё не сохранено | components/places/contents-list.tsx |
| 203 | Nothing here in this phone's copy. | В копии на этом телефоне здесь ничего нет. | components/places/offline-pages.tsx |
| 204 | Nothing here matches. | Здесь ничего не найдено. | components/places/rack.tsx |
| 205 | Nothing here yet | Здесь пока пусто | components/places/contents-list.tsx |
| 206 | Nothing moved. They're still in Unplaced. | Ничего не перемещено. Они по-прежнему в разделе «Без места». | components/places/unplaced-sort.tsx |
| 207 | On its side | На боку | components/places/furniture.tsx |
| 208 | On the map at its size. | На плане в своём размере. | components/places/add-here-sheet.tsx |
| 209 | On this phone | На этом телефоне | components/places/offline-pages.tsx |
| 210 | On this phone, as of last sync, {time} | На этом телефоне, последняя синхронизация: {time} | components/places/offline-pages.tsx |
| 211 | Only {0} goes to the trash. | В корзину попадёт только {0}. | components/places/trash-contents-dialog.tsx |
| 212 | Only {placeName} and its compartments go to the trash. | В корзину попадёт только {placeName} вместе с отсеками. | components/places/trash-contents-dialog.tsx |
| 213 | Only how it stands changes: each keeps its number, name and codes. | Меняется только то, как стоит мебель: номера, названия и коды отсеков остаются. | components/places/compartments.tsx |
| 214 | Open all | Развернуть все | components/places/tree.tsx |
| 215 | Optional, to the centimetre. Leave it empty and the map sizes the room itself. | Необязательно, с точностью до сантиметра. Если оставить пустым, размер комнаты определит план. | components/places/add-here-sheet.tsx |
| 216 | Or add a new thing | Или добавьте новую вещь | components/places/rack.tsx |
| 217 | Order of the places in {0} | Порядок мест: {0} | components/places/sub-places.tsx |
| 218 | Path | Путь | components/places/breadcrumb.tsx |
| 219 | Photo {n}, the cover | Фото {n}, обложка | components/places/cover.tsx |
| 220 | photos | фото | components/places/contents-list.tsx |
| 221 | Photos of what's in {name} | Фото содержимого: {name} | components/places/contents-list.tsx |
| 222 | Picked up {0}. Up and down arrows move it, Enter puts it down. | Взято: {0}. Стрелки вверх и вниз перемещают, Enter ставит на место. | components/places/rack.tsx |
| 223 | Place it | Поставить | components/places/rack.tsx |
| 224 | Placed {name} | Поставлено: {name} | components/places/rack.tsx |
| 225 | Places in {name} | Места внутри: {name} | components/places/offline-pages.tsx |
| 226 | Places inside | Места внутри | components/places/sub-places-lazy.tsx |
| 227 | Places inside {0} | Места внутри: {0} | components/places/sub-places.tsx |
| 228 | Places keep their own order. | У мест свой порядок. | components/places/contents-list.tsx |
| 229 | Places, <0>{placeCount}</0> | Места, <0>{placeCount}</0> | components/places/contents-list.tsx |
| 230 | Print their labels | Распечатать их этикетки | components/places/compartments.tsx |
| 231 | Put {0} down here | Поставить сюда: {0} | components/places/rack.tsx |
| 232 | Put back at {0}. | Возвращено на {0}. | components/places/rack.tsx |
| 233 | Put down | Поставить | components/places/rack.tsx |
| 234 | Put something here | Поставить сюда что-нибудь | components/places/rack.tsx |
| 235 | Put something in {where} | Поставить что-нибудь: {where} | components/places/rack.tsx |
| 236 | Rack | Стойка | components/places/rack-elevation.tsx |
| 237 | Rear | Сзади | components/places/rack-elevation.tsx |
| 238 | Recent | Недавние | components/places/move-picker.tsx |
| 239 | Renumbered. Print their labels again for the new names. | Номера изменены. Распечатайте этикетки снова, чтобы на них были новые названия. | components/places/compartments.tsx |
| 240 | Room or spot | Комната или место | components/places/add-here-sheet.tsx |
| 241 | Search {name} | Поиск: {name} | components/places/contents-list.tsx |
| 242 | Search places | Поиск мест | components/places/move-picker.tsx |
| 243 | Seen from | Вид | components/places/rack-elevation.tsx |
| 244 | Select {0} | Выбрать: {0} | components/places/contents-list.tsx |
| 245 | Select all | Выбрать все | components/places/sub-places.tsx |
| 246 | Set a field… | Задать поле… | components/places/contents-list.tsx |
| 247 | Set it up as a rack to put gear at its units. | Настройте как стойку, чтобы ставить оборудование на её юниты. | components/places/rack.tsx |
| 248 | Set up | Настроить | components/places/rack.tsx |
| 249 | Set up {name} as a rack | Настроить как стойку: {name} | components/places/rack.tsx |
| 250 | Set up as a rack | Настроить как стойку | components/places/rack.tsx |
| 251 | Shelf | Полка | components/places/labels.ts |
| 252 | Shelf {n} | Полка {n} | components/places/furniture.tsx |
| 253 | Shelves | Полки | components/places/furniture.tsx |
| 254 | Shelving unit | Стеллаж | components/places/furniture.tsx |
| 255 | Size of {name} | Размер: {name} | components/places/place-size.tsx |
| 256 | Size saved | Размер сохранён | components/places/place-size.tsx |
| 257 | Small | Мелкий | components/places/contents-list.tsx |
| 258 | Some places weren't turned into boxes | Некоторые места не стали коробками | components/places/sub-places.tsx |
| 259 | Someone | Кто-то | components/places/place-fields.tsx |
| 260 | Sort them | Разобрать | components/places/unplaced-sort.tsx |
| 261 | Sort Unplaced | Разобрать «Без места» | components/places/unplaced-sort.tsx |
| 262 | Sort Unplaced, {n} of {total} | Разобрать «Без места», {n} из {total} | components/places/unplaced-sort.tsx |
| 263 | Split {0} | Разделить: {0} | components/places/compartments.tsx |
| 264 | Spot | Место | components/places/labels.ts |
| 265 | Starts at | Начинается с | components/places/rack.tsx |
| 266 | table | таблица | components/places/contents-list.tsx |
| 267 | Table | Таблица | components/places/contents-list.tsx |
| 268 | Take it off its unit | Снять с юнита | components/places/rack.tsx |
| 269 | Template | Шаблон | components/places/furniture.tsx |
| 270 | That photo is now the cover. | Теперь это фото — обложка. | components/places/cover.tsx |
| 271 | The cover of {0} | Обложка: {0} | components/places/cover.tsx |
| 272 | The cover shows at the top of <0>{name}</0>, on its tile, in search and on the map. | Обложка видна вверху страницы <0>{name}</0>, на плитке, в поиске и на плане. | components/places/cover.tsx |
| 273 | The numbers and codes are as they were. | Номера и коды стали прежними. | components/places/compartments.tsx |
| 274 | The photo was added, but it couldn't be made the cover. | Фото добавлено, но сделать его обложкой не удалось. | components/places/cover.tsx |
| 275 | The room inside it, for the things it holds. | Пространство внутри, для вещей, которые там лежат. | components/places/place-size.tsx |
| 276 | them | эти вещи | components/places/move-picker.tsx |
| 277 | Things here, <0>{thingCount}</0> | Вещи здесь, <0>{thingCount}</0> | components/places/contents-list.tsx |
