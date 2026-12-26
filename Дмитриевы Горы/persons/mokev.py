# ai: Дмитриевы Горы: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

# ai: Отец в 1899 году (мужская № 28), жена Агафья Феодорова; крестил у Михаила Феодоровича Кекева
# ai: (1893, женская № 10, и 1904, женская № 13) и у Феодора Ивановича Кекева (1895, мужская № 44).
# ai: Агафья Феодорова Мокева, восприемница 1896 года (женская № 1), с его женой не сведена: слово о
# ai: её звании, «девица», на листе испорчено.
person("ivan_alekseevich_mokev",
       mention("r1:Дмитриевы Горы/590-12-197/1893/birth/f10/godfather", "ivan_alekseevich_mokev"),
       mention("r1:Дмитриевы Горы/590-12-197/1895/birth/m44/godfather", "ivan_alekseevich_mokev"),
       mention("r1:Дмитриевы Горы/590-12-197/1899/birth/m28/father", "ivan_alekseevich_mokev"),
       mention("r1:Дмитриевы Горы/590-12-198/1904/birth/f13/godfather", "ivan_alekseevich_mokev"))
