# ai: Дмитриевы Горы: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

# ai: Родилась 16.09.1906 (женская № 52), умерла 29.10.1907 (женская № 44), «1» год, «болезнь в
# ai: горле».
person("ljubov_ivanovna_jukacheva_1906",
       mention("r1:Дмитриевы Горы/590-12-198/1906/birth/f52/child", "ljubov_ivanovna_jukacheva"),
       mention("r1:Дмитриевы Горы/590-12-198/1907/death/f44/deceased", "ljubov_ivanovna"))

person("ivan_efimovich_jukachev",
       mention("r1:Дмитриевы Горы/590-12-197/1899/marriage/18/groom", "ivan_efimovich_jukachev"),
       mention("r1:Дмитриевы Горы/590-12-198/1904/birth/f48/father", "ivan_efimovich_jukachev"),
       mention("r1:Дмитриевы Горы/590-12-198/1906/birth/f52/father", "ivan_efimovich_jukachev"),
       mention("r1:Дмитриевы Горы/590-12-198/1907/death/f44/relative1", "ivan_efimovich_jukachev"),
       mention("r1:Дмитриевы Горы/590-12-198/1909/birth/m19/father", "ivan_efimovich_jukachev"),
       mention("r1:Дмитриевы Горы/590-12-198/1909/death/m46/relative1", "ivan_efimovich_jukachev"),
       mention("r1:Дмитриевы Горы/590-12-198/1910/birth/f45/father", "ivan_efimovich_jukachev"),
       mention("r1:Дмитриевы Горы/590-12-199/1913/birth/f11/father", "ivan_efimovich_jukachev"),
       mention("r1:Дмитриевы Горы/590-12-199/1916/death/f35/relative1", "ivan_efimovich_jukachev"),
       mention("r1:Дмитриевы Горы/590-12-199/1918/birth/m12/father", "ivan_efimovich_jukachev"),
       mention("r1:Дмитриевы Горы/590-12-200/1919/birth/m71/father", "ivan_efimovich_jukachev"))

# ai: Родилась 11.02.1913 (женская № 11), умерла 27.12.1916 (женская № 35). Возраст в погребении,
# ai: «5», завышен: ей было 3 года 10 месяцев; другой Марии у этой пары не нашлось.
person("marija_ivanovna_jukacheva_1913",
       mention("r1:Дмитриевы Горы/590-12-199/1913/birth/f11/child", "marija_ivanovna_jukacheva"),
       mention("r1:Дмитриевы Горы/590-12-199/1916/death/f35/deceased", "marija_ivanovna"))

# ai: Родился 16.03.1909 (мужская № 19), умер 24.11.1909 (мужская № 46), «8 месяцев».
person("aleksej_ivanovich_jukachev_1909",
       mention("r1:Дмитриевы Горы/590-12-198/1909/birth/m19/child", "aleksej_ivanovich_jukachev"),
       mention("r1:Дмитриевы Горы/590-12-198/1909/death/m46/deceased", "aleksej_ivanovich_jukachev"))

# ai: Дочь Романа Андреева и Агафьи Прокопьевой, родилась 14.03.1877 (женская № 19); 10.11.1899
# ai: вышла за Ивана Ефимовича Юкачева. В том же году, ещё девицей, крестила у сестры Дарьи Рыбкиной
# ai: (мужская № 17).
person("matrona_romanovna_kekeva",
       mention("r1:Дмитриевы Горы/590-12-195/1877/birth/f19/child", "matrona_romanovna"),
       mention("r1:Дмитриевы Горы/590-12-197/1892/birth/m42/godmother", "matrona_romanovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-197/1899/birth/m17/godmother", "matrona_romanovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-197/1899/marriage/18/bride", "matrona_romanovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1904/birth/f48/mother", "matrona_romanovna_jukacheva"),
       mention("r1:Дмитриевы Горы/590-12-198/1906/birth/f52/mother", "matrona_romanovna_jukacheva"),
       mention("r1:Дмитриевы Горы/590-12-198/1909/birth/m19/mother", "matrona_romanovna_jukacheva"),
       mention("r1:Дмитриевы Горы/590-12-198/1910/birth/f45/mother", "matrona_romanovna_jukacheva"),
       mention("r1:Дмитриевы Горы/590-12-199/1913/birth/f11/mother", "matrona_romanovna_jukacheva"),
       mention("r1:Дмитриевы Горы/590-12-199/1918/birth/m12/mother", "matrona_romanovna_jukacheva"),
       mention("r1:Дмитриевы Горы/590-12-200/1919/birth/m71/mother", "matrona_romanovna_jukacheva"),
       name=Name(aliases=["Юкачева"]))

# ai: Родилась 14.08.1904 (женская № 48); девицей, пятнадцати лет, крестила брата Василия (1919,
# ai: мужская № 71).
person("natalja_ivanovna_jukacheva_1904",
       mention("r1:Дмитриевы Горы/590-12-198/1904/birth/f48/child", "natalja_ivanovna_jukacheva"),
       mention("r1:Дмитриевы Горы/590-12-200/1919/birth/m71/godmother", "natalja_ivanovna_jukacheva"))
