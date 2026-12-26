# ai: Дмитриевы Горы: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

# ai: Второй муж Натальи Евфимиевны, вдовы Андрея Ивановича Кекева; жених 1904 года (№ 6), вдовец,
# ai: 42 лет.
person("aleksej_nikolaevich_proshin",
       mention("r1:Дмитриевы Горы/590-12-198/1904/marriage/6/groom", "aleksej_nikolaevich_proshin"),
       mention("r1:Дмитриевы Горы/590-12-198/1905/birth/f14/father", "aleksej_nikolaevich_proshin"),
       mention("r1:Дмитриевы Горы/590-12-198/1909/death/f55/relative1", "aleksej_nikolaevich_proshin"),
       mention("r1:Дмитриевы Горы/590-12-199/1913/birth/f33/father", "aleksej_nikolaevich_proshin"),
       mention("r1:Дмитриевы Горы/590-12-199/1913/death/f24/relative1", "aleksej_nikolaevich_proshin"))

# ai: Родилась 4.02.1905 (женская № 14), умерла 22.11.1909 (женская № 55), «4¾ лет».
person("evdokija_alekseevna_proshina_1905",
       mention("r1:Дмитриевы Горы/590-12-198/1905/birth/f14/child", "evdokija_alekseevna_proshina"),
       mention("r1:Дмитриевы Горы/590-12-198/1909/death/f55/deceased", "evdokija_alekseevna"))

# ai: Родилась 2.07.1913 (женская № 33), погребена 10.07.1913 (женская № 24), «1 неделя».
person("marija_alekseevna_proshina_1913",
       mention("r1:Дмитриевы Горы/590-12-199/1913/birth/f33/child", "marija_alekseevna_proshina"),
       mention("r1:Дмитриевы Горы/590-12-199/1913/death/f24/deceased", "marija_alekseevna"))

# ai: Восприемник двух детей 1913 года (женские № 35 и 61).
person("vasilij_nikiforovich_proshin",
       mention("r1:Дмитриевы Горы/590-12-199/1913/birth/f35/godfather", "vasilij_nikiforovich_proshin"),
       mention("r1:Дмитриевы Горы/590-12-199/1913/birth/f61/godfather", "vasilij_nikiforovich_proshin"))
