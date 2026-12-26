# ai: Дмитриевы Горы: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

person("tihon__ekzempljarskij",
       mention("r1:Дмитриевы Горы/556-106-557/1833/birth/f21/father", "tihon_ekzempljarskij"),
       mention("r1:Дмитриевы Горы/556-106-599/1836/birth/m41/father", "tihon_ekzempljarskij"))

person("anna_stepanovna_ekzempljarskaja",
       mention("r1:Дмитриевы Горы/556-106-557/1833/birth/f21/mother", "anna_stepanovna_ekzempljarskaja"),
       mention("r1:Дмитриевы Горы/556-106-599/1836/birth/m41/mother", "anna_stepanovna_ekzempljarskaja"))
