from verso.ru.dsl import (Gender, Month, RecordDefaults, birth, birth_month, birth_records, page,
                          person)
from verso.ru.dsl.statuses import (PEASANT_FEMALE, PEASANT_MAIDEN, PEASANT_MALE, PEASANT_SON,
                                   PEASANT_SPOUSE, PEASANT_WIFE, PEASANT_ZHONKA, SOLDIER,
                                   SOLDIER_LEGAL_WIFE, UNTER_OFFICER)

# ai: Метрическая книга Покровской церкви с. Димитриевы Горы за 1912 г.,
# ai: часть первая «О родившихся». ГАВО ф.590 оп.12 д.199, лл. 36об–60об.
# ai:
# ai: Прочитано на ОБЕ фамилии — Кикев/Кекев и Земсков. Семь записей, где Кекев
# ai: родитель — больше, чем в любом другом прочитанном году; Земсковых нет.
# ai:
# ai: Фолиация альбома 1912 г. проверена по самим страницам и совпадает с именами
# ai: файлов (в отличие от 1913 г., см. ARCHIVES.md). Вложенные посторонние листы:
# ai: лл. 37, 38, 44, 49, 51 — советские справки 1920-х–30-х гг.; из-за л. 37 разворот
# ai: л. 36об смотрит на л. 39, а из-за л. 44 разворот л. 43об — на л. 45.
# ai:
# ai: Proofread by the owner on the review page (server); carried back 10.12.2026.
# ai: Заметки `#` над записями — перекрёстные ссылки первого чтения, убранные вычиткой; возвращены по слову
# ai: владельца 10.12.2026.

DEFAULTS = RecordDefaults(residence="Дмитриевы Горы", status_male=PEASANT_MALE,
                          status_female=PEASANT_FEMALE, status_mother=PEASANT_FEMALE)

dmitrievy_gory_births_1912 = birth_records(
    "ГАВО", "590", "12", "199", "Дмитриевы Горы", "Покровская",
    1912,
    *page("40об",
          *birth_month(Month.FEBRUARY,
                       # ai: возвращено 10.12.2026 из комментария первого чтения (убран вычиткой 96bb52191): третье
                       # ai: независимое подтверждение пары: «Марія Васильева» стоит женой Евфимия и здесь, и в 1913 г.
                       # ai: (л. 96об), и в 1918 г. (л. 262об) — «Марія Антоніева» записи 1916 г. остаётся единственным
                       # ai: выпадающим чтением
                       birth(11, Gender.FEMALE, 19, 20,
                             child=person("Клавдія"),
                             father=person("Евфимій", "Ивановъ", last_name_orig="Кекевъ", status=SOLDIER, comment="запасный солдат"),
                             mother=person("Марія", "Васильева", status=PEASANT_WIFE),
                             god_parent1=person("Косма", "Петровъ", last_name_orig="Хохловъ", status=UNTER_OFFICER, comment="старший унтер-офицер"),
                             god_parent2=person("Марія", "Евфиміева", last_name_orig="Макарова", status="жена волостного писаря")),
                       ),
          ),
    *page("43об",
          *birth_month(Month.APRIL,
                       # ai: отец — тот Иоанн Михайлов, что пять раз поручитель в 1914 г. и ещё раз в 1916 г.; здесь он
                       # ai: впервые в своей записи. Восприемник Николай Дмитриев — четвёртый брат к Александру, Петру и
                       # ai: Феодору Дмитриевым. Восприемники на л. 45 (из-за вложенного л. 44 разворот смещён)
                       birth(20, Gender.MALE, 22, 23,
                             child=person("Николай"),
                             father=person("Іоаннъ", "Михайловъ", last_name_orig="Кекевъ"),
                             mother=person("Наталія", "Георгіева", status=PEASANT_WIFE),
                             god_parent1=person("Николай", "Дмитріевъ", last_name_orig="Кекевъ", status=PEASANT_SON),
                             god_parent2=person("Евфросинія", "Іоаннова", last_name_orig="Кекева", status=PEASANT_MAIDEN)),
                       ),
          ),
    *page("45об",
          *birth_month(Month.MAY,
                       # ai: этот мальчик умер 26 января 1913 в возрасте 1 года — запись о смерти № м9, л. 114об. Отчество
                       # ai: матери здесь «Антипина», в 1913 г. «Антипова» — один корень; «Антоніева» записей 1915 и 1918
                       # ai: гг. из ряда выпадает. Восприемница — из того же села, что и восприемник 1907 г.
                       # ai: Иоанн Иоаннов Ковязин
                       birth(26, Gender.MALE, 14, 15,
                             child=person("Ѳеодоръ"),
                             father=person("Косма", "Романовъ", last_name_orig="Кекевъ"),
                             mother=person("Параскева", "Антипина", status=PEASANT_WIFE),
                             god_parent1=person("Василий", "Алексѣевъ", last_name_orig="Залетинъ", status=SOLDIER, comment="запасный солдат"),
                             god_parent2=person("Анисія", "Павлова", last_name_orig="Ковязина", residence="Истобинск", status=PEASANT_ZHONKA),
                             comment="Вятской губ. Орловского уезда, села Истобинска"),
                       # ai: ЭТА Елена умерла 22 декабря того же года (запись о смерти № ж33, л. 78об), и в 1914
                       # ai: г. у той же пары родилась ВТОРАЯ Елена (л. 130об) — имя дано повторно. Восприемник
                       # ai: Игнатий Феодоров по отчеству — брат отца, и его детьми по отчеству оказываются Андрей
                       # ai: Игнатиев (1915, л. 176об) и Феодор Игнатиев (1914, л. 136об)
                       birth(26, Gender.FEMALE, 21, 22,
                             child=person("Елена"),
                             father=person("Андрѣй", "Ѳеодоровъ", last_name_orig="Кекевъ"),
                             mother=person("Іуліанія", "Іоаннова", status=PEASANT_WIFE),
                             god_parent1=person("Игнатій", "Ѳеодоровъ", last_name_orig="Кекевъ"),
                             god_parent2=person("Варвара", "Андрѣева", last_name_orig="Кекева", status=PEASANT_MAIDEN)),
                       ),
          ),
    *page("52об",
          *birth_month(Month.AUGUST,
                       # ai: через две недели после этих родов у пары умер двухлетний сын Павел — запись о смерти № м27,
                       # ai: л. 74об. Та же пара крестит Александру в 1915 г. (л. 163об)
                       birth(49, Gender.FEMALE, 19, 20,
                             child=person("Анна"),
                             father=person("Сергій", "Алексѣевъ", last_name_orig="Кекевъ", status=SOLDIER, comment="запасный солдат"),
                             mother=person("Екатерина", "Алексѣева", status=SOLDIER_LEGAL_WIFE),
                             god_parent1=person("Стефанъ", "Тимофѣевъ", last_name_orig="Скрулетовъ"),
                             god_parent2=person("Татіана", "Филиппова", last_name_orig="Кандрушина", status=PEASANT_MAIDEN)),
                       # ai: восприемница Евдокия Георгиева по отчеству — сестра отца; она же невеста брака № 1 1915 г.
                       # ai: (л. 182об). Восприемник Симеон Климентов по отчеству — брат матери
                       birth(50, Gender.FEMALE, 24, 25,
                             child=person("Любовь"),
                             father=person("Евфимій", "Георгіевъ", last_name_orig="Кекевъ"),
                             mother=person("Анна", "Климентіева", status=PEASANT_WIFE),
                             god_parent1=person("Симеонъ", "Климентовъ", last_name_orig="Шишковъ"),
                             god_parent2=person("Евдокія", "Георгіева", last_name_orig="Кекева", status=PEASANT_MAIDEN)),
                       ),
          ),
    *page("53об",
          *birth_month(Month.SEPTEMBER,
                       # ai: ⚠ ЭТА ЗАПИСЬ ЗАКРЫВАЕТ ЗАГАДКУ 1917 ГОДА. В записи о рождении № м5 1917 г. (л. 238об)
                       # ai: писец правил всё подряд, а отчество отца «Андреевъ» густо зачеркнул, не вписав
                       # ai: замены, и пара осталась как «Іоаннъ … Кекевъ + Татіана Онисимова». Вот она же за пять
                       # ai: лет до того, целиком. Младенец умер 29 сентября двух недель от роду — запись о смерти
                       # ai: № м30, л. 75об
                       birth(52, Gender.MALE, 19, 20,
                             child=person("Михаилъ"),
                             father=person("Іоаннъ", "Андрѣевъ", last_name_orig="Кекевъ"),
                             mother=person("Татіана", "Онисимова", status=PEASANT_WIFE),
                             god_parent1=person("Іоаннъ", "Іаковлевъ", last_name_orig="Царевъ"),
                             god_parent2=person("Варвара", "Андрѣева", last_name_orig="Кекева", status=PEASANT_MAIDEN)),
                       ),
          ),
    # ai: Вторая волна (09.11.2026): дети замужних дочерей Кекевых, найденные по имени мужа.
    *page("59об",
          *birth_month(Month.DECEMBER,
                       # ai: мать — Дарья Романовна Кекева (брак 1894 № 34 с Григорием Петровичем Рыбкиным); восприемник — их сын
                       # ai: Иаков (р. 1901 № м36)
                       birth(69, Gender.MALE, 16, 17,
                             child=person("Василій"),
                             father=person("Григорій", "Петровъ", last_name_orig="Рыбкинъ"),
                             mother=person("Дарія", "Романова", status=PEASANT_WIFE),
                             god_parent1=person("Іаковъ", "Григорьевъ", last_name_orig="Рыбкинъ", status=PEASANT_SON),
                             god_parent2=person("Елена", "Васильева", last_name_orig="Рыбкина", status=PEASANT_ZHONKA)),
                       # ai: мать — Елена Игнатьевна Кекева (брак 1897 № 12 с Алексеем Наумовичем Ивановым); восприемник — их сын
                       # ai: Василий (р. 1901 № м8); восприемница Елена Наумова Пысина — сестра отца, прежде Елена
                       # ai: Наумовна Иванова, восприемница 1901 и 1903 гг. у той же пары
                       birth(71, Gender.MALE, 25, 26,
                             child=person("Іоаннъ"),
                             father=person("Алексій", "Наумовъ", last_name_orig="Ивановъ"),
                             mother=person("Елена", "Игнатіева", status=PEASANT_SPOUSE),
                             god_parent1=person("Василій", "Алексіевъ", last_name_orig="Ивановъ", status=PEASANT_SON),
                             god_parent2=person("Елена", "Наумова", last_name_orig="Пысина", status=PEASANT_ZHONKA)),
                       ),
          ),
    defaults=DEFAULTS,
)
