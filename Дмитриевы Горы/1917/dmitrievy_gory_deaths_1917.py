from verso.ru.dsl import (Gender, Month, RecordDefaults, Relationship, death, death_month,
                          death_records, page, person, relative)
from verso.ru.dsl.causes_of_death import DEBILITY
from verso.ru.dsl.statuses import PEASANT_FEMALE, PEASANT_MALE, SOLDIER

# ai: Метрическая книга Покровской церкви с. Димитриевы Горы за 1917 г.,
# ai: часть третья «Объ умершихъ». ГАВО ф.590 оп.12 д.199, and NOT in one run:
# ai: январь — л. 284об (bound among the 1919 leaves, the year left blank on the
# ai: form), февраль и начало марта — л. 255об, the rest — лл. 248об–254об. See
# ai: ARCHIVES.md § «Оговорки по д. 199» → «1918 и 1919 гг.».
# ai:
# ai: TARGETED extract: only the КЕКЕВЪ family. Лл. 248об–254об were read first —
# ai: a bad dysentery year, most entries are infants «отъ дизентеріи» — and gave
# ai: the August entry. January and 255об were found on 30.09.2026: January adds
# ai: Николай, 255об names no Кекевъ.
# ai:
# ai: Вычитано владельцем на странице 14–15.12.2026 (все записи файла).

DEFAULTS = RecordDefaults(residence="Дмитриевы Горы", status_male=PEASANT_MALE,
                          status_female=PEASANT_FEMALE)

dmitrievy_gory_deaths_1917 = death_records(
    "ГАВО", "590", "12", "199", "Дмитриевы Горы", "Покровская",
    1917,
    *page("284об",
          *death_month(Month.JANUARY,
                       # ai: лист подшит в деле среди листов 1919 г., год на бланке не проставлен; 1917-й доказан счётом
                       # ai: (январь — м1–8, ж1; л. 255об продолжает с ж2 и м9) и Иоанном Андреевым Залетиным того же листа:
                       # ai: † 20 января «3 нед.», рождён 28 декабря 1916 (л. 215об, № м50). Это близнец Николай, рождённый
                       # ai: 1 мая 1914 (запись о рождении № м24, л. 130об): ему 2 г. 8 мес.; старший Николай этого отца
                       # ai: (рождён 1901) погребён в 1905 г. Причина смерти стоит на правой половине разворота, а её в деле нет
                       death(6, Gender.MALE, 23, 25,
                             deceased=person("Николай"), age=2,
                             relatives=[relative(person("Георгій", "Іоанновъ", last_name_orig="Кекевъ"), Relationship.FATHER)]),
                       ),
          ),
    *page("253об",
          *death_month(Month.AUGUST,
                       # ai: это младенец, рождённый 29 июля 1917 — запись о рождении № 21, л. 237об. Причина по вычитке
                       # ai: владельца 15.12.2026 — «слабосилие» (прежде «слабость»)
                       death(24, Gender.FEMALE, 17, 19,
                             deceased=person("Наталія"), age="3 нед",
                             relatives=[relative(person("Алексій", "Николаевъ", last_name_orig="Кекевъ", status=SOLDIER), Relationship.FATHER)],
                             cause_of_death=DEBILITY),
                       ),
          ),
    # ai: Вторая волна (09.11.2026): мужья и дети замужних дочерей Кекевых. Вычитано владельцем 15.12.2026.
    *page("255об",
          *death_month(Month.MARCH,
                       # ai: Павел Ипполитович Кузнецов — муж Марии Михайловны Кекевой (брак 1914 № 12); дочь Евдокия род. 20.02.1916,
                       # ai: †23.06.1916
                       death(10, Gender.MALE, 4, 6,
                             deceased=person("Павелъ", "Ипполитовъ", last_name_orig="Кузнецовъ"), age=22),
                       ),
          ),
    defaults=DEFAULTS,
)
