# ai: Дмитриевы Горы: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

person("anastasija_petrovna_abashina",
       mention("r1:Дмитриевы Горы/590-12-196/1883/marriage/22/bride", "anastasija_petrovna"),
       mention("r1:Дмитриевы Горы/590-12-196/1888/birth/f10/mother", "anastasija_petrovna_abashina"))

person("fedor_fedorovich_abashin",
       mention("r1:Дмитриевы Горы/590-12-196/1883/marriage/22/groom", "fedor_fedorovich"),
       mention("r1:Дмитриевы Горы/590-12-196/1888/birth/f10/father", "fedor_fedorovich_abashin"),
       mention("r1:Дмитриевы Горы/590-12-196/1888/marriage/23/witness1", "fedor_fedorovich_abashin"),
       mention("r1:Дмитриевы Горы/590-12-197/1899/birth/m70/godfather", "fedor_fedorovich_abashin"))
