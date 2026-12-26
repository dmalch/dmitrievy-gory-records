# ai: Дмитриевы Горы: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

# ai: «Крестьянская девица», дважды крестила вместе с Иваном Михайловичем Кекевым: 1889 (женская №
# ai: 11) и 1890 (женская № 34).
person("matrona_efimovna_polzhkova",
       mention("r1:Дмитриевы Горы/590-12-196/1889/birth/f11/godmother", "matrona_efimovna_polzhkova"),
       mention("r1:Дмитриевы Горы/590-12-196/1890/birth/f34/godmother", "matrona_efimovna_polzhkova"))
