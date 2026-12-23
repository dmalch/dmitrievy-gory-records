from verso.ru.dsl import (Gender, Month, RecordDefaults, Relationship, death, death_month,
                          death_records, page, person, relative)
from verso.ru.dsl.causes_of_death import CONSUMPTION, DEBILITY
from verso.ru.dsl.statuses import PEASANT_FEMALE, PEASANT_MALE, PEASANT_WIDOW, SOLDIER

# ai: Метрическая книга Покровской церкви с. Димитриевы Горы за 1915 г.,
# ai: часть третья «Объ умершихъ». ГАВО ф.590 оп.12 д.199, лл. 219об–229об.
# ai:
# ai: ⚠ ЭТОТ ФАЙЛ — НЕ РЕЗУЛЬТАТ ПРОХОДА ПО ЗЕМСКОВЫМ. Весь раздел о умерших за 1915 г.
# ai: прочитан, но ТАРГЕТИРОВАННО НА КЕКЕВЫХ, и Кекевых в нём нет ни одного. Запись ниже —
# ai: Земсков, замеченный попутно. Земсковы (двор 4 переписи 1897, свойственники Кикевых)
# ai: входят в проход начиная с 1914 г. и глубже; годы 1915–1919 на них НЕ проверялись,
# ai: так что отсутствие других Земсковых здесь НИЧЕГО не доказывает.
# ai:
# ai: Вычитано владельцем на странице 12.12.2026 (перенесено server-pull): все записи файла; ни одна не удержана.

DEFAULTS = RecordDefaults(residence="Дмитриевы Горы", status_male=PEASANT_MALE,
                          status_female=PEASANT_FEMALE)

dmitrievy_gory_deaths_1915 = death_records(
    "ГАВО", "590", "12", "199", "Дмитриевы Горы", "Покровская",
    1915,
    *page("187об",
          *death_month(Month.APRIL,
                       # ai: в источнике фамилия отца стоит в родительном падеже — «Николая Флорова ЗЕМСКАГО», то
                       # ai: есть прилагательная форма «Земскій», тогда как перепись 1897 г. пишет «Земсковъ»;
                       # ai: вариант сводить преференс-пином, не правкой имени. По вычитке владельца 12.12.2026 отец —
                       # ai: «Николай ФЛОРОВЪ Земскій» (прежде «Феодоров», и запись держалась за брата Игната Феодорова
                       # ai: Земскова, двор 4 № 3 переписи 1897): это Николай Флорович, с которым запись и сведена.
                       death(9, Gender.MALE, 26, 28,
                             deceased=person("Петръ"), age=21,
                             relatives=[relative(person("Николай", "Флоровъ", last_name_orig="Земский"), Relationship.FATHER)],
                             cause_of_death=CONSUMPTION),
                       ),
          ),
    # ai: Вторая волна (09.11.2026): мужья и дети замужних дочерей Кекевых; вычитано 12.12.2026.
    # ai: Раздел о умерших 1915 г. стоит на лл. 184об–196об (а не 219об–229об, как в шапке выше).
    *page("192об",
          *death_month(Month.SEPTEMBER,
                       # ai: Алексей Наумович Иванов — муж Елены Игнатиевны Кекевой (брак 1897 № 12); дочь Мария род. 10.03.1915
                       death(27, Gender.MALE, 3, 5,
                             deceased=person("Алексій", "Наумовъ", last_name_orig="Ивановъ"), age=36, cause_of_death="катар желудка"),
                       ),
          *death_month(Month.OCTOBER,
                       # ai: Иоанн — сын Петра Георгиевича Шимарянова и Александры Иоанновны Кекевой, род. 8.08.1915 (ч. 1, № м56)
                       death(30, Gender.MALE, 6, 8,
                             deceased=person("Іоаннъ"), age="2 мес",
                             relatives=[relative(person("Петръ", "Георгіевъ", last_name_orig="Шимаряновъ", status=SOLDIER, comment="запасный солдат"), Relationship.FATHER)],
                             cause_of_death=DEBILITY),
                       ),
          ),
    *page("194об",
          *death_month(Month.NOVEMBER,
                       # ai: Екатерина — дочь Марии Феодоровны Кекевой (брак 1896 № 8 с Феодором Петровичем Ореховым), вдовы с
                       # ai: 1905 г.; Екатерина род. в 1911 г. без отца
                       death(30, Gender.FEMALE, 17, 19,
                             deceased=person("Екатерина"), age=4,
                             relatives=[relative(person("Марія", "Ѳеодорова", last_name_orig="Орѣхова", status=PEASANT_WIDOW), Relationship.MOTHER)],
                             cause_of_death="ожог"),
                       ),
          ),
    defaults=DEFAULTS,
)
