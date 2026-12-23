# Batch 18 review (src/components/places … src/components/registries)

Edit `tr-18.txt` (index|Russian), then `node .tmp/ru/tr2out.mjs 18 && node .tmp/ru/po.mjs merge 18`.

| # | English | Russian | File |
|---|---|---|---|
| 0 | Things, <0>{thingCount}</0> | Вещи, <0>{thingCount}</0> | components/places/contents-list.tsx |
| 1 | Things: sort by | Вещи: сортировка | components/places/contents-list.tsx |
| 2 | This moves it to {target} | Переместится в локацию «{target}» | components/places/move-picker.tsx |
| 3 | To the left | Влево | components/places/compartments.tsx |
| 4 | To the right | Вправо | components/places/compartments.tsx |
| 5 | Took {name} off its unit | Снято с юнита: {name} | components/places/rack.tsx |
| 6 | Trash them too | Убрать в корзину и их | components/places/trash-contents-dialog.tsx |
| 7 | Turn {name} into a box? | Сделать коробкой: {name}? | components/places/convert-dialog.tsx |
| 8 | Turn {unit} | Повернуть: {unit} | components/places/compartments.tsx |
| 9 | Turn it… | Повернуть… | components/places/compartments.tsx |
| 10 | Turned {unit} | Повёрнуто: {unit} | components/places/compartments.tsx |
| 11 | [rack] Units | Юниты | components/places/furniture.tsx |
| 12 | Untitled | Без названия | components/places/move-picker.tsx |
| 13 | Upright | Вертикально | components/places/furniture.tsx |
| 14 | Use {N} for the number, or {ROW} and {COL}. | Используйте {N} для номера или {ROW} и {COL}. | components/places/furniture.tsx |
| 15 | Use {N}, or {ROW} and {COL}, so each one gets its own code. | Используйте {N} или {ROW} и {COL}, чтобы у каждого был свой код. | components/places/furniture.tsx |
| 16 | Use Add here to put the first thing in. | Нажмите «Добавить сюда», чтобы положить первую вещь. | components/places/contents-list.tsx |
| 17 | What happens to what's inside | Что будет с содержимым | components/places/trash-contents-dialog.tsx |
| 18 | Where to | Куда | components/places/move-picker.tsx |
| 19 | Width | Ширина | components/places/room-size.tsx |
| 20 | With {who} | У кого: {who} | components/places/offline-pages.tsx |
| 21 | With {who}, due {due} | У кого: {who}, вернуть до {due} | components/places/offline-pages.tsx |
| 22 | {bytes, plural, one {# byte} other {# bytes}} | {bytes, plural, one {# байт} few {# байта} many {# байт} other {# байта}} | components/portability/size.ts |
| 23 | {0, plural, one {# day} other {# days}} | {0, plural, one {# день} few {# дня} many {# дней} other {# дня}} | components/readings/reading-field.tsx |
| 24 | {typed} {unit} is lower than {before} {unit} on {on}. Readings can't go down: check the digits, or record that the meter was replaced. | {typed} {unit} меньше показания от {on}: {before} {unit}. Показания не могут уменьшаться: проверьте цифры или отметьте, что счётчик заменили. | components/readings/reading-field.tsx |
| 25 | A new meter starts again from 0. Kept adds what the old one had reached, so the history keeps going up. | Новый счётчик снова начинает с 0. Kept прибавит то, что успел насчитать старый, и история продолжит расти. | components/readings/log-reading-sheet.tsx |
| 26 | Couldn't upload the photo | Не удалось загрузить фото | components/readings/log-reading-sheet.tsx |
| 27 | Enter the reading it carries on from, like 51220. | Введите показание, с которого он продолжает, например 51220. | components/readings/log-reading-sheet.tsx |
| 28 | Enter the reading, like 53000 or 53000.5. | Введите показание, например 53000 или 53000,5. | components/readings/log-reading-sheet.tsx |
| 29 | Fits: {delta} {unit} since {before} {unit} on {on}, about {perDay} {unit} a day. | Сходится: {delta} {unit} с {on}, когда было {before} {unit}, примерно {perDay} {unit} в день. | components/readings/reading-field.tsx |
| 30 | Fits: {delta} {unit} since {before} {unit} on {on}. | Сходится: {delta} {unit} с {on}, когда было {before} {unit}. | components/readings/reading-field.tsx |
| 31 | It's right | Всё верно | components/readings/log-reading-sheet.tsx |
| 32 | Kept as proof | Сохранено как подтверждение | components/readings/log-reading-sheet.tsx |
| 33 | Kept checks it against your other readings when it syncs; if it doesn't fit, it waits in your Inbox. | При синхронизации Kept сверит его с другими показаниями; если не сойдётся, оно будет ждать во «Входящих». | components/readings/log-reading-sheet.tsx |
| 34 | Last reading <0>{0} {unit}</0>, {1} | Последнее показание <0>{0} {unit}</0>, {1} | components/readings/log-reading-sheet.tsx |
| 35 | No connection. The reading is saved on this phone and checked against the others when it syncs. | Нет интернета. Показание сохранено на этом телефоне и будет сверено с другими при синхронизации. | components/readings/log-reading-sheet.tsx |
| 36 | Optional. It joins the meter's proof photos. | Необязательно. Добавится к фото-подтверждениям счётчика. | components/readings/log-reading-sheet.tsx |
| 37 | Photo of the meter | Фото счётчика | components/readings/log-reading-sheet.tsx |
| 38 | Pick the day it was read. | Выберите день, когда сняли показание. | components/readings/log-reading-sheet.tsx |
| 39 | Record and save the reading | Отметить и сохранить показание | components/readings/log-reading-sheet.tsx |
| 40 | Remove the photo | Убрать фото | components/readings/log-reading-sheet.tsx |
| 41 | Save reading | Сохранить показание | components/readings/log-reading-sheet.tsx |
| 42 | Saved for review | Сохранено на проверку | components/readings/log-reading-sheet.tsx |
| 43 | Saved on this phone | Сохранено на этом телефоне | components/readings/log-reading-sheet.tsx |
| 44 | Taken on | Когда снято | components/readings/log-reading-sheet.tsx |
| 45 | That's {delta} {unit} in {days}, about {perDay} {unit} a day, over the limit of {limit} {unit} a day. Is it right? | Это {delta} {unit} за {days}, примерно {perDay} {unit} в день, больше предела {limit} {unit} в день. Всё верно? | components/readings/reading-field.tsx |
| 46 | The old meter had reached ({unit}) | Последнее показание старого счётчика ({unit}) | components/readings/log-reading-sheet.tsx |
| 47 | This phone isn't ready to save offline yet. Try again in a moment. | Телефон пока не готов сохранять офлайн. Повторите через минуту. | components/readings/log-reading-sheet.tsx |
| 48 | waiting to sync | ждёт синхронизации | components/readings/pending.tsx |
| 49 | , inherited | , унаследовано | components/registries/type-editor.tsx |
| 50 | “{clash}” is already a field of this type, one it inherits from, or one below it. Pick another key. | Поле «{clash}» уже есть у этого типа, у того, от которого он наследует, или у вложенного в него. Выберите другой ключ. | components/registries/field-sheet.tsx |
| 51 | {0, plural, =0 {no fields} one {# field} other {# fields}} | {0, plural, =0 {нет полей} one {# поле} few {# поля} many {# полей} other {# поля}} | components/registries/place-kinds.tsx |
| 52 | {0, plural, one {# converts} other {# convert}} | {0, plural, one {# преобразуется} few {# преобразуются} many {# преобразуются} other {# преобразуются}} | components/registries/convert-field-sheet.household.tsx |
| 53 | {0, plural, one {# goes to the notes} other {# go to the notes}} | {0, plural, one {# уйдёт в заметки} few {# уйдут в заметки} many {# уйдут в заметки} other {# уйдут в заметки}} | components/registries/convert-field-sheet.household.tsx |
| 54 | {0, plural, one {# thing uses it} other {# things use it}} | {0, plural, one {Его использует # вещь} few {Его используют # вещи} many {Его используют # вещей} other {Его используют # вещи}} | components/registries/type-editor.tsx |
| 55 | {0, plural, one {# value becomes plain text} other {# values become plain text}} | {0, plural, one {# значение станет обычным текстом} few {# значения станут обычным текстом} many {# значений станут обычным текстом} other {# значения станут обычным текстом}} | components/registries/convert-field-sheet.household.tsx |
| 56 | {0, plural, one {# value moves to secrets} other {# values move to secrets}} | {0, plural, one {# значение перейдёт в секреты} few {# значения перейдут в секреты} many {# значений перейдут в секреты} other {# значения перейдут в секреты}} | components/registries/convert-field-sheet.household.tsx |
| 57 | {0, plural, one {Also affects # location you can't see.} other {Also affects # locations you can't see.}} | {0, plural, one {Также затронет # локацию, которую вы не видите.} few {Также затронет # локации, которые вы не видите.} many {Также затронет # локаций, которые вы не видите.} other {Также затронет # локации, которые вы не видите.}} | components/registries/impact-preview.tsx |
| 58 | {0} changed kind | {0}: тип поля изменён | components/registries/convert-field-sheet.household.tsx |
| 59 | {0} converted, {1} moved to the things' notes. | Преобразовано: {0}, перенесено в заметки вещей: {1}. | components/registries/convert-field-sheet.household.tsx |
| 60 | {0} is plain text now | {0}: теперь обычный текст | components/registries/convert-field-sheet.household.tsx |
| 61 | {0} is secret now | {0}: теперь секретное | components/registries/convert-field-sheet.household.tsx |
| 62 | {0} months | {0} мес. | components/registries/registry-page.tsx |
| 63 | {0}'s account | Аккаунт: {0} | components/registries/account-switcher.tsx |
| 64 | {group} group | Группа: {group} | components/registries/field-list.tsx |
| 65 | {group} group, shared by {shared} | Группа: {group}, общая для: {shared} | components/registries/field-list.tsx |
| 66 | {label}, inherited | {label}, унаследовано | components/registries/type-editor.tsx |
| 67 | {more, plural, one {# more icon matches. Type more to narrow.} other {# more icons match. Type more to narrow.}} | {more, plural, one {Подходит ещё # значок. Введите больше, чтобы сузить поиск.} few {Подходят ещё # значка. Введите больше, чтобы сузить поиск.} many {Подходят ещё # значков. Введите больше, чтобы сузить поиск.} other {Подходят ещё # значка. Введите больше, чтобы сузить поиск.}} | components/registries/icon-picker.tsx |
| 68 | {name} is in use: things or types below it still use it. Merge it into another type instead. | Тип «{name}» используется вещами или вложенными типами. Вместо удаления объедините его с другим типом. | components/registries/type-editor.tsx |
| 69 | {name} is now your account's own | «{name}» теперь принадлежит вашему аккаунту | components/registries/place-kinds.tsx |
| 70 | {name} is now your account's own type | «{name}» теперь собственный тип вашего аккаунта | components/registries/type-editor.tsx |
| 71 | {name} is still used by some things. Merge it into another instead. | «{name}» ещё используется некоторыми вещами. Вместо удаления объедините с другой записью. | components/registries/registry-list.tsx |
| 72 | {repointed, plural, one {# thing changed type.} other {# things changed type.}} | {repointed, plural, one {# вещь сменила тип.} few {# вещи сменили тип.} many {# вещей сменили тип.} other {# вещи сменили тип.}} | components/registries/type-editor.tsx |
| 73 | {repointed, plural, one {# thing updated.} other {# things updated.}} | {repointed, plural, one {Обновлена # вещь.} few {Обновлены # вещи.} many {Обновлено # вещей.} other {Обновлено # вещи.}} | components/registries/merge-sheet.tsx |
| 74 | {who} changed this type since you opened it. Reload to see their change, then make yours again. | Этот тип изменился с тех пор, как вы его открыли ({who}). Обновите страницу, чтобы увидеть изменение, затем внесите своё снова. | components/registries/type-editor.tsx |
| 75 | <0>{0}</0> is already in this list | <0>{0}</0> уже есть в этом списке | components/registries/registry-list.tsx |
| 76 | A contact, without a Kept account | Контакт без аккаунта Kept | components/registries/registry-page.tsx |
| 77 | A field group | Группа полей | components/registries/type-editor.tsx |
| 78 | A key is a lower-case word in English letters, digits and _, starting with a letter. | Ключ — это слово из строчных английских букв, цифр и _, которое начинается с буквы. | components/registries/field-sheet.tsx |
| 79 | A kind needs a name. | Типу места нужно название. | components/registries/place-kinds.tsx |
| 80 | A location you can't see | Локация, которую вы не видите | components/registries/convert-field-sheet.household.tsx |
| 81 | A name is needed. | Нужно название. | components/registries/registry-edit-sheet.tsx |
| 82 | A similar name was already here. An admin can merge them if they're the same. | Похожее название здесь уже было. Если это одно и то же, администратор может их объединить. | components/registries/registry-list.tsx |
| 83 | A similar name was already here. If they're the same, merge them. | Похожее название здесь уже было. Если это одно и то же, объедините их. | components/registries/registry-list.tsx |
| 84 | A type can't sit inside itself or a type below it. Pick a parent outside this branch. | Тип нельзя вложить в самого себя или в тип внутри него. Выберите родителя вне этой ветки. | components/registries/type-editor.tsx |
| 85 | A type inherits the capabilities and fields of the types it sits inside. | Тип наследует свойства и поля типов, в которые он вложен. | components/registries/type-editor.tsx |
| 86 | A type needs a name. | Типу нужно название. | components/registries/type-editor.tsx |
| 87 | Account-wide | Во всём аккаунте | components/registries/impact-preview.tsx |
| 88 | Actions for {name} | Действия: {name} | components/registries/registry-list.tsx |
| 89 | Add a brand | Добавить бренд | components/registries/labels.ts |
| 90 | Add a field | Добавить поле | components/registries/field-sheet.tsx |
| 91 | Add a group | Добавить группу | components/registries/type-editor.tsx |
| 92 | Add a logo | Добавить логотип | components/registries/brand-logo.household.tsx |
| 93 | Add a person | Добавить человека | components/registries/labels.ts |
| 94 | Add a shop or service | Добавить магазин или сервис | components/registries/labels.ts |
| 95 | Add a tag | Добавить тег | components/registries/labels.ts |
| 96 | Add the people things belong to, and who you lend to. | Добавьте людей, которым принадлежат вещи и которым вы одалживаете. | components/registries/registry-list.tsx |
| 97 | Added {value} | Добавлено: {value} | components/registries/registry-list.tsx |
| 98 | Added <0>{0}</0>. Is it <1>{1}</1>, already here? | Добавлено: <0>{0}</0>. Это <1>{1}</1>, который уже есть в списке? | components/registries/registry-list.tsx |
| 99 | All place kinds | Все типы мест | components/registries/place-kinds.tsx |
| 100 | Archive | Архивировать | components/registries/field-list.tsx |
| 101 | Archive {0} | Архивировать: {0} | components/registries/field-list.tsx |
| 102 | Archived fields, values are kept | Поля в архиве, значения сохраняются | components/registries/field-list.tsx |
| 103 | Asked for on new edits only; things saved before aren't flagged. | Запрашивается только при новых изменениях; сохранённое раньше не отмечается. | components/registries/field-sheet.tsx |
| 104 | Belongs to {name} | Принадлежит: {name} | components/registries/registry-page.tsx |
| 105 | Bought from {name} | Куплено здесь: {name} | components/registries/registry-page.tsx |
| 106 | Brands are added here, or while you add a thing. | Бренды добавляются здесь или когда вы добавляете вещь. | components/registries/registry-list.tsx |
| 107 | Built in | Встроенный | components/registries/place-kinds.tsx |
| 108 | Built in, read-only until you customise it | Встроенный, только для чтения, пока вы его не настроите | components/registries/type-editor.tsx |
| 109 | Built in, read-only. Its fields are listed above | Встроенный, только для чтения. Его поля перечислены выше | components/registries/type-editor.tsx |
| 110 | Built in. Customise it to rename it or give it fields | Встроенный. Настройте его, чтобы переименовать или добавить поля | components/registries/place-kinds.tsx |
| 111 | Built-in field group, read-only | Встроенная группа полей, только для чтения | components/registries/type-editor.tsx |
| 112 | Built-in types are customised first: use Customise to make an editable copy. | Встроенные типы сначала настраивают: нажмите «Настроить», чтобы создать копию, которую можно менять. | components/registries/field-sheet.tsx |
| 113 | Built-in types are shared by everyone on this server. Customise makes your account's own copy: your things of this type move to it, the built-in types below it come along, and then you can change its name, icon, capabilities and fields. | Встроенные типы общие для всех на этом сервере. «Настроить» создаёт собственную копию для вашего аккаунта: ваши вещи этого типа переходят на неё вместе с вложенными встроенными типами, после чего можно менять название, значок, свойства и поля. | components/registries/type-editor.tsx |
| 114 | Can carry warranties. | Может иметь гарантии. | components/registries/labels.ts |
| 115 | Can hold other things, like a box or a car. | Может содержать другие вещи, как коробка или машина. | components/registries/labels.ts |
| 116 | Can hold several values | Может содержать несколько значений | components/registries/field-sheet.tsx |
| 117 | Capabilities | Свойства | components/registries/type-editor.tsx |
| 118 | Change icon | Изменить значок | components/registries/icon-choice.tsx |
| 119 | Change kind | Изменить тип поля | components/registries/convert-field-sheet.household.tsx |
| 120 | Change the kind of {0} | Изменить тип поля: {0} | components/registries/convert-field-sheet.household.tsx |
| 121 | Choose an icon | Выбрать значок | components/registries/icon-choice.tsx |
| 122 | Consumable | Расходник | components/registries/labels.ts |
| 123 | Contact for {name} | Контакты: {name} | components/registries/contact-card.tsx |
| 124 | Contact saved | Контакты сохранены | components/registries/contact-card.tsx |
| 125 | Customise | Настроить | components/registries/place-kinds.tsx |
| 126 | Customise makes this account's own copy: every place of this kind uses it, and you can rename it and give it fields. | «Настроить» создаёт собственную копию для этого аккаунта: её используют все места этого типа, и вы можете переименовать её и добавить поля. | components/registries/place-kinds.tsx |
| 127 | Customised from the built-in type | Настроен на основе встроенного типа | components/registries/type-editor.tsx |
| 128 | Each owner's locations share one set of types and lists. | У локаций одного владельца общий набор типов и списков. | components/registries/account-switcher.tsx |
| 129 | Edit {0} | Изменить: {0} | components/registries/field-list.tsx |
| 130 | Edit {name} | Изменить: {name} | components/registries/registry-edit-sheet.tsx |
| 131 | Edit on {0} | Меняется в типе: {0} | components/registries/field-list.tsx |
| 132 | Every room or spot has a kind. Give your own kinds fields, like a shelf's width or an air filter's size, and every place of that kind can record them. | У каждой комнаты или места есть тип. Добавьте своим типам поля, например ширину полки или размер фильтра, и их можно будет заполнять у каждого места этого типа. | components/registries/place-kinds.tsx |
| 133 | Everything that points at <0>{from}</0> will point at the one you choose, and <1>{from}</1> goes away. Its history stays with the things. | Всё, что указывает на <0>{from}</0>, будет указывать на выбранную вами запись, а <1>{from}</1> исчезнет. История останется у вещей. | components/registries/merge-sheet.tsx |
| 134 | Expires on | Истекает | components/registries/labels.ts |
| 135 | Exports made before now still hold it. | В экспортах, созданных раньше, оно останется. | components/registries/convert-field-sheet.household.tsx |
| 136 | Field groups | Группы полей | components/registries/type-editor.tsx |
| 137 | Fields | Поля | components/registries/place-kinds.tsx |
| 138 | Fields to archive | Поля, которые уйдут в архив | components/registries/impact-preview.tsx |
| 139 | File | Файл | components/registries/labels.ts |
| 140 | From {from}, inherited | Из типа «{from}», унаследовано | components/registries/field-list.tsx |
| 141 | Fuel station | АЗС | components/registries/labels.ts |
| 142 | Give the field a label, like Screen size. | Введите название поля, например «Диагональ экрана». | components/registries/field-sheet.tsx |
| 143 | Give the kind a name, like Shelf or Bay. | Введите название типа, например «Полка» или «Ниша». | components/registries/place-kinds.tsx |
| 144 | Give the type a name, like Board game. | Введите название типа, например «Настольная игра». | components/registries/new-type-sheet.tsx |
| 145 | Has a Kept account | Есть аккаунт Kept | components/registries/registry-list.tsx |
| 146 | Has a reading that grows, like kilometres or hours. | Есть растущее показание, например километры или часы. | components/registries/labels.ts |
| 147 | Has an expiry date to be reminded about. | Есть дата окончания, о которой нужно напомнить. | components/registries/labels.ts |
| 148 | Icons | Значки | components/registries/icon-picker.tsx |
| 149 | Identity | Название и значок | components/registries/type-editor.tsx |
| 150 | Inherited | Унаследовано | components/registries/type-editor.tsx |
| 151 | Inside <0>{0}</0> | Внутри: <0>{0}</0> | components/registries/type-editor.tsx |
| 152 | It inherits the capabilities and fields of the type it sits inside. | Он наследует свойства и поля типа, в который вложен. | components/registries/new-type-sheet.tsx |
| 153 | Its fields show on every type that uses the group. | Его поля видны во всех типах, которые используют эту группу. | components/registries/type-editor.tsx |
| 154 | Its things move to the type you choose and take its fields; values the other type doesn't have are archived, not lost. Then <0>{name}</0> is gone. | Его вещи перейдут к типу, который вы выберете, и получат его поля; значения, которых у другого типа нет, уйдут в архив, а не потеряются. После этого <0>{name}</0> исчезнет. | components/registries/type-editor.tsx |
| 155 | Its values show to everyone who can see the thing, and history keeps them from now on. | Его значения увидят все, кто видит вещь, и с этого момента их будет хранить история. | components/registries/convert-field-sheet.household.tsx |
| 156 | Keep both | Оставить оба | components/registries/registry-list.tsx |
| 157 | Keep notes to 5,000 characters. | Заметки — не длиннее 5000 символов. | components/registries/contact-card.tsx |
| 158 | Keep the label to 80 characters. | Название поля — не длиннее 80 символов. | components/registries/field-sheet.tsx |
| 159 | Keep the name to {max} characters. | Название — не длиннее {max} символов. | components/registries/registry-edit-sheet.tsx |
| 160 | Keep the name to 80 characters. | Название — не длиннее 80 символов. | components/registries/new-type-sheet.tsx |
| 161 | Keep the phone number to 40 characters. | Номер телефона — не длиннее 40 символов. | components/registries/contact-card.tsx |
| 162 | Keep the unit short, like cm or W. | Единица должна быть короткой, например см или Вт. | components/registries/field-sheet.tsx |
| 163 | Kept apart and encrypted, and revealed only per its policy. Only you, the account owner, can make a field secret, and only now. | Хранится отдельно в зашифрованном виде и показывается только по своему правилу. Сделать поле секретным можете только вы, владелец аккаунта, и только сейчас. | components/registries/field-sheet.tsx |
| 164 | Key | Ключ | components/registries/field-sheet.tsx |
| 165 | Key <0>{0}</0>, {1} | Ключ <0>{0}</0>, {1} | components/registries/field-sheet.tsx |
| 166 | Like a MAC address for Wi-Fi and one for Ethernet. | Например, один MAC-адрес для Wi-Fi и один для Ethernet. | components/registries/field-sheet.tsx |
| 167 | List the choices, separated by commas. | Перечислите варианты через запятую. | components/registries/field-sheet.tsx |
| 168 | Loading icons | Загрузка значков | components/registries/icon-choice.tsx |
| 169 | Loading the type | Загрузка типа | components/registries/type-editor.tsx |
| 170 | Logo of {name} | Логотип: {name} | components/registries/brand-logo.household.tsx |
| 171 | Made {n} | Создано: {n} | components/registries/new-type-sheet.tsx |
| 172 | Make {0} plain? | Сделать обычным: {0}? | components/registries/convert-field-sheet.household.tsx |
| 173 | Make {0} secret? | Сделать секретным: {0}? | components/registries/convert-field-sheet.household.tsx |
| 174 | Make plain | Сделать обычным | components/registries/convert-field-sheet.household.tsx |
| 175 | Make secret | Сделать секретным | components/registries/convert-field-sheet.household.tsx |
| 176 | Make the kind | Создать тип места | components/registries/place-kinds.tsx |
| 177 | Make the type | Создать тип | components/registries/new-type-sheet.tsx |
| 178 | Merge {name} into {into}? | Объединить «{name}» с «{into}»? | components/registries/type-editor.tsx |
| 179 | Merge into {0} | Объединить с «{0}» | components/registries/registry-list.tsx |
| 180 | Merge into… | Объединить с… | components/registries/registry-list.tsx |
| 181 | Merged {name} into {into} | Объединено: {name} → {into} | components/registries/type-editor.tsx |
| 182 | Metered | Со счётчиком | components/registries/labels.ts |
| 183 | Money | Деньги | components/registries/labels.ts |
| 184 | Months as a whole number, like 24. | Целое число месяцев, например 24. | components/registries/registry-edit-sheet.tsx |
| 185 | Names are matched ignoring case, accents and Arabic letter forms, so it wasn't added twice. | Названия сравниваются без учёта регистра, диакритики и форм арабских букв, поэтому запись не добавлена второй раз. | components/registries/registry-list.tsx |
| 186 | New kind | Новый тип | components/registries/convert-field-sheet.household.tsx |
| 187 | New place kind | Новый тип места | components/registries/place-kinds.tsx |
| 188 | New type | Новый тип | components/registries/new-type-sheet.tsx |
| 189 | No contact details yet. | Контактов пока нет. | components/registries/contact-card.tsx |
| 190 | No field groups. | Групп полей нет. | components/registries/type-editor.tsx |
| 191 | No fields yet. Places of this kind have a name and what's in them. | Полей пока нет. У мест этого типа есть название и содержимое. | components/registries/place-kinds.tsx |
| 192 | No fields yet. Things of this type have the usual name, photo and place. | Полей пока нет. У вещей этого типа есть обычные название, фото и место. | components/registries/field-list.tsx |
| 193 | No icon matches. Try another word, like "box" or "tool". | Таких значков нет. Попробуйте другое слово, например «коробка» или «инструмент». | components/registries/icon-picker.tsx |
| 194 | No place kinds | Типов мест нет | components/registries/place-kinds.tsx |
| 195 | No things use it in the locations you can see. | В локациях, которые вы видите, его не использует ни одна вещь. | components/registries/impact-preview.tsx |
| 196 | No type matches. | Таких типов нет. | components/registries/type-tree.tsx |
| 197 | Not inside another type | Не вложен в другой тип | components/registries/type-editor.tsx |
| 198 | Nothing holds a value yet: only the field changes. | Значений пока нет: изменится только само поле. | components/registries/convert-field-sheet.household.tsx |
| 199 | Nothing yet | Пока ничего | components/registries/registry-page.tsx |
| 200 | Now: {0} | Сейчас: {0} | components/registries/convert-field-sheet.household.tsx |
| 201 | Off by default. When on, the assistant can use it to answer you. | По умолчанию выключено. Если включить, помощник сможет использовать это в ответах вам. | components/registries/secret-policy-sheet.tsx |
| 202 | Offered when you add a warranty for this brand. | Предлагается, когда вы добавляете гарантию для этого бренда. | components/registries/registry-edit-sheet.tsx |
| 203 | One choice | Один вариант | components/registries/labels.ts |
| 204 | One of a kind, with a serial number: always quantity 1. | Единственный экземпляр с серийным номером: количество всегда 1. | components/registries/labels.ts |
| 205 | Online shop | Интернет-магазин | components/registries/labels.ts |
| 206 | Only a type nothing uses can be deleted. To move its things to another type, merge it instead. | Удалить можно только тип, который ничем не используется. Чтобы перевести его вещи на другой тип, объедините его. | components/registries/type-editor.tsx |
| 207 | Only admins of every location that uses <0>{name}</0> see these, and never offline. | Это видят только администраторы всех локаций, где используется <0>{name}</0>, и никогда — офлайн. | components/registries/contact-card.tsx |
| 208 | Only something nothing uses can be deleted. Otherwise, merge it into another. | Удалить можно только то, что ничем не используется. Иначе объедините с другой записью. | components/registries/registry-list.tsx |
| 209 | Only the owner and admins add and change brands. | Бренды добавляют и меняют только владелец и администраторы. | components/registries/registry-list.tsx |
| 210 | Only the owner and admins change these. You can look them up here. | Менять это могут только владелец и администраторы. Здесь можно посмотреть. | components/registries/registry-list.tsx |
| 211 | Only the owner and admins change types. You can see how they're set up. | Типы меняют только владелец и администраторы. Вы можете посмотреть, как они устроены. | components/registries/type-editor.tsx |
| 212 | Only the owner of a location sets its secret policies. | Правила для секретов задаёт только владелец локации. | components/registries/secret-policy-sheet.tsx |
| 213 | Past history keeps that the value changed, but no longer the value. | В прошлой истории останется, что значение менялось, но не само значение. | components/registries/convert-field-sheet.household.tsx |
| 214 | person | человек | components/registries/labels.ts |
| 215 | Pick a field group | Выбрать группу полей | components/registries/type-editor.tsx |
| 216 | Pick a kind | Выберите тип | components/registries/place-kinds.tsx |
| 217 | Place kinds | Типы мест | components/registries/place-kinds.tsx |
| 218 | PNG, JPEG, WebP or SVG, up to 2 MB. | PNG, JPEG, WebP или SVG, до 2 МБ. | components/registries/brand-logo.household.tsx |
| 219 | Policy | Правило | components/registries/field-list.tsx |
| 220 | Policy {0} | Правило: {0} | components/registries/field-list.tsx |
| 221 | Policy saved | Правило сохранено | components/registries/secret-policy-sheet.tsx |
| 222 | Reload | Обновить | components/registries/type-editor.tsx |
| 223 | Remove the {gname} group | Убрать группу: {gname} | components/registries/type-editor.tsx |
| 224 | Remove the logo | Удалить логотип | components/registries/brand-logo.household.tsx |
| 225 | Remove the logo? | Удалить логотип? | components/registries/brand-logo.household.tsx |
| 226 | repeatable | несколько значений | components/registries/field-list.tsx |
| 227 | Replace the logo | Заменить логотип | components/registries/brand-logo.household.tsx |
| 228 | Restore {0} | Восстановить: {0} | components/registries/field-list.tsx |
| 229 | Reveal: owner and admins by default. AI: not allowed | Показ: по умолчанию владелец и администраторы. ИИ: запрещено | components/registries/field-list.tsx |
| 230 | Save changes to {name}? | Сохранить изменения: {name}? | components/registries/type-editor.tsx |
| 231 | Saved {n} | Сохранено: {n} | components/registries/registry-edit-sheet.tsx |
| 232 | Saving shows what it changes first: the things affected in each location, and the types below it. | Перед сохранением Kept покажет, что изменится: затронутые вещи в каждой локации и вложенные типы. | components/registries/type-editor.tsx |
| 233 | Search brands | Поиск брендов | components/registries/labels.ts |
| 234 | Search icons | Поиск значков | components/registries/icon-picker.tsx |
| 235 | Search icons: sofa, drill, box… | Поиск значков: диван, дрель, коробка… | components/registries/icon-picker.tsx |
| 236 | Search place kinds | Поиск типов мест | components/registries/place-kinds.tsx |
| 237 | Search tags | Поиск тегов | components/registries/labels.ts |
| 238 | Search types | Поиск типов | components/registries/type-tree.tsx |
| 239 | Search vendors | Поиск продавцов | components/registries/labels.ts |
| 240 | Secret | Секретное | components/registries/field-sheet.tsx |
| 241 | secret text | секретный текст | components/registries/field-list.tsx |
| 242 | Secret: | Секретное: | components/registries/field-list.tsx |
| 243 | Secrets are values Kept must be able to recover. Save the recovery kit on the status page, then make the field secret again. | Секреты — это значения, которые Kept должен уметь восстановить. Сохраните набор для восстановления на странице состояния, затем снова сделайте поле секретным. | components/registries/convert-field-sheet.household.tsx |
| 244 | Separate the choices with commas. | Разделяйте варианты запятыми. | components/registries/field-sheet.tsx |
| 245 | Separate the choices with commas. A value that isn't one of them goes to the notes. | Разделяйте варианты запятыми. Значение, которого среди них нет, уйдёт в заметки. | components/registries/convert-field-sheet.household.tsx |
| 246 | Serialized | С серийным номером | components/registries/labels.ts |
| 247 | Service centre | Сервисный центр | components/registries/labels.ts |
| 248 | Several choices | Несколько вариантов | components/registries/labels.ts |
| 249 | Shop or service | Магазин или сервис | components/registries/labels.ts |
| 250 | Shops and services are added here, or while you record a purchase. | Магазины и сервисы добавляются здесь или когда вы записываете покупку. | components/registries/registry-list.tsx |
| 251 | Shown next to the number, never converted: in, cm, W. | Показывается рядом с числом и не пересчитывается: дюйм, см, Вт. | components/registries/convert-field-sheet.household.tsx |
| 252 | Someone changed this {0} since you opened it. Close and open it again to see their change. | Эта запись ({0}) изменилась с тех пор, как вы её открыли. Закройте и откройте её снова, чтобы увидеть изменение. | components/registries/registry-edit-sheet.tsx |
| 253 | tag | тег | components/registries/labels.ts |
| 254 | Tags are labels you filter and search by, like "winter" or "kids". | Теги — это метки для фильтров и поиска, например «зима» или «дети». | components/registries/registry-list.tsx |
| 255 | Text | Текст | components/registries/labels.ts |
| 256 | That doesn't look like an email address. | Это не похоже на адрес почты. | components/registries/contact-card.tsx |
| 257 | That key is already a field of this type, one it inherits from, or one below it. Pick another key. | Поле с таким ключом уже есть у этого типа, у того, от которого он наследует, или у вложенного в него. Выберите другой ключ. | components/registries/field-sheet.tsx |
| 258 | That name is already in this list. Merge the two instead. | Такое название уже есть в этом списке. Лучше объедините их. | components/registries/registry-edit-sheet.tsx |
| 259 | That would give a field key twice: a group or parent already has a field this type defines. Remove the clash first. | Тогда один ключ поля встретится дважды: в группе или родителе уже есть поле, которое задаёт этот тип. Сначала уберите совпадение. | components/registries/type-editor.tsx |
| 260 | That would give the field “{clash}” twice: a group or parent already has it. Remove the clash first. | Тогда поле «{clash}» встретится дважды: оно уже есть в группе или родителе. Сначала уберите совпадение. | components/registries/type-editor.tsx |
| 261 | The assistant may read it | Помощник может его читать | components/registries/secret-policy-sheet.tsx |
| 262 | The brand's icon shows instead. | Вместо него будет показан значок бренда. | components/registries/brand-logo.household.tsx |
| 263 | The key and kind stay as they are. Changing a kind comes with a preview, later. | Ключ и тип поля не меняются. Изменение типа с предпросмотром — позже. | components/registries/field-sheet.tsx |
| 264 | The person who runs this server needs to save the recovery kit before secrets can be kept. Ask them, then make the field secret again. | Чтобы хранить секреты, тот, кто управляет этим сервером, должен сохранить набор для восстановления. Попросите его об этом, затем снова сделайте поле секретным. | components/registries/convert-field-sheet.household.tsx |
| 265 | There's already a kind with that name. | Тип с таким названием уже есть. | components/registries/place-kinds.tsx |
| 266 | These fields leave the type. Their values are archived on each thing, not deleted, and come back if the field does: | Эти поля уйдут из типа. Их значения сохранятся в архиве у каждой вещи, а не удалятся, и вернутся, если вернётся поле: | components/registries/impact-preview.tsx |
| 267 | These things change type: | Эти вещи сменят тип: | components/registries/type-editor.tsx |
| 268 | Things affected | Затронутые вещи | components/registries/impact-preview.tsx |
| 269 | Things by {name} | Вещи бренда: {name} | components/registries/registry-page.tsx |
| 270 | Things show here when a purchase from here is recorded for them. | Вещи появятся здесь, когда для них запишут покупку у этого продавца. | components/registries/registry-page.tsx |
| 271 | Things show here when you set their brand. | Вещи появятся здесь, когда вы укажете у них этот бренд. | components/registries/registry-page.tsx |
| 272 | Things show here when you set who they belong to, on the thing's page. | Вещи появятся здесь, когда вы укажете на странице вещи, кому она принадлежит. | components/registries/registry-page.tsx |
| 273 | This can't be undone. | Это нельзя отменить. | components/registries/convert-field-sheet.household.tsx |
| 274 | Top level | Верхний уровень | components/registries/new-type-sheet.tsx |
| 275 | Type {0} to confirm | Для подтверждения введите: {0} | components/registries/convert-field-sheet.household.tsx |
| 276 | Type a name first. | Сначала введите название. | components/registries/registry-list.tsx |
| 277 | Types below it, which inherit the change | Вложенные типы, которые унаследуют изменение | components/registries/impact-preview.tsx |
| 278 | Types, place kinds and lists here are shared by every location in <0>{0}</0>. | Типы, типы мест и списки здесь общие для всех локаций (<0>{0}</0>). | components/registries/account-switcher.tsx |
| 279 | Types, place kinds and lists here are shared by every location you own. | Типы, типы мест и списки здесь общие для всех ваших локаций. | components/registries/account-switcher.tsx |
