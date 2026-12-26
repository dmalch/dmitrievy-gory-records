# ai: Дмитриевы Горы: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

person("pelageja_jakovlevna",
       mention("r1:Дмитриевы Горы/556-106-466/1825/birth/f48/mother", "pelageja_jakovlevna_dybkova"),
       mention("r1:Дмитриевы Горы/556-106-476/1826/birth/m88/mother", "pelageja_jakovlevna"),
       mention("r1:Дмитриевы Горы/556-106-500/1828/birth/f70/mother", "pelageja_jakovlevna_dybkova"))

person("nikolaj_ivanovich_dybkov",
       mention("r1:Дмитриевы Горы/556-106-466/1825/birth/f48/father", "nikolaj_dybkov"),
       mention("r1:Дмитриевы Горы/556-106-476/1826/birth/m88/father", "nikolaj_ivanovich"),
       mention("r1:Дмитриевы Горы/556-106-500/1828/birth/f70/father", "nikolaj_dybkov"))
