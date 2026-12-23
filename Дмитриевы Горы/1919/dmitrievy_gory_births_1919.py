from verso.ru.dsl import (Gender, Month, RecordDefaults, birth, birth_month, birth_records, page,
                          person)
from verso.ru.dsl.statuses import (PEASANT_DAUGHTER, PEASANT_FEMALE, PEASANT_MAIDEN, PEASANT_MALE,
                                   PEASANT_SON, PEASANT_SPOUSE, PEASANT_WIFE, PEASANT_ZHONKA)

# ai: Метрическая книга Покровской церкви с. Димитриевы Горы за 1919 г.,
# ai: часть первая «О родившихся». ГАВО ф.590 оп.12 д.200.
# ai:
# ai: TARGETED extract: only the КИКЕВЪ / КЕКЕВЪ family. The 1919 birth section
# ai: runs л. 1об–26об and holds 151 births (№ 77 муж. + № 74 жен.); all of it was
# ai: read, and these three are every entry naming the family. Everyone else is
# ai: deliberately absent — this is not a digitisation of the year.
# ai:
# ai: SPELLING. The same priest (І. Вертоградовъ) writes the surname two ways in
# ai: one book, and the source itself proves they are one family: Павелъ Ѳеодоровъ
# ai: is «Кикевъ» at the birth of his son Василій (л. 3об, № 8) and «Кекевъ» at
# ai: that same son's death six months later (л. 48об, № 23 — see the deaths file).
# ai: Each record therefore carries the form its own page uses; unifying them onto
# ai: one canonical profile is a `preference` pin in generate_config_names.py, per
# ai: ../CLAUDE.md — never a DSL name edit.
# ai:
# ai: ⚠ A THIRD form, «Кексевъ» (л. 5об), was withdrawn on re-reading — see the
# ai: comment on that record. It was the only occurrence in 92 years of read books,
# ai: and the same couple is «Ѳеодоръ ИГНАТІЕВЪ КЕКЕВЪ» in 1914. Withdrawing it is
# ai: a correction of OUR reading, not a normalisation of the scribe's spelling.
# ai:
# ai: Вычитано владельцем на странице 16.12.2026 (все записи файла).

DEFAULTS = RecordDefaults(residence="Дмитриевы Горы", status_male=PEASANT_MALE,
                          status_female=PEASANT_FEMALE, status_mother=PEASANT_FEMALE)

dmitrievy_gory_births_1919 = birth_records(
    "ГАВО", "590", "12", "200", "Дмитриевы Горы", "Покровская",
    1919,
    *page("3об",
          *birth_month(Month.JANUARY,
                       # ai: сын умер 6 июля 1919 в возрасте 6 мес — запись о смерти № 23, л. 48об, где отец записан «Кекевъ».
                       # ai: По вычитке владельца 16.12.2026 восприемница «Александра Ѳеодорова Елискина», крестьянская женка
                       # ai: (прежде «Анискина», крестьянская жена).
                       birth(8, Gender.MALE, 21, 22,
                             child=person("Василій"),
                             father=person("Павелъ", "Ѳеодоровъ", last_name_orig="Кикевъ"),
                             mother=person("Татіана", "Никитина", status=PEASANT_WIFE),
                             god_parent1=person("Іоаннъ", "Никитинъ", last_name_orig="Ганинъ", status=PEASANT_SON),
                             god_parent2=person("Александра", "Ѳеодорова", last_name_orig="Елискина", status=PEASANT_ZHONKA)),
                       ),
          ),
    *page("5об",
          *birth_month(Month.MARCH,
                       # ai: ⚠ ОБА ИМЕНИ ОТЦА ИСПРАВЛЕНЫ ПО ЗАПИСИ 1914 г. Прежнее чтение — «Ѳеодоръ ИППОЛИТОВЪ
                       # ai: КЕКСЕВЪ»; лист поднят и пересмотрен при 9–24×, и скан этого не решает: при ~900 px с
                       # ai: листа спорная буква занимает около четырёх пикселей, входного штриха «е» (против «с»)
                       # ai: там физически нет, а ширина слова (78 px) равно ложится и на шесть букв, и на семь —
                       # ai: у этой руки разброс 11–17 px на букву в соседних словах той же строки. Решает второй
                       # ai: признак: та же пара — «Ѳеодоръ + Параскева Никитина» — в МК 1914 г. (д. 199 л. 136об,
                       # ai: № 39) записана «Ѳеодоръ ИГНАТІЕВЪ КЕКЕВЪ», а Параскева Никитина Филаткина — жена
                       # ai: Феодора Игнатьевича по венчанию 02.10.1902 г. ✅ И ЭТО ПОТЯНУЛО ЗА СОБОЙ 1887 г.:
                       # ai: вторая и единственная другая «Кексевъ» корпуса — брак № 27 (д.196 л. 373об) —
                       # ai: разрешалась в эту форму ссылкой на ЭТУ запись. Опора снята, лист 373об перечитан, и
                       # ai: жених оказался **Канышевымъ**: формы «Кексевъ» в корпусе больше нет вовсе, а
                       # ai: «Полянковъ» перестал быть третьей уличной фамилией рода. ⚠ У восприемника «того же
                       # ai: села» зачёркнуто и надписано «села Санчура». По вычитке владельца 16.12.2026 восприемница
                       # ai: «Евдокія Михайлова Залетина» (прежде «Маркелова Занетина»).
                       birth(10, Gender.MALE, 28, 29,
                             child=person("Андрей"),
                             father=person("Ѳеодоръ", "Игнатіевъ", last_name_orig="Кекевъ"),
                             mother=person("Параскева", "Никитина", status=PEASANT_WIFE),
                             god_parent1=person("Сергій", "Григоріевъ", last_name_orig="Ермаковъ", status=PEASANT_SON, residence="с. Санчур"),
                             god_parent2=person("Евдокія", "Михайлова", last_name_orig="Залетина", status=PEASANT_SPOUSE)),
                       ),
          ),
    *page("13об",
          *birth_month(Month.AUGUST,
                       # ai: оба восприемника — Кекевы. Татьяна Никитова Кекева, вероятно, та же Татиана Никитина, жена Павла
                       # ai: Феодорова (№ 8, л. 3об). По вычитке владельца 16.12.2026 первый восприемник «Дмитрій Алексиевъ».
                       birth(34, Gender.MALE, 12, 13,
                             child=person("Алексѣй"),
                             father=person("Ѳедоръ", "Іоанновъ", last_name_orig="Кекевъ"),
                             mother=person("Ѳеодосія", "Иванова"),
                             god_parent1=person("Дмитрій", "Алексиевъ", last_name_orig="Кекевъ", status=PEASANT_SON),
                             god_parent2=person("Татьяна", "Никитова", last_name_orig="Кекева", status=PEASANT_SPOUSE)),
                       ),
          ),
    # ai: Вторая волна (09.11.2026): дети замужних дочерей Кекевых, найденные по имени мужа (д. 200; восприемники — на
    # ai: правой странице разворота).
    # ai: Вычитано владельцем 16.12.2026.
    *page("2об",
          *birth_month(Month.JANUARY,
                       # ai: мать — Мария Кекева (брак 1916 № 1 с Иоанном Тимофеевичем Савиным: там по вычитке 14.12.2026 тоже «Игнатіева», прежде «Ипполитова»; здесь, как и в
                       # ai: 1917 г., «Игнатіева»); восприемница — сестра отца Мария Тимофеевна Савина. Григорий умер 8.07.1919
                       # ai: (ч. 3, № м25)
                       birth(5, Gender.MALE, 17, 18,
                             child=person("Григорій"),
                             father=person("Іоаннъ", "Тимофеевъ", last_name_orig="Савинъ"),
                             mother=person("Марія", "Игнатіева", status=PEASANT_WIFE),
                             god_parent1=person("Матѳій", "Ѳеодоровъ", last_name_orig="Крайновъ", status=PEASANT_SON),
                             god_parent2=person("Марія", "Тимофеева", last_name_orig="Савина", status=PEASANT_DAUGHTER)),
                       ),
          ),
    *page("20об",
          *birth_month(Month.NOVEMBER,
                       # ai: мать — Надежда Евфимиевна Кекева (брак 1914 № 13); отец и здесь «Михаилъ ЛАЗАРЕВЪ Орѣховъ», как в 1917 г.
                       # ai: и на скане брака 1914 г. Восприемница — его сестра Наталия Лазаревна, уже в замужестве Крайнова
                       birth(64, Gender.MALE, 1, 1,
                             child=person("Василій"),
                             father=person("Михаилъ", "Лазаревъ", last_name_orig="Орѣховъ"),
                             mother=person("Надежда", "Евфиміева", status=PEASANT_WIFE),
                             god_parent1=person("Павелъ", "Ермиловъ", last_name_orig="Маіоровъ", last_name_modern_orth="Майоров", status=PEASANT_SON),
                             god_parent2=person("Наталія", "Лазарева", last_name_orig="Крайнова", status=PEASANT_ZHONKA)),
                       ),
          ),
    *page("24об",
          *birth_month(Month.DECEMBER,
                       # ai: мать — Матрона Романовна Кекева (брак 1899 № 18 с Иоанном Евфимиевичем Юкачевым); восприемники — брат
                       # ai: отца Никифор Евфимиевич и дочь Наталия Иоанновна (род. 1904)
                       birth(71, Gender.MALE, 16, 17,
                             child=person("Василій"),
                             father=person("Іоаннъ", "Евфиміевъ", last_name_orig="Юкачевъ"),
                             mother=person("Матрона", "Романова", status=PEASANT_WIFE),
                             god_parent1=person("Никифоръ", "Евфиміевъ", last_name_orig="Юкачевъ"),
                             god_parent2=person("Наталія", "Іоаннова", last_name_orig="Юкачева", status=PEASANT_MAIDEN)),
                       ),
          ),
    *page("25об",
          *birth_month(Month.DECEMBER,
                       # ai: мать — Александра Иоанновна Кекева (брак 1905 № 8 с Петром Георгиевичем Шимаряновым). По вычитке
                       # ai: владельца 16.12.2026 восприемница «Маслихина» (прежде «Масликина», фамилия читалась неуверенно).
                       birth(71, Gender.FEMALE, 23, 24,
                             child=person("Татіана"),
                             father=person("Петръ", "Георгіевъ", last_name_orig="Шимаряновъ"),
                             mother=person("Александра", "Іоаннова", status=PEASANT_WIFE),
                             god_parent1=person("Алексій", "Петровъ", last_name_orig="Шиковъ", status=PEASANT_SON),
                             god_parent2=person("Наталія", "Ѳеодорова", last_name_orig="Маслихина", status=PEASANT_MAIDEN)),
                       # ai: мать — по всему Ирина Михайловна Кекева (брак 1911 № 15 с Феодором Иосифовичем). Здесь отец —
                       # ai: «Ѳеодоръ Іосиф. Филатовъ», восприемники тоже Филатовы; жениха 1911 г. владелец при вычитке 07.12.2026
                       # ai: тоже прочёл «Филатовъ» (прежде «Абашовъ»), так что расхождения фамилий больше нет.
                       birth(74, Gender.MALE, 28, 29,
                             child=person("Іоаннъ"),
                             father=person("Ѳеодоръ", "Іосифовъ", last_name_orig="Филатовъ"),
                             mother=person("Ирина", "Михайлова", status=PEASANT_WIFE),
                             god_parent1=person("Николай", "Іоанновъ", last_name_orig="Филатовъ", status=PEASANT_SON),
                             god_parent2=person("Анна", "Прокопіева", last_name_orig="Филатова", status=PEASANT_MAIDEN)),
                       ),
          ),
    defaults=DEFAULTS,
)
