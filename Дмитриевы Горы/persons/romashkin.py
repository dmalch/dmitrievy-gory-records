# ai: Дмитриевы Горы: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

person("andrej_filippovich_romashin",
       mention("r1:Дмитриевы Горы/590-12-198/1904/marriage/12/witness1", "andrej_filippovich_romashin"),
       mention("r1:Дмитриевы Горы/590-12-198/1904/marriage/13/witness4", "andrej_filippovich_romashin"),
       mention("r1:Дмитриевы Горы/590-12-198/1905/marriage/18/witness1", "andrej_filippovich_romashin"),
       name=Name(surname="Ромашкин", aliases=["Ромашин"]))
