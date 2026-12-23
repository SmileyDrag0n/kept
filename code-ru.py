import re,sys
sys.stdout.reconfigure(encoding='utf8')
def rd(p): return open(p,encoding='utf8',newline='').read()
def wr(p,s): open(p,'w',encoding='utf8',newline='').write(s)
def once(s,a,b):
    assert s.count(a)==1,(s.count(a),a[:80]); return s.replace(a,b)
T=dict(l.split('|') for l in '''device|Устройство
furniture|Мебель
appliance|Бытовая техника
large_appliance|Крупная бытовая техника
small_appliance|Мелкая бытовая техника
electronics|Электроника
phone|Телефон
tablet|Планшет
computer|Компьютер
tv_display|Телевизор / экран
network_device|Сетевое устройство
camera|Камера
console|Игровая приставка
cable|Кабель
charger|Зарядное устройство / блок питания
tool|Инструмент
power_tool|Электроинструмент
box_bin|Коробка / контейнер
safe|Сейф
vehicle|Транспорт
car|Машина
motorbike|Мотоцикл
bicycle|Велосипед
generator|Генератор
safety_equipment|Средства безопасности
fire_extinguisher|Огнетушитель
first_aid_kit|Аптечка
smoke_detector|Датчик дыма
child_car_seat|Детское автокресло
valuables|Ценные вещи
collectible|Коллекционный предмет
consumables|Расходники
batteries|Батарейки
filters|Фильтры'''.split('\n'))
F=dict(l.split('|') for l in '''os|Операционная система
os_version|Версия системы
firmware|Прошивка
mac_address|MAC-адрес
linked_account|Связанный аккаунт или логин
material|Материал
dimensions|Размеры
imei|IMEI
imei_2|Второй IMEI
storage|Встроенная память
cpu|Процессор
ram|Оперативная память
licence_key|Лицензионный ключ
screen_size|Диагональ экрана
wifi_password|Пароль Wi-Fi
connector_a|Разъём A
connector_b|Разъём B
length|Длина
wattage|Мощность
connector|Разъём
voltage|Напряжение
battery_platform|Аккумулятор
combination|Кодовая комбинация
vin|VIN
plate|Госномер
frame_number|Номер рамы
appraisal_value|Оценочная стоимость
appraisal_date|Дата оценки
edition|Издание
condition_grade|Степень сохранности
provenance_notes|Заметки о происхождении
size|Типоразмер батареек
chemistry|Химический состав
fits|Подходит для'''.split('\n'))
p='packages/shared/src/builtin-names.ts'; s=rd(p); nl='\r\n' if '\r\n' in s else '\n'
i=s.index('BUILTIN_FIELD_NAMES_MORE:')
def add(part,names):
    used=set()
    def r(m):
        used.add(m[1]); return m[0]+f"    ru: '{names[m[1]]}',"+nl
    out=re.sub(r"^  (\w+): \{\r?\n(?:    (?:de|es|fr|it|pl): .*\r?\n){5}",r,part,flags=re.M)
    assert used==set(names),used^set(names); return out
s=add(s[:i],T)+add(s[i:],F)
s=once(s,f"  /** Optional until the Russian names land; English meanwhile. */{nl}  readonly ru?: string;","  readonly ru: string;")
wr(p,s)
p='packages/shared/src/builtin-names.test.ts'; s=rd(p)
s=once(s,"'pl', 'uk', 'vi', 'zh'] as const","'pl', 'ru', 'uk', 'vi', 'zh'] as const")
s=once(s,"Italian, Polish, Simplified Chinese","Italian, Polish, Russian, Simplified Chinese")
s=once(s,"    expect(builtinTypeName('furniture', 'uk')).toBe('Меблі');","    expect(builtinTypeName('furniture', 'ru')).toBe('Мебель');\n    expect(builtinFieldName('voltage', 'ru')).toBe('Напряжение');\n    expect(builtinTypeName('furniture', 'uk')).toBe('Меблі');".replace('\n',nl))
wr(p,s)
p='apps/web/src/i18n/catalogue-words.test.ts'; s=rd(p)
s=once(s,"    ['uk', 'Таблиця',","    ['ru', 'Таблица', 'Ссылка на инструкцию'],"+nl+"    ['uk', 'Таблиця',")
s=once(s,"'pl', 'uk', 'vi', 'zh'])(\n    'use the words".replace('\n',nl),"'pl', 'ru', 'uk', 'vi', 'zh'])(\n    'use the words".replace('\n',nl))
wr(p,s)

K={
'history':'истори|случилос|произош|что стало с|кто перемест|кто перенес|кто перелож|кто перестав|кто передвин|кто измен|кто поменя|кто добав|кто трога|когда$|в последний раз|в прошлый раз',
'documents':'чек$|чека$|чеку$|чеки$|чеков$|чеком$|чеке$|чеками$|квитанц|счет$|счета$|счет-фактур|накладная$|накладную$|накладной$|инструкци|руководств|документ|пдф',
'places':'стойка$|стойки$|стойку$|стойке$|стойкой$|комната$|комнаты$|комнату$|комнате$|комнатой$|комнат$|комнатах$|спальня$|спальни$|спальню$|спальне$|спальней$|ванная$|ванной$|ванную$|ванна$|ванну$|ванне$|кухня$|кухни$|кухню$|кухне$|кухней$|гостиная$|гостиной$|гостиную$|столовую$|в столовой$|кабинет|коридор|прихож|балкон|лоджи|чердак|подвал|погреб|кладовая$|кладовой$|кладовую$|кладовк|гараж|полка$|полки$|полку$|полке$|полкой$|полок$|полках$|полочк|ящик$|ящика$|ящику$|ящике$|ящиком$|ящики$|ящиков$|ящиках$|шкаф|стеллаж|комод$|комода$|комоде$|тумбочк|гардероб|мебел|зона$|зоны$|зону$|зоне$|зоной$|место$|места$|месте$|местом$|мест$|местах$|помещени|созда|фото$|фотограф|фотк|сфотограф|снимок|снимк|картинк|изображени|сканируй|отсканир|просканир|ссылк|прикреп|переимен|измени название|изменить название|смени название|в коробку$|в коробки$|порядок$|в своем порядке|упорядоч|отсортир|перемести вверх|перемести вниз|перемести выше|перемести ниже|передвинь выше|передвинь ниже|поверни$|поверните$|повернуть$|разверни$|развернуть$|переверни$|перевернуть$|на бок$|набок$|на боку$|вертикально$|горизонтально$|стоймя|габарит',
'schedules':'срок$|срока$|сроки$|сроков$|сроку$|сроком$|просроч|расписани|график$|графики$|графику$|графике$|напомн|напомин|обслуживани|ближайш|предстоящ|следующ|скоро$|вскоре|истека|истеч|заканчивается|закончится|нужно сделать|надо сделать|сделано$|выполн|готово$|отложи|отложен|откладыва|позже$|задач|задани|на этой неделе|на эту неделю|в этом месяце|на этот месяц|на следующей неделе',
'lending':'одолж|одалжива|взаймы|дал$|дала$|дали$|отдал|отдай|отдать$|выдал|забрал|забери|забрать$|у кого|кому$|кто взял|кто брал|взял у$|взяла у$|взяли у$|передал|передай|передать$|верни$|верните$|вернул|вернут|вернет$|возвращ|возврат|обратно$',
'warranties':'гаранти|рекламаци|претензи|обращени|страхов|ремонт|отремонт|почин|сломал|сломан|поломк|полома|разбит|разбил|неисправн|дефект|не работает|не включается',
'vehicles':'автомобил|авто$|моя машин|мою машин|моей машин|наша машин|нашу машин|нашей машин|на машине$|в машине$|у машины$|транспорт|мотоцикл|скутер|мопед|велосипед|байк$|в сервис$|в сервисе$|автосервис|техосмотр|техобслуживани|обслуживани|замена масла|замену масла|замены масла|заменил масло|заменила масло|заменили масло|поменял масло|поменяла масло|поменяли масло|моторное масло|моторного масла|шина$|шины$|шину$|шине$|шин$|покрышк|покрышек|шиномонтаж|зимнюю резину|летнюю резину|пробег|одометр|спидометр|километр|км$|миль$|топлив|бензин$|бензина$|бензином$|бензобак|дизел|солярк|заправ|полный бак|счетчик|показани|моточас|электроэнерг|киловатт|квт',
'tags':'тег|протег|хештег|хэштег|метка$|метки$|метку$|метке$|меткой$|меток$|метками$|ярлык|ярлычк',
'stock':'запас$|запаса$|запасы$|запасов$|запасом$|запасах$|припас|осталос|осталас|осталис|остался$|остаток|остатк|закончил|заканчива|кончил|кончае|израсход|расходник|расходн|использовал|использован|исчерп|больше нет$|больше не осталось|пополн|докуп|количеств',
}
p='apps/server/src/assistant/select.ts'; s=rd(p)
for k,v in K.items():
    a=s.index(f'  {k}: {{'); m=re.compile(r"^      uk: '",re.M).search(s,a)
    s=s[:m.start()]+f"      ru: '{v}',"+nl+s[m.start():]
s=once(s,"| 'pl' | 'uk' | 'vi' | 'zh';","| 'pl' | 'ru' | 'uk' | 'vi' | 'zh';")
s=once(s,"'pl', 'uk'], normalise, atStart)","'pl', 'ru', 'uk'], normalise, atStart)")
s=once(s,"метр(?:и|а|ів)?","метр(?:и|а|ів|ов)?")
s=once(s," * stem runs on: szafa$ is not szafran, naprawa$ not naprawdę, zapas$ not zapasowe. */",""" * stem runs on: szafa$ is not szafran, naprawa$ not naprawdę, zapas$ not zapasowe. Russian folds
 * ё as е and й as и, and takes the same `$` and spelled-out forms: графики$ is not графика, метка$
 * not метко. A bare машина is as often a washing machine, so a car's is мою машин or в машине. */""".replace('\n',nl))
wr(p,s)

pos='''Я одолжил дрель Луису|lend_thing
Одолжила стремянку Брюсу|lend_thing
Кому я дал камеру?|lend_thing
У кого стремянка?|lend_thing
Кто взял камеру?|lend_thing
Мы передали камеру Талии|lend_thing
Луис вернул стремянку|return_thing
Дрель вернули|return_thing
Что нужно сделать на этой неделе?|upcoming
Какое обслуживание просрочено?|upcoming
Напомни про фильтр|upcoming
Какой ближайший срок?|upcoming
Задача выполнена|complete_schedule
Отложи обслуживание котла на май|snooze_schedule
Где чек на телевизор?|find_documents
Нет чека на чайник|find_documents
Найди квитанцию|find_documents
Где инструкция к чайнику?|find_documents
Покажи документы на телевизор|find_documents
Счёт за чайник|find_documents
У телевизора гарантия на два года|add_warranty
Чайник ещё на гарантии?|add_warranty
Открой обращение по чайнику|open_claim
Чайник сломался|open_claim
Телевизор не работает, нужен ремонт|open_claim
Заправил машину: 40 литров|log_fuel
Залил бензин в авто|log_fuel
Пробег 52 300 км|log_reading
Показания счётчика электроэнергии|log_reading
Мотоцикл прошёл техосмотр|log_service
Поменяли шины на зимние|log_service
Поменял масло в машине|log_service
Закончились батарейки AA|adjust_stock
Сколько мыла осталось?|adjust_stock
Пополни запас мыла|adjust_stock
Использовали все фильтры|adjust_stock
Что случилось с чайником?|thing_history
Кто переместил вебкамеру?|thing_history
История телевизора|thing_history
Когда я купил чайник?|thing_history
Добавь полку в кабинете|create_place
Создай комнату|create_place
Что в спальне?|create_place
Шкаф в коридоре|create_place
Переименуй кабинет в офис|update_place
Измени порядок полок|update_place
Поверни Kallax на бок|update_place
Преврати ящики в коробки|turn_into_boxes
Добавь фото чека|attach_link
Поставь тег кемпинг на палатку|tag_things
Какие у нас теги?|list_tags
Сколько меток?|list_tags
// A Russian room with its size.
Добавь мастерскую 4 на 3|create_place
Добавь мастерскую 4 м на 3 м|create_place
Добавь мастерскую, 5 метров на 3|create_place
Мастерская 3,5 на 2,5|create_place
Мастерская 4х3|create_place'''
neg='''Где мой фотоаппарат?|create_place
Где спальный мешок?|create_place
Где кухонный нож?|create_place
Где столовая ложка?|create_place
Где комнатное растение?|create_place
Где сканер?|create_place
Где местный путеводитель?|create_place
Какого размера телевизор?|create_place
Где рулетка на 5 метров?|create_place
Кто включил обогреватель?|update_place
Где вертикальный пылесос?|update_place
Всё в порядке?|update_place
Где бумажные полотенца?|find_documents
Где стиральная машина?|log_fuel
Где автор этой книги?|log_fuel
Где бензопила?|log_fuel
Где газонокосилка?|log_fuel
Где сливочное масло?|log_service
Где чайный сервиз?|log_service
Где запасное колесо?|adjust_stock
Я оставила ключи на столе|adjust_stock
Где раскладной стол?|upcoming
Где графика к книге?|upcoming
Давно купил дрель|lend_thing
Где передатчик?|lend_thing
Где пульт дистанционного управления?|lend_thing
Где рекламная сумка?|open_claim'''
def rows(b): return ''.join('    '+(l if l.startswith('//') else "['%s', '%s'],"%tuple(l.split('|')))+nl for l in b.split('\n'))
p='apps/server/src/assistant/select.test.ts'; s=rd(p)
s=once(s,"    // Spanish, as it is asked."+nl,"    // Russian, inflected as it is asked."+nl+rows(pos)+"    // Spanish, as it is asked."+nl)
s=once(s,"    ['¿Dónde está el ordenador?', 'update_place'],"+nl,rows(neg)+"    ['¿Dónde está el ordenador?', 'update_place'],"+nl)
s=once(s,"  it('matches a Spanish stem at a word’s start, and a short word whole:","""  it('folds ё and й in Russian on both sides, whichever way a keyboard writes them', () => {
    expect(offered('Счет за чайник')).toContain('find_documents');
    expect(offered('Счётчик воды'.normalize('NFD'))).toContain('log_reading');
    expect(offered('Переименуй кабинет'.normalize('NFD'))).toContain('update_place');
  });

  it('matches a short Russian word whole: “метко” (aptly) is not “метка” (tag)', () => {
    expect(offered('Метко сказано')).toEqual(offered('Are you working?'));
  });

""".replace('\n',nl)+"  it('matches a Spanish stem at a word’s start, and a short word whole:")
wr(p,s)
