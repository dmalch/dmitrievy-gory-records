# ai: Дмитриевы Горы: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

person("marija_ivanovna_orehova",
       mention("r1:Дмитриевы Горы/590-12-199/1912/marriage/20/bride", "marija_ivanovna_orehova"),
       mention("r1:Дмитриевы Горы/590-12-199/1914/birth/m38/mother", "marija_ivanovna_kekeva"))

# ai: «Крестьянская девица», в 1910 году крестила сестру Александру (женская № 13), в 1913-м — Анну,
# ai: дочь Григория Андреевича Кекева (женская № 61).
person("nadezhda_efimovna_kekeva_1895",
       mention("r1:Дмитриевы Горы/590-12-197/1895/birth/f43/child", "nadezhda_efimovna_kekeva"),
       mention("r1:Дмитриевы Горы/433-1-101/1897/household/7/member12", "nadezhda_efimovna_kikeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1910/birth/f13/godmother", "nadezhda_efimovna_kikeva"),
       mention("r1:Дмитриевы Горы/590-12-199/1914/marriage/13/bride", "nadezhda_efimovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-199/1913/birth/f61/godmother", "nadezhda_efimovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-199/1917/birth/f24/mother", "nadezhda_efimovna_orehova"),
       mention("r1:Дмитриевы Горы/590-12-200/1919/birth/m64/mother", "nadezhda_efimovna_orehova"),
       name=Name(surname="Орехова", maiden="Кекева", aliases=["Кикева"]))

# ai: Венчан 18.08.1896 (№ 8) с Марией Феодоровной Кекевой. К 1905 году она вдова.
person("fedor_petrovich_orehov",
       mention("r1:Дмитриевы Горы/590-12-197/1896/marriage/8/groom", "fedor_petrovich_orehov"),
       mention("r1:Дмитриевы Горы/590-12-197/1897/birth/f58/father", "fedor_petrovich_orehov"),
       mention("r1:Дмитриевы Горы/590-12-197/1899/birth/m70/father", "fedor_petrovich_orehov"),
       mention("r1:Дмитриевы Горы/590-12-198/1902/birth/m18/father", "fedor_petrovich_orehov"))

# ai: Урождённая Кекева, сестра Михаила и Игнатия Феодоровичей: девицей крестила у обоих братьев семь
# ai: раз за 1887–1894 годы. 18.08.1896 (№ 8), 22 лет, вышла за Феодора Петровича Орехова; поручители
# ai: по невесте — Николай и Михаил Феодоровичи Кекевы. В 1899 году (женская № 10) у Михаила крестит
# ai: «Марія Ѳеодорова Орѣхова»: писец начал «Кекева» и исправил. В 1905 году уже вдова; вдовой
# ai: крестила у Михаила (1906, женская № 11) и, вероятно, у Феодора Ивановича Кекева (1907, женская
# ai: № 82). Отца детей 1905 (мужская № 59), 1908 (женская № 46) и 1911 (женская № 69) годов записи
# ai: не называют.
person("marija_fedorovna_orehova",
       mention("r1:Дмитриевы Горы/590-12-196/1887/birth/f39/godmother", "marija_fedorovna"),
       mention("r1:Дмитриевы Горы/590-12-196/1888/birth/m74/godmother", "marija_fedorovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-197/1891/birth/m14/godmother", "marija_fedorovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-197/1893/birth/f9/godmother", "marija_fedorovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-197/1893/birth/f10/godmother", "marija_fedorovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-197/1894/birth/m37/godmother", "marija_fedorovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-197/1894/birth/m52/godmother", "marija_fedorovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-197/1896/marriage/8/bride", "marija_fedorovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-197/1897/birth/f58/mother", "marija_fedorovna_orehova"),
       mention("r1:Дмитриевы Горы/590-12-197/1899/birth/m70/mother", "marija_fedorovna_orehova"),
       mention("r1:Дмитриевы Горы/590-12-197/1899/birth/f10/godmother", "marija_fedorovna_orehova"),
       mention("r1:Дмитриевы Горы/590-12-198/1902/birth/m18/mother", "marija_fedorovna_orehova"),
       mention("r1:Дмитриевы Горы/590-12-198/1905/birth/m59/mother", "marija_fedorovna_orehova"),
       mention("r1:Дмитриевы Горы/590-12-198/1906/birth/f11/godmother", "marija_fedorovna_orehova"),
       mention("r1:Дмитриевы Горы/590-12-198/1907/birth/f82/godmother", "marija_fedorovna_orehova"),
       mention("r1:Дмитриевы Горы/590-12-198/1908/birth/f46/mother", "marija_fedorovna_orehova"),
       mention("r1:Дмитриевы Горы/590-12-199/1911/birth/f69/mother", "marija_fedorovna_orehova"),
       mention("r1:Дмитриевы Горы/590-12-199/1915/death/f30/relative1", "marija_fedorovna_orehova"),
       name=Name(surname="Орехова", maiden="Кекева"))

# ai: Венчан 3.10.1899 (№ 14) с Евдокией Ивановной Кекевой; в 1901 году (женская № 36) крестил у её
# ai: сестры Ксении Шиковой.
person("aleksej_semenovich_orehov",
       mention("r1:Дмитриевы Горы/590-12-197/1899/marriage/14/groom", "aleksej_semenovich_orehov"),
       mention("r1:Дмитриевы Горы/590-12-198/1901/birth/f36/godfather", "aleksej_semenovich_orehov"))

# ai: Жених 1914 года (№ 13), муж Надежды Евфимиевны Кекевой.
person("mihail_lazarevich_orehov",
       mention("r1:Дмитриевы Горы/590-12-199/1914/marriage/13/groom", "mihail_lazarevich_orehov"),
       mention("r1:Дмитриевы Горы/590-12-199/1917/birth/f24/father", "mihail_lazarevich_orehov"),
       mention("r1:Дмитриевы Горы/590-12-200/1919/birth/m64/father", "mihail_lazarevich_orehov"))

# ai: Дочь вдовы Марии Феодоровны Ореховой: родилась 19.11.1911 (женская № 69), погребена 19.11.1915
# ai: (женская № 30), «4» лет, «от ожога».
person("ekaterina_orehova_1911",
       mention("r1:Дмитриевы Горы/590-12-199/1911/birth/f69/child", "ekaterina_orehova"),
       mention("r1:Дмитриевы Горы/590-12-199/1915/death/f30/deceased", "ekaterina"))

# ai: Сестра Михаила Лазаревича, крестила обоих его детей: в 1917 году (женская № 24) девицей, в
# ai: 1919-м (мужская № 64) уже замужем, Крайнова.
person("natalja_lazarevna_orehova",
       mention("r1:Дмитриевы Горы/590-12-199/1917/birth/f24/godmother", "natalja_lazarevna_orehova"),
       mention("r1:Дмитриевы Горы/590-12-200/1919/birth/m64/godmother", "natalja_lazarevna_krajnova"),
       name=Name(surname="Крайнова", maiden="Орехова"))
