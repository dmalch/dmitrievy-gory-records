from verso.ru.dsl import (Gender, Month, RecordDefaults, Relationship, death, death_month,
                          death_records, page, person, relative)
from verso.ru.dsl.causes_of_death import DIARRHEA, OLD_AGE
from verso.ru.dsl.statuses import PEASANT_FEMALE, PEASANT_MALE, PEASANT_WIDOW

# ai: Метрическая книга Покровской церкви с. Димитриевы Горы за 1919 г.,
# ai: часть третья «Объ умершихъ». ГАВО ф.590 оп.12 д.200.
# ai:
# ai: TARGETED extract: only the КЕКЕВЪ / КИКЕВЪ family. The 1919 death section
# ai: runs л. 43об–52об and holds 70 deaths (38 муж. + 32 жен.); all of it was read
# ai: and these three are every entry naming the family. Часть вторая
# ai: «О бракосочетавшихся» (л. 34об–40об, 30 браков) names none of them at all.
# ai:
# ai: ⚠ The book does NOT stop at 1919: from л. 53об the same volume carries 1934
# ai: death entries, and the priest drafted a rough birth register over the blank
# ai: and printed pages (л. 33об, 34, 40об). Neither is transcribed here — see
# ai: ../CLAUDE.md.
# ai:
# ai: Вычитано владельцем на странице 16.12.2026 (все записи файла).

DEFAULTS = RecordDefaults(residence="Дмитриевы Горы", status_male=PEASANT_MALE,
                          status_female=PEASANT_FEMALE)

dmitrievy_gory_deaths_1919 = death_records(
    "ГАВО", "590", "12", "200", "Дмитриевы Горы", "Покровская",
    1919,
    *page("44об",
          *death_month(Month.FEBRUARY,
                       death(4, Gender.FEMALE, 10, 12,
                             deceased=person("Іуліанія", "Андреева", last_name_orig="Кекева", status=PEASANT_WIDOW),
                             age=70, cause_of_death=OLD_AGE),
                       ),
          ),
    *page("45об",
          *death_month(Month.APRIL,
                       death(14, Gender.MALE, 10, 12,
                             deceased=person("Іоаннъ"), age="10 мес",
                             relatives=[relative(person("Евфимій", "Ивановъ", last_name_orig="Кекевъ"), Relationship.FATHER)],
                             cause_of_death="испанка"),
                       ),
          ),
    *page("48об",
          *death_month(Month.JULY,
                       # ai: это младенец, рождённый 21 января 1919 — запись о рождении № 8, л. 3об, где отец записан «Кикевъ».
                       # ai: Одно и то же лицо в двух написаниях.
                       death(23, Gender.MALE, 6, 8,
                             deceased=person("Василій"), age="6 мес",
                             relatives=[relative(person("Павелъ", "Ѳедоровъ", last_name_orig="Кекевъ"), Relationship.FATHER)],
                             cause_of_death=DIARRHEA),
                       ),
          ),
    # ai: Вторая волна (09.11.2026): дети замужних дочерей Кекевых. Вычитано владельцем 16.12.2026.
    *page("48об",
          *death_month(Month.JULY,
                       # ai: Григорий — сын Иоанна Тимофеевича Савина и Марии Кекевой, род. 17.01.1919 (ч. 1, № м5)
                       death(25, Gender.MALE, 8, 10,
                             deceased=person("Григорій"), age="7 мес",
                             relatives=[relative(person("Іоаннъ", "Тимофѣевъ", last_name_orig="Савинъ"), Relationship.FATHER)],
                             cause_of_death=DIARRHEA,
                             source_age_error="«7 мес» при рождении 17.01.1919 (ч. 1, № м5) и смерти 08.07.1919 — "
                                              "прожил около 5½ месяцев; ошибка писца (слово владельца 16.12.2026)"),
                       ),
          ),
    defaults=DEFAULTS,
)
