# ai: Дмитриевы Горы: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

# ai: Отец Агафьи (рождение 1885, женская № 9) и Натальи (рождение 1887, женская № 50), жена Марья
# ai: Павлова.
person("adrian_mihajlovich_burmistrov",
       mention("r1:Дмитриевы Горы/590-12-196/1885/birth/f9/father", "adrian_mihajlovich_burmistrov"),
       mention("r1:Дмитриевы Горы/590-12-196/1887/birth/f50/father", "adrian_mihajlovich_burmistrov"))

person("marija_pavlovna_burmistrova",
       mention("r1:Дмитриевы Горы/590-12-196/1885/birth/f9/mother", "marija_pavlovna_burmistrova"),
       mention("r1:Дмитриевы Горы/590-12-196/1887/birth/f50/mother", "marija_pavlovna_burmistrova"))
