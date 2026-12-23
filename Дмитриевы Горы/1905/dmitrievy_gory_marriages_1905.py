from verso.ru.dsl import (Month, RecordDefaults, Side, marriage, marriage_month, marriage_records,
                          page, person)
from verso.ru.dsl.statuses import (PEASANT_DAUGHTER, PEASANT_FEMALE, PEASANT_MAIDEN, PEASANT_MALE,
                                   PEASANT_SON, RETIRED_SOLDIER, SOLDIER)

# ai: Метрическая книга Покровской церкви с. Димитриевы Горы за 1905 г.,
# ai: часть вторая «О бракосочетавшихся». ГАВО ф.590 оп.12 д.**198**,
# ai: лл. 270–275об (титул — л. 270, записи — на лл. 270об–275об). 30 браков,
# ai: из них ДВАДЦАТЬ ЧЕТЫРЕ обвенчаны 2 октября — рекорд прочитанных лет.
# ai:
# ai: **ТРИ кекевских брака** — больше, чем в любом другом прочитанном году
# ai: (в 1907 и 1908 гг. было по два и по одному); Земсковых нет. Сверх того
# ai: **Григорий Андреев Кекев и Флор Михайлов Кекев** стоят поручителями при
# ai: браке № 7 (л. 271) — Флор Михайлов в корпусе больше не встречается нигде.
# ai: Записи для поручителей не заводятся: правило прохода требует Кекева
# ai: участником брака, а не свидетелем.
# ai:
# ai: Вычитано владельцем на странице сервера 28–30.11.2026 (перенесено pull).

DEFAULTS = RecordDefaults(residence="Дмитриевы Горы", status_male=PEASANT_MALE,
                          status_female=PEASANT_FEMALE)

dmitrievy_gory_marriages_1905 = marriage_records(
    "ГАВО", "590", "12", "198", "Дмитриевы Горы", "Покровская",
    1905,
    *page("271об",
          *marriage_month(Month.OCTOBER,
                          # ai: НОВОЕ лицо — **Александра Иоаннова Кекева**, 18 лет (род. ок. 1887 г.), и брак
                          # ai: этот связывает её с уже известной ветвью: год спустя её муж **Пётр Георгиев
                          # ai: Шимарянов** крестит дочь **Андрея Иоаннова Кекева** (запись о рождении № ж46 1906
                          # ai: г., л. 306об). Андрей Иоаннович по отчеству её брат, и восприемничество зятя у
                          # ai: шурина — обычное дело. Прямо родство не сказано нигде
                          marriage(8, 2,
                                   groom=person("Петръ", "Георгіевъ", last_name_orig="Шимаряновъ"),
                                   groom_marriage_num=1, groom_age=19,
                                   bride=person("Александра", "Іоаннова", last_name_orig="Кекева", status=PEASANT_MAIDEN),
                                   bride_marriage_num=1, bride_age=18,
                                   witness1=person("Петръ", "Іоанновъ", last_name_orig="Сухаревъ", side=Side.GROOM),
                                   witness2=person("Александръ", "Дмитріевъ", last_name_orig="Дурановъ", side=Side.GROOM),
                                   witness3=person("Ѳеодоръ", "Иродіоновъ", last_name_orig="Маслихинъ", side=Side.BRIDE),
                                   witness4=person("Ѳеодоръ", "Филипповъ", last_name_orig="Шуяновъ", side=Side.BRIDE)),
                          ),
          ),
    *page("273об",
          *marriage_month(Month.OCTOBER,
                          # ai: ЭТО ВЕНЧАНИЕ ЗАКРЫВАЕТ СПОР ОБ ИМЕНИ. В 1908 г. (л. 386об) отец записи № ж14 писан
                          # ai: «**Ермилій** Георгіевъ Кекевъ» при жене Анне Климентьевой, в 1912 г. (л. 52об
                          # ai: д.199) та же пара — «**Евфимій** Георгіевъ» и «Анна Климентіева», и вопрос был
                          # ai: оставлен открытым. Здесь, за три года до первой из них, жених — **Евфимій
                          # ai: Георгіевъ Кекевъ**, 22 лет (род. ок. 1883 г., перепись 1897 г. даёт Ефиму
                          # ai: Егоровичу двора 5 тринадцать лет — сходится), первым браком. Значит «Ермилій» 1908
                          # ai: года и есть описка. Заодно названа ДЕВИЧЬЯ фамилия жены — **Шичкина** (при первом
                          # ai: чтении «Шишкина»; вычитка владельца 11.2026 — «Анна Климентова Шичкина»), и это
                          # ai: объясняет восприемника 1912 г. Симеона Климентова Шишкова, «брата матери». ⚠ На
                          # ai: поле л. 274 против этой записи позднейшая приписка красными чернилами: «Согласно
                          # ai: постановленія Народ. Судьи 3 участ. отъ 27 декабря 1921 г. бракъ расторгнутъ» —
                          # ai: советский развод, отмеченный в церковной книге шестнадцать лет спустя
                          marriage(18, 2,
                                   groom=person("Евфимій", "Георгіевъ", last_name_orig="Кекевъ", status=PEASANT_SON),
                                   groom_marriage_num=1, groom_age=22,
                                   bride=person("Анна", "Климентова", last_name_orig="Шичкина", status=PEASANT_DAUGHTER),
                                   bride_marriage_num=1, bride_age=17,
                                   witness1=person("Андрей", "Филипповъ", last_name_orig="Ромашинъ", status=SOLDIER, side=Side.GROOM, comment="запасный солдат"),
                                   witness2=person("Ѳеодоръ", "Филипповъ", last_name_orig="Шуяновъ", side=Side.GROOM),
                                   witness3=person("Василій", "Петровъ", last_name_orig="Орѣховъ", status=RETIRED_SOLDIER, side=Side.BRIDE),
                                   witness4=person("Максимъ", "Филипповъ", last_name_orig="Гавриловъ", side=Side.BRIDE)),
                          # ai: **Анна Игнатиева Кекева**, 19 лет (род. ок. 1886 г.), — та самая «крестьянская
                          # ai: дѣвица», что в феврале того же года крестит сына у Феодора Игнатиева (запись о
                          # ai: рождении № м10, л. 253). По отчеству она сестра Феодора и Андрея Игнатиевых
                          # ai: Кекевых, то есть дочь того Игнатия, чьё имя корпус знает только по отчествам
                          # ai: детей. ⚠ Жених при первом чтении — «Юкачев»; вычитка владельца 11.2026 читает «Михаилъ Гавриловъ
                          # ai: **Іонониевъ**»
                          marriage(23, 2,
                                   groom=person("Михаилъ", "Гавриловъ", last_name_orig="Іонониевъ", status=PEASANT_SON),
                                   groom_marriage_num=1, groom_age="20¾",
                                   bride=person("Анна", "Игнатіева", last_name_orig="Кекева", status=PEASANT_DAUGHTER),
                                   bride_marriage_num=1, bride_age=19,
                                   witness1=person("Петръ", "Іоанновъ", last_name_orig="Сухаревъ", side=Side.GROOM),
                                   witness2=person("Ѳеодоръ", "Филипповъ", last_name_orig="Шуяновъ", side=Side.GROOM),
                                   witness3=person("Петръ", "Іоанновъ", last_name_orig="Шикинъ", side=Side.BRIDE),
                                   witness4=person("Михаилъ", "Филипповъ", last_name_orig="Гавриловъ", side=Side.BRIDE)),
                          ),
          ),
    defaults=DEFAULTS,
)
