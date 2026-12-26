# ai: Дмитриевы Горы: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

# ai: Венчан 2.10.1894 (№ 26) с Ксенией Ивановной Кекевой; умер 10.04.1916 (мужская № 18), 40 лет,
# ai: «рак желудка».
person("petr_ivanovich_shikov",
       mention("r1:Дмитриевы Горы/590-12-197/1894/marriage/26/groom", "petr_ivanovich_shikov"),
       mention("r1:Дмитриевы Горы/590-12-197/1898/birth/m42/father", "petr_ivanovich_shikov"),
       mention("r1:Дмитриевы Горы/590-12-198/1901/birth/f36/father", "petr_ivanovich_shikov"),
       mention("r1:Дмитриевы Горы/590-12-198/1902/marriage/14/witness2", "petr_ivanovich_shikov"),
       mention("r1:Дмитриевы Горы/590-12-198/1906/birth/m15/father", "petr_ivanovich_shikov"),
       mention("r1:Дмитриевы Горы/590-12-198/1908/birth/f33/father", "petr_ivanovich_shikov"),
       mention("r1:Дмитриевы Горы/590-12-199/1913/birth/f43/father", "petr_ivanovich_shikov"),
       mention("r1:Дмитриевы Горы/590-12-199/1916/death/m18/deceased", "petr_ivanovich_shikov"))

# ai: Урождённая Кекева, жена Петра Ивановича; младший сын (1916, мужская № 31) родился уже после
# ai: смерти мужа.
person("ksenija_ivanovna_shikova",
       mention("r1:Дмитриевы Горы/590-12-197/1894/marriage/26/bride", "ksenija_ivanovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-197/1898/birth/m42/mother", "ksenija_ivanovna_shikova"),
       mention("r1:Дмитриевы Горы/590-12-198/1901/birth/f36/mother", "ksenija_ivanovna_shikova"),
       mention("r1:Дмитриевы Горы/590-12-198/1906/birth/m15/mother", "ksenija_ivanovna_shikova"),
       mention("r1:Дмитриевы Горы/590-12-198/1908/birth/f33/mother", "ksenija_ivanovna_shikova"),
       mention("r1:Дмитриевы Горы/590-12-199/1913/birth/f43/mother", "ksenija_ivanovna_shikova"),
       mention("r1:Дмитриевы Горы/590-12-199/1916/birth/m31/mother", "ksenija_ivanovna_shikova"),
       mention("r1:Дмитриевы Горы/590-12-199/1916/death/f34/relative1", "ksenija_ivanovna_shikova"))

# ai: Родилась 19.08.1913 (женская № 43), погребена 27.11.1916 (женская № 34), «3» лет.
person("natalja_petrovna_shikova_1913",
       mention("r1:Дмитриевы Горы/590-12-199/1913/birth/f43/child", "natalja_petrovna_shikova"),
       mention("r1:Дмитриевы Горы/590-12-199/1916/death/f34/deceased", "natalja"))

# ai: Родился в 1898 году (мужская № 42); в 1916-м (мужская № 31) крестил младшего брата.
person("ivan_petrovich_shikov_1898",
       mention("r1:Дмитриевы Горы/590-12-197/1898/birth/m42/child", "ivan_petrovich_shikov"),
       mention("r1:Дмитриевы Горы/590-12-199/1916/birth/m31/godfather", "ivan_petrovich_shikov"))

# ai: Родился 10.03.1906 (мужская № 15); тринадцати лет крестил у тётки Александры Шимаряновой
# ai: (1919, женская № 71).
person("aleksej_petrovich_shikov_1906",
       mention("r1:Дмитриевы Горы/590-12-198/1906/birth/m15/child", "aleksej_petrovich_shikov"),
       mention("r1:Дмитриевы Горы/590-12-200/1919/birth/f71/godfather", "aleksej_petrovich_shikov"))
