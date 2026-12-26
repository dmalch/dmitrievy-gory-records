# ai: Дмитриевы Горы: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

person("elena_ignatievna_kekeva_1880",
       mention("r1:Дмитриевы Горы/590-12-196/1880/birth/f42/child", "elena_ignatievna"),
       mention("r1:Дмитриевы Горы/433-1-100/1897/household/4/member10", "elena_ignatievna_zemskova"))

# ai: Брат Игнатия Феодоровича; в 1893 году (женская № 9) крестил у него вместе с сестрой Марьей.
# ai: Это не Николай Флорович Кекев.
person("nikolaj_fedorovich_zemskov",
       mention("r1:Дмитриевы Горы/590-12-196/1884/marriage/17/groom", "nikolaj_fedorovich"),
       mention("r1:Дмитриевы Горы/590-12-197/1893/birth/f9/godfather", "nikolaj_fedorovich_kekev"),
       mention("r1:Дмитриевы Горы/433-1-100/1897/household/4/member5", "nikolaj_fedorovich_zemskov"),
       name=Name(maiden="Земсков", aliases=["Кекев"]))

person("praskovja_pavlovna_zemskova",
       mention("r1:Дмитриевы Горы/590-12-196/1884/marriage/17/bride", "praskovja_pavlovna"),
       mention("r1:Дмитриевы Горы/433-1-100/1897/household/4/member16", "praskovja_pavlovna_zemskova"))

person("nikolaj_andreevich_zemskov_1896",
       mention("r1:Дмитриевы Горы/433-1-100/1897/household/4/member20", "nikolaj_andreevich_zemskov"),
       mention("r1:Дмитриевы Горы/590-12-197/1897/death/m5/deceased", "nikolaj_andreevich_kekev"),
       name=Name(maiden="Земсков"))

person("feodora_daniilovna_zemskova",
       mention("r1:Дмитриевы Горы/556-111-681/1855/household/23/member197", "feodora_daniilovna"),
       mention("r1:Дмитриевы Горы/301-5-784/1858/household/42/member24", "feodora_daniilovna"),
       mention("r1:Дмитриевы Горы/433-1-100/1897/household/4/member2", "feodora_daniilovna_zemskova"))
