from verso.ru.dsl import (Gender, Month, RecordDefaults, Relationship, death, death_month,
                          death_records, page, person, relative)
from verso.ru.dsl.causes_of_death import DEBILITY, SCARLATINA
from verso.ru.dsl.statuses import PEASANT_FEMALE, PEASANT_MALE, SOLDIER

# ai: Метрическая книга Покровской церкви с. Димитриевы Горы за 1912 г.,
# ai: часть третья «Объ умершихъ». ГАВО ф.590 оп.12 д.199, лл. 69об–78об.
# ai:
# ai: Прочитано на ОБЕ фамилии. Скарлатинный год, как и следующий. Кекевых три,
# ai: Земсковых нет. Все три записи смыкаются с записями о рождении: два младенца
# ai: этого же года и один двухлетний.
# ai:
# ai: Proofread by the owner on the review page (server); carried back 10.12.2026.
# ai: Заметки `#` над записями — перекрёстные ссылки первого чтения, убранные вычиткой; возвращены по слову
# ai: владельца 10.12.2026.

DEFAULTS = RecordDefaults(residence="Дмитриевы Горы", status_male=PEASANT_MALE,
                          status_female=PEASANT_FEMALE)

dmitrievy_gory_deaths_1912 = death_records(
    "ГАВО", "590", "12", "199", "Дмитриевы Горы", "Покровская",
    1912,
    *page("74об",
          *death_month(Month.SEPTEMBER,
                       # ai: умер через две недели после рождения сестры Анны (запись о рождении № ж49, л. 52об). Родился
                       # ai: 9 января 1910 г. — метрика ч. 1 № м1 того года, те же родители; прожил 2 года 8 месяцев, что
                       # ai: сходится с записанными «2»
                       death(27, Gender.MALE, 5, 7,
                             deceased=person("Павелъ"), age=2,
                             relatives=[relative(person("Сергій", "Алексіевъ", last_name_orig="Кекевъ", status=SOLDIER, comment="запасный солдат"), Relationship.FATHER)],
                             cause_of_death=SCARLATINA),
                       ),
          ),
    *page("75об",
          *death_month(Month.SEPTEMBER,
                       # ai: это младенец, рождённый 19 сентября 1912 — запись о рождении № м52, л. 53об. Погребён 1
                       # ai: октября, то есть уже следующим месяцем
                       death(30, Gender.MALE, 29, 1, b_month=Month.OCTOBER,
                             deceased=person("Михаилъ"), age="2 нед",
                             relatives=[relative(person("Іоаннъ", "Андрѣевъ", last_name_orig="Кекевъ"), Relationship.FATHER)],
                             cause_of_death=DEBILITY),
                       ),
          ),
    *page("78об",
          *death_month(Month.DECEMBER,
                       # ai: это девочка, рождённая 21 мая 1912 — запись о рождении № ж26, л. 45об; на момент смерти ей
                       # ai: семь месяцев. В 1914 г. у той же пары родилась вторая Елена (л. 130об) — имя дано повторно
                       death(33, Gender.FEMALE, 22, 24,
                             deceased=person("Елена"),
                             relatives=[relative(person("Андрѣй", "Ѳеодоровъ", last_name_orig="Кекевъ", status=SOLDIER, comment="запасный солдат"), Relationship.FATHER)],
                             comment="графа «Лѣта» на этой последней странице не заполнена, и причина смерти не записана"),
                       ),
          ),
    # ai: Вторая волна (09.11.2026): дети замужних дочерей Кекевых, найденные по имени мужа.
    *page("69об",
          *death_month(Month.JANUARY,
                       # ai: Василий — сын Петра Георгиевича Шимарянова и Александры Иоанновны Кекевой, род. 29.12.1911 (1911 ч. 1, № м67)
                       death(1, Gender.MALE, 11, 13,
                             deceased=person("Василій"), age="2 нед",
                             relatives=[relative(person("Петръ", "Георгіевъ", last_name_orig="Шимаряновъ"), Relationship.FATHER)],
                             cause_of_death=DEBILITY),
                       ),
          ),
    defaults=DEFAULTS,
)
