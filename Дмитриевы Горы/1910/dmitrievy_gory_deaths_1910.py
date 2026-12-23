from verso.ru.dsl import (Gender, Month, RecordDefaults, Relationship, death, death_month,
                          death_records, page, person, relative)
from verso.ru.dsl.causes_of_death import DIARRHEA, TYPHUS, WHOOPING_COUGH
from verso.ru.dsl.statuses import PEASANT_FEMALE, PEASANT_MALE

# ai: Метрическая книга Покровской церкви с. Димитриевы Горы за 1910 г.,
# ai: часть третья «Об умерших». ГАВО ф.590 оп.12 д.**198**, лл. 417–426
# ai: (записи — на лл. 417об–426об). Часть лежит В ДРУГОМ КОНЦЕ ДЕЛА, чем части
# ai: первая и вторая того же года: см. заголовок births-файла.
# ai:
# ai: Прочитано на ОБЕ фамилии. Кекевых двое, и оба — младенцы этого же года,
# ai: сыновья двух братьев Иоанновых; Земсковых нет. Год в целом тяжёлый —
# ai: 49 мужского и 49 женского пола, с летней волной поноса и осенней коклюша.
# ai:
# ai: Proofread by the owner on the review page (server); carried back 06.12.2026.

DEFAULTS = RecordDefaults(residence="Дмитриевы Горы", status_male=PEASANT_MALE,
                          status_female=PEASANT_FEMALE)

dmitrievy_gory_deaths_1910 = death_records(
    "ГАВО", "590", "12", "198", "Дмитриевы Горы", "Покровская",
    1910,
    *page("421об",
          *death_month(Month.JUNE,
                       # ai: младенец, рождённый 6 марта того же года (запись о рождении № м11, л. 162об); мать, здесь не
                       # ai: названная, — Пелагия Феодорова, первая жена; в сентябре 1913 г. отец венчается вторым браком
                       death(23, Gender.MALE, 27, 29,
                             deceased=person("Алексій"), age="4 мес",
                             relatives=[relative(person("Ѳеодоръ", "Іоанновъ", last_name_orig="Кекевъ"), Relationship.FATHER)],
                             cause_of_death=DIARRHEA),
                       ),
          ),
    *page("425об",
          *death_month(Month.OCTOBER,
                       # ai: младенец, рождённый 9 февраля того же года (запись о рождении № м6, л. 161об); у той же пары
                       # ai: дочь Евдокия (р. 15.02.1907) умрёт 2 января 1911 г., «3 г 9 мес» (л. 28об д.199; прежде то
                       # ai: погребение читалось «трёх дней»)
                       death(44, Gender.MALE, 15, 17,
                             deceased=person("Алексій"), age="8 мес",
                             relatives=[relative(person("Георгій", "Іоанновъ", last_name_orig="Кекевъ"), Relationship.FATHER)],
                             cause_of_death=WHOOPING_COUGH),
                       ),
          ),
    # ai: Вторая волна (09.11.2026): мужья и дети замужних дочерей Кекевых. Вычитано владельцем на странице 05.12.2026.
    *page("423об",
          *death_month(Month.JULY,
                       # ai: Феодор Филиппович Шимарянов — муж Марии Георгиевны Кекевой (брак 1903 № 7); дети Николай 1904,
                       # ai: Михаил 1907, Василий 1909
                       death(31, Gender.MALE, 30, 1, b_month=Month.AUGUST,
                             deceased=person("Ѳеодоръ", "Филипповъ", last_name_orig="Шимаряновъ"), age=25, cause_of_death=TYPHUS),
                       ),
          ),
    *page("426об",
          *death_month(Month.DECEMBER,
                       # ai: Александр — сын Александра Георгиевича Шимарянова и Екатерины Димитриевны Кекевой, род. 17.10.1910
                       # ai: (ч. 1, № м63)
                       death(48, Gender.MALE, 20, 22,
                             deceased=person("Александръ"),
                             relatives=[relative(person("Александръ", "Георгіевъ", last_name_orig="Шимаряновъ"), Relationship.FATHER)]),
                       ),
          ),
    defaults=DEFAULTS,
)
