# ai: Дмитриевы Горы: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

# ai: Родился 12.03.1908 (мужская № 21), погребён 7.08.1908 (мужская № 28), «5 месяцев».
person("vasilij_grigorevich_rybkin_1908",
       mention("r1:Дмитриевы Горы/590-12-198/1908/birth/m21/child", "vasilij_grigorevich_rybkin"),
       mention("r1:Дмитриевы Горы/590-12-198/1908/death/m28/deceased", "vasilij_grigorevich_rybkin"))

person("marija_grigorevna_rybkina_1906",
       mention("r1:Дмитриевы Горы/590-12-198/1906/birth/f31/child", "marija_grigorevna_rybkina"),
       mention("r1:Дмитриевы Горы/590-12-198/1906/death/f13/deceased", "marija_grigorevna"))

# ai: Крестил у Рыбкиных в 1901 (мужская № 36) и 1909 (мужская № 56) годах. Он же, рядовой 92-го
# ai: Печорского полка, умер от ран 24.03.1915; его тёзка из 47-го Украинского полка — другой
# ai: человек.
person("ivan_daniilovich_rybkin",
       mention("r1:Дмитриевы Горы/590-12-198/1901/birth/m36/godfather", "ivan_daniilovich_rybkin"),
       mention("r1:Дмитриевы Горы/590-12-198/1902/birth/f47/godfather", "ivan_daniilovich_rybkin"),
       mention("r1:Дмитриевы Горы/590-12-198/1909/birth/m56/godfather", "ivan_daniilovich_rybkin"),
       mention("r1:Дмитриевы Горы/card/wwi/chelovek_donesenie10855331/person", "ivan_daniilovich_rybkin"))

# ai: Венчан 11.11.1894 (№ 34) с Дарьей Романовной Кекевой. В 1915 году (женская № 47) крестил у её
# ai: брата Космы Романовича.
person("grigorij_petrovich_rybkin",
       mention("r1:Дмитриевы Горы/590-12-197/1894/marriage/34/groom", "grigorij_petrovich_rybkin"),
       mention("r1:Дмитриевы Горы/590-12-197/1895/birth/f52/father", "grigorij_petrovich_rybkin"),
       mention("r1:Дмитриевы Горы/590-12-197/1895/death/f40/relative1", "grigorij_petrovich_rybkin"),
       mention("r1:Дмитриевы Горы/590-12-197/1899/birth/m17/father", "grigorij_petrovich_rybkin"),
       mention("r1:Дмитриевы Горы/590-12-198/1901/birth/m36/father", "grigorij_petrovich_rybkin"),
       mention("r1:Дмитриевы Горы/590-12-198/1904/birth/f16/father", "grigorij_petrovich_rybkin"),
       mention("r1:Дмитриевы Горы/590-12-198/1906/birth/f31/father", "grigorij_petrovich_rybkin"),
       mention("r1:Дмитриевы Горы/590-12-198/1906/death/f13/relative1", "grigorij_petrovich_rybkin"),
       mention("r1:Дмитриевы Горы/590-12-198/1908/birth/m21/father", "grigorij_petrovich_rybkin"),
       mention("r1:Дмитриевы Горы/590-12-198/1908/death/m28/relative1", "grigorij_petrovich_rybkin"),
       mention("r1:Дмитриевы Горы/590-12-199/1915/birth/f47/godfather", "grigorij_petrovich_rybkin"),
       mention("r1:Дмитриевы Горы/590-12-198/1909/birth/m56/father", "grigorij_petrovich_rybkin"),
       mention("r1:Дмитриевы Горы/590-12-199/1912/birth/m69/father", "grigorij_petrovich_rybkin"),
       mention("r1:Дмитриевы Горы/590-12-199/1917/birth/m4/father", "grigorij_petrovich_rybkin"))

person("darja_romanovna_rybkina",
       mention("r1:Дмитриевы Горы/590-12-197/1894/marriage/34/bride", "darja_romanovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-197/1895/birth/f52/mother", "darja_romanovna_rybkina"),
       mention("r1:Дмитриевы Горы/590-12-197/1899/birth/m17/mother", "darja_romanovna_rybkina"),
       mention("r1:Дмитриевы Горы/590-12-198/1901/birth/m36/mother", "darja_romanovna_rybkina"),
       mention("r1:Дмитриевы Горы/590-12-198/1904/birth/f16/mother", "darja_romanovna_rybkina"),
       mention("r1:Дмитриевы Горы/590-12-198/1906/birth/f31/mother", "darja_romanovna_rybkina"),
       mention("r1:Дмитриевы Горы/590-12-198/1908/birth/m21/mother", "darja_romanovna_rybkina"),
       mention("r1:Дмитриевы Горы/590-12-198/1909/birth/m56/mother", "darja_romanovna_rybkina"),
       mention("r1:Дмитриевы Горы/590-12-199/1912/birth/m69/mother", "darja_romanovna_rybkina"),
       mention("r1:Дмитриевы Горы/590-12-199/1917/birth/m4/mother", "darja_romanovna_rybkina"))

# ai: Родилась 21.11.1895 (женская № 52), умерла 28.12.1895 (женская № 40), «5 недель 3 дня».
person("ekaterina_grigorevna_rybkina_1895",
       mention("r1:Дмитриевы Горы/590-12-197/1895/birth/f52/child", "ekaterina_grigorevna_rybkina"),
       mention("r1:Дмитриевы Горы/590-12-197/1895/death/f40/deceased", "ekaterina_grigorevna"))

# ai: Родился 30.09.1901 (мужская № 36). В 1912 году (мужская № 69) крестил брата Василия, хотя ему
# ai: было только одиннадцать лет: старшего тёзки в семье нет.
person("jakov_grigorevich_rybkin_1901",
       mention("r1:Дмитриевы Горы/590-12-198/1901/birth/m36/child", "jakov_grigorevich_rybkin"),
       mention("r1:Дмитриевы Горы/590-12-199/1912/birth/m69/godfather", "jakov_grigorevich_rybkin"),
       mention("r1:Дмитриевы Горы/590-12-199/1913/birth/f11/godfather", "jakov_grigorevich_rybkin"),
       mention("r1:Дмитриевы Горы/590-12-199/1918/birth/m19/godfather", "jakov_grigorevich_rybkin"))

# ai: Сын Григория Петровича и Дарьи Романовны, родился 24.03.1899 (мужская № 17); крестил у дяди
# ai: Космы Романовича Кекева (1913, женская № 67) и у тётки Матроны Юкачевой (1918, мужская № 12).
person("gavriil_grigorevich_rybkin_1899",
       mention("r1:Дмитриевы Горы/590-12-197/1899/birth/m17/child", "gavriil_grigorevich_rybkin"),
       mention("r1:Дмитриевы Горы/590-12-199/1913/birth/f67/godfather", "gavriil_grigorevich_rybkin"),
       mention("r1:Дмитриевы Горы/590-12-199/1918/birth/m12/godfather", "gavriil_grigorevich_rybkin"))

# ai: Дочь Григория Петровича и Дарьи Романовны, родилась 18.02.1904 (женская № 16); в 1918 году
# ai: (мужская № 12) крестила у тётки Матроны Юкачевой вместе с братом Гавриилом.
person("evdokija_grigorevna_rybkina_1904",
       mention("r1:Дмитриевы Горы/590-12-198/1904/birth/f16/child", "evdokija_grigorevna_rybkina"),
       mention("r1:Дмитриевы Горы/590-12-199/1918/birth/m12/godmother", "evdokija_grigorevna_rybkina"))
