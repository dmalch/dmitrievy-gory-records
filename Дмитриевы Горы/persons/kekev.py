# ai: Дмитриевы Горы: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, Residence, mention, person

person("andrej_dmitrievich_kekev",
       mention("r1:Дмитриевы Горы/433-1-101/1897/household/5/member6", "andrej_dmitrievich_kikev"),
       mention("r1:Дмитриевы Горы/590-12-198/1900/marriage/26/groom", "andrej_dmitrievich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1902/birth/f60/father", "andrej_dmitrievich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1902/death/f39/relative1", "andrej_dmitrievich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1908/birth/m2/father", "andrej_dmitrievich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-199/1911/birth/m16/godfather", "andrej_dmitrievich_kekev"),
       mention("r1:Дмитриевы Горы/card/wwi/chelovek_donesenie13687918/person", "andrej_dmitrievich_kikev"),
       mention("r1:Дмитриевы Горы/card/wwi/chelovek_donesenie13692869/person", "andrej_dmitrievich_kikeev"),
       name=Name(aliases=["Кикев", "Кикеев"]))

# ai: Вдова; в 1887 году (женская № 85) крестила у Степана Иванова Кекева. По переписи 1897 года оба
# ai: живут во дворе 7.
person("efrosinija_prokopievna",
       mention("r1:Дмитриевы Горы/590-12-195/1871/birth/f16/mother", "efrosinija_prokopievna"),
       mention("r1:Дмитриевы Горы/590-12-195/1878/birth/m70/mother", "efrosinija_prokopievna"),
       mention("r1:Дмитриевы Горы/590-12-196/1887/birth/f85/godmother", "efrosinija_prokopievna_kekeva"),
       mention("r1:Дмитриевы Горы/433-1-101/1897/household/7/member6", "efrosinija_prokopievna_kikeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1909/death/f2/deceased", "efrosinija_prokopievna_kekeva"),
       name=Name(surname="Кекева", aliases=["Кикева"]))

person("feodosija_ivanovna_purkova",
       mention("r1:Дмитриевы Горы/590-12-198/1907/birth/f10/godmother", "feodosija_ivanovna_pupkova"),
       mention("r1:Дмитриевы Горы/590-12-199/1913/marriage/10/bride", "feodosija_ivanovna_pupkova"),
       mention("r1:Дмитриевы Горы/590-12-199/1914/birth/m54/mother", "feodosija_ivanovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-200/1919/birth/m34/mother", "feodosija_ivanovna_kekeva"),
       name=Name(aliases=["Кекева"]))

# ai: Родился 20.10.1892 (мужская № 52), венчан 3.10.1912 (№ 20) с Марией Ивановной Ореховой.
# ai: Отчество пишут по-разному: восприемник 1909 года (женская № 51), «Силиверстов», — тоже он.
person("jakov_silvestrovich_kekev",
       mention("r1:Дмитриевы Горы/590-12-197/1892/birth/m52/child", "jakov_silvestrovich_kekev"),
       mention("r1:Дмитриевы Горы/433-1-100/1897/household/3/member8", "jakov_silvestrovich_kikev"),
       mention("r1:Дмитриевы Горы/590-12-198/1906/birth/f66/godfather", "jakov_silvestrovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1909/birth/f51/godfather", "jakov_silvestrovich_kikev"),
       mention("r1:Дмитриевы Горы/590-12-198/1909/birth/f79/godfather", "jakov_silvestrovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-199/1912/marriage/20/groom", "jakov_silvestrovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-199/1913/birth/m70/godfather", "jakov_silvestrovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-199/1914/birth/m38/father", "jakov_silvestrovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-199/1914/death/m20/relative1", "jakov_silvestrovich_kekev"),
       name=Name(aliases=["Кикев", "Силвестрович"]))

# ai: Дочь Ивана Павлова и Прасковьи Петровой, родилась 9.12.1869 (женская № 85); единственная жена
# ai: Андрея Фёдоровича Кекева в 1887–1914 годах. Поручитель на её свадьбе Василий Павлов и
# ai: восприемник при её крещении Яков Павлов, по-видимому, братья отца. Перепись 1897 года даёт ей
# ai: 25 лет, на два года меньше.
person("juliana_ivanovna_pupkova",
       mention("r1:Дмитриевы Горы/590-5-34/1869/birth/f85/child", "juliana_ivanovna"),
       mention("r1:Дмитриевы Горы/590-12-196/1887/marriage/10/bride", "juliana_ivanovna_pupkova"),
       mention("r1:Дмитриевы Горы/590-12-196/1887/birth/f75/mother", "juliana_ivanovna_kekeva"),
       mention("r1:Дмитриевы Горы/433-1-100/1897/household/4/member17", "juliana_ivanovna_zemskova"),
       mention("r1:Дмитриевы Горы/590-12-198/1906/birth/f19/mother", "julianija_ivanovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-199/1912/birth/f26/mother", "julianija_ivanovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-199/1914/birth/f17/mother", "julianija_ivanovna_kekeva"),
       name=Name(aliases=["Земскова"]))

person("matrona_semenovna_kekeva",
       mention("r1:Дмитриевы Горы/590-12-198/1904/marriage/12/bride", "matrona_semenovna"),
       mention("r1:Дмитриевы Горы/590-12-198/1905/birth/f62/mother", "matrona_semenovna_kekeva"))

# ai: Урождённая Петухова: так в записи венчания с Андреем Ивановичем Кекевым 12.11.1895 (№ 20).
# ai: Овдовев, 12.04.1904 (№ 6) вышла за Алексея Николаевича Прошина; в этой записи она «Кекева», по
# ai: покойному мужу.
person("natalja_efimovna_potuhova",
       mention("r1:Дмитриевы Горы/590-12-197/1895/marriage/20/bride", "natalja_efimovna_petuhova"),
       mention("r1:Дмитриевы Горы/433-1-101/1897/household/7/member2", "natalja_efimovna_kikeva"),
       mention("r1:Дмитриевы Горы/590-12-197/1897/birth/f51/mother", "natalja_efimovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-197/1899/birth/m12/mother", "natalja_efimovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1901/birth/f26/mother", "natalja_efimovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1903/birth/f18/mother", "natalja_efimovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1904/marriage/6/bride", "natalja_efimovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1905/birth/f14/mother", "natalja_efimovna_proshina"),
       mention("r1:Дмитриевы Горы/590-12-199/1913/birth/f33/mother", "natalja_efimovna_proshina"),
       name=Name(aliases=["Кекева", "Кикева", "Прошина"]))

# ai: Сын Фоки, отставной солдат; в 1897 году хозяин двора 6, погребён в 1901-м, 61 года. В ревизии
# ai: 1858 года «Антона Фёдорова племянник».
person("pavel_fokich",
       mention("r1:Дмитриевы Горы/556-107-246/1838/household/19/member94", "pavel_fokich"),
       mention("r1:Дмитриевы Горы/301-5-629/1850/household/45/member26", "pavel_fokich"),
       mention("r1:Дмитриевы Горы/556-111-681/1855/household/22/member109", "pavel"),
       mention("r1:Дмитриевы Горы/301-5-784/1858/household/42/member29", "pavel_fokich"),
       mention("r1:Дмитриевы Горы/590-5-45/1872/birth/m19/godfather", "pavel_fokich"),
       mention("r1:Дмитриевы Горы/590-5-45/1872/birth/m68/father", "pavel_fokich"),
       mention("r1:Дмитриевы Горы/590-12-195/1873/death/f3/relative1", "pavel_fokich"),
       mention("r1:Дмитриевы Горы/590-12-195/1873/death/m3/relative1", "pavel_fokich"),
       mention("r1:Дмитриевы Горы/590-12-195/1873/marriage/4/groom", "pavel_fokich"),
       mention("r1:Дмитриевы Горы/590-12-195/1874/birth/f20/father", "pavel_fokich"),
       mention("r1:Дмитриевы Горы/590-12-195/1876/birth/m70/father", "pavel_fokich"),
       mention("r1:Дмитриевы Горы/590-12-195/1879/birth/m75/father", "pavel_fokich"),
       mention("r1:Дмитриевы Горы/590-12-196/1880/birth/m13/godfather", "pavel_fokich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-196/1884/birth/f56/godfather", "pavel_fokich"),
       mention("r1:Дмитриевы Горы/433-1-101/1897/household/6/member1", "pavel_fokich_kikev"),
       mention("r1:Дмитриевы Горы/590-12-198/1901/death/m37/deceased", "pavel_fokich_kekev"),
       name=Name(surname="Кекев", aliases=["Кикев"]))

# ai: Родился 9.01.1910 (мужская № 1), умер 5.09.1912 (мужская № 27) от скарлатины, «2» года.
person("pavel_sergeevich_kekev",
       mention("r1:Дмитриевы Горы/590-12-198/1910/birth/m1/child", "pavel_sergeevich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-199/1912/death/m27/deceased", "pavel_sergeevich_kekev"))

person("tatjana_onisimovna_nikitova",
       mention("r1:Дмитриевы Горы/590-12-198/1909/marriage/3/bride", "tatjana_onisimovna_nikitova"),
       mention("r1:Дмитриевы Горы/590-12-199/1912/birth/m52/mother", "tatjana_onisimovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-199/1917/birth/m18/mother", "tatjana_onisimovna_kekeva"))

# ai: Первая жена Андрея Ивановича, венчана 2.10.1881 (№ 15); отчество пишут «Егорова» и
# ai: «Георгиева». Умерла 26.06.1895 (женская № 8) от чахотки, 31 года; в самой переписи 1897 года
# ai: её нет, ко двору 7 она добавлена как мать старших детей.
person("stepanida_egorovna_kekeva",
       mention("r1:Дмитриевы Горы/590-12-196/1881/marriage/15/bride", "stepanida_egorovna"),
       mention("r1:Дмитриевы Горы/590-12-196/1882/birth/f54/mother", "stepanida_egorovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-196/1884/birth/m76/mother", "stepanida_egorovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-196/1888/birth/f19/mother", "stepanida_egorovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-196/1889/birth/m102/mother", "stepanida_egorovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-197/1891/birth/f15/mother", "stepanida_egorovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-197/1894/birth/f40/mother", "stepanida_georgievna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-197/1895/death/f8/deceased", "stepanida_georgievna_kekeva"),
       mention("r1:Дмитриевы Горы/433-1-101/1897/household/7/member14", "stepanida_egorovna_kikeva"),
       name=Name(aliases=["Георгиевна", "Кикева"]))

# ai: Родилась 10.06.1888 (женская № 29) у Климента Ильина Шичкина и Марины Антоновой; невеста 1905
# ai: года, 17 лет.
person("anna_klimentievna_shishkina",
       mention("r1:Дмитриевы Горы/590-12-196/1888/birth/f29/child", "anna_klimentovna_shichkina"),
       mention("r1:Дмитриевы Горы/590-12-198/1905/marriage/18/bride", "anna_klimentovna_shichkina"),
       mention("r1:Дмитриевы Горы/590-12-198/1908/birth/f14/mother", "anna_klimentovna_kekeeva"),
       mention("r1:Дмитриевы Горы/590-12-199/1912/birth/f50/mother", "anna_klimentovna_kekeva"),
       name=Name(surname="Кекева", maiden="Шишкина", aliases=["Климентиевна", "Кекеева", "Шичкина"]))

# ai: Родился 22.07.1914 (мужская № 38), умер 11.10.1914 (мужская № 20), «2½ месяца».
person("nikolaj_jakovlevich_kekev",
       mention("r1:Дмитриевы Горы/590-12-199/1914/birth/m38/child", "nikolaj_jakovlevich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-199/1914/death/m20/deceased", "nikolaj_jakovlevich_kekev"))

# ai: Сын Георгия Ивановича и Анны Ивановны (в записи о рождении мать названа «Александра Иоаннова»,
# ai: во всех прочих — Анна): родился 26.11.1901 (мужская № 54), умер от скарлатины 1.10.1905
# ai: (мужская № 33), «4» года. На следующий день умерла и его сестра Евдокия.
person("nikolaj_georgievich_kekev_1901",
       mention("r1:Дмитриевы Горы/590-12-198/1901/birth/m54/child", "nikolaj_georgievich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1905/death/m33/deceased", "nikolaj_georgievich_kekev"))

person("evdokija_georgievna_kekeva_1904",
       mention("r1:Дмитриевы Горы/590-12-198/1904/birth/f5/child", "evdokija_georgievna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1905/death/f44/deceased", "evdokija_georgievna"))

# ai: Сестра Михаила и Игнатия Феодоровичей: девицей крестила у обоих братьев семь раз за 1887–1894
# ai: годы. По-видимому, она же 18.08.1896 (№ 8) вышла за Феодора Петровича Орехова (поручителями
# ai: невесты были Николай и Михаил Феодоровичи Кекевы) и уже вдовой, «Ореховой», крестила у Михаила
# ai: в 1906 году (женская № 11).
person("marija_fedorovna_kekeva",
       mention("r1:Дмитриевы Горы/590-12-196/1887/birth/f39/godmother", "marija_fedorovna"),
       mention("r1:Дмитриевы Горы/590-12-196/1888/birth/m74/godmother", "marija_fedorovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-197/1891/birth/m14/godmother", "marija_fedorovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-197/1893/birth/f9/godmother", "marija_fedorovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-197/1893/birth/f10/godmother", "marija_fedorovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-197/1894/birth/m37/godmother", "marija_fedorovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-197/1894/birth/m52/godmother", "marija_fedorovna_kekeva"))

# ai: Трижды крестил у брата Сильвестра: Стефана (1896, мужская № 74) и двойню Анну и Любовь (1899,
# ai: женские № 50 и 51).
person("petr_alekseevich_kekev_gp",
       mention("r1:Дмитриевы Горы/590-12-197/1896/birth/m74/godfather", "petr_alekseevich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1899/birth/f50/godfather", "petr_alekseevich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1899/birth/f51/godfather", "petr_alekseevich_kekev"))

# ai: «Девица», крестила у Георгия Ивановича в 1911 и 1914 годах; вероятно, его дочь, родившаяся в
# ai: 1899-м. Восприемница 1901 года и невеста 1903-го — другая, дочь Егора Максимовича.
person("marija_georgievna_kekeva_gp",
       mention("r1:Дмитриевы Горы/590-12-199/1911/birth/f51/godmother", "marija_georgievna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-199/1914/birth/m24/godmother", "marija_georgievna_kekeva"))

# ai: Родилась 20.05.1901 (женская № 27), умерла 10.02.1902 (женская № 3), «8½ месяцев»; отец
# ai: Евфимий Иоаннов.
person("elena_efimovna_kekeva",
       mention("r1:Дмитриевы Горы/590-12-198/1901/birth/f27/child", "elena_efimovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1902/death/f3/deceased", "elena_efimovna"))

# ai: Многократный восприемник 1890-х годов: сперва «крестьянский сын», в 1901 (женская № 26) и 1912
# ai: (поручитель, № 6) годах «запасный солдат».
person("efim_ioannovich_kekev_1901",
       mention("r1:Дмитриевы Горы/590-12-196/1890/birth/f50/godfather", "efim_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-196/1890/birth/m66/godfather", "efim_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1891/birth/m12/godfather", "efim_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1891/birth/f64/godfather", "efim_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1892/birth/m54/godfather", "efim_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1895/birth/f43/father", "efim_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1896/birth/f49/father", "efim_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/433-1-101/1897/household/7/member8", "efim_ivanovich_kikev"),
       mention("r1:Дмитриевы Горы/590-12-197/1897/death/f4/relative1", "efim_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1901/birth/f26/godfather", "efim_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1901/birth/f27/father", "efim_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1902/death/f3/relative1", "efim_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1902/birth/f70/father", "efim_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1905/birth/f26/father", "efim_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1907/birth/f2/father", "efim_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1908/birth/f20/father", "efim_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1910/birth/f13/father", "efim_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-199/1912/birth/f11/father", "efim_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-199/1912/marriage/6/witness3", "efim_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-199/1913/birth/m53/father", "efim_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-199/1916/birth/m17/father", "efim_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-199/1918/birth/m23/father", "efim_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-200/1919/death/m14/relative1", "efim_ivanovich_kekev"),
       name=Name(aliases=["Кикев"]))

# ai: Родился 14.06.1894 (мужская № 27), умер 26.04.1915 (мужская № 9) от чахотки, «21» год. Отец
# ai: при рождении «Николай Флоров Кекев», при погребении «Николай Флоров Земский»: это одно лицо,
# ai: семья писалась обеими фамилиями. Крестил брата Иоанна (1908, мужская № 53) и двоюродную сестру
# ai: Матрону, дочь Алексея Флоровича (1910, женская № 59).
person("petr_nikolaevich_kekev",
       mention("r1:Дмитриевы Горы/590-12-197/1894/birth/m27/child", "petr_nikolaevich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1908/birth/m53/godfather", "petr_nikolaevich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1910/birth/f59/godfather", "petr_nikolaevich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-199/1915/death/m9/deceased", "petr_nikolaevich_zemskij"),
       name=Name(aliases=["Земский"]))

# ai: Николай Флорович Кекев, он же «Земсков» и «Земский»; жена Фомаида Петровна. Фамилии чередуются
# ai: в одной семье: дочь Параскева, родившаяся в 1888 году (женская № 62), погребена в 1898-м
# ai: (женская № 55) дочерью «Николая Флорова Земскова». В записи 1908 года (мужская № 53) отчество
# ai: написано «Феодоров», но жена та же.
person("nikolaj_florovich_kekev_1894",
       mention("r1:Дмитриевы Горы/590-12-196/1882/marriage/15/groom", "nikolaj_florovich"),
       mention("r1:Дмитриевы Горы/590-12-196/1884/birth/f27/father", "nikolaj_florovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-196/1886/birth/m6/father", "nikolaj_florovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-196/1887/birth/m59/godfather", "nikolaj_florovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-196/1887/birth/m76/godfather", "nikolaj_florovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-196/1888/birth/f62/father", "nikolaj_florovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-196/1888/birth/m74/godfather", "nikolaj_florovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-196/1890/marriage/20/witness1", "nikolaj_florovich"),
       mention("r1:Дмитриевы Горы/590-12-197/1894/birth/m27/father", "nikolaj_florovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1895/death/f36/relative1", "nikolaj_florovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1897/birth/m42/father", "nikolaj_florovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1898/death/f55/relative1", "nikolaj_florovich_zemskov"),
       mention("r1:Дмитриевы Горы/590-12-198/1900/birth/f20/father", "nikolaj_florovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1903/birth/m20/father", "nikolaj_florovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1906/birth/f3/father", "nikolaj_florovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1908/birth/m53/father", "nikolaj_fedorovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-199/1915/death/m9/relative1", "nikolaj_florovich_zemskij"),
       name=Name(aliases=["Земсков", "Земский", "Федорович"]))

# ai: Дочь Николая Флоровича и Фомаиды Петровой, родилась 9.06.1884 (женская № 27). Девицей трижды
# ai: крестила у Феодора Иоанновича Кекева и Пелагеи Феодоровой: 1898 (мужская № 4), 1899 (женская №
# ai: 12), 1902 (мужская № 19). Это не Анна Николаевна, жена Стефана Павловича Кузина: та с 1897
# ai: года замужем.
person("anna_nikolaevna_kekeva_1884",
       mention("r1:Дмитриевы Горы/590-12-196/1884/birth/f27/child", "anna_nikolaevna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-197/1898/birth/m4/godmother", "anna_nikolaevna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-197/1899/birth/f12/godmother", "anna_nikolaevna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1902/birth/m19/godmother", "anna_nikolaevna_kekeva"))

# ai: Сын Георгия Максимовича: родился 2.06.1899 (мужская № 30), умер 30.07.1899 (мужская № 37), «2
# ai: месяца».
person("fedor_georgievich_kekev_1899",
       mention("r1:Дмитриевы Горы/590-12-197/1899/birth/m30/child", "fedor_georgievich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1899/death/m37/deceased", "fedor_georgievich_kekev"))

# ai: Жена Сильвестра Алексеевича, венчана 2.10.1891 (№ 11), 17 лет 11 месяцев. Уже через месяц
# ai: крестила как «крестьянская жена» (1891, мужская № 83). В записях о двойне 1905 года (женская №
# ai: 13 и мужская № 5) отчество написано «Ипатиева».
person("evdokija_ignatievna_kekeva_1892",
       mention("r1:Дмитриевы Горы/590-12-197/1891/marriage/11/bride", "evdokija_ignatievna"),
       mention("r1:Дмитриевы Горы/590-12-197/1891/birth/m83/godmother", "evdokija_ignatievna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-197/1892/birth/m52/mother", "evdokija_ignatievna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-197/1895/birth/f38/mother", "evdokija_ignatievna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-197/1896/birth/m74/mother", "evdokija_ignatievna_kekeva"),
       mention("r1:Дмитриевы Горы/433-1-100/1897/household/3/member7", "evdokija_ignatievna_kikeva"),
       mention("r1:Дмитриевы Горы/590-12-197/1899/birth/f50/mother", "evdokija_ignatievna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-197/1899/birth/f51/mother", "evdokija_ignatievna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1903/birth/f3/mother", "evdokija_ignatievna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1905/birth/f13/mother", "evdokija_ipatievna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1905/birth/m5/mother", "evdokija_ipatievna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1906/birth/f66/mother", "evdokija_ignatievna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1910/birth/m45/mother", "evdokija_ignatievna_kekeva"),
       name=Name(aliases=["Ипатиевна", "Кикева"]))

# ai: Жена Николая Флоровича; во всех записях 1882–1908 годов «Фомаида Петрова». Венчана 3.10.1882
# ai: (№ 15), 16 лет 6 месяцев.
person("solomonida_petrovna_kekeva",
       mention("r1:Дмитриевы Горы/590-12-196/1882/marriage/15/bride", "fomaida_petrovna"),
       mention("r1:Дмитриевы Горы/590-12-196/1884/birth/f27/mother", "fomaida_petrovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-196/1886/birth/m6/mother", "fomaida_petrovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-196/1888/birth/f62/mother", "fomaida_petrovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-197/1894/birth/m27/mother", "fomaida_petrovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-197/1897/birth/m42/mother", "fomaida_petrovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1900/birth/f20/mother", "fomaida_petrovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1903/birth/m20/mother", "fomaida_petrovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1906/birth/f3/mother", "fomaida_petrovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1908/birth/m53/mother", "fomaida_petrovna_kekeva"))

# ai: Жена Егора (Георгия) Максимовича; в записи 1879 года отчество «Ефимовна», но муж тот же.
person("nadezhda_dmitrievna_kekeva",
       mention("r1:Дмитриевы Горы/590-12-195/1877/marriage/12/bride", "nadezhda_dmitrievna"),
       mention("r1:Дмитриевы Горы/590-12-195/1879/birth/m46/mother", "nadezhda_efimovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-196/1883/birth/m53/mother", "nadezhda_dmitrievna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-196/1886/birth/f43/mother", "nadezhda_dmitrievna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-196/1889/birth/f11/mother", "nadezhda_dmitrievna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-197/1891/birth/f50/mother", "nadezhda_dmitrievna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-197/1893/birth/f52/mother", "nadezhda_dmitrievna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-197/1896/birth/f41/mother", "nadezhda_dmitrievna_kekeva"),
       mention("r1:Дмитриевы Горы/433-1-101/1897/household/5/member13", "nadezhda_dmitrievna_kikeva"),
       mention("r1:Дмитриевы Горы/590-12-197/1899/birth/m30/mother", "nadezhda_dmitrievna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1900/birth/m30/mother", "nadezhda_dmitrievna_kekeva"),
       name=Name(patronymic="Дмитриевна", aliases=["Ефимовна", "Кикева"]))

# ai: Родился 1.01.1872 (мужская № 1), венчан 2.10.1891 (№ 11). В переписи 1897 года он во дворе 3,
# ai: «Кикев». Отчество жены пишут «Игнатиевна» и «Ипатиевна».
person("silvestr_alekseevich_kekev",
       mention("r1:Дмитриевы Горы/590-5-45/1872/birth/m1/child", "silvestr_alekseevich"),
       mention("r1:Дмитриевы Горы/590-12-197/1891/marriage/11/groom", "silvestr_alekseevich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1892/birth/m52/father", "silvestr_alekseevich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1895/birth/f38/father", "silvestr_alekseevich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1896/death/f8/relative1", "silvestr_alekseevich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1896/birth/m74/father", "silvestr_alekseevich_kekev"),
       mention("r1:Дмитриевы Горы/433-1-100/1897/household/3/member3", "silvestr_alekseevich_kikev"),
       mention("r1:Дмитриевы Горы/590-12-197/1898/death/m45/relative1", "silvestr_alekseevich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1899/birth/f50/father", "silvestr_alekseevich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1899/birth/f51/father", "silvestr_alekseevich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1901/death/f16/relative1", "silvestr_alekseevich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1903/birth/f3/father", "silvestr_alekseevich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1903/death/f45/relative1", "silvestr_alekseevich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1905/birth/f13/father", "silvestr_alekseevich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1905/birth/m5/father", "silvestr_alekseevich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1906/birth/f66/father", "silvestr_alekseevich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1910/birth/m45/father", "silvestr_alekseevich_kekev"),
       name=Name(aliases=["Кикев"]))

# ai: В переписи 1897 года хозяин двора 2; венчан 2.10.1891 (№ 20) восемнадцати лет. До свадьбы
# ai: часто крестил как «крестьянский сын»: других Иванов Михайловичей Кекевых до 1900 года нет.
# ai: Жена в записях Наталья Егоровна, она же Георгиевна; в переписи она «Настасья».
person("ivan_mihajlovich_kekev",
       mention("r1:Дмитриевы Горы/590-12-196/1886/birth/f43/godfather", "ivan_mihajlovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-196/1886/birth/f63/godfather", "ivan_mihajlovich_kikev"),
       mention("r1:Дмитриевы Горы/590-12-196/1887/birth/f1/godfather", "ivan_mihajlovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-196/1887/birth/m17/godfather", "ivan_mihajlovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-196/1887/birth/m70/godfather", "ivan_mihajlovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-196/1888/birth/m73/godfather", "ivan_mihajlovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-196/1888/birth/m79/godfather", "ivan_mihajlovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-196/1889/birth/f11/godfather", "ivan_mihajlovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-196/1890/birth/f34/godfather", "ivan_mihajlovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-196/1890/birth/f53/godfather", "ivan_mihajlovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1891/birth/m15/godfather", "ivan_mihajlovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1891/birth/f50/godfather", "ivan_mihajlovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1891/marriage/20/groom", "ivan_mihajlovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1892/birth/m59/father", "ivan_mihajlovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1895/birth/f16/father", "ivan_mihajlovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1895/death/m47/relative1", "ivan_mihajlovich_kekev"),
       mention("r1:Дмитриевы Горы/433-1-100/1897/household/2/member1", "ivan_mihajlovich_kikev"),
       mention("r1:Дмитриевы Горы/590-12-197/1897/birth/f12/father", "ivan_mihajlovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1899/death/f29/relative1", "ivan_mihajlovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1899/birth/f23/father", "ivan_mihajlovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1901/birth/m20/father", "ivan_mihajlovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1902/birth/f45/godfather", "ivan_mihajlovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1903/birth/f43/father", "ivan_mihajlovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1904/death/m41/relative1", "ivan_mihajlovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1905/birth/m51/father", "ivan_mihajlovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1907/birth/f64/father", "ivan_mihajlovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1909/birth/m92/father", "ivan_mihajlovich_kikeev"),
       mention("r1:Дмитриевы Горы/590-12-199/1912/birth/m20/father", "ivan_mihajlovich_kekev"),
       name=Name(aliases=["Кикеев", "Кикев"]))

# ai: Родился 22.10.1881 (мужская № 72) у Романа Андреева и Агафьи Прокопьевой, венчан 3.10.1901,
# ai: «двадцати лет». Отчество жены, Прасковьи, пишут «Антоновна» и «Антиповна». Трижды крестил у
# ai: сестры Дарьи Рыбкиной.
person("kuzma_romanovich_kekev",
       mention("r1:Дмитриевы Горы/590-12-196/1881/birth/m72/child", "kuzma_romanovich"),
       mention("r1:Дмитриевы Горы/590-12-197/1895/birth/f52/godfather", "kuzma_romanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1899/birth/m17/godfather", "kuzma_romanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1901/marriage/15/groom", "kuzma_romanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1904/birth/f16/godfather", "kuzma_romanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1905/death/m6/relative1", "kuzma_romanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1906/birth/m50/father", "kuzma_romanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1908/birth/f59/father", "kuzma_romanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1909/death/f61/relative1", "kuzma_romanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1910/birth/f38/father", "kuzma_romanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-199/1911/death/f14/relative1", "kuzma_romanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-199/1912/birth/m26/father", "kuzma_romanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-199/1913/death/m9/relative1", "kuzma_romanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-199/1913/birth/f67/father", "kuzma_romanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-199/1914/death/f18/relative1", "kuzma_romanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-199/1915/birth/f47/father", "kuzma_romanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-199/1918/birth/m19/father", "kuzma_romanovich_kekev"))

# ai: Венчан 3.02.1887 (№ 10), 19 лет 4 месяцев, значит, родился осенью 1867 года. Другого Андрея
# ai: Фёдоровича Кекева в приходе нет, поэтому восприемник у брата Игнатия в 1880 году (женская №
# ai: 42) — тоже он, хотя ему было двенадцать лет.
person("andrej_fedorovich_kekev",
       mention("r1:Дмитриевы Горы/590-12-196/1880/birth/f42/godfather", "andrej_fedorovich"),
       mention("r1:Дмитриевы Горы/590-12-196/1886/birth/m6/godfather", "andrej_fedorovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-196/1886/birth/f86/godfather", "andrej_fedorovich"),
       mention("r1:Дмитриевы Горы/590-12-196/1887/marriage/10/groom", "andrej_fedorovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-196/1887/birth/f75/father", "andrej_fedorovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-196/1888/birth/f10/godfather", "andrej_fedorovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-196/1890/birth/m9/godfather", "andrej_fedorovich_kekev"),
       mention("r1:Дмитриевы Горы/433-1-100/1897/household/4/member6", "andrej_fedorovich_zemskov"),
       mention("r1:Дмитриевы Горы/590-12-197/1897/death/m5/relative1", "andrej_fedorovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1906/birth/f19/father", "andrej_fedorovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-199/1912/birth/f26/father", "andrej_fedorovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-199/1912/death/f33/relative1", "andrej_fedorovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-199/1914/birth/f17/father", "andrej_fedorovich_kekev"),
       name=Name(surname="Кекев", aliases=["Земсков"]))

# ai: Младший сын Фоки Фёдорова, хозяин двора 3 переписи 1897 года, жена Ксения Емельяновна.
# ai: Поручитель на свадьбах брата Павла (1873, № 4) и племянников Андрея (1881, № 15) и Стефана
# ai: (1886, № 18), сыновей покойного брата Ивана.
person("aleksej_fokich_kekev",
       mention("r1:Дмитриевы Горы/301-5-629/1850/household/45/member28", "aleksej_fokich"),
       mention("r1:Дмитриевы Горы/556-111-681/1855/household/22/member111", "aleksej"),
       mention("r1:Дмитриевы Горы/301-5-784/1858/household/42/member33", "aleksej_fokich"),
       mention("r1:Дмитриевы Горы/590-5-45/1872/birth/m1/father", "aleksej_fokich"),
       mention("r1:Дмитриевы Горы/590-12-195/1873/marriage/4/witness2", "aleksej_fokich"),
       mention("r1:Дмитриевы Горы/590-12-195/1874/birth/f20/godfather", "aleksej_fokich"),
       mention("r1:Дмитриевы Горы/590-12-195/1874/birth/m52/godfather", "aleksej_fokich"),
       mention("r1:Дмитриевы Горы/590-12-195/1874/birth/f50/father", "aleksej_fokich"),
       mention("r1:Дмитриевы Горы/590-12-195/1875/death/f49/relative1", "aleksej_fokich"),
       mention("r1:Дмитриевы Горы/590-12-195/1877/birth/m27/father", "aleksej_fokich"),
       mention("r1:Дмитриевы Горы/590-12-195/1877/death/m25/relative1", "aleksej_fokich"),
       mention("r1:Дмитриевы Горы/590-12-195/1878/birth/m39/father", "aleksej_fokich"),
       mention("r1:Дмитриевы Горы/590-12-196/1880/birth/f68/father", "aleksej_fokich"),
       mention("r1:Дмитриевы Горы/590-12-196/1881/marriage/15/witness1", "aleksej_fokich"),
       mention("r1:Дмитриевы Горы/590-12-196/1881/marriage/26/witness1", "aleksej_fokich"),
       mention("r1:Дмитриевы Горы/590-12-196/1883/birth/m11/father", "aleksej_fokich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-196/1885/birth/m24/father", "aleksej_fokich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-196/1886/marriage/18/witness2", "aleksej_fokich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-196/1887/birth/m70/father", "aleksej_fokich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-196/1890/birth/f50/father", "aleksej_fokich"),
       mention("r1:Дмитриевы Горы/590-12-197/1894/death/f26/relative1", "aleksej_fokich_kekev"),
       mention("r1:Дмитриевы Горы/433-1-100/1897/household/3/member1", "aleksej_fokich_kikev"),
       mention("r1:Дмитриевы Горы/590-12-197/1897/death/m11/deceased", "aleksej_fokich_kekev"),
       name=Name(surname="Кекев", aliases=["Кикев", "Кикеев"]))

# ai: Жена Алексея Фокича. В ревизии 1858 года (двор 41) ей 10 лет, при матери-солдатке и сестре
# ai: Анне.
person("ksenija_emeljanovna_kekeva",
       mention("r1:Дмитриевы Горы/301-5-784/1858/household/41/member14", "ksenija_emeljanovna"),
       mention("r1:Дмитриевы Горы/590-5-45/1872/birth/m1/mother", "ksenija_emeljanovna"),
       mention("r1:Дмитриевы Горы/590-12-195/1874/birth/f50/mother", "ksenija_emeljanovna"),
       mention("r1:Дмитриевы Горы/590-12-195/1877/birth/m27/mother", "ksenija_emeljanovna"),
       mention("r1:Дмитриевы Горы/590-12-195/1878/birth/m39/mother", "ksenija_emeljanovna"),
       mention("r1:Дмитриевы Горы/590-12-196/1880/birth/f68/mother", "ksenija_emeljanovna"),
       mention("r1:Дмитриевы Горы/590-12-196/1883/birth/m11/mother", "ksenija_emeljanovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-196/1885/birth/m24/mother", "ksenija_emeljanovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-196/1887/birth/m70/mother", "ksenija_emeljanovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-196/1890/birth/f50/mother", "ksenija_emeljanovna"),
       mention("r1:Дмитриевы Горы/433-1-100/1897/household/3/member2", "ksenija_emeljanovna_kikeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1901/death/f64/deceased", "ksenija_emeljanovna_kekeva"),
       name=Name(surname="Кекева", aliases=["Кикева"]))

# ai: Первая жена Евдокия Тимофеева; в записях 1884, 1886 и 1888 годов писец назвал её «Николаева»,
# ai: но перепись 1897 года числит Феодора (1884) и Анну (1886) в той же семье, а Иоанн (1888) до
# ai: переписи не дожил. Овдовев в 1901 году, 27.10.1904 (№ 22) женился на вдове Неониле Евфимиевой
# ai: Кучкиной. Братья Михаил, Николай и Андрей: он поручитель на их свадьбах.
person("ignatij_fedorovich_kekev_1877",
       mention("r1:Дмитриевы Горы/590-12-195/1877/marriage/16/groom", "ignatij_fedorovich"),
       mention("r1:Дмитриевы Горы/590-12-195/1878/birth/f52/father", "ignatij_fedorovich"),
       mention("r1:Дмитриевы Горы/590-12-196/1880/birth/f42/father", "ignatij_fedorovich"),
       mention("r1:Дмитриевы Горы/590-12-196/1881/death/f54/relative1", "ignatij_fedorovich"),
       mention("r1:Дмитриевы Горы/590-12-196/1881/marriage/18/witness1", "ignatij_fedorovich"),
       mention("r1:Дмитриевы Горы/590-12-196/1882/birth/f62/father", "ignatij_fedorovich"),
       mention("r1:Дмитриевы Горы/590-12-196/1883/death/f38/relative1", "ignatij_fedorovich"),
       mention("r1:Дмитриевы Горы/590-12-196/1883/birth/f42/godfather", "ignatij_fedorovich"),
       mention("r1:Дмитриевы Горы/590-12-196/1884/birth/m48/father", "ignatij_fedorovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-196/1884/marriage/17/witness1", "ignatij_fedorovich"),
       mention("r1:Дмитриевы Горы/590-12-196/1886/birth/f86/father", "ignatij_fedorovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-196/1887/marriage/10/witness1", "ignatij_fedorovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-196/1887/birth/m11/godfather", "ignatij_fedorovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-196/1888/marriage/23/witness2", "ignatij_fedorovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-196/1888/birth/m74/father", "ignatij_fedorovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-196/1889/birth/m38/godfather", "ignatij_fedorovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1891/birth/m14/father", "ignatij_fedorovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1893/death/m5/relative1", "ignatij_fedorovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1893/birth/f9/father", "ignatij_fedorovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1893/death/f31/relative1", "ignatij_fedorovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1894/birth/m37/father", "ignatij_fedorovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1894/death/m53/relative1", "ignatij_fedorovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1896/birth/f71/father", "ignatij_fedorovich_kekev"),
       mention("r1:Дмитриевы Горы/433-1-100/1897/household/4/member3", "ignatij_fedorovich_zemskov"),
       mention("r1:Дмитриевы Горы/590-12-197/1899/birth/m29/father", "ignatij_fedorovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1904/marriage/22/groom", "ignatij_fedorovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-199/1912/birth/f26/godfather", "ignatij_fedorovich_kekev"),
       name=Name(surname="Кекев", aliases=["Земсков"]))

# ai: Жена Михаила Феодоровича. При венчании 1881 года и в переписи 1897 года «Савельева», в
# ai: метриках детей «Саввина»; оба чтения верны.
person("marija_savelevna_kekeva",
       mention("r1:Дмитриевы Горы/590-12-196/1881/marriage/18/bride", "marija_savelevna"),
       mention("r1:Дмитриевы Горы/590-12-196/1883/birth/f42/mother", "marija_savvichna"),
       mention("r1:Дмитриевы Горы/590-12-196/1887/birth/f39/mother", "marija_savvichna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-196/1889/birth/m38/mother", "marija_savvichna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-196/1890/birth/m33/mother", "marija_savvichna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-197/1891/birth/f87/mother", "marija_savvichna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-197/1893/birth/f10/mother", "marija_savvichna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-197/1894/birth/m52/mother", "marija_savvichna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-197/1896/birth/f1/mother", "marija_savvichna_kekeva"),
       mention("r1:Дмитриевы Горы/433-1-100/1897/household/4/member13", "marija_savelevna_zemskova"),
       mention("r1:Дмитриевы Горы/590-12-197/1897/birth/f68/mother", "marija_savvichna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-197/1899/birth/f10/mother", "marija_savvichna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1901/birth/m10/mother", "marija_savvichna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1902/birth/f62/mother", "marija_savvichna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1904/birth/f13/mother", "marija_savvichna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1906/birth/f11/mother", "marija_savvichna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-199/1914/death/f20/deceased", "marija_savelevna_kekeva"),
       name=Name(patronymic="Савельевна", aliases=["Саввична", "Земскова"]))

# ai: Солдат Великолуцкого полка, жена Мария Савельевна. Братья Игнатий, Николай и Андрей, сестра
# ai: Мария Орехова, у которой он крестил в 1902 году (мужская № 18).
person("mihail_fedorovich_kekev",
       mention("r1:Дмитриевы Горы/590-12-196/1881/marriage/18/groom", "mihail_fedorovich"),
       mention("r1:Дмитриевы Горы/590-12-196/1883/birth/f42/father", "mihail_fedorovich"),
       mention("r1:Дмитриевы Горы/590-12-196/1887/birth/f39/father", "mihail_fedorovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-196/1887/death/f33/relative1", "mihail_fedorovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-196/1889/birth/m38/father", "mihail_fedorovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-196/1889/death/m24/relative1", "mihail_fedorovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-196/1890/birth/m33/father", "mihail_fedorovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-196/1890/death/m45/relative1", "mihail_fedorovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1891/birth/m14/godfather", "mihail_fedorovich"),
       mention("r1:Дмитриевы Горы/590-12-197/1891/birth/f87/father", "mihail_fedorovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1892/death/f44/relative1", "mihail_fedorovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1893/birth/f10/father", "mihail_fedorovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1894/birth/m52/father", "mihail_fedorovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1896/birth/f1/father", "mihail_fedorovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1896/death/m16/relative1", "mihail_fedorovich_kekev"),
       mention("r1:Дмитриевы Горы/433-1-100/1897/household/4/member4", "mihail_fedorovich_zemskov"),
       mention("r1:Дмитриевы Горы/590-12-197/1897/birth/f68/father", "mihail_fedorovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1899/birth/f10/father", "mihail_fedorovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1900/death/f9/relative1", "mihail_fedorovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1901/birth/m10/father", "mihail_fedorovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1901/death/m14/relative1", "mihail_fedorovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1902/birth/m18/godfather", "mihail_fedorovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1902/birth/f62/father", "mihail_fedorovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1904/birth/f13/father", "mihail_fedorovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1906/birth/f11/father", "mihail_fedorovich_kekev"),
       name=Name(aliases=["Земсков"]))

# ai: По книгам Алексей Флорович, брат Николая Флоровича; «Кекев», «Кикеев» и «Земсков». Запасной
# ai: солдат, 19.11.1885 (№ 30) венчан с Евдокией Мироновой из Воютина.
person("aleksej_fedorovich_kekev",
       mention("r1:Дмитриевы Горы/590-12-196/1885/marriage/30/groom", "aleksej_florovich_kikeev"),
       mention("r1:Дмитриевы Горы/590-12-196/1887/birth/m59/father", "aleksej_florovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-196/1887/death/m50/relative1", "aleksej_florovich"),
       mention("r1:Дмитриевы Горы/590-12-196/1888/birth/f68/father", "aleksej_florovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-196/1889/death/f5/relative1", "aleksej_florovich"),
       mention("r1:Дмитриевы Горы/590-12-196/1890/birth/m31/godfather", "aleksej_florovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-196/1890/birth/f66/father", "aleksej_florovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-196/1890/marriage/20/witness2", "aleksej_florovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1893/birth/m46/father", "aleksej_florovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1895/death/m42/relative1", "aleksej_florovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1896/birth/m36/father", "aleksej_florovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1897/death/m21/relative1", "aleksej_florovich_zemskov"),
       mention("r1:Дмитриевы Горы/590-12-197/1898/birth/f21/father", "aleksej_florovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1898/death/f56/relative1", "aleksej_florovich_zemskov"),
       mention("r1:Дмитриевы Горы/590-12-198/1900/birth/m53/father", "aleksej_florovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1903/birth/f20/father", "aleksej_florovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1910/birth/f59/father", "aleksej_florovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-199/1914/birth/m15/father", "aleksej_florovich_kikeev"),
       name=Name(aliases=["Кикеев", "Земсков"]))

# ai: Из Воютина, жена Алексея Флоровича. В 1886 году (мужская № 6) «солдатская жена», крестит у его
# ai: брата Николая.
person("evdokija_mironovna_kekeva",
       mention("r1:Дмитриевы Горы/590-12-196/1885/marriage/30/bride", "evdokija_mironovna"),
       mention("r1:Дмитриевы Горы/590-12-196/1886/birth/m6/godmother", "evdokija_mironovna"),
       mention("r1:Дмитриевы Горы/590-12-196/1887/birth/m59/mother", "evdokija_mironovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-196/1888/birth/f68/mother", "evdokija_mironovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-196/1890/birth/f66/mother", "evdokija_mironovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-197/1893/birth/m46/mother", "evdokija_mironovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-197/1896/birth/m36/mother", "evdokija_mironovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-197/1898/birth/f21/mother", "evdokija_mironovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1900/birth/m53/mother", "evdokija_mironovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1903/birth/f20/mother", "evdokija_mironovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1910/birth/f59/mother", "evdokija_mironovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-199/1914/birth/m15/mother", "evdokija_mironovna_kikeeva"),
       name=Name(aliases=["Кикеева"]))

# ai: Венчан дважды: 3.10.1890, 18 лет, с Пелагеей Феодоровой, и 25.09.1913 (№ 10), 41 года,
# ai: вдовцом, с вдовой Феодосией Ивановной Пупковой. Оба возраста дают рождение около 1872 года.
person("fedor_ivanovich_kekev",
       mention("r1:Дмитриевы Горы/590-12-196/1888/birth/f62/godfather", "fedor_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-196/1890/marriage/20/groom", "fedor_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1891/birth/m74/father", "fedor_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1892/birth/f4/godfather", "fedor_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1893/birth/f32/father", "fedor_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1894/death/m4/relative1", "fedor_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1895/birth/m44/father", "fedor_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1895/death/f31/relative1", "fedor_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1898/birth/m4/father", "fedor_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1898/death/m22/relative1", "fedor_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1899/birth/f12/father", "fedor_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1901/death/m21/relative1", "fedor_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1902/birth/m19/father", "fedor_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1903/death/m27/relative1", "fedor_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1904/birth/m25/father", "fedor_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1906/birth/m74/father", "fedor_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1907/death/m3/relative1", "fedor_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1907/birth/f82/father", "fedor_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1910/birth/m11/father", "fedor_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1910/death/m23/relative1", "fedor_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-199/1911/birth/m28/father", "fedor_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-199/1913/death/m18/relative1", "fedor_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-199/1913/marriage/10/groom", "fedor_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-199/1914/birth/m54/father", "fedor_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-200/1919/birth/m34/father", "fedor_ivanovich_kekev"))

# ai: Первая жена Феодора Ивановича, невеста 1890 года, 18 лет. Запись о смерти 7.09.1913 (женская №
# ai: 37), 41 года, «от родов», отнесена к ней по имени и возрасту: мужа запись не называет, а
# ai: вдовец венчался через 18 дней.
person("pelageja_fedorovna_kekeva",
       mention("r1:Дмитриевы Горы/590-12-196/1890/marriage/20/bride", "pelageja_fedorovna_filatova"),
       mention("r1:Дмитриевы Горы/590-12-197/1891/birth/m74/mother", "pelageja_fedorovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-197/1893/birth/f32/mother", "pelageja_fedorovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-197/1895/birth/m44/mother", "pelageja_fedorovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-197/1898/birth/m4/mother", "pelageja_fedorovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-197/1899/birth/f12/mother", "pelageja_fedorovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1902/birth/m19/mother", "pelageja_fedorovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1904/birth/m25/mother", "pelageja_fedorovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1906/birth/m74/mother", "pelageja_fedorovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1907/birth/f82/mother", "pelageja_fedorovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1910/birth/m11/mother", "pelageja_fedorovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-199/1911/birth/m28/mother", "pelageja_fedorovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-199/1913/death/f37/deceased", "pelageja_fedorovna_kekeva"))

person("natalja_egorovna_kekeva",
       mention("r1:Дмитриевы Горы/590-12-197/1891/marriage/20/bride", "natalja_egorovna_kozlova"),
       mention("r1:Дмитриевы Горы/590-12-197/1892/birth/m59/mother", "natalja_egorovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-197/1895/birth/f16/mother", "natalja_georgievna_kekeva"),
       mention("r1:Дмитриевы Горы/433-1-100/1897/household/2/member2", "anastasija_egorovna_kikeva"),
       mention("r1:Дмитриевы Горы/590-12-197/1897/birth/f12/mother", "natalja_georgievna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-197/1899/birth/f23/mother", "natalja_georgievna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1901/birth/m20/mother", "natalja_georgievna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1903/birth/f43/mother", "natalja_georgievna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1905/birth/m51/mother", "natalja_georgievna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1907/birth/f64/mother", "natalja_georgievna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1909/birth/m92/mother", "natalja_georgievna_kikeeva"),
       mention("r1:Дмитриевы Горы/590-12-199/1912/birth/m20/mother", "natalja_georgievna_kekeva"),
       name=Name(aliases=["Георгиевна", "Кикеева", "Кикева", "Настасья"]))

person("marija_vasilevna_kekeva",
       mention("r1:Дмитриевы Горы/590-12-197/1895/birth/f43/mother", "marija_vasilevna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-197/1896/birth/f49/mother", "marija_vasilevna_kekeva"),
       mention("r1:Дмитриевы Горы/433-1-101/1897/household/7/member11", "marija_vasilevna_kikeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1901/birth/f27/mother", "marija_vasilevna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1902/birth/f70/mother", "marija_vasilevna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1905/birth/f26/mother", "marija_vasilevna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1907/birth/f2/mother", "marija_vasilevna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1908/birth/f20/mother", "marija_vasilevna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1910/birth/f13/mother", "marija_vasilevna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-199/1912/birth/f11/mother", "marija_vasilevna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-199/1913/birth/m53/mother", "marija_vasilevna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-199/1916/birth/m17/mother", "marija_antonovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-199/1918/birth/m23/mother", "marija_vasilevna_kekeva"),
       name=Name(aliases=["Антоновна", "Кикева"]))

# ai: Жена Георгия Ивановича; в одной записи, 1901 года (мужская № 54), мать названа «Александра
# ai: Иоаннова».
person("anna_ivanovna_romanshina",
       mention("r1:Дмитриевы Горы/590-12-197/1897/marriage/13/bride", "anna_ivanovna_romanova"),
       mention("r1:Дмитриевы Горы/590-12-197/1899/birth/f13/mother", "anna_ivanovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1901/birth/m54/mother", "aleksandra_ivanovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1904/birth/f5/mother", "anna_ivanovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1907/birth/f10/mother", "anna_ivanovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1910/birth/m6/mother", "anna_ivanovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-199/1911/birth/f51/mother", "anna_ivanovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-199/1914/birth/f15/mother", "anna_ivanovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-199/1914/birth/m24/mother", "anna_ivanovna_kekeva"))

# ai: Венчан в 1897 году, жена Анна Ивановна; в записи о рождении сына 1901 года (мужская № 54) она
# ai: названа «Александра Иоаннова». Георгий Иванович, родившийся в 1899 году (мужская № 28), —
# ai: другой человек, Мокев.
person("georgij_ivanovich_kekev",
       mention("r1:Дмитриевы Горы/590-12-197/1897/marriage/13/groom", "georgij_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1899/birth/f13/father", "georgij_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1901/birth/m54/father", "georgij_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1904/birth/f5/father", "georgij_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1905/death/m33/relative1", "georgij_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1905/death/f44/relative1", "georgij_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1907/birth/f10/father", "georgij_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1910/birth/m6/father", "georgij_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1910/death/m44/relative1", "georgij_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-199/1911/birth/f51/father", "georgij_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-199/1914/birth/f15/father", "georgij_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-199/1914/birth/m24/father", "georgij_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-199/1917/death/m6/relative1", "georgij_ivanovich_kekev"))

# ai: Родился 1.05.1914 (мужская № 24), близнец Пелагеи (женская № 15); умер 23.01.1917 (мужская №
# ai: 6), 2 лет. Старший Николай тех же родителей умер в 1905 году.
person("nikolaj_georgievich_kekev_1914",
       mention("r1:Дмитриевы Горы/590-12-199/1914/birth/m24/child", "nikolaj_georgievich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-199/1917/death/m6/deceased", "nikolaj_georgievich_kekev"))

# ai: Родилась 17.10.1881 (женская № 68) у Антипа Евсигнеева и Евдокии Александровой; невеста 1901
# ai: года, 20 лет, жена Космы Романовича.
person("praskovja_antonovna_markina",
       mention("r1:Дмитриевы Горы/590-12-196/1881/birth/f68/child", "praskovja_antipovna"),
       mention("r1:Дмитриевы Горы/590-12-198/1901/marriage/15/bride", "praskovja_antonovna_markina"),
       mention("r1:Дмитриевы Горы/590-12-198/1906/birth/m50/mother", "praskovja_antipovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1908/birth/f59/mother", "praskovja_antipovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1910/birth/f38/mother", "praskovja_antipovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1910/birth/f45/godmother", "praskovja_antipovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-199/1912/birth/m26/mother", "praskovja_antipovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-199/1913/birth/f67/mother", "praskovja_antipovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-199/1915/birth/f47/mother", "praskovja_antipovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-199/1918/birth/m19/mother", "praskovja_antonovna_kekeva"),
       name=Name(aliases=["Антоновна"]))

# ai: Жена Прасковья Никитична. Погребённый в 1909 году (мужская № 49) в 76 лет — его дед и тёзка:
# ai: этот был отцом и позже, в 1911–1919 годах.
person("fedor_ignatievich_kekev",
       mention("r1:Дмитриевы Горы/590-12-196/1884/birth/m48/child", "fedor_ignatievich_kekev"),
       mention("r1:Дмитриевы Горы/433-1-100/1897/household/4/member8", "fedor_ignatievich_zemskov"),
       mention("r1:Дмитриевы Горы/590-12-198/1902/marriage/14/groom", "fedor_ignatievich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1905/birth/m10/father", "fedor_ignatievich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1906/birth/m72/father", "fedor_ignatievich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1909/birth/f16/father", "fedor_ignatievich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-199/1911/birth/m54/father", "fedor_ignatievich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-199/1914/birth/f39/father", "fedor_ignatievich_kekeev"),
       mention("r1:Дмитриевы Горы/590-12-200/1919/birth/m10/father", "fedor_ignatievich_kekev"),
       name=Name(aliases=["Земсков", "Кекеев"]))

# ai: Жена Феодора Игнатиевича, невеста 1902 года, 18 лет. Вероятно, она родилась 6.10.1884 (женская
# ai: № 63) у Никиты Власова и Ненилы Иерофеевой: фамилии та запись не даёт, но другой Параскевы
# ai: Никитиной в 1884 году нет.
person("praskovja_nikitichna_filatkina",
       mention("r1:Дмитриевы Горы/590-12-196/1884/birth/f63/child", "praskovja_nikitichna"),
       mention("r1:Дмитриевы Горы/590-12-198/1902/marriage/14/bride", "praskovja_nikitichna_filatkina"),
       mention("r1:Дмитриевы Горы/590-12-198/1905/birth/m10/mother", "praskovja_nikitichna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1906/birth/m72/mother", "praskovja_nikitichna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1909/birth/f16/mother", "praskovja_nikitichna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-199/1911/birth/m54/mother", "praskovja_nikitichna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-199/1914/birth/f39/mother", "praskovja_nikitichna_kekeeva"),
       mention("r1:Дмитриевы Горы/590-12-200/1919/birth/m10/mother", "praskovja_nikitichna_kekeva"),
       name=Name(surname="Кекева", aliases=["Никифоровна", "Кекеева"]))

# ai: Родился 19.12.1896, записан во дворе 3 переписи 1897 года, умер 26.11.1898, «2 лет».
person("stepan_silvestrovich_kekev",
       mention("r1:Дмитриевы Горы/590-12-197/1896/birth/m74/child", "stepan_silvestrovich_kekev"),
       mention("r1:Дмитриевы Горы/433-1-100/1897/household/3/member9", "stepan_silvestrovich_kikev"),
       mention("r1:Дмитриевы Горы/590-12-197/1898/death/m45/deceased", "stepan_silvestrovich_kekev"),
       name=Name(aliases=["Кикев"]))

# ai: Родился 6.03.1910, умер 27.06.1910.
person("aleksej_fedorovich_kekev_1910",
       mention("r1:Дмитриевы Горы/590-12-198/1910/birth/m11/child", "aleksej_fedorovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1910/death/m23/deceased", "aleksej_fedorovich_kekev"))

# ai: Родился 9.02.1910 (мужская № 6), умер 15.10.1910 (мужская № 44), «8 месяцев», от коклюша.
person("aleksej_georgievich_kekev_1910",
       mention("r1:Дмитриевы Горы/590-12-198/1910/birth/m6/child", "aleksej_georgievich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1910/death/m44/deceased", "aleksej_georgievich_kekev"))

person("anna_fedorovna_kekeva_1893",
       mention("r1:Дмитриевы Горы/590-12-197/1893/birth/f32/child", "anna_fedorovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-197/1895/death/f31/deceased", "anna_fedorovna"))

person("vasilij_fedorovich_kekev_1911",
       mention("r1:Дмитриевы Горы/590-12-199/1911/birth/m28/child", "vasilij_fedorovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-199/1913/death/m18/deceased", "vasilij_fedorovich_kekev"))

person("georgij_fedorovich_kekev_1902",
       mention("r1:Дмитриевы Горы/590-12-198/1902/birth/m19/child", "georgij_fedorovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1903/death/m27/deceased", "georgij_fedorovich_kekev"))

person("nikolaj_fedorovich_kekev_1906",
       mention("r1:Дмитриевы Горы/590-12-198/1906/birth/m74/child", "nikolaj_fedorovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1907/death/m3/deceased", "nikolaj_fedorovich_kekev"))

person("petr_fedorovich_kekev_1898",
       mention("r1:Дмитриевы Горы/590-12-197/1898/birth/m4/child", "petr_fedorovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1898/death/m22/deceased", "petr_fedorovich_kekev"))

person("anna_kuzminichna_kekeva_1908",
       mention("r1:Дмитриевы Горы/590-12-198/1908/birth/f59/child", "anna_kuzminichna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1909/death/f61/deceased", "anna_kuzminichna"))

person("fedor_kuzmich_kekev_1912",
       mention("r1:Дмитриевы Горы/590-12-199/1912/birth/m26/child", "fedor_kuzmich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-199/1913/death/m9/deceased", "fedor_kuzmich_kekev"))

# ai: Вторая жена солдата Ивана Флоровича; во всех трёх записях «Акулина Андреева», невеста 1881
# ai: года (№ 2).
person("akilina_jakovlevna_kekeva",
       mention("r1:Дмитриевы Горы/590-12-196/1881/marriage/2/bride", "akilina_andreevna"),
       mention("r1:Дмитриевы Горы/590-12-196/1881/birth/m78/mother", "akilina_andreevna"),
       mention("r1:Дмитриевы Горы/590-12-196/1884/birth/f15/mother", "akilina_andreevna_kekeva"))

# ai: Жена Сергея Алексеевича, невеста 1897 года, «21 года». Вероятно, она родилась 16.11.1876
# ai: (женская № 68) у Алексея Степанова и Феодоры Карповой: фамилии та запись не даёт, но других
# ai: Екатерин Алексеевных в 1875–1876 годах нет.
person("ekaterina_alekseevna_kandrjushina",
       mention("r1:Дмитриевы Горы/590-12-195/1876/birth/f68/child", "ekaterina_alekseevna"),
       mention("r1:Дмитриевы Горы/590-12-197/1897/marriage/22/bride", "ekaterina_alekseevna_kandrjushina"),
       mention("r1:Дмитриевы Горы/590-12-197/1899/birth/f9/mother", "ekaterina_alekseevna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1904/birth/f27/mother", "ekaterina_alekseevna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1907/birth/m29/mother", "ekaterina_alekseevna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1910/birth/m1/mother", "ekaterina_alekseevna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-199/1912/birth/f49/mother", "ekaterina_alekseevna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-199/1915/birth/f22/mother", "ekaterina_alekseevna_kekeva"))

# ai: Родился 14.01.1884; жених 1906 года (№ 5), 22 лет, жена Марфа Матвеевна Мирошкина. В 1911 году
# ai: (мужская № 16) у него крестит брат, запасной солдат Андрей Димитриев Кекев. В переписи 1897
# ai: года (двор 5) у Максима Антоновича записан внук Иван, 11 лет, — возможно, это он, но не
# ai: доказано: возраст меньше на два года, и мальчик числится живущим с отцом в Ардатовском уезде.
person("ivan_dmitrievich_kekev",
       mention("r1:Дмитриевы Горы/590-12-196/1884/birth/m4/child", "ivan_dmitrievich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1906/marriage/5/groom", "ivan_dmitrievich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-199/1911/birth/m16/father", "ivan_dmitrievich_kekev"))

# ai: «Максимова» в записи 1884 года (мужская № 4) — по мужу; отчество Ивановна.
person("agrippina_ivanovna_kekeva",
       mention("r1:Дмитриевы Горы/590-12-195/1875/marriage/25/bride", "agrippina_ivanovna"),
       mention("r1:Дмитриевы Горы/590-12-196/1884/birth/m4/mother", "agrippina_maksimovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-196/1887/birth/f79/mother", "agrippina_ivanovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-196/1888/birth/m90/mother", "agrippina_ivanovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-197/1891/birth/m73/mother", "agrippina_ivanovna_kekeva"),
       mention("r1:Дмитриевы Горы/433-1-101/1897/household/5/member5", "agrippina_ivanovna_kikeva"),
       name=Name(patronymic="Ивановна", aliases=["Кикеева", "Кикева", "Максимовна"]))

# ai: «Кикев» в переписи 1897 года и «Кикеев» в метрике 1914 года (мужская № 14) — одна фамилия.
person("aleksandr_dmitrievich_kekev",
       mention("r1:Дмитриевы Горы/433-1-101/1897/household/5/member8", "aleksandr_dmitrievich_kikev"),
       mention("r1:Дмитриевы Горы/590-12-199/1912/marriage/24/groom", "aleksandr_dmitrievich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-199/1914/birth/m14/father", "aleksandr_dmitrievich_kikeev"),
       mention("r1:Дмитриевы Горы/card/wwi/chelovek_gospital1373652/person", "aleksandr_dmitrievich_kikeev"),
       mention("r1:Дмитриевы Горы/card/wwi/chelovek_gospital22952713/person", "aleksandr_dmitrievich_kikeev"),
       mention("r1:Дмитриевы Горы/590-12-199/1918/birth/f15/father", "aleksandr_dmitrievich_kekev"),
       name=Name(surname="Кикев", maiden="Кекев", aliases=["Кикеев"]))

# ai: Егор, он же Георгий; жена Надежда Дмитриевна (в 1879 году, мужская № 46, записана «Надежда
# ai: Ефимова»). Егор Максимович Горячев из того же села — другой человек.
person("egor_maksimovich_kekev",
       mention("r1:Дмитриевы Горы/301-5-784/1858/household/42/member17", "egor_maksimovich_kikeev"),
       mention("r1:Дмитриевы Горы/590-12-195/1877/marriage/12/groom", "egor_maksimovich"),
       mention("r1:Дмитриевы Горы/590-12-195/1879/birth/m46/father", "egor_maksimovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-196/1883/birth/m53/father", "egor_maksimovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-196/1886/birth/f43/father", "egor_maksimovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-196/1889/birth/f11/father", "egor_maksimovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-196/1890/marriage/16/witness2", "egor_maksimovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1891/birth/f50/father", "egor_maksimovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1891/marriage/20/witness1", "egor_maksimovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1893/birth/f52/father", "egor_maksimovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1896/birth/f41/father", "georgij_maksimovich_kekev"),
       mention("r1:Дмитриевы Горы/433-1-101/1897/household/5/member4", "egor_maksimovich_kikev"),
       mention("r1:Дмитриевы Горы/590-12-197/1899/birth/m30/father", "georgij_maksimovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1899/death/m37/relative1", "georgij_maksimovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1900/birth/m30/father", "georgij_maksimovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1900/marriage/26/witness1", "georgij_maksimovich_kekev"),
       name=Name(aliases=["Кикев", "Кикеев"]))

person("grigorij_andreevich_kekev",
       mention("r1:Дмитриевы Горы/590-12-198/1903/marriage/11/groom", "grigorij_andreevich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1904/birth/m42/father", "grigorij_andreevich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1906/birth/m54/father", "grigorij_andreevich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1909/birth/f51/father", "grigorij_andreevich_kikev"),
       mention("r1:Дмитриевы Горы/590-12-199/1911/birth/f63/father", "grigorij_andreevich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-199/1913/birth/f61/father", "grigorij_andreevich_kekev"),
       name=Name(aliases=["Кикев"]))

# ai: Урождённая Терентьева: так в записи венчания 1895 года.
person("iulitta_maksimovna_mersiteva",
       mention("r1:Дмитриевы Горы/590-12-197/1895/marriage/3/bride", "iulitta_maksimovna_terenteva"),
       mention("r1:Дмитриевы Горы/433-1-101/1897/household/6/member5", "iulitta_maksimovna_kikeva"),
       mention("r1:Дмитриевы Горы/590-12-197/1897/birth/f47/mother", "iulitta_maksimovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-197/1899/birth/f27/mother", "iulitta_maksimovna_kekeva"),
       name=Name(aliases=["Кузина", "Кикева"]))

# ai: Солдат, родился около 1852 года. В 1878 году (женская № 52) крестил ещё «билетным солдатом», в
# ai: 1881-м венчался, 29 лет.
person("ivan_florovich_kekev",
       mention("r1:Дмитриевы Горы/590-12-195/1878/birth/f52/godfather", "ivan_florovich"),
       mention("r1:Дмитриевы Горы/590-12-196/1881/marriage/2/groom", "ivan_florovich"),
       mention("r1:Дмитриевы Горы/590-12-196/1881/birth/m78/father", "ivan_florovich"),
       mention("r1:Дмитриевы Горы/590-12-196/1884/birth/f15/father", "ivan_florovich_kekev"))

person("juliana_andreevna_kekeva",
       mention("r1:Дмитриевы Горы/590-12-195/1874/birth/m82/mother", "juliana_andreevna"),
       mention("r1:Дмитриевы Горы/590-12-195/1877/birth/f8/mother", "juliana_andreevna"),
       mention("r1:Дмитриевы Горы/590-12-196/1887/birth/f21/mother", "juliana_andreevna_kekeva"))

# ai: Родилась 19.03.1897, умерла 26.01.1899 (женская № 29), «1¾» года.
person("lidija_ivanovna_kekeva",
       mention("r1:Дмитриевы Горы/590-12-197/1897/birth/f12/child", "lidija_ivanovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-197/1899/death/f29/deceased", "lidija_ivanovna"))

# ai: «Кекев, тож Кузин», сын Павла Фокина и Евдокии Меркурьевой, родился 15.11.1876; жених 1895
# ai: года, 18 лет 2 месяцев, жена Иулитта Максимовна. Григорий Павлов Кекев, восприемник трёх
# ai: записей 1887 года (мужские № 31 и 67, женская № 50), — вероятно, другой: этому было всего
# ai: десять лет.
person("grigorij_pavlovich_kekev",
       mention("r1:Дмитриевы Горы/590-12-195/1876/birth/m70/child", "grigorij_pavlovich"),
       mention("r1:Дмитриевы Горы/590-12-197/1895/marriage/3/groom", "grigorij_pavlovich_kuzin"),
       mention("r1:Дмитриевы Горы/433-1-101/1897/household/6/member2", "grigorij_pavlovich_kikev"),
       mention("r1:Дмитриевы Горы/590-12-197/1897/birth/f47/father", "grigorij_pavlovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1898/death/f4/relative1", "grigorij_pavlovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1899/birth/f27/father", "grigorij_pavlovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-199/1911/birth/f63/godfather", "grigorij_pavlovich_kuzin"),
       name=Name(aliases=["Кузин", "Кикев"]))

# ai: Родилась 29.10.1897 (женская № 47), умерла 17.01.1898 (женская № 4), «2 месяцев».
person("ekaterina_grigorevna_kekeva_1897",
       mention("r1:Дмитриевы Горы/590-12-197/1897/birth/f47/child", "ekaterina_grigorevna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-197/1898/death/f4/deceased", "ekaterina_grigorevna"))

person("tatjana_ivanovna_maslihina",
       mention("r1:Дмитриевы Горы/590-12-199/1913/marriage/15/bride", "tatjana_ivanovna_maslihina"),
       mention("r1:Дмитриевы Горы/590-12-199/1914/birth/f39/godmother", "tatjana_ivanovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-199/1915/birth/m69/mother", "tatjana_ivanovna_kekeva"),
       name=Name(aliases=["Земская"]))

# ai: Жена Иулиания Андреева; с 1887 года записан «Кекев».
person("ivan_andreevich_1874",
       mention("r1:Дмитриевы Горы/590-12-195/1874/birth/m82/father", "ivan_andreevich"),
       mention("r1:Дмитриевы Горы/590-12-195/1877/birth/f8/father", "ivan_andreevich"),
       mention("r1:Дмитриевы Горы/590-12-196/1887/birth/f21/father", "ivan_andreevich_kekev"))

# ai: Венчан дважды: 3.10.1904 (№ 12), 18 лет 7 месяцев, первым браком, и 3.10.1908 (№ 17), вдовцом,
# ai: 23 лет, с Любовью Емельяновой Шерстневой. Первая жена — Матрона Симеонова, их дочь Анна
# ai: родилась 5.11.1905. Алексей Николаевич Прошин, вдовец 1904 года (№ 6), — другой.
person("aleksej_nikolaevich_kekev",
       mention("r1:Дмитриевы Горы/590-12-196/1886/birth/m6/child", "aleksej_nikolaevich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1904/marriage/12/groom", "aleksej_nikolaevich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1905/birth/f62/father", "aleksej_nikolaevich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1908/marriage/17/groom", "aleksej_nikolaevich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1909/birth/f56/father", "aleksej_nikolaevich_kikev"),
       mention("r1:Дмитриевы Горы/590-12-199/1911/birth/f30/father", "aleksej_nikolaevich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-199/1914/birth/f36/father", "aleksej_nikolaevich_kekev"),
       mention("r1:Дмитриевы Горы/card/wwi/chelovek_gospital21593368/person", "aleksej_nikolaevich_kikeev"),
       mention("r1:Дмитриевы Горы/card/wwi/chelovek_gospital23985598/person", "aleksej_nikolaevich_kekeev"),
       mention("r1:Дмитриевы Горы/590-12-199/1917/birth/f21/father", "aleksej_nikolaevich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-199/1917/death/f24/relative1", "aleksej_nikolaevich_kekev"),
       name=Name(aliases=["Кикев", "Кикеев", "Кекеев"]))

# ai: Старший из двух Андреев Ивановичей, родился около 1862 года, в 1897-м глава двора 7, умер
# ai: 2.03.1904, 41 года. Жёны: Стефанида Егоровна, умершая 26.06.1895, и Наталья Евфимиевна
# ai: Петухова, венчаны 12.11.1895. Младший тёзка женился первым браком в 1902 году; дети 1903 года
# ai: (женская № 18 и мужская № 42) — от разных отцов.
person("andrej_ivanovich_kekev_1862",
       mention("r1:Дмитриевы Горы/590-12-196/1881/marriage/15/groom", "andrej_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-196/1882/birth/f54/father", "andrej_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-196/1884/birth/m76/father", "andrej_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-196/1886/marriage/18/witness1", "andrej_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-196/1888/birth/f19/father", "andrej_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-196/1888/death/f10/relative1", "andrej_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-196/1888/marriage/14/witness3", "andrej_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-196/1889/birth/m24/godfather", "andrej_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-196/1889/birth/m102/father", "andrej_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-196/1890/death/m39/relative1", "andrej_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1891/birth/f15/father", "andrej_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1891/marriage/11/witness1", "andrej_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1894/birth/f40/father", "andrej_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1895/death/f19/relative1", "andrej_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1895/marriage/20/groom", "andrej_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/433-1-101/1897/household/7/member1", "andrej_ivanovich_kikev"),
       mention("r1:Дмитриевы Горы/590-12-197/1897/birth/f51/father", "andrej_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1897/death/f36/relative1", "andrej_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1899/birth/m12/father", "andrej_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1901/birth/f26/father", "andrej_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1902/death/f18/relative1", "andrej_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1903/birth/f18/father", "andrej_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1904/death/m9/deceased", "andrej_ivanovich_kekev"),
       name=Name(aliases=["Кикев"]))

# ai: Младший из двух Андреев Ивановичей, родился около 1884 года; 2.10.1902 (№ 23) венчан с
# ai: Евфросинией Афанасьевной Секретовой. Старший тёзка погребён в марте 1904 года, поэтому записи
# ai: после этого — о младшем.
person("andrej_ivanovich_kekev_1884",
       mention("r1:Дмитриевы Горы/590-12-198/1902/marriage/23/groom", "andrej_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1903/birth/m42/father", "andrej_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1903/death/m34/relative1", "andrej_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1904/birth/m48/father", "andrej_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1905/death/m5/relative1", "andrej_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1906/birth/f46/father", "andrej_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1909/death/f15/relative1", "andrej_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-199/1913/birth/f35/father", "andrej_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-199/1916/birth/m25/father", "andrej_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-199/1916/death/m25/relative1", "andrej_ivanovich_kekev"))

# ai: Сын Андрея Ивановича младшего и Евфросинии Афанасьевны: родился 17.08.1904 (мужская № 48),
# ai: умер 13.03.1905 (мужская № 5), «7» месяцев.
person("pavel_andreevich_kekev_1904",
       mention("r1:Дмитриевы Горы/590-12-198/1904/birth/m48/child", "pavel_andreevich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1905/death/m5/deceased", "pavel_andreevich_kekev"))

# ai: Дочь Андрея Ивановича младшего и Евфросинии Афанасьевны: родилась 4.09.1906 (женская № 46),
# ai: умерла 18.06.1909 (женская № 15), «2 лет».
person("anna_andreevna_kekeva_1906",
       mention("r1:Дмитриевы Горы/590-12-198/1906/birth/f46/child", "anna_andreevna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1909/death/f15/deceased", "anna_andreevna"))

# ai: Урождённая Секретова, жена Андрея Ивановича младшего. В 1910 году (мужская № 6) крестила
# ai: вместе с братом Николаем Афанасьевым Секретовым.
person("efrosinija_afanasievna_aprjatinova",
       mention("r1:Дмитриевы Горы/590-12-198/1902/marriage/23/bride", "efrosinija_afanasievna_sekretova"),
       mention("r1:Дмитриевы Горы/590-12-198/1903/birth/m42/mother", "efrosinija_afanasievna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1904/birth/m48/mother", "efrosinija_afanasievna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1906/birth/f46/mother", "efrosinija_afanasievna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1910/birth/m6/godmother", "efrosinija_afanasievna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-199/1913/birth/f35/mother", "efrosinija_afanasievna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-199/1916/birth/m25/mother", "efrosinija_afanasievna_kekeva"))

# ai: Жена Игнатия Феодоровича, венчаны в 1877 году; умерла 7.06.1901 (женская № 22), «41» года,
# ai: «Кекева, тож Зескова» (то есть Земскова). «Евдокия Николаева» в записях 1884 (мужская № 48),
# ai: 1886 (женская № 86) и 1888 (мужская № 74) годов — она же: перепись 1897 года знает у Игнатия
# ai: одну жену и называет её Тимофеевой.
person("evdokija_timofeevna_kekeva",
       mention("r1:Дмитриевы Горы/590-12-195/1877/marriage/16/bride", "evdokija_timofeevna"),
       mention("r1:Дмитриевы Горы/590-12-195/1878/birth/f52/mother", "evdokija_timofeevna"),
       mention("r1:Дмитриевы Горы/590-12-196/1880/birth/f42/mother", "evdokija_timofeevna"),
       mention("r1:Дмитриевы Горы/590-12-196/1882/birth/f62/mother", "evdokija_timofeevna"),
       mention("r1:Дмитриевы Горы/590-12-196/1884/birth/m48/mother", "evdokija_nikolaevna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-196/1886/birth/f86/mother", "evdokija_nikolaevna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-196/1888/birth/m74/mother", "evdokija_nikolaevna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-197/1891/birth/m14/mother", "evdokija_timofeevna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-197/1893/birth/f9/mother", "evdokija_timofeevna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-197/1894/birth/m37/mother", "evdokija_timofeevna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-197/1896/birth/f71/mother", "evdokija_timofeevna_kekeva"),
       mention("r1:Дмитриевы Горы/433-1-100/1897/household/4/member7", "evdokija_timofeevna_zemskova"),
       mention("r1:Дмитриевы Горы/590-12-197/1899/birth/m29/mother", "evdokija_timofeevna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1901/death/f22/deceased", "evdokija_timofeevna_kekeva"),
       name=Name(surname="Кекева", aliases=["Николаевна", "Земскова"]))

# ai: Родился 8.06.1916, умер 17.06.1916, «недели от роду». Другой Иван Андреевич, родившийся
# ai: 6.10.1915, — сын Андрея Игнатьева и Татьяны Иоанновой.
person("ivan_andreevich_kekev_1916",
       mention("r1:Дмитриевы Горы/590-12-199/1916/birth/m25/child", "ivan_andreevich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-199/1916/death/m25/deceased", "ivan_andreevich_kekev"))

# ai: «Солдатский сын», венчан 30.01.1909, 18 лет 3 месяцев, с вдовой Татьяной Онисимовной
# ai: Никитовой, 19 лет.
person("ivan_andreevich_kekev_1909",
       mention("r1:Дмитриевы Горы/590-12-198/1909/marriage/3/groom", "ivan_andreevich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-199/1912/birth/m52/father", "ivan_andreevich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-199/1912/death/m30/relative1", "ivan_andreevich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-199/1917/birth/m18/father", "ivan_andreevich_kekev"))

# ai: Сын Андрея Ивановича старшего и Стефаниды Егоровны, родился 23.09.1884 (мужская № 76); в
# ai: переписи 1897 года ему 12 лет.
person("grigorij_andreevich_kekev_1884",
       mention("r1:Дмитриевы Горы/590-12-196/1884/birth/m76/child", "grigorij_andreevich_kekev"),
       mention("r1:Дмитриевы Горы/433-1-101/1897/household/7/member3", "grigorij_andreevich_kikev"),
       name=Name(aliases=["Кикев"]))

# ai: Дочь Андрея Ивановича старшего и Стефаниды Егоровны, родилась 28.08.1882 (женская № 54).
# ai: Перепись 1897 года занижает её возраст на год: 13 лет.
person("marfa_andreevna_kekeva_1882",
       mention("r1:Дмитриевы Горы/590-12-196/1882/birth/f54/child", "marfa_andreevna_kekeva"),
       mention("r1:Дмитриевы Горы/433-1-101/1897/household/7/member4", "marfa_andreevna_kikeva"),
       name=Name(aliases=["Кикева"]))

# ai: Старшая из двух сестёр с этим именем, дочь Стефаниды: родилась 16.02.1891 (женская № 15), в
# ai: переписи 1897 года ей 5 лет; невеста 1912 года (№ 6), 20 лет, вышла за Феодора Евфимиева
# ai: Бельчихина. Младшая, дочь Натальи, прожила две недели в 1897 году.
person("ekaterina_andreevna_kekeva_1891",
       mention("r1:Дмитриевы Горы/590-12-197/1891/birth/f15/child", "ekaterina_andreevna_kekeva"),
       mention("r1:Дмитриевы Горы/433-1-101/1897/household/7/member5", "ekaterina_andreevna_kikeva"),
       mention("r1:Дмитриевы Горы/590-12-199/1912/marriage/6/bride", "ekaterina_andreevna_kekeva"),
       name=Name(aliases=["Кикева"]))

# ai: Дочь Натальи Евфимиевны: родилась 14.11.1897 (женская № 51), умерла 29.11.1897 (женская № 36),
# ai: «двух недель». Имя старшей сестры дали снова, хотя та была жива.
person("ekaterina_andreevna_kekeva_1897",
       mention("r1:Дмитриевы Горы/590-12-197/1897/birth/f51/child", "ekaterina_andreevna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-197/1897/death/f36/deceased", "ekaterina_andreevna"))

# ai: Сын Игнатия Фёдорова и Евдокии Ивановой, родился 1.06.1833 (мужская № 17), умер 3.12.1909
# ai: (мужская № 49), 76 лет. Фёдор Игнатьевич, родившийся в 1884 году, — его внук.
person("fedor_ignatievich_1833",
       mention("r1:Дмитриевы Горы/556-106-557/1833/birth/m17/child", "fedor_ignatievich"),
       mention("r1:Дмитриевы Горы/301-5-485/1834/household/49/member15", "fedor_ignatievich"),
       mention("r1:Дмитриевы Горы/556-107-246/1838/household/20/member97", "fedor_ignatievich"),
       mention("r1:Дмитриевы Горы/301-5-629/1850/household/45/member21", "fedor_ignatievich"),
       mention("r1:Дмитриевы Горы/556-111-681/1855/household/23/member115", "fedor_ignatievich"),
       mention("r1:Дмитриевы Горы/301-5-784/1858/household/42/member23", "fedor_ignatievich"),
       mention("r1:Дмитриевы Горы/433-1-100/1897/household/4/member1", "fedor_ignatievich_zemskov"),
       mention("r1:Дмитриевы Горы/590-12-198/1909/death/m49/deceased", "fedor_ignatievich_kekev"),
       name=Name(surname="Кекев", aliases=["Земсков"]))

person("anisja_alekseevna_kekeva_1880",
       mention("r1:Дмитриевы Горы/590-12-196/1880/birth/f68/child", "anisja_alekseevna"),
       mention("r1:Дмитриевы Горы/590-12-197/1894/death/f26/deceased", "anisja_alekseevna"))

person("petr_alekseevich_kekev_1885",
       mention("r1:Дмитриевы Горы/590-12-196/1885/birth/m24/child", "petr_alekseevich_kekev"),
       mention("r1:Дмитриевы Горы/433-1-100/1897/household/3/member5", "petr_alekseevich_kikev"),
       name=Name(aliases=["Кикев"]))

# ai: Родился в 1887 году, в переписи 1897-го ему 9 лет; венчан 3.10.1907, 19 лет 11 месяцев.
# ai: Невеста в той записи «Анисия Дамианова Горячева», но это та же Анна Дамиановна, мать его детей
# ai: 1909 и 1913 годов.
person("grigorij_alekseevich_kekev",
       mention("r1:Дмитриевы Горы/590-12-196/1887/birth/m70/child", "grigorij_alekseevich_kekev"),
       mention("r1:Дмитриевы Горы/433-1-100/1897/household/3/member6", "grigorij_alekseevich_kikev"),
       mention("r1:Дмитриевы Горы/590-12-198/1907/marriage/18/groom", "grigorij_alekseevich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1909/birth/f79/father", "grigorij_alekseevich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-199/1913/birth/m70/father", "grigorij_alekseevich_kekev"),
       name=Name(aliases=["Кикев"]))

person("anna_ignatievna_kekeva_1886",
       mention("r1:Дмитриевы Горы/590-12-196/1886/birth/f86/child", "anna_ignatievna_kekeva"),
       mention("r1:Дмитриевы Горы/433-1-100/1897/household/4/member11", "anna_ignatievna_zemskova"),
       mention("r1:Дмитриевы Горы/590-12-198/1902/birth/f62/godmother", "anna_ignatievna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1905/marriage/23/bride", "anna_ignatievna_kekeva"),
       name=Name(aliases=["Земскова"]))

# ai: Невеста 1916 года (№ 1), 19 лет, вышла за Иоанна Тимофеевича Савина.
person("marija_ignatievna_kekeva_1896",
       mention("r1:Дмитриевы Горы/590-12-197/1896/birth/f71/child", "marija_ignatievna_kekeva"),
       mention("r1:Дмитриевы Горы/433-1-100/1897/household/4/member12", "marija_ignatievna_zemskova"),
       mention("r1:Дмитриевы Горы/590-12-199/1916/marriage/1/bride", "marija_ignatievna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-199/1917/birth/f2/mother", "marija_ignatievna_savina"),
       mention("r1:Дмитриевы Горы/590-12-200/1919/birth/m5/mother", "marija_ignatievna_savina"),
       name=Name(aliases=["Земскова"]))

person("irina_mihajlovna_kekeva_1893",
       mention("r1:Дмитриевы Горы/590-12-197/1893/birth/f10/child", "irina_mihajlovna_kekeva"),
       mention("r1:Дмитриевы Горы/433-1-100/1897/household/4/member14", "irina_mihajlovna_zemskova"),
       mention("r1:Дмитриевы Горы/590-12-199/1911/marriage/15/bride", "irina_mihajlovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-200/1919/birth/m74/mother", "irina_mihajlovna_filatova"),
       name=Name(aliases=["Земскова"]))

person("tatjana_mihajlovna_kekeva_1896",
       mention("r1:Дмитриевы Горы/590-12-197/1896/birth/f1/child", "tatjana_mihajlovna_kekeva"),
       mention("r1:Дмитриевы Горы/433-1-100/1897/household/4/member15", "tatjana_mihajlovna_zemskova"),
       name=Name(aliases=["Земскова"]))

person("feodora_petrovna_kekeva",
       mention("r1:Дмитриевы Горы/301-5-629/1850/household/45/member15", "feodora_petrovna"),
       mention("r1:Дмитриевы Горы/556-111-681/1855/household/21/member191", "feodora_petrovna"),
       mention("r1:Дмитриевы Горы/301-5-784/1858/household/42/member13", "feodora_petrovna_kikeeva"),
       mention("r1:Дмитриевы Горы/590-5-4/1859/birth/f61/mother", "feodora_petrovna"),
       mention("r1:Дмитриевы Горы/590-5-34/1869/birth/m1/mother", "feodora_petrovna"),
       mention("r1:Дмитриевы Горы/433-1-101/1897/household/5/member2", "feodora_petrovna_kikeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1904/death/f15/deceased", "feodora_petrovna_kekeva"),
       name=Name(surname="Кекева", aliases=["Кикева", "Кикеева"]))

person("vasilij_dmitrievich_kekev_1888",
       mention("r1:Дмитриевы Горы/590-12-196/1888/birth/m90/child", "vasilij_dmitrievich_kekev"),
       mention("r1:Дмитриевы Горы/433-1-101/1897/household/5/member9", "vasilij_dmitrievich_kikev"),
       name=Name(aliases=["Кикев"]))

# ai: Крестил «крестьянским сыном» в 1904 году (женская № 48), до венчания; отец в 1908 году
# ai: (женская № 14), «Ефимий Георгиев Кекеев», жена Анна Климентовна.
person("efim_egorovich_kekev",
       mention("r1:Дмитриевы Горы/590-12-196/1883/birth/m53/child", "efim_egorovich_kekev"),
       mention("r1:Дмитриевы Горы/433-1-101/1897/household/5/member14", "efim_egorovich_kikev"),
       mention("r1:Дмитриевы Горы/590-12-198/1904/birth/f48/godfather", "efim_georgievich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1905/marriage/18/groom", "efim_georgievich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1908/birth/f14/father", "efim_georgievich_kekeev"),
       mention("r1:Дмитриевы Горы/590-12-199/1912/birth/f50/father", "efim_georgievich_kekev"),
       name=Name(aliases=["Георгиевич", "Кекеев", "Кикев"]))

# ai: Девицей дважды крестила у сестры Марьи Шимаряновой: 1904 (мужская № 61) и 1909 (мужская № 40),
# ai: за три месяца до своего венчания.
person("matrona_egorovna_kekeva_1889",
       mention("r1:Дмитриевы Горы/590-12-196/1889/birth/f11/child", "matrona_egorovna_kekeva"),
       mention("r1:Дмитриевы Горы/433-1-101/1897/household/5/member16", "matrona_egorovna_kikeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1904/birth/m61/godmother", "matrona_georgievna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1909/birth/m40/godmother", "matrona_georgievna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1909/marriage/21/bride", "matrona_georgievna_kekeva"),
       name=Name(aliases=["Кикева", "Георгиевна"]))

# ai: Родилась 18.12.1893, отец «Егор Максимов»; невеста 1913 года (№ 8), «Анастасия Георгиева», 19
# ai: лет, вышла за Павла Тимофеевича Пышонина. Свидетель по невесте — её дядя Дмитрий Максимович.
person("anastasija_egorovna_kekeva_1893",
       mention("r1:Дмитриевы Горы/590-12-197/1893/birth/f52/child", "anastasija_egorovna_kekeva"),
       mention("r1:Дмитриевы Горы/433-1-101/1897/household/5/member18", "anastasija_egorovna_kikeva"),
       mention("r1:Дмитриевы Горы/590-12-199/1913/marriage/8/bride", "anastasija_georgievna_kekeva"),
       name=Name(aliases=["Кикева", "Георгиевна"]))

# ai: В 1912 году (женская № 50) крестила у брата Евфимия; жена Ивана Максимовича Липатова (он же
# ai: Ипаткин).
person("evdokija_georgievna_kekeva_1896",
       mention("r1:Дмитриевы Горы/590-12-197/1896/birth/f41/child", "evdokija_georgievna_kekeva"),
       mention("r1:Дмитриевы Горы/433-1-101/1897/household/5/member19", "evdokija_egorovna_kikeva"),
       mention("r1:Дмитриевы Горы/590-12-199/1912/birth/f50/godmother", "evdokija_georgievna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-199/1915/marriage/1/bride", "evdokija_georgievna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-199/1916/birth/f43/mother", "evdokija_georgievna_lipatova"),
       mention("r1:Дмитриевы Горы/590-12-199/1918/birth/f38/mother", "evdokija_egorovna_ipatova"),
       name=Name(surname="Кекева", aliases=["Егоровна", "Кикева", "Липатова", "Ипатова"]))

person("anna_egorovna_kekeva_1891",
       mention("r1:Дмитриевы Горы/590-12-197/1891/birth/f50/child", "anna_egorovna_kekeva"),
       mention("r1:Дмитриевы Горы/433-1-101/1897/household/5/member17", "anna_egorovna_kikeva"),
       name=Name(aliases=["Кикева"]))

# ai: Венчан 3.10.1886 (№ 18), 19 лет 10 месяцев, с Евфимией Игнатьевной Кириллиной, 20 лет.
# ai: Перепись 1897 года (двор 7) даёт и ему, и ей по 27 лет — года на три меньше.
person("stepan_ivanovich_kekev_1866",
       mention("r1:Дмитриевы Горы/590-12-196/1886/marriage/18/groom", "stepan_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-196/1887/birth/f85/father", "stepan_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-196/1888/death/f3/relative1", "stepan_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-196/1888/marriage/14/witness4", "stepan_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/433-1-101/1897/household/7/member7", "stepan_ivanovich_kikev"),
       name=Name(aliases=["Кикев"]))

# ai: Жена Стефана Ивановича. В 1892 году (мужская № 57) «солдатка», крестит у Михаила Евсигнеевича
# ai: Пышонина; в 1897 (женская № 51) и 1899 (женская № 51) годах «солдатская жёнка», крестит у
# ai: родни мужа: у его брата Андрея и двоюродного брата Сильвестра.
person("efimija_ignatievna_kirillina",
       mention("r1:Дмитриевы Горы/590-12-196/1886/marriage/18/bride", "efimija_ignatievna_kirillina"),
       mention("r1:Дмитриевы Горы/590-12-196/1887/birth/f85/mother", "efimija_ignatievna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-197/1892/birth/m57/godmother", "efimija_ignatievna_kekeva"),
       mention("r1:Дмитриевы Горы/433-1-101/1897/household/7/member10", "efimija_ignatievna_kikeva"),
       mention("r1:Дмитриевы Горы/590-12-197/1897/birth/f51/godmother", "efimija_ignatievna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-197/1899/birth/f51/godmother", "efimija_ignatievna_kekeva"),
       name=Name(aliases=["Кикева"]))

person("praskovja_efimovna_kekeva_1896",
       mention("r1:Дмитриевы Горы/590-12-197/1896/birth/f49/child", "praskovja_efimovna_kekeva"),
       mention("r1:Дмитриевы Горы/433-1-101/1897/household/7/member13", "praskovja_efimovna_kikeva"),
       mention("r1:Дмитриевы Горы/590-12-197/1897/death/f4/deceased", "praskovja_efimovna"))

# ai: Родилась 11.03.1895; в переписи 1897 года (двор 2) мать названа «Настасья Егорова», но во всех
# ai: метриках она Наталья. Невеста 1912 года (№ 33), 17 лет, вышла за Павла Михайловича Мирошкина.
person("marija_ivanovna_kekeva_1895",
       mention("r1:Дмитриевы Горы/590-12-197/1895/birth/f16/child", "marija_ivanovna_kekeva"),
       mention("r1:Дмитриевы Горы/433-1-100/1897/household/2/member3", "marija_ivanovna_kikeva"),
       mention("r1:Дмитриевы Горы/590-12-199/1912/marriage/33/bride", "marija_ivanovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-199/1914/birth/f40/mother", "marija_ivanovna_miroshkina"),
       mention("r1:Дмитриевы Горы/590-12-199/1918/birth/m15/mother", "marija_ivanovna_miroshkina"),
       name=Name(aliases=["Кикева"]))

# ai: Дочь Ивана Михайловича и Натальи Егоровны, родилась в 1899 году (женская № 23); крестила брата
# ai: Николая (1912, мужская № 20) и дочь сестры Марии (1914, женская № 40); невеста 1916 года (№
# ai: 10), 17 лет, вышла за Николая Филиппова Кандрушина.
person("efrosinija_ivanovna_kekeva_1899",
       mention("r1:Дмитриевы Горы/590-12-197/1899/birth/f23/child", "efrosinija_ivanovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-199/1912/birth/m20/godmother", "efrosinija_ivanovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-199/1914/birth/f40/godmother", "efrosinija_ivanovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-199/1916/marriage/10/bride", "efrosinija_ivanovna_kekeva"))

# ai: Дочь Ивана Михайловича и Натальи Егоровны, родилась 6.09.1903 (женская № 43); в 1918 году
# ai: (мужская № 15) крестила у сестры Марии Мирошкиной.
person("anna_ivanovna_kekeva_1903",
       mention("r1:Дмитриевы Горы/590-12-198/1903/birth/f43/child", "anna_ivanovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-199/1918/birth/m15/godmother", "anna_ivanovna_kekeva"))

person("miropija_vasilevna_kekeva",
       mention("r1:Дмитриевы Горы/590-12-195/1876/birth/m28/mother", "miropija_vasilevna"),
       mention("r1:Дмитриевы Горы/590-12-196/1884/birth/f12/mother", "miropija_vasilevna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-196/1888/birth/m77/godmother", "miropija_vasilevna_kekeva"),
       mention("r1:Дмитриевы Горы/433-1-100/1897/household/2/member4", "miropija_vasilevna"),
       mention("r1:Дмитриевы Горы/590-12-198/1909/death/f30/deceased", "miropija_vasilevna_kikeva"),
       name=Name(aliases=["Кикева"]))

# ai: Сын Максима Антоновича, родился около 1850 года, умер 1.04.1893 (мужская № 10), 43 лет; жена
# ai: Миропия Васильева. Поручитель на венчании брата Егора (1877 № 12), восприемник у сестры
# ai: Неонилы Ромашиной (1892, женская № 30).
person("mihail_maksimovich_kekev",
       mention("r1:Дмитриевы Горы/556-111-681/1855/household/21/member105", "mihail_maksimovich"),
       mention("r1:Дмитриевы Горы/301-5-784/1858/household/42/member15", "mihail_maksimovich_kikeev"),
       mention("r1:Дмитриевы Горы/590-12-195/1876/birth/m28/father", "mihail_maksimovich"),
       mention("r1:Дмитриевы Горы/590-12-195/1877/marriage/12/witness1", "mihail_maksimovich"),
       mention("r1:Дмитриевы Горы/590-12-196/1884/birth/f12/father", "mihail_maksimovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-196/1887/death/f31/relative1", "mihail_maksimovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1892/birth/f30/godfather", "mihail_maksimovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1893/death/m10/deceased", "mihail_maksimovich_kekev"),
       name=Name(aliases=["Кикеев"]))

# ai: Сын Ивана Фокина и Евфросинии Прокопьевой: родился 9.11.1878 (мужская № 70), умер 9.11.1893
# ai: (мужская № 34), «15» лет.
person("matvej_ivanovich_kekev_1878",
       mention("r1:Дмитриевы Горы/590-12-195/1878/birth/m70/child", "matvej_ivanovich"),
       mention("r1:Дмитриевы Горы/590-12-197/1893/death/m34/deceased", "matvej_ivanovich_kekev"))

person("irina_mihajlovna_kekeva_1884",
       mention("r1:Дмитриевы Горы/590-12-196/1884/birth/f12/child", "irina_mihajlovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-196/1887/death/f31/deceased", "irina_mihajlovna"))

# ai: Жених 1912 года (№ 4). Ефрейтор 310-го Шацкого полка, ранен или контужен (26.11.1916): в
# ai: списке потерь «Кокеев», указана только Дмитрогорская волость. Василий Андреевич, родившийся в
# ai: 1889 году, умер младенцем.
person("vasilij_andreevich_kekev_1912",
       mention("r1:Дмитриевы Горы/590-12-198/1906/birth/f19/godfather", "vasilij_andreevich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-199/1912/marriage/4/groom", "vasilij_andreevich_kekev"),
       mention("r1:Дмитриевы Горы/card/wwi/chelovek_donesenie13614854/person", "vasilij_andreevich_kokeev"),
       name=Name(aliases=["Кокеев"]))

person("ivan_ivanovich_kekev_1917",
       mention("r1:Дмитриевы Горы/590-12-199/1917/birth/m18/child", "ivan_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/card/wwii/podvig-chelovek_yubileinaya_kartoteka1523023858/person", "ivan_ivanovich_kikeev"),
       name=Name(aliases=["Кикеев"]))

# ai: Родился 10.07.1900, отец Георгий Максимович; жена Евдокия. Пропал без вести в декабре 1941
# ai: года.
person("ilja_georgievich_kekev_1900",
       mention("r1:Дмитриевы Горы/590-12-198/1900/birth/m30/child", "ilja_georgievich_kekev"),
       mention("r1:Дмитриевы Горы/card/wwii/memorial-chelovek_dopolnitelnoe_donesenie58086936/person", "ilja_egorovich_kikeev"),
       name=Name(aliases=["Кикеев", "Егорович"]))

person("nikolaj_efimovich_kekev_1916",
       mention("r1:Дмитриевы Горы/590-12-199/1916/birth/m17/child", "nikolaj_efimovich_kekev"),
       mention("r1:Дмитриевы Горы/card/wwii/podvig-chelovek_yubileinaya_kartoteka1523023872/person", "nikolaj_efimovich_kikeev"),
       name=Name(aliases=["Кикеев"]))

# ai: Родился 3.09.1905, отец Иван Михайлович; жена Анна Петровна. Пропал без вести под Ленинградом
# ai: в декабре 1941 года.
person("sergej_ivanovich_kekev_1905",
       mention("r1:Дмитриевы Горы/590-12-198/1905/birth/m51/child", "sergej_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/card/wwii/memorial-chelovek_dopolnitelnoe_donesenie58086941/person", "sergej_ivanovich_kikeev"),
       name=Name(aliases=["Кикеев"]))

# ai: Родился 4.06.1903, отец Николай Флорович; награждён орденом Славы III степени.
person("fedor_nikolaevich_kekev_1903",
       mention("r1:Дмитриевы Горы/590-12-198/1903/birth/m20/child", "fedor_nikolaevich_kekev"),
       mention("r1:Дмитриевы Горы/card/wwii/podvig-chelovek_kartoteka1503974444/person", "fedor_nikolaevich_kikeev"),
       name=Name(aliases=["Кикеев"]))

# ai: «Крестьянский сын», дважды крестил у Андрея Ивановича: 1894 (женская № 40) и 1899 (мужская №
# ai: 12). Он же, по решению составителя, Семён Иванов Кикеев, 27 лет, в списке судимых 1908 года.
person("semen_ivanovich_kekev_1899",
       mention("r1:Дмитриевы Горы/590-12-197/1894/birth/f40/godfather", "semen_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1899/birth/m12/godfather", "semen_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/card/criminal/rsl01005455266-page-166/person", "semen_ivanovich_kikeev"),
       name=Name(aliases=["Кикеев"]))

# ai: Родилась 3.11.1902 (женская № 60), умерла 14.11.1902 (женская № 39), 11 дней.
person("matrona_andreevna_kekeva_1902",
       mention("r1:Дмитриевы Горы/590-12-198/1902/birth/f60/child", "matrona_andreevna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1902/death/f39/deceased", "matrona_andreevna"))

# ai: Родилась 29.07.1917 (женская № 21), умерла 17.08.1917 (женская № 24), 3 недель.
person("natalja_alekseevna_kekeva_1917",
       mention("r1:Дмитриевы Горы/590-12-199/1917/birth/f21/child", "natalja_alekseevna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-199/1917/death/f24/deceased", "natalja_alekseevna"))

# ai: Сын Андрея Ивановича старшего: родился 23.12.1889 (мужская № 102), умер 9.07.1890 (мужская №
# ai: 39), 6 месяцев 2 недель.
person("vasilij_andreevich_kekev_1889",
       mention("r1:Дмитриевы Горы/590-12-196/1889/birth/m102/child", "vasilij_andreevich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-196/1890/death/m39/deceased", "vasilij_andreevich_kekev"))

# ai: Девицей Кекевой крестила в 1898 году (мужская № 42) и 18.03.1899 у Георгия Ивановича (женская
# ai: № 13); 3.10.1899 (№ 14), 18 лет, вышла за Алексея Симеонова Орехова. По отчеству, вероятно,
# ai: сестра Георгия.
person("evdokija_ivanovna_orehova_1881",
       mention("r1:Дмитриевы Горы/590-12-197/1898/birth/m42/godmother", "evdokija_ivanovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-197/1899/birth/f13/godmother", "evdokija_ivanovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-197/1899/marriage/14/bride", "evdokija_ivanovna_kekeva"),
       name=Name(aliases=["Кекева"]))

# ai: Дочь Михаила Феодоровича: родилась 22.07.1887 (женская № 39), умерла 29.07.1887 (женская №
# ai: 33), «1 неделя».
person("anna_mihajlovna_kekeva_1887",
       mention("r1:Дмитриевы Горы/590-12-196/1887/birth/f39/child", "anna_mihajlovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-196/1887/death/f33/deceased", "anna_mihajlovna"))

# ai: Сын Алексея Флоровича: родился 30.09.1887 (мужская № 59), умер 25.10.1887 (мужская № 50), «4
# ai: недели».
person("aleksej_alekseevich_kekev_1887",
       mention("r1:Дмитриевы Горы/590-12-196/1887/birth/m59/child", "aleksej_alekseevich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-196/1887/death/m50/deceased", "aleksej_alekseevich"))

# ai: Дочь Стефана Ивановича: родилась 18.12.1887 (женская № 85), умерла 13.01.1888 (женская № 3),
# ai: «1 месяц».
person("anastasija_stepanovna_kekeva_1887",
       mention("r1:Дмитриевы Горы/590-12-196/1887/birth/f85/child", "anastasija_stepanovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-196/1888/death/f3/deceased", "anastasija_stepanovna"))

# ai: Дочь Андрея Ивановича старшего и Стефаниды Егоровны: родилась 25.04.1888 (женская № 19),
# ai: умерла 7.05.1888 (женская № 10), «2 недели». Вторая дочь с тем же именем родилась в 1894 году.
person("pelageja_andreevna_kekeva_1888",
       mention("r1:Дмитриевы Горы/590-12-196/1888/birth/f19/child", "pelageja_andreevna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-196/1888/death/f10/deceased", "pelageja_andreevna"))

# ai: Дочь Николая Флоровича: родилась 27.08.1888 (женская № 62), умерла 18.12.1898 (женская № 55),
# ai: десяти лет; отец при погребении «Земсков».
person("praskovja_nikolaevna_kekeva_1888",
       mention("r1:Дмитриевы Горы/590-12-196/1888/birth/f62/child", "praskovja_nikolaevna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-197/1898/death/f55/deceased", "praskovja_nikolaevna"),
       name=Name(aliases=["Земскова"]))

# ai: «Крестьянская девица», крестила у братьев Игнатия (1886, женская № 86) и Михаила (1889,
# ai: мужская № 38) и у двоюродного брата Алексея Флоровича (1890, женская № 66).
person("agafja_fedorovna_kekeva",
       mention("r1:Дмитриевы Горы/590-12-196/1886/birth/f86/godmother", "agafja_fedorovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-196/1889/birth/m38/godmother", "agafja_fedorovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-196/1890/birth/f66/godmother", "agafja_fedorovna_kekeva"))

# ai: Сын Михаила Феодоровича: родился 29.05.1889 (мужская № 38), умер 13.06.1889 (мужская № 24), «2
# ai: недели».
person("petr_mihajlovich_kekev_1889",
       mention("r1:Дмитриевы Горы/590-12-196/1889/birth/m38/child", "petr_mihajlovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-196/1889/death/m24/deceased", "petr_mihajlovich_kekev"))

# ai: Дочь Алексея Флоровича: родилась 6.11.1888 (женская № 68), умерла 7.02.1889 (женская № 5). В
# ai: записи о смерти «5 месяцев», хотя прошло три: другой дочери этого возраста у пары быть не
# ai: могло.
person("ekaterina_alekseevna_kekeva_1888",
       mention("r1:Дмитриевы Горы/590-12-196/1888/birth/f68/child", "ekaterina_alekseevna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-196/1889/death/f5/deceased", "ekaterina_alekseevna"))

# ai: Сын Феодора Ивановича: родился 11.10.1891 (мужская № 74), умер 11.01.1894 (мужская № 4), «2¼»
# ai: года. Второй сын с тем же именем родился в 1901 году.
person("ivan_fedorovich_kekev_1891",
       mention("r1:Дмитриевы Горы/590-12-197/1891/birth/m74/child", "ivan_fedorovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1894/death/m4/deceased", "ivan_fedorovich_kekev"))

# ai: Сын Михаила Феодоровича: родился 21.06.1890 (мужская № 33), умер 22.07.1890 (мужская № 45), «1
# ai: месяц».
person("pavel_mihajlovich_kekev_1890",
       mention("r1:Дмитриевы Горы/590-12-196/1890/birth/m33/child", "pavel_mihajlovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-196/1890/death/m45/deceased", "pavel_mihajlovich_kekev"))

# ai: Дочь Алексея Флоровича: родилась 8.09.1890 (женская № 66), умерла 18.12.1898 (женская № 56);
# ai: отец при погребении «Земсков».
person("ljubov_alekseevna_kekeva_1890",
       mention("r1:Дмитриевы Горы/590-12-196/1890/birth/f66/child", "ljubov_alekseevna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-197/1898/death/f56/deceased", "ljubov_alekseevna"),
       name=Name(aliases=["Земскова"]))

# ai: Сын Ивана Михайловича: родился 14.12.1892 (мужская № 59), умер 26.11.1895 (мужская № 47), «3»
# ai: года.
person("stepan_ivanovich_kekev_1892",
       mention("r1:Дмитриевы Горы/590-12-197/1892/birth/m59/child", "stepan_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1895/death/m47/deceased", "stepan_ivanovich_kekev"))

# ai: Сын Игнатия Феодоровича: родился 12.11.1888 (мужская № 74), умер 23.02.1893 (мужская № 5). В
# ai: записи о смерти «4 года 6 месяцев», на деле прошло 4 года 3 месяца.
person("ivan_ignatievich_kekev_1888",
       mention("r1:Дмитриевы Горы/590-12-196/1888/birth/m74/child", "ivan_ignatievich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1893/death/m5/deceased", "ivan_ignatievich_kekev"))

# ai: Родилась 3.04.1893 (женская № 9), умерла 29.07.1893 (женская № 31), «4 месяца 15 дней».
person("agapija_ignatievna_kekeva_1893",
       mention("r1:Дмитриевы Горы/590-12-197/1893/birth/f9/child", "agapija_ignatievna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-197/1893/death/f31/deceased", "agapija_ignatievna"))

# ai: Сын Алексея Флоровича: родился 24.10.1893 (мужская № 46), умер 25.10.1895 (мужская № 42), «2»
# ai: лет.
person("stepan_alekseevich_kekev_1893",
       mention("r1:Дмитриевы Горы/590-12-197/1893/birth/m46/child", "stepan_alekseevich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1895/death/m42/deceased", "stepan_alekseevich_kekev"))

# ai: Дочь Андрея Ивановича старшего и Стефаниды Егоровны: родилась 21.09.1894 (женская № 40),
# ai: умерла 29.07.1895 (женская № 19) от поноса, «11 месяцев»; мать умерла за месяц до неё.
person("pelageja_andreevna_kekeva_1894",
       mention("r1:Дмитриевы Горы/590-12-197/1894/birth/f40/child", "pelageja_andreevna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-197/1895/death/f19/deceased", "pelageja_andreevna"))

# ai: Сын Михаила Феодоровича: родился 17.11.1894 (мужская № 52), умер 27.03.1896 (мужская № 16). В
# ai: записи о смерти «1 год 6 месяцев», прошло на два месяца меньше; другого Феодора у пары нет.
person("fedor_mihajlovich_kekev_1894",
       mention("r1:Дмитриевы Горы/590-12-197/1894/birth/m52/child", "fedor_mihajlovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1896/death/m16/deceased", "fedor_mihajlovich_kekev"))

# ai: Дочь Сильвестра Алексеевича: родилась 16.08.1895 (женская № 38), умерла 25.01.1896 (женская №
# ai: 8) от колотья, «5 месяцев 2 недели».
person("natalja_silvestrovna_kekeva_1895",
       mention("r1:Дмитриевы Горы/590-12-197/1895/birth/f38/child", "natalja_silvestrovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-197/1896/death/f8/deceased", "natalja_silvestrovna"))

# ai: Сын Алексея Флоровича: родился 16.07.1896 (мужская № 36), умер 8.07.1897 (мужская № 21) от
# ai: поноса. В записи о смерти «10 месяцев 15 дней», прошло на месяц больше; другого Симеона у пары
# ai: нет.
person("semen_alekseevich_kekev_1896",
       mention("r1:Дмитриевы Горы/590-12-197/1896/birth/m36/child", "semen_alekseevich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1897/death/m21/deceased", "semen_alekseevich_zemskov"),
       name=Name(aliases=["Земсков"]))

# ai: Сын Игнатия Феодоровича: родился 27.02.1891 (мужская № 14), умер 6.12.1894 (мужская № 53), «4»
# ai: лет.
person("aleksej_ignatievich_kekev_1891",
       mention("r1:Дмитриевы Горы/590-12-197/1891/birth/m14/child", "aleksej_ignatievich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1894/death/m53/deceased", "aleksej_ignatievich_kekev"))

# ai: Родилась 21.11.1887 (женская № 79), дочь запасного солдата Дмитрия Максимовича Кекева.
# ai: Перепись 1897 года даёт ей 6 лет вместо девяти; занижен там и возраст её брата Ивана. Замужем
# ai: с 1909 года; в 1911-м (мужская № 16) крестила у брата Ивана вместе с братом Андреем.
person("ekaterina_dmitrievna_shimarjanova",
       mention("r1:Дмитриевы Горы/590-12-196/1887/birth/f79/child", "ekaterina_dmitrievna_kekeva"),
       mention("r1:Дмитриевы Горы/433-1-101/1897/household/5/member11", "ekaterina_dmitrievna_kikeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1909/marriage/12/bride", "ekaterina_dmitrievna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1910/birth/m63/mother", "ekaterina_dmitrievna_shimarjanova"),
       mention("r1:Дмитриевы Горы/590-12-199/1911/birth/m16/godmother", "ekaterina_dmitrievna_shamarjanova"),
       mention("r1:Дмитриевы Горы/590-12-199/1915/birth/f5/mother", "ekaterina_dmitrievna_shimarjanova"),
       name=Name(aliases=["Шамарянова", "Кикева"]),
       fixed=[Residence("Дмитриевы Горы")])

# ai: Родилась 21.05.1912 (женская № 26), погребена 24.12.1912 (женская № 33).
person("elena_andreevna_kekeva_1912",
       mention("r1:Дмитриевы Горы/590-12-199/1912/birth/f26/child", "elena_andreevna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-199/1912/death/f33/deceased", "elena_andreevna"))

# ai: Родился 19.09.1912 (мужская № 52), погребён 1.10.1912 (мужская № 30), «2 недели».
person("mihail_ivanovich_kekev_1912",
       mention("r1:Дмитриевы Горы/590-12-199/1912/birth/m52/child", "mihail_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-199/1912/death/m30/deceased", "mihail_ivanovich_kekev"))

# ai: Дочь Михаила Феодоровича: родилась 6.03.1899 (женская № 10), умерла 30.03.1900 (женская № 9)
# ai: от колотья, «1 год». Матрона, умершая в 1906 году восьми месяцев, — её младшая сестра.
person("matrona_mihajlovna_kekeva_1899",
       mention("r1:Дмитриевы Горы/590-12-197/1899/birth/f10/child", "matrona_mihajlovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1900/death/f9/deceased", "matrona_mihajlovna"))

# ai: Сын Михаила Феодоровича: родился 11.03.1901 (мужская № 10), умер 17.06.1901 (мужская № 14), «3
# ai: месяца».
person("aleksandr_mihajlovich_kekev_1901",
       mention("r1:Дмитриевы Горы/590-12-198/1901/birth/m10/child", "aleksandr_mihajlovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1901/death/m14/deceased", "aleksandr_mihajlovich_kekev"))

# ai: Дочь Андрея Ивановича старшего и Натальи Евфимиевны: родилась 15.05.1901 (женская № 26),
# ai: умерла 24.06.1902 (женская № 18). В записи о смерти «1 год 6 месяцев», прошёл год с месяцем;
# ai: другой Анны у пары нет.
person("anna_andreevna_kekeva_1901",
       mention("r1:Дмитриевы Горы/590-12-198/1901/birth/f26/child", "anna_andreevna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1902/death/f18/deceased", "anna_andreevna"))

# ai: Дочь Сильвестра Алексеевича, двойня с Любовью: родилась 29.08.1899 (женская № 50), умерла
# ai: 5.04.1901 (женская № 16), «1½ года».
person("anna_silvestrovna_kekeva_1899",
       mention("r1:Дмитриевы Горы/590-12-197/1899/birth/f50/child", "anna_silvestrovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1901/death/f16/deceased", "anna_silvestrovna"))

# ai: Дочь Сильвестра Алексеевича: родилась 17.01.1903 (женская № 3), умерла 14.09.1903 (женская №
# ai: 45), «8 месяцев».
person("marija_silvestrovna_kekeva_1903",
       mention("r1:Дмитриевы Горы/590-12-198/1903/birth/f3/child", "marija_silvestrovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1903/death/f45/deceased", "marija_silvestrovna"))

# ai: Сын Андрея Ивановича младшего: родился 13.09.1903 (мужская № 42), умер 17.09.1903 (мужская №
# ai: 34), «5 дней».
person("sergej_andreevich_kekev_1903",
       mention("r1:Дмитриевы Горы/590-12-198/1903/birth/m42/child", "sergej_andreevich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1903/death/m34/deceased", "sergej_andreevich_kekev"))

person("ivan_ivanovich_kekev_1901",
       mention("r1:Дмитриевы Горы/590-12-198/1901/birth/m20/child", "ivan_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1904/death/m41/deceased", "ivan_ivanovich_kekev"))

# ai: Родился 1.07.1918 (мужская № 23), умер 10.04.1919 (мужская № 14) от испанки, «10 месяцев».
person("ivan_efimovich_kekev_1918",
       mention("r1:Дмитриевы Горы/590-12-199/1918/birth/m23/child", "ivan_efimovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-200/1919/death/m14/deceased", "ivan_efimovich_kekev"))

# ai: «Кикев» при рождении сына Василия (1919, мужская № 8) и «Кекев» при его погребении (мужская №
# ai: 23); жена Татьяна Никитина. В 1911 году (мужская № 28) крестил своего брата Василия, сына
# ai: Феодора Ивановича.
person("pavel_fedorovich_kekev_1919",
       mention("r1:Дмитриевы Горы/590-12-199/1911/birth/m28/godfather", "pavel_fedorovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-200/1919/birth/m8/father", "pavel_fedorovich_kikev"),
       mention("r1:Дмитриевы Горы/590-12-200/1919/death/m23/relative1", "pavel_fedorovich_kekev"),
       name=Name(surname="Кекев", aliases=["Кикев"]))

person("tatjana_nikitichna_kekeva_1919",
       mention("r1:Дмитриевы Горы/590-12-200/1919/birth/m8/mother", "tatjana_nikitichna_kikeva"),
       mention("r1:Дмитриевы Горы/590-12-200/1919/birth/m34/godmother", "tatjana_nikitichna_kekeva"),
       name=Name(surname="Кекева", aliases=["Кикева"]))

person("vasilij_pavlovich_kekev_1919",
       mention("r1:Дмитриевы Горы/590-12-200/1919/birth/m8/child", "vasilij_pavlovich_kikev"),
       mention("r1:Дмитриевы Горы/590-12-200/1919/death/m23/deceased", "vasilij_pavlovich_kekev"),
       name=Name(surname="Кекев", aliases=["Кикев"]))
