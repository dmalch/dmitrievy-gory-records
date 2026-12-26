# ai: Дмитриевы Горы: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

# ai: Девица, крестила у братьев Шимаряновых в 1915 году: у Александра Георгиевича (женская № 5) и у
# ai: Петра Георгиевича (мужская № 56). Отец, по-видимому, унтер-офицер Косма Петров Хохлов.
person("marija_kuzminichna_hohlova",
       mention("r1:Дмитриевы Горы/590-12-199/1915/birth/f5/godmother", "marija_kuzminichna_hohlova"),
       mention("r1:Дмитриевы Горы/590-12-199/1915/birth/m56/godmother", "marija_kuzminichna_hohlova"))
