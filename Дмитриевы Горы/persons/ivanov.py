# ai: Дмитриевы Горы: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

# ai: Родился 7.11.1907 (мужская № 55; фамилия отца в записи не указана), умер 2.11.1909 (мужская №
# ai: 37), «2» года.
person("ivan_alekseevich_ivanov_1907",
       mention("r1:Дмитриевы Горы/590-12-198/1907/birth/m55/child", "ivan_alekseevich"),
       mention("r1:Дмитриевы Горы/590-12-198/1909/death/m37/deceased", "ivan_alekseevich_ivanov"))

# ai: Венчан 3.10.1897 (№ 12) с Еленой Игнатьевной Кекевой. При рождении сына Иоанна в 1907 году
# ai: (мужская № 55) записан без фамилии. Умер 3.09.1915 (мужская № 27), 36 лет.
person("aleksej_naumovich_ivanov",
       mention("r1:Дмитриевы Горы/590-12-197/1897/marriage/12/groom", "aleksej_naumovich_ivanov"),
       mention("r1:Дмитриевы Горы/590-12-197/1899/birth/m41/father", "aleksej_naumovich_ivanov"),
       mention("r1:Дмитриевы Горы/590-12-198/1900/death/m22/relative1", "aleksej_naumovich_ivanov"),
       mention("r1:Дмитриевы Горы/590-12-198/1901/birth/m8/father", "aleksej_naumovich_ivanov"),
       mention("r1:Дмитриевы Горы/590-12-198/1902/birth/f62/godfather", "aleksej_naumovich_ivanov"),
       mention("r1:Дмитриевы Горы/590-12-198/1903/birth/m11/father", "aleksej_naumovich_ivanov"),
       mention("r1:Дмитриевы Горы/590-12-198/1905/birth/m46/father", "aleksej_naumovich_ivanov"),
       mention("r1:Дмитриевы Горы/590-12-198/1907/birth/m55/father", "aleksej_naumovich"),
       mention("r1:Дмитриевы Горы/590-12-198/1909/death/m37/relative1", "aleksej_naumovich_ivanov"),
       mention("r1:Дмитриевы Горы/590-12-198/1910/birth/m14/father", "aleksej_naumovich_ivanov"),
       mention("r1:Дмитриевы Горы/590-12-199/1912/birth/m71/father", "aleksej_naumovich_ivanov"),
       mention("r1:Дмитриевы Горы/590-12-199/1915/birth/f21/father", "aleksej_naumovich_ivanov"),
       mention("r1:Дмитриевы Горы/590-12-199/1915/death/m27/deceased", "aleksej_naumovich_ivanov"))

person("elena_ignatievna_ivanova",
       mention("r1:Дмитриевы Горы/590-12-197/1897/marriage/12/bride", "elena_ignatievna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-197/1899/birth/m41/mother", "elena_ignatievna_ivanova"),
       mention("r1:Дмитриевы Горы/590-12-198/1901/birth/m8/mother", "elena_ignatievna_ivanova"),
       mention("r1:Дмитриевы Горы/590-12-198/1903/birth/m11/mother", "elena_ignatievna_ivanova"),
       mention("r1:Дмитриевы Горы/590-12-198/1905/birth/m46/mother", "elena_ignatievna_ivanova"),
       mention("r1:Дмитриевы Горы/590-12-198/1907/birth/m55/mother", "elena_ignatievna"),
       mention("r1:Дмитриевы Горы/590-12-198/1910/birth/m14/mother", "elena_ignatievna_ivanova"),
       mention("r1:Дмитриевы Горы/590-12-199/1912/birth/m71/mother", "elena_ignatievna_ivanova"),
       mention("r1:Дмитриевы Горы/590-12-199/1915/birth/f21/mother", "elena_ignatievna_ivanova"),
       mention("r1:Дмитриевы Горы/590-12-199/1916/death/f9/relative1", "elena_ignatievna_ivanova"))

# ai: Поручитель на венчании брата Алексея (1897, № 12) и восприемник его сына Андрея (1899, мужская
# ai: № 41).
person("petr_naumovich_ivanov",
       mention("r1:Дмитриевы Горы/590-12-197/1897/marriage/12/witness1", "petr_naumovich_ivanov"),
       mention("r1:Дмитриевы Горы/590-12-197/1899/birth/m41/godfather", "petr_naumovich_ivanov"))

# ai: Родился 1.07.1899 (мужская № 41), умер 17.08.1900 (мужская № 22) от поноса, «1 год».
person("andrej_alekseevich_ivanov_1899",
       mention("r1:Дмитриевы Горы/590-12-197/1899/birth/m41/child", "andrej_alekseevich_ivanov"),
       mention("r1:Дмитриевы Горы/590-12-198/1900/death/m22/deceased", "andrej_alekseevich_ivanov"))

# ai: Родился 6.03.1901 (мужская № 8). В 1912 году (мужская № 71) крестил брата Иоанна, хотя ему
# ai: было одиннадцать лет: старшего тёзки в семье нет.
person("vasilij_alekseevich_ivanov_1901",
       mention("r1:Дмитриевы Горы/590-12-198/1901/birth/m8/child", "vasilij_alekseevich_ivanov"),
       mention("r1:Дмитриевы Горы/590-12-199/1912/birth/m71/godfather", "vasilij_alekseevich_ivanov"))

# ai: Сестра Алексея и Петра Наумовичей, крестила у Алексея в 1901 (мужская № 8), 1903 (мужская №
# ai: 11), 1912 (мужская № 71) и 1915 (женская № 21) годах; с 1912 года она уже замужем, «Пысина».
person("elena_naumovna_ivanova",
       mention("r1:Дмитриевы Горы/590-12-198/1901/birth/m8/godmother", "elena_naumovna_ivanova"),
       mention("r1:Дмитриевы Горы/590-12-198/1903/birth/m11/godmother", "elena_naumovna_ivanova"),
       mention("r1:Дмитриевы Горы/590-12-199/1912/birth/m71/godmother", "elena_naumovna_pysina"),
       mention("r1:Дмитриевы Горы/590-12-199/1915/birth/f21/godmother", "elena_naumovna_pysina"),
       name=Name(aliases=["Пысина"]))

# ai: Родилась 10.03.1915 (женская № 21), умерла 5.04.1916 (женская № 9) от дизентерии, «1» год.
person("marija_alekseevna_ivanova_1915",
       mention("r1:Дмитриевы Горы/590-12-199/1915/birth/f21/child", "marija_alekseevna_ivanova"),
       mention("r1:Дмитриевы Горы/590-12-199/1916/death/f9/deceased", "marija"))
