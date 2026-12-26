# ai: Дмитриевы Горы: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

# ai: Урождённая Маслихина, родилась 27.03.1882 (женская № 29) у Иродиона Филиппова и Евдокии
# ai: Александровой; невеста 1900 года (№ 26), 18 лет 6 месяцев.
person("elena_irodionovna_mazilihina",
       mention("r1:Дмитриевы Горы/590-12-196/1882/birth/f29/child", "elena_irodionovna_maslihina"),
       mention("r1:Дмитриевы Горы/590-12-198/1900/marriage/26/bride", "elena_irodionovna_maslihina"),
       mention("r1:Дмитриевы Горы/590-12-198/1902/birth/f60/mother", "elena_irodionovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1908/birth/m2/mother", "elena_irodionovna_kekeva"),
       name=Name(maiden="Маслихина"))

# ai: «Крестьянский сын», крестил у Рыбкиных (1906, женская № 31) и у Мирошкиных (1907, женская №
# ai: 28, и 1909, мужская № 30).
person("pavel_maksimovich_maslihin",
       mention("r1:Дмитриевы Горы/590-12-198/1906/birth/f31/godfather", "pavel_maksimovich_maslihin"),
       mention("r1:Дмитриевы Горы/590-12-198/1907/birth/f28/godfather", "pavel_maksimovich_maslihin"),
       mention("r1:Дмитриевы Горы/590-12-198/1909/birth/m30/godfather", "pavel_maksimovich_maslihin"))

# ai: Отец Алексея (рождение 1880, мужская № 13, без фамилии) и Елены (1882, женская № 29,
# ai: «Маслихин»); жена Евдокия Александрова.
person("irodion_filippovich_maslihin",
       mention("r1:Дмитриевы Горы/590-12-196/1880/birth/m13/father", "irodion_filippovich"),
       mention("r1:Дмитриевы Горы/590-12-196/1882/birth/f29/father", "irodion_filippovich_maslihin"))

person("evdokija_aleksandrovna_maslihina",
       mention("r1:Дмитриевы Горы/590-12-196/1880/birth/m13/mother", "evdokija_aleksandrovna"),
       mention("r1:Дмитриевы Горы/590-12-196/1882/birth/f29/mother", "evdokija_aleksandrovna_maslihina"))

# ai: Родился 5.02.1880 (мужская № 13, без фамилии); запасной солдат, трижды крестил в 1910 году
# ai: (мужские № 1 и 45, женская № 45).
person("aleksej_irodionovich_maslihin_1880",
       mention("r1:Дмитриевы Горы/590-12-196/1880/birth/m13/child", "aleksej_irodionovich"),
       mention("r1:Дмитриевы Горы/590-12-198/1910/birth/m1/godfather", "aleksej_irodionovich_maslihin"),
       mention("r1:Дмитриевы Горы/590-12-198/1910/birth/m45/godfather", "aleksej_irodionovich_maslihin"),
       mention("r1:Дмитриевы Горы/590-12-198/1910/birth/f45/godfather", "aleksej_irodionovich_maslihin"))

# ai: Дважды крестил у Мирошкиных: 1890 (мужская № 16) и 1893 (женская № 35).
person("maksim_petrovich_maslihin",
       mention("r1:Дмитриевы Горы/590-12-196/1890/birth/m16/godfather", "maksim_petrovich_maslihin"),
       mention("r1:Дмитриевы Горы/590-12-197/1893/birth/f35/godfather", "maksim_petrovich_maslihin"))
