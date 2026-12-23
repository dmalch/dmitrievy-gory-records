from verso.ru.dsl import (Gender, Month, RecordDefaults, Relationship, death, death_month,
                          death_records, page, person, relative)
from verso.ru.dsl.causes_of_death import SCARLATINA
from verso.ru.dsl.statuses import PEASANT_FEMALE, PEASANT_MALE, SOLDIER

# ai: Метрическая книга Покровской церкви с. Димитриевы Горы за 1906 г.,
# ai: часть третья «О умерших». ГАВО ф.590 оп.12 д.**198**, лл. 320–333об
# ai: (титул — л. 320, записи — на лл. 320об–333об). Итог года: м69 + ж55.
# ai:
# ai: Прочитано на ОБЕ фамилии. Кекевых трое, и все три — девочки, унесённые одной
# ai: и той же **осенне-зимней волной скарлатины**; Земсковых нет.
# ai:
# ai: ⚠ **Скарлатина 1906/07 гг. — самое смертоносное, что видели прочитанные годы
# ai: этого прихода.** Она берёт октябрь, ноябрь и декабрь почти без остатка (на
# ai: л. 328 подряд восемь «отъ Скарлатины» из десяти, на л. 332 — семь из
# ai: одиннадцати) и не кончается с годом: январь 1907 г. даёт десять погребений из
# ai: одиннадцати той же причины (ч. 3 1907 г., л. 370). За три месяца она уносит
# ai: у Кекевых троих: двух дочерей Михаила Феодорова (записи ниже) и дочь Евфимия
# ai: Иоаннова, а в январе — сына Феодора Иоаннова.
# ai:
# ai: Proofread by the owner on the review page (server), 01.12.2026.

DEFAULTS = RecordDefaults(residence="Дмитриевы Горы", status_male=PEASANT_MALE,
                          status_female=PEASANT_FEMALE)

dmitrievy_gory_deaths_1906 = death_records(
    "ГАВО", "590", "12", "198", "Дмитриевы Горы", "Покровская",
    1906,
    *page("327об",
          *death_month(Month.OCTOBER,
                       death(28, Gender.FEMALE, 18, 20,
                             deceased=person("Матрона"), age="8 мес",
                             relatives=[relative(person("Михаилъ", "Ѳеодоровъ", last_name_orig="Кекевъ", status=SOLDIER, comment="запасный солдат"), Relationship.FATHER)],
                             cause_of_death=SCARLATINA,
                             comment="это девочка, рождённая 20 февраля того же года (запись о рождении № ж11, "
                                     "л. 293об): оба конца жизни в одной книге, и возраст сходится день в день. "
                                     "Через четыре дня отец хоронит и вторую дочь (запись № ж30 ниже)"),
                       # ai: старшая дочь той же пары, рождённая **8 февраля 1904 г.** (запись о рождении № ж13,
                       # ai: л. 215об 1904 г.); «2¾» источника точны почти до месяца. Двух дочерей Михаил Феодоров
                       # ai: потерял за четыре дня; больше о его семье корпус пока не знает ничего, кроме имени
                       # ai: жены (Мария Саввина) ⚠ **Первенство снято 05.09.2026**: Михаил Федорович Кекев назван
                       # ai: раньше — рождение 1893 № 10, 1893-04-08.
                       death(30, Gender.FEMALE, 22, 25,
                             deceased=person("Евдокія"), age="2¾",
                             relatives=[relative(person("Михаилъ", "Ѳеодоровъ", last_name_orig="Кекевъ", status=SOLDIER, comment="запасный солдат"), Relationship.FATHER)],
                             cause_of_death=SCARLATINA),
                       ),
          ),
    *page("331об",
          *death_month(Month.DECEMBER,
                       # ai: ЭТО девочка, рождённая **21 марта 1905 г.** (запись о рождении № ж26, л. 254об 1905
                       # ai: г.); «два года» источника округлены — ей был год и восемь месяцев. Имя пары
                       # ai: освободилось и было дано снова — вторая Мария родилась у Евфимия Иоаннова и Марии
                       # ai: Васильевой 21 марта 1908 г. (л. 388об); между ними, 16 января 1907 г., родилась Анна,
                       # ai: умершая полутора лет (л. 334об 1907 г., л. 414об 1908 г.). Трое подряд, и только
                       # ai: третья выжила
                       death(49, Gender.FEMALE, 5, 7,
                             deceased=person("Марія"), age=2,
                             relatives=[relative(person("Евфимій", "Іоанновъ", last_name_orig="Кекевъ", status=SOLDIER, comment="запасный солдат"), Relationship.FATHER)],
                             cause_of_death=SCARLATINA),
                       ),
          ),
    # ai: Вторая волна (09.11.2026): дети замужних дочерей Кекевых и Кузиных, найденные по имени мужа. Вычитаны 01.12.2026.
    *page("324об",
          *death_month(Month.JULY,
                       # ai: Мария — дочь Григория Петровича Рыбкина и Дарьи Романовны Кекевой, род. 7.07.1906 (ч. 1, № ж31)
                       death(13, Gender.FEMALE, 26, 28,
                             deceased=person("Марія"), age="3 нед",
                             relatives=[relative(person("Григорій", "Петровъ", last_name_orig="Рыбкинъ"), Relationship.FATHER)]),
                       ),
          ),
    *page("326об",
          *death_month(Month.SEPTEMBER,
                       # ai: Андрей — сын Максима Архипповича Ипаткина и Феодосии Павловны Кузиной, род. 10.08.1902 (1902 ч. 1, № м45)
                       death(36, Gender.MALE, 26, 28,
                             deceased=person("Андрей"), age=4,
                             relatives=[relative(person("Максимъ", "Архиповъ", last_name_orig="Ипаткинъ"), Relationship.FATHER)],
                             cause_of_death=SCARLATINA),
                       ),
          ),
    defaults=DEFAULTS,
)
