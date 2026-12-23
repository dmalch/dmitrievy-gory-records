from verso.ru.dsl import (Gender, Month, RecordDefaults, Relationship, death, death_month,
                          death_records, page, person, relative)
from verso.ru.dsl.causes_of_death import CHILDBIRTH, CONSUMPTION, DEBILITY, DYSENTERY, SCARLATINA
from verso.ru.dsl.statuses import PEASANT_FEMALE, PEASANT_MALE, PEASANT_SON, PEASANT_ZHONKA

# ai: Метрическая книга Покровской церкви с. Димитриевы Горы за 1913 г.,
# ai: часть третья «Объ умершихъ». ГАВО ф.590 оп.12 д.199, лл. 113об–123об.
# ai:
# ai: Прочитано на ОБЕ фамилии. Скарлатинный и дифтеритный год — детских записей
# ai: больше половины. Кекевых шесть, Земсковых нет.
# ai:
# ai: Вычитано владельцем на странице 12.12.2026 (перенесено server-pull); ни одна запись не удержана.

DEFAULTS = RecordDefaults(residence="Дмитриевы Горы", status_male=PEASANT_MALE,
                          status_female=PEASANT_FEMALE)

dmitrievy_gory_deaths_1913 = death_records(
    "ГАВО", "590", "12", "199", "Дмитриевы Горы", "Покровская",
    1913,
    *page("114об",
          *death_month(Month.JANUARY,
                       # ai: ✅ **17.09.2026 НОМЕР, ДАТЫ И ВОЗРАСТ СВЕРЕНЫ ПО СКАНУ.** Счёт «м9», смерть 26,
                       # ai: погребение 28 — сходится с DSL; возраст писан «**1 г**» при 7×. Родился 14 мая 1912
                       # ai: г. (ч. 1 № м26) ⇒ прожил 8 месяцев 12 дней, и «1 г» — **округление причта вверх**, а
                       # ai: не другой ребёнок: тождество уже утверждено комментарием при метрике 1912 года.
                       # ai: `death-age-check` держал это HIGH «расхождение 3.6 мес»
                       # ai: возвращено 12.12.2026 из комментария первого чтения (убран вычиткой владельца на странице): в
                       # ai: декабре того же года у этой пары родилась дочь Мария (запись о рождении № ж67, л. 104об).
                       # ai: `source_age_error` вычитка тоже убрала; возвращён по решению владельца 12.12.2026.
                       death(9, Gender.MALE, 26, 28,
                             deceased=person("Ѳеодоръ"), age=1,
                             relatives=[relative(person("Косьма", "Романовъ", last_name_orig="Кекевъ"), Relationship.FATHER)],
                             cause_of_death=SCARLATINA,
                             source_age_error="в книге «1 г» (сверено при 7×), прожито 8 мес 12 дн от "
                                              "рождения 14.05.1912 ч.1 № м26 — округление причта вверх; "
                                              "тождество ребёнка не под вопросом"),
                       ),
          ),
    *page("117об",
          *death_month(Month.MAY,
                       # ai: возвращено 12.12.2026 из комментария первого чтения (убран вычиткой владельца на странице): сын от
                       # ai: первого брака: 25 сентября того же года отец женится вторым браком на вдове Феодосии Иоанновой
                       # ai: (запись о браке № 10, л. 108об)
                       death(18, Gender.MALE, 14, 16,
                             deceased=person("Василій"), age=2,
                             relatives=[relative(person("Ѳеодоръ", "Іоанновъ", last_name_orig="Кекевъ"), Relationship.FATHER)],
                             cause_of_death=SCARLATINA),
                       ),
          ),
    *page("118об",
          *death_month(Month.JULY,
                       # ai: возвращено 12.12.2026 из комментария первого чтения (убран вычиткой владельца на странице): в графе
                       # ai: «Лѣта» стоит «6» без единицы; в мужской колонке это годы. Второй ребёнок этой семьи умер через два
                       # ai: месяца — Екатерина, № ж36, л. 121об
                       death(24, Gender.MALE, 1, 3,
                             deceased=person("Александръ"), age=6,
                             relatives=[relative(person("Григорій", "Андреевъ", last_name_orig="Кекевъ", status=PEASANT_SON), Relationship.FATHER)],
                             cause_of_death=SCARLATINA),
                       ),
          ),
    *page("120об",
          *death_month(Month.AUGUST,
                       # ai: возвращено 12.12.2026 из комментария первого чтения (убран вычиткой владельца на
                       # ai: странице): ГЛАВА СТАРШЕГО ПОКОЛЕНИЯ, единственный взрослый Кекев-мужчина, чью смерть
                       # ai: мы застали. По отчествам детей — отец Космы Романова, Матроны Романовой и Кристины
                       # ai: Романовой (в замужестве Федюниной, 1918); по своему отчеству — брат Григория Андреева
                       # ai: Кекева. Матрона Романовна — жена Иоанна Евфимиева Юкачева (брак МК 1899 № 18, л. 321об).
                       death(40, Gender.MALE, 29, 31,
                             deceased=person("Романъ", "Андреевъ", last_name_orig="Кекевъ"), age=61,
                             cause_of_death=CONSUMPTION),
                       ),
          ),
    *page("121об",
          *death_month(Month.AUGUST,
                       # ai: возвращено 12.12.2026 из комментария первого чтения (убран вычиткой владельца на странице): вторая
                       # ai: потеря этой семьи за лето — ср. № м24, л. 118об.
                       # ai: По вычитке владельца 12.12.2026: причина — «дизентерия» (прежде читалась «дифтерит»).
                       death(36, Gender.FEMALE, 29, 31,
                             deceased=person("Екатерина"), age=2,
                             relatives=[relative(person("Григорій", "Андреевъ", last_name_orig="Кекевъ", status=PEASANT_SON), Relationship.FATHER)],
                             cause_of_death=DYSENTERY),
                       ),
          *death_month(Month.SEPTEMBER,
                       # ai: По вычитке владельца 12.12.2026: умершая — «Пелагія Ѳеодорова Кекева» (прежде читалась «Анисия»).
                       # ai: Возвращено из комментария первого чтения (убран вычиткой): умерла родами; ребёнок в метрической
                       # ai: книге не назван — ни записи о рождении, ни второй записи о смерти в этом году нет. Мужа запись не
                       # ai: называет
                       death(37, Gender.FEMALE, 7, 9,
                             deceased=person("Пелагія", "Ѳеодорова", last_name_orig="Кекева", status=PEASANT_ZHONKA),
                             age=41,
                             cause_of_death=CHILDBIRTH),
                       ),
          ),
    # ai: Вторая волна (09.11.2026): дети замужних дочерей Кекевых, найденные по имени мужа; вычитано 12.12.2026.
    *page("118об",
          *death_month(Month.JULY,
                       # ai: Мария — дочь Алексия Николаевича Прошина и Наталии Евфимиевны Кекевой, род. 2.07.1913 (ч. 1, № ж33).
                       # ai: ⚠ 13 марта того же года погребён «Алексія Васильева Прошина сынъ Михаилъ» — другой Прошин
                       death(24, Gender.FEMALE, 8, 10,
                             deceased=person("Марія"), age="1 нед",
                             relatives=[relative(person("Алексій", "Николаевъ", last_name_orig="Прошинъ"), Relationship.FATHER)],
                             cause_of_death=DEBILITY),
                       ),
          ),
    defaults=DEFAULTS,
)
