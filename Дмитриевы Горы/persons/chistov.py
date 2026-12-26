# ai: Дмитриевы Горы: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

# ai: Чистова, она же «Частова» в 1888 году (мужская № 79).
person("aleksandra_maksimovna_chistova",
       mention("r1:Дмитриевы Горы/590-12-196/1883/birth/f52/mother", "aleksandra_maksimovna_chistova"),
       mention("r1:Дмитриевы Горы/590-12-196/1888/birth/m79/mother", "aleksandra_maksimovna_chastova"),
       name=Name(aliases=["Частова"]))
