# Batch 24 review (src/map … src/routes)

Edit `tr-24.txt` (index|Russian), then `node .tmp/ru/tr2out.mjs 24 && node .tmp/ru/po.mjs merge 24`.

| # | English | Russian | File |
|---|---|---|---|
| 0 | Guitar | Гитара | map/labels.ts |
| 1 | Headphones | Наушники | map/labels.ts |
| 2 | Headset | Гарнитура | map/labels.ts |
| 3 | Higher | Выше | map/height.tsx |
| 4 | Hooks | Крючки | map/labels.ts |
| 5 | Inside, {n} | Внутри, {n} | map/card.tsx |
| 6 | Keyboard | Клавиатура | map/labels.ts |
| 7 | Kitchen and laundry | Кухня и стирка | map/labels.ts |
| 8 | Kitchen counter | Кухонная столешница | map/labels.ts |
| 9 | Kitchen island | Кухонный остров | map/labels.ts |
| 10 | Label of this place | Этикетка этого места | map/card.tsx |
| 11 | Label of this thing | Этикетка этой вещи | map/card.tsx |
| 12 | Laptop | Ноутбук | map/labels.ts |
| 13 | Lent to {who} | Одолжено: {who} | map/card.tsx |
| 14 | Lent to {who}, back by {back} | Одолжено: {who}, вернуть до {back} | map/card.tsx |
| 15 | Less | Свернуть | map/card.tsx |
| 16 | Levels | Уровни | map/size.tsx |
| 17 | Long planter | Длинное кашпо | map/labels.ts |
| 18 | Lower | Ниже | map/height.tsx |
| 19 | Map arranged | План упорядочен | map/map-view.tsx |
| 20 | Map of {name} | План: {name} | map/map-view.tsx |
| 21 | Metal shelf | Металлический стеллаж | map/labels.ts |
| 22 | Microwave | Микроволновка | map/labels.ts |
| 23 | Mini PC | Мини-ПК | map/labels.ts |
| 24 | Missing a shape? <0>Request it</0>, or browse the <1>shape library</1>. | Нет нужной фигуры? <0>Предложите её</0> или посмотрите <1>библиотеку фигур</1>. | map/shapes.tsx |
| 25 | Monitor | Монитор | map/labels.ts |
| 26 | Monitor arm | Кронштейн для монитора | map/labels.ts |
| 27 | Mouse | Мышь | map/labels.ts |
| 28 | Moved {room} down. | Комната «{room}» сдвинута вниз. | map/map-view.tsx |
| 29 | Moved {room} left. | Комната «{room}» сдвинута влево. | map/map-view.tsx |
| 30 | Moved {room} right. | Комната «{room}» сдвинута вправо. | map/map-view.tsx |
| 31 | Moved {room} up. | Комната «{room}» сдвинута вверх. | map/map-view.tsx |
| 32 | Moving box | Коробка для переезда | map/labels.ts |
| 33 | NAS | NAS | map/labels.ts |
| 34 | Needs attention | Требует внимания | map/whats-in.tsx |
| 35 | Network switch | Сетевой коммутатор | map/labels.ts |
| 36 | No monitor in {roomName} is free. | В комнате «{roomName}» нет свободных мониторов. | map/put-on.tsx |
| 37 | No photo yet | Фото пока нет | map/card.tsx |
| 38 | No shape matches “{query}”. Try Small thing or Small device, and give it a name that says what it is. | По запросу «{query}» фигур нет. Попробуйте «Мелкая вещь» или «Мелкое устройство» и дайте название, по которому понятно, что это. | map/shapes.tsx |
| 39 | Not on a floor | Без этажа | map/map-view.tsx |
| 40 | Not on the map yet | Ещё не на плане | map/put-on.tsx |
| 41 | Nothing else in {roomName} can carry it. | В комнате «{roomName}» больше не на что поставить. | map/put-on.tsx |
| 42 | Nothing here yet. | Здесь пока ничего нет. | map/whats-in.tsx |
| 43 | Nothing here. | Здесь ничего нет. | map/whats-in.tsx |
| 44 | Nothing in {roomName} can carry it. Put a desk, a shelf or a monitor on the map first. | В комнате «{roomName}» не на что поставить. Сначала разместите на плане стол, полку или монитор. | map/put-on.tsx |
| 45 | Nothing in it yet. | Внутри пока ничего нет. | map/card.tsx |
| 46 | Nothing is added. The plan is deleted. | Ничего не добавится. План этажа удалится. | map/map-view.tsx |
| 47 | Nothing matches. | Ничего не найдено. | map/card.tsx |
| 48 | On {0} | Стоит на «{0}» | map/put-on.tsx |
| 49 | on {host} | на «{host}» | map/card.tsx |
| 50 | On it | Сверху | map/card.tsx |
| 51 | On it now: {onNow} | Сейчас сверху: {onNow} | map/put-on.tsx |
| 52 | on it: {x} | сверху: {x} | map/map-view.tsx |
| 53 | On the map | На плане | map/put-on.tsx |
| 54 | On the wall, {hangs} m up | На стене, высота {hangs} м | map/card.tsx |
| 55 | On the wall, {hangs} up | На стене, высота {hangs} | map/card.tsx |
| 56 | [map: go into the room] Open | Открыть | map/card.tsx |
| 57 | Open the map of <0>{name}</0> | Открыть план: <0>{name}</0> | map/map-view.tsx |
| 58 | Open the place | Открыть место | map/card.tsx |
| 59 | Oven | Духовка | map/labels.ts |
| 60 | Patch panel | Патч-панель | map/labels.ts |
| 61 | [map shape] Phone | Телефон | map/labels.ts |
| 62 | Photograph this room | Сфотографировать эту комнату | map/card.tsx |
| 63 | Pick a shape | Выбрать фигуру | map/shapes.tsx |
| 64 | Pick what goes on it | Выберите, что поставить | map/put-on.tsx |
| 65 | Picture or mirror | Картина или зеркало | map/labels.ts |
| 66 | Placed by Kept from room photos: move them where they stand. | Размещено Kept по фото комнат: передвиньте туда, где всё стоит на самом деле. | map/map-view.tsx |
| 67 | Places on this level | Места на этом уровне | map/map-view.tsx |
| 68 | Plan | План | map/map-view.tsx |
| 69 | Plant | Растение | map/labels.ts |
| 70 | Planter | Кашпо | map/labels.ts |
| 71 | Plants and outdoor | Растения и улица | map/labels.ts |
| 72 | Plastic chair | Пластиковый стул | map/labels.ts |
| 73 | Portable speaker | Портативная колонка | map/labels.ts |
| 74 | Power strip | Удлинитель | map/labels.ts |
| 75 | Printer | Принтер | map/labels.ts |
| 76 | Put {0} on… | Куда поставить «{0}» | map/put-on.tsx |
| 77 | Put on the map | Разместить на плане | map/card.tsx |
| 78 | Put on… | Поставить на… | map/card.tsx |
| 79 | QR label for {printed} | QR-этикетка: {printed} | map/card.tsx |
| 80 | Raspberry Pi or SBC | Raspberry Pi или другой одноплатник | map/labels.ts |
| 81 | Room {n} | Комната {n} | map/map-view.tsx |
| 82 | Room 1 | Комната 1 | map/map-view.tsx |
| 83 | Rooms can’t overlap. | Комнаты не могут пересекаться. | map/card.tsx |
| 84 | Rooms can’t overlap. Draw on empty ground. | Комнаты не могут пересекаться. Рисуйте на пустом месте. | map/map-view.tsx |
| 85 | Router | Роутер | map/labels.ts |
| 86 | Satellite dish | Спутниковая тарелка | map/labels.ts |
| 87 | Serial | Серийный номер | map/card.tsx |
| 88 | Server rack 24U | Серверная стойка 24U | map/labels.ts |
| 89 | Server rack 42U | Серверная стойка 42U | map/labels.ts |
| 90 | Shape for {name} | Фигура для: {name} | map/shapes.tsx |
| 91 | Shape: {shape} | Фигура: {shape} | map/shapes.tsx |
| 92 | Shape: {shape}, a guess | Фигура: {shape}, предположение | map/shapes.tsx |
| 93 | Shape: {shape}, from its name | Фигура: {shape}, по названию | map/shapes.tsx |
| 94 | Shape: {shape}, from its type | Фигура: {shape}, по типу | map/shapes.tsx |
| 95 | Shapes | Фигуры | map/shapes.tsx |
| 96 | [how many shelves] Shelves | Полки | map/size.tsx |
| 97 | Show {0} more | Показать ещё {0} | map/whats-in.tsx |
| 98 | Show fewer | Показать меньше | map/whats-in.tsx |
| 99 | Show the plan | Показать план этажа | map/map-view.tsx |
| 100 | Show the whole floor | Показать весь этаж | map/map-view.tsx |
| 101 | Sink counter | Столешница с раковиной | map/labels.ts |
| 102 | Small device | Мелкое устройство | map/labels.ts |
| 103 | Small thing | Мелкая вещь | map/labels.ts |
| 104 | Smart speaker | Умная колонка | map/labels.ts |
| 105 | Sofa | Диван | map/labels.ts |
| 106 | someone | кто-то | map/card.tsx |
| 107 | Someone arranged this map since you opened it | Кто-то изменил этот план, пока он был у вас открыт | map/map-view.tsx |
| 108 | Someone arranged this map since you started. Load it again; your rooms stay to add. | Кто-то изменил этот план, пока вы работали. Загрузите его снова; ваши комнаты останутся в очереди на добавление. | map/map-view.tsx |
| 109 | Someone else added or discarded this plan. | Кто-то другой уже добавил или отбросил этот план этажа. | map/map-view.tsx |
| 110 | Soundbar | Саундбар | map/labels.ts |
| 111 | Stairs | Лестница | map/labels.ts |
| 112 | Stairs and areas | Лестницы и зоны | map/labels.ts |
| 113 | Stairwell | Лестничный проём | map/labels.ts |
| 114 | Stick vacuum | Вертикальный пылесос | map/labels.ts |
| 115 | Storage | Хранение | map/labels.ts |
| 116 | Storage box | Коробка для хранения | map/labels.ts |
| 117 | Succulent | Суккулент | map/labels.ts |
| 118 | Table lamp | Настольная лампа | map/labels.ts |
| 119 | Tablet | Планшет | map/labels.ts |
| 120 | Take off | Снять | map/put-on.tsx |
| 121 | Take off the map | Убрать с плана | map/card.tsx |
| 122 | Tall bookcase | Высокий книжный шкаф | map/labels.ts |
| 123 | Tall plant | Высокое растение | map/labels.ts |
| 124 | Tall speaker | Напольная колонка | map/labels.ts |
| 125 | The map draws a location’s floors, the rooms on them and what stands in each room. | На плане — этажи локации, комнаты на них и то, что стоит в каждой комнате. | map/map-view.tsx |
| 126 | The map goes back to how it was. Rooms and floors you added stay in Kept. | План вернётся к прежнему виду. Добавленные комнаты и этажи останутся в Kept. | map/map-view.tsx |
| 127 | The map lists the first {0} things; search the location for the rest. | План показывает первые вещи ({0}); остальные ищите поиском по локации. | map/whats-in.tsx |
| 128 | Things to add on it | Что можно поставить сюда | map/put-on.tsx |
| 129 | This browser can’t draw the map. The list below has everything on it. | Этот браузер не может нарисовать план. В списке ниже есть всё, что на нём. | map/map-view.tsx |
| 130 | Throw away | Отбросить | map/map-view.tsx |
| 131 | Throw away these changes? | Отбросить эти изменения? | map/map-view.tsx |
| 132 | Tiles | Плитка | map/labels.ts |
| 133 | Tool cart | Тележка для инструментов | map/labels.ts |
| 134 | Tools | Инструменты | map/labels.ts |
| 135 | Turn on its side | Положить на бок | map/size.tsx |
| 136 | Turn the rooms | Повернуть комнаты | map/map-view.tsx |
| 137 | TV | Телевизор | map/labels.ts |
| 138 | TV stand | Тумба под телевизор | map/labels.ts |
| 139 | [map: go up a floor] Up to {0} | Вверх: {0} | map/card.tsx |
| 140 | UPS | ИБП | map/labels.ts |
| 141 | View | Вид | map/map-view.tsx |
| 142 | Wall cabinet | Навесной шкаф | map/labels.ts |
| 143 | Wall clock | Настенные часы | map/labels.ts |
| 144 | Wall guitar | Гитара на стене | map/labels.ts |
| 145 | Wall rack 12U | Настенная стойка 12U | map/labels.ts |
| 146 | Wall rack 6U | Настенная стойка 6U | map/labels.ts |
| 147 | Wall shelf | Настенная полка | map/labels.ts |
| 148 | Wall TV | Телевизор на стене | map/labels.ts |
| 149 | Wardrobe | Платяной шкаф | map/labels.ts |
| 150 | Washing machine | Стиральная машина | map/labels.ts |
| 151 | Water purifier | Очиститель воды | map/labels.ts |
| 152 | Water tank | Бак для воды | map/labels.ts |
| 153 | Watering can | Лейка | map/labels.ts |
| 154 | Webcam | Веб-камера | map/labels.ts |
| 155 | What can carry it | На что можно поставить | map/put-on.tsx |
| 156 | What’s here, {0} | Что здесь, {0} | map/card.tsx |
| 157 | What’s in {name} | Что внутри: {name} | map/whats-in.tsx |
| 158 | Where you are on the map | Где вы на плане | map/map-view.tsx |
| 159 | Wood | Дерево | map/labels.ts |
| 160 | Workbench | Верстак | map/labels.ts |
| 161 | <0>{room}</0> is… | Размер: <0>{room}</0> | map/floor-plan/panel.tsx |
| 162 | A floor plan is ready to check. | План этажа готов к проверке. | map/floor-plan/notices.tsx |
| 163 | A new floor | Новый этаж | map/floor-plan/panel.tsx |
| 164 | A photo, a screenshot or a PDF of a plan. Kept reads the rooms and their sizes; you check them before anything is added. | Фото, скриншот или PDF плана этажа. Kept прочитает комнаты и их размеры; вы проверите их до добавления. | map/floor-plan/start-sheet.tsx |
| 165 | Add {room} | Добавить: {room} | map/floor-plan/panel.tsx |
| 166 | Already on the map. | Уже на плане. | map/floor-plan/panel.tsx |
| 167 | Check it | Проверить | map/floor-plan/notices.tsx |
| 168 | Choose a file | Выбрать файл | map/floor-plan/start-sheet.tsx |
| 169 | Couldn’t read this plan. | Не удалось прочитать этот план этажа. | map/floor-plan/notices.tsx |
| 170 | Depth (m) | Глубина (м) | map/floor-plan/panel.tsx |
| 171 | Draw rooms yourself | Нарисовать комнаты вручную | map/floor-plan/notices.tsx |
| 172 | For a PDF, try a screenshot of the plan. | Если это PDF, попробуйте скриншот плана этажа. | map/floor-plan/notices.tsx |
| 173 | Garden | Сад | map/floor-plan/panel.tsx |
| 174 | Keep the plan with <0>{location}</0> | Сохранить план этажа в локации <0>{location}</0> | map/floor-plan/panel.tsx |
| 175 | Kept read the first 60 rooms. Add the rest by drawing. | Kept прочитал первые 60 комнат. Остальные нарисуйте сами. | map/floor-plan/panel.tsx |
| 176 | Kept sends the plan, without its location data, to <0>{name}</0>. It is deleted when you finish, unless you keep it. | Kept отправляет план этажа без данных о местоположении сюда: <0>{name}</0>. Когда вы закончите, он удалится, если вы не решите его сохранить. | map/floor-plan/start-sheet.tsx |
| 177 | Make a new room | Создать новую комнату | map/floor-plan/panel.tsx |
| 178 | Name unclear on the plan. | Название на плане этажа неразборчиво. | map/floor-plan/panel.tsx |
| 179 | No rooms found on this plan. | На этом плане этажа не найдено комнат. | map/floor-plan/notices.tsx |
| 180 | No rooms on the map yet | На плане пока нет комнат | map/floor-plan/notices.tsx |
| 181 | No sizes on the plan: these are a guess | На плане этажа нет размеров: эти примерные | map/floor-plan/panel.tsx |
| 182 | Not a rectangle: drawn as its largest part. | Не прямоугольник: нарисована самая большая часть. | map/floor-plan/panel.tsx |
| 183 | Only the first page is read. | Читается только первая страница. | map/floor-plan/start-sheet.tsx |
| 184 | Read the plan | Прочитать план этажа | map/floor-plan/start-sheet.tsx |
| 185 | Reading the plan… | Чтение плана этажа… | map/floor-plan/notices.tsx |
| 186 | Rescale | Изменить масштаб | map/floor-plan/panel.tsx |
| 187 | Rooms from the plan | Комнаты с плана этажа | map/floor-plan/panel.tsx |
| 188 | Scale from {room}’s size | Масштаб по размеру комнаты «{room}» | map/floor-plan/panel.tsx |
| 189 | Scale from the doors, taken as {door} wide: check one room | Масштаб по дверям, ширина принята за {door}: проверьте одну комнату | map/floor-plan/panel.tsx |
| 190 | Scale from the doors, taken as 80 cm wide: check one room | Масштаб по дверям, ширина принята за 80 см: проверьте одну комнату | map/floor-plan/panel.tsx |
| 191 | Scale from the plan’s scale bar | Масштаб по масштабной линейке плана этажа | map/floor-plan/panel.tsx |
| 192 | Set a room’s size | Задать размер комнаты | map/floor-plan/panel.tsx |
| 193 | Sizes from the plan: {n} of {m} rooms agree | Размеры с плана этажа: сходятся у {n} из {m} комнат | map/floor-plan/panel.tsx |
| 194 | Start from a floor plan | Начать с плана этажа | map/floor-plan/notices.tsx |
| 195 | Start from a floor plan, or draw the rooms yourself. | Начните с плана этажа или нарисуйте комнаты вручную. | map/floor-plan/notices.tsx |
| 196 | Terrace | Терраса | map/floor-plan/panel.tsx |
| 197 | The plan says <0>{size}</0>. | На плане этажа указано <0>{size}</0>. | map/floor-plan/panel.tsx |
| 198 | The plan you chose | Выбранный план этажа | map/floor-plan/start-sheet.tsx |
| 199 | This doesn’t look like a floor plan. | Это не похоже на план этажа. | map/floor-plan/notices.tsx |
| 200 | Turn the plan a quarter turn | Повернуть план этажа на четверть оборота | map/floor-plan/start-sheet.tsx |
| 201 | Under {smallest}: too small for the map. | Меньше {smallest}: слишком мало для плана. | map/floor-plan/panel.tsx |
| 202 | Under 50 cm: too small for the map. | Меньше 50 см: слишком мало для плана. | map/floor-plan/panel.tsx |
| 203 | Up to ~{tokens} tokens | До ~{tokens} токенов | map/floor-plan/start-sheet.tsx |
| 204 | Use a sample floor plan | Взять пример плана этажа | map/floor-plan/start-sheet.tsx |
| 205 | Uses your <0>{existing}</0> | Это ваша комната <0>{existing}</0> | map/floor-plan/panel.tsx |
| 206 | Width (m) | Ширина (м) | map/floor-plan/panel.tsx |
| 207 | You can leave; the plan waits on the map. | Можно уйти: план этажа подождёт в разделе «План». | map/floor-plan/notices.tsx |
| 208 | {0, plural, one {# capture} other {# captures}} | {0, plural, one {# добавление} few {# добавления} many {# добавлений} other {# добавления}} | offline/provider.tsx |
| 209 | {0, plural, one {# other change goes too.} other {# other changes go too.}} | {0, plural, one {Удалится и ещё # изменение.} few {Удалятся и ещё # изменения.} many {Удалятся и ещё # изменений.} other {Удалится и ещё # изменения.}} | offline/provider.tsx |
| 210 | {captures} and {photos} were taken on this phone by someone who has signed out. They can't go to your account, so they will be deleted. | На этом телефоне остались {captures} и {photos} человека, который уже вышел из аккаунта. В ваш аккаунт их не перенести, поэтому они удалятся. | offline/provider.tsx |
| 211 | Captures from another account are on this phone | На этом телефоне есть добавления из другого аккаунта | offline/provider.tsx |
| 212 | Delete them | Удалить их | offline/provider.tsx |
| 213 | Sign out instead | Лучше выйти | offline/provider.tsx |
| 214 | A new version is ready | Готова новая версия | pwa/update-prompt.tsx |
| 215 | Barcode scanner | Сканер штрихкодов | pwa/diagnostics.tsx |
| 216 | Camera | Камера | pwa/diagnostics.tsx |
| 217 | Camera, offline capture and install need HTTPS. | Для камеры, добавления офлайн и установки нужен HTTPS. | pwa/insecure-banner.tsx |
| 218 | Checks what this phone or browser can do: the camera, offline support, storage and install. Nothing is sent; you copy the report yourself. The camera check asks for permission. | Проверяет, что умеет этот телефон или браузер: камера, работа офлайн, хранилище и установка. Никуда ничего не отправляется: отчёт вы копируете сами. Для проверки камеры нужно разрешение. | pwa/diagnostics.tsx |
| 219 | Copy report | Скопировать отчёт | pwa/diagnostics.tsx |
| 220 | Diagnostics results | Результаты диагностики | pwa/diagnostics.tsx |
| 221 | Dictation (the mic) | Диктовка (микрофон) | pwa/diagnostics.tsx |
| 222 | Doesn't work | Не работает | pwa/diagnostics.tsx |
| 223 | For information | Для сведения | pwa/diagnostics.tsx |
| 224 | iPhone photos (HEIC) | Фото с iPhone (HEIC) | pwa/diagnostics.tsx |
| 225 | Location permission | Доступ к местоположению | pwa/diagnostics.tsx |
| 226 | Offline support (service worker) | Работа офлайн (service worker) | pwa/diagnostics.tsx |
| 227 | Opened as the installed app | Открыто как установленное приложение | pwa/diagnostics.tsx |
| 228 | Print page sizes | Размеры страниц для печати | pwa/diagnostics.tsx |
| 229 | Run the checks | Запустить проверку | pwa/diagnostics.tsx |
| 230 | Run the checks again | Запустить проверку снова | pwa/diagnostics.tsx |
| 231 | Saving on this device | Сохранение на этом устройстве | pwa/diagnostics.tsx |
| 232 | Secure connection (HTTPS) | Защищённое соединение (HTTPS) | pwa/diagnostics.tsx |
| 233 | Storage kept by the phone | Постоянное хранилище | pwa/diagnostics.tsx |
| 234 | Works | Работает | pwa/diagnostics.tsx |
| 235 | {inviter} invites you to | {inviter} приглашает вас в локацию | routes/invite.tsx |
| 236 | {name} asks for two-factor. You can join now; it stays hidden until you add a passkey or an authenticator app. | {name}: нужна двухфакторная аутентификация. Присоединиться можно сейчас, но локация будет скрыта, пока вы не добавите ключ доступа или приложение-аутентификатор. | routes/invite.tsx |
| 237 | {role} until {until} | {role} до {until} | routes/invite.tsx |
| 238 | 6 characters, printed as <0>KEPT SETUP CODE: K7Q-2M9</0>. The dash is optional; case doesn't matter. | 6 символов, в журнале это выглядит так: <0>KEPT SETUP CODE: K7Q-2M9</0>. Дефис необязателен, регистр не важен. | routes/setup.tsx |
| 239 | Add one in Sign-in and security | Добавьте в разделе «Вход и безопасность» | routes/invite.tsx |
| 240 | AI and barcode lookup can be connected later, from Settings. Kept works without them. | ИИ и поиск по штрихкоду можно подключить позже в настройках. Kept работает и без них. | routes/setup.tsx |
| 241 | Archive or delete this home. | Архивировать или удалить этот дом. | routes/gallery.tsx |
| 242 | Ask the person who shared it for a new one. | Попросите новую у того, кто ею поделился. | routes/s.$token.tsx |
| 243 | British pound | Фунт стерлингов | routes/gallery.tsx |
| 244 | Buttons | Кнопки | routes/gallery.tsx |
| 245 | Cables | Кабели | routes/gallery.tsx |
| 246 | Canadian dollar | Канадский доллар | routes/gallery.tsx |
| 247 | Cards and tabs | Карточки и вкладки | routes/gallery.tsx |
| 248 | Colour tokens | Цветовые токены | routes/gallery.tsx |
| 249 | Cordless drill | Аккумуляторная дрель | routes/gallery.tsx |
| 250 | Cordless drill with two batteries and the long charger | Аккумуляторная дрель с двумя батареями и длинной зарядкой | routes/gallery.tsx |
| 251 | Couldn't open this invite | Не удалось открыть это приглашение | routes/invite.tsx |
| 252 | Couldn't open this link | Не удалось открыть эту ссылку | routes/s.$token.tsx |
| 253 | Create account and join | Создать аккаунт и присоединиться | routes/invite.tsx |
| 254 | Create an account and join | Создать аккаунт и присоединиться | routes/invite.tsx |
| 255 | Create the first account | Создайте первый аккаунт | routes/setup.tsx |
| 256 | Danger zone | Опасная зона | routes/gallery.tsx |
| 257 | Design system | Дизайн-система | routes/gallery.tsx |
| 258 | Dialog, confirm and toast | Диалог, подтверждение и всплывающее сообщение | routes/gallery.tsx |
| 259 | e.g. Cordless drill | например, аккумуляторная дрель | routes/gallery.tsx |
| 260 | Egyptian pound | Египетский фунт | routes/gallery.tsx |
| 261 | Email me when something is due | Присылать письмо, когда подходит срок | routes/gallery.tsx |
| 262 | Enter an email address, like name@example.com. | Введите адрес почты, например name@example.com. | routes/gallery.tsx |
| 263 | Enter the setup code | Введите код настройки | routes/setup.tsx |
| 264 | Enter your name. | Введите ваше имя. | routes/invite.tsx |
| 265 | Euro | Евро | routes/gallery.tsx |
| 266 | Every control Kept's screens are built from, on React Aria. Switch the theme and the language above: everything here should mirror cleanly. | Все элементы, из которых собраны экраны Kept, на React Aria. Переключите тему и язык вверху: всё здесь должно правильно отражаться зеркально. | routes/gallery.tsx |
| 267 | Finish setup | Завершить настройку | routes/setup.tsx |
| 268 | First account | Первый аккаунт | routes/setup.tsx |
| 269 | Garage › Wall shelf › Blue bin | Гараж › Настенная полка › Синий контейнер | routes/gallery.tsx |
| 270 | Go to Kept | Перейти в Kept | routes/invite.tsx |
| 271 | How should this Kept work? | Как должен работать этот Kept? | routes/setup.tsx |
| 272 | I have an account: sign in | У меня есть аккаунт: войти | routes/invite.tsx |
| 273 | ID chip and status | Чип ID и статус | routes/gallery.tsx |
| 274 | In a sentence: the drill <0/> is on the tool wall. | В предложении: дрель <0/> висит на стене с инструментами. | routes/gallery.tsx |
| 275 | Instance options | Настройки сервера | routes/setup.tsx |
| 276 | It was used, revoked, or it's more than 7 days old. Ask the person who sent it for a new one. | Оно использовано, отозвано или старше 7 дней. Попросите новое у того, кто его прислал. | routes/invite.tsx |
| 277 | Join {name} | Присоединиться: {name} | routes/invite.tsx |
| 278 | Join with <0>{oidcName}</0> | Присоединиться через <0>{oidcName}</0> | routes/invite.tsx |
| 279 | Join with Google | Присоединиться через Google | routes/invite.tsx |
