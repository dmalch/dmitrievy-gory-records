from verso.ru.dsl import (Gender, Month, RecordDefaults, Relationship, death, death_month,
                          death_records, page, person, relative)
from verso.ru.dsl.causes_of_death import DYSENTERY, WEAKNESS
from verso.ru.dsl.statuses import PEASANT_FEMALE, PEASANT_MALE, PEASANT_WIDOW, SOLDIER

# ai: Метрическая книга Покровской церкви с. Димитриевы Горы за 1916 г.,
# ai: часть третья «Объ умершихъ». ГАВО ф.590 оп.12 д.199, лл. 219об–229об.
# ai:
# ai: TARGETED extract: only the КЕКЕВЪ family. Вся часть третья прочитана —
# ai: корьевый год, большинство записей детские «отъ кори» — и это единственная
# ai: запись, называющая семью.
# ai:
# ai: Вычитано владельцем на странице 14.12.2026 (перенесено руками): все записи файла.

DEFAULTS = RecordDefaults(residence="Дмитриевы Горы", status_male=PEASANT_MALE,
                          status_female=PEASANT_FEMALE)

dmitrievy_gory_deaths_1916 = death_records(
    "ГАВО", "590", "12", "199", "Дмитриевы Горы", "Покровская",
    1916,
    *page("225об",
          *death_month(Month.JUNE,
                       # ai: Возвращено 14.12.2026 из комментария первого чтения (убран вычиткой владельца на странице): «это младенец, рождённый
                       # ai: 8 июня 1916 — запись о рождении № 25, л. 206об»
                       death(25, Gender.MALE, 17, 19,
                             deceased=person("Іоаннъ"), age="1 нед",
                             relatives=[relative(person("Андрей", "Іоанновъ", last_name_orig="Кекевъ", status=SOLDIER, comment="запасный солдат"), Relationship.FATHER)],
                             cause_of_death=WEAKNESS),
                       ),
          ),
    # ai: Вторая волна (09.11.2026): мужья и дети замужних дочерей Кекевых; вычитано владельцем 14.12.2026.
    *page("222об",
          *death_month(Month.APRIL,
                       # ai: Мария — дочь Алексея Наумовича Иванова (†3.09.1915) и Елены Игнатиевны Кекевой, род. 10.03.1915
                       # ai: (1915 ч. 1, № ж21)
                       death(9, Gender.FEMALE, 5, 7,
                             deceased=person("Марія"), age=1,
                             relatives=[relative(person("Елена", "Игнатіева", last_name_orig="Иванова", status=PEASANT_WIDOW), Relationship.MOTHER)],
                             cause_of_death=DYSENTERY),
                       ),
          ),
    *page("223об",
          *death_month(Month.APRIL,
                       # ai: Петр Иоаннович Шиков — муж Ксении Иоанновны Кекевой (брак 1894 № 26); сын Василий родился уже после
                       # ai: его смерти, 24.07.1916 (ч. 1, № м31)
                       death(18, Gender.MALE, 10, 12,
                             deceased=person("Петръ", "Іоанновъ", last_name_orig="Шиковъ"), age=40, cause_of_death="рак желудка"),
                       ),
          ),
    *page("225об",
          *death_month(Month.JUNE,
                       # ai: Евдокия — дочь Павла Ипполитовича Кузнецова и Марии Михайловны Кекевой, род. 20.02.1916 (ч. 1, № ж9)
                       death(16, Gender.FEMALE, 23, 25,
                             deceased=person("Евдокія"), age="3 мес",
                             relatives=[relative(person("Павелъ", "Ипполитовъ", last_name_orig="Кузнецовъ", status=SOLDIER, comment="запасный солдат"), Relationship.FATHER)],
                             cause_of_death=DYSENTERY),
                       ),
          ),
    *page("229об",
          *death_month(Month.NOVEMBER,
                       # ai: Наталия — дочь Петра Иоанновича Шикова (†10.04.1916) и Ксении Иоанновны Кекевой, род. 19.08.1913
                       death(34, Gender.FEMALE, 25, 27,
                             deceased=person("Наталія"), age=3,
                             relatives=[relative(person("Ксенія", "Іоаннова", last_name_orig="Шикова", status=PEASANT_WIDOW), Relationship.MOTHER)]),
                       ),
          *death_month(Month.DECEMBER,
                       # ai: Мария — дочь Иоанна Евфимиевича Юкачева и Матроны Романовны Кекевой (брак 1899 № 18); её рождения
                       # ai: (~1911) во второй волне не найдено. У той же пары есть Мария, род. 1913 (№ ж11): к смерти ей
                       # ai: 3,9 г. против «5» в записи. Решение владельца 15.12.2026: та же девочка, возраст в записи
                       # ai: завышен (свод marija_ivanovna_jukacheva_1913). Скан л. 229об сверен 15.12.2026 при 8×: «5» стоит
                       # ai: дважды — в мужской графе написано и зачёркнуто, в женской написано заново; от «3» той же руки
                       # ai: (№ ж34 выше) отличается; возраст отозван по решению владельца 15.12.2026
                       death(35, Gender.FEMALE, 27, 29,
                             deceased=person("Марія"), age=5,
                             relatives=[relative(person("Іоаннъ", "Евфиміевъ", last_name_orig="Юкачевъ"), Relationship.FATHER)],
                             source_age_error="в книге «5» (сверено при 8×; в мужской графе то же «5» зачёркнуто), "
                                              "прожито 3 г 10 мес 16 дн от рождения 11.02.1913 ч.1 № ж11 — "
                                              "возраст причтом завышен; тождество девочки — решение владельца"),
                       ),
          ),
    defaults=DEFAULTS,
)
