# ai: Дмитриевы Горы: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

person("andrej_maksimovich_ipatkin_1902",
       mention("r1:Дмитриевы Горы/590-12-198/1902/birth/m45/child", "andrej_maksimovich_ipatkin"),
       mention("r1:Дмитриевы Горы/590-12-198/1906/death/m36/deceased", "andrej_maksimovich_ipatkin"))

# ai: Ипаткин, он же Липатов; венчан 11.11.1894 (№ 33) с Феодосией Павловной Кузиной.
person("maksim_arhippovich_ipatkin",
       mention("r1:Дмитриевы Горы/590-12-197/1894/marriage/33/groom", "maksim_arhippovich_ipatkin"),
       mention("r1:Дмитриевы Горы/590-12-197/1895/birth/f37/father", "maksim_arhippovich_ipatkin"),
       mention("r1:Дмитриевы Горы/590-12-197/1896/death/f31/relative1", "maksim_ipatkin"),
       mention("r1:Дмитриевы Горы/590-12-197/1897/birth/m16/father", "maksim_arhippovich_ipatkin"),
       mention("r1:Дмитриевы Горы/590-12-197/1899/birth/m76/father", "maksim_arhippovich_ipatkin"),
       mention("r1:Дмитриевы Горы/590-12-198/1902/birth/m45/father", "maksim_arhippovich_ipatkin"),
       mention("r1:Дмитриевы Горы/590-12-198/1904/marriage/6/witness1", "maksim_arhippovich_ipatkin"),
       mention("r1:Дмитриевы Горы/590-12-198/1904/marriage/13/witness2", "maksim_arhippovich_ipatkin"),
       mention("r1:Дмитриевы Горы/590-12-198/1905/birth/m3/father", "maksim_arhippovich_ipatkin"),
       mention("r1:Дмитриевы Горы/590-12-198/1906/death/m36/relative1", "maksim_arhippovich_ipatkin"),
       mention("r1:Дмитриевы Горы/590-12-198/1909/birth/m10/father", "maksim_arhippovich_ipatkin"),
       mention("r1:Дмитриевы Горы/590-12-199/1911/birth/m64/father", "maksim_arhippovich_ipatkin"),
       mention("r1:Дмитриевы Горы/590-12-199/1916/birth/f44/father", "maksim_arhippovich_lipatov"),
       name=Name(aliases=["Липатов"]))

person("feodosija_pavlovna_ipatkina",
       mention("r1:Дмитриевы Горы/590-12-197/1894/marriage/33/bride", "feodosija_pavlovna_kuzina"),
       mention("r1:Дмитриевы Горы/590-12-197/1895/birth/f37/mother", "feodosija_pavlovna_ipatkina"),
       mention("r1:Дмитриевы Горы/590-12-197/1897/birth/m16/mother", "feodosija_pavlovna_ipatkina"),
       mention("r1:Дмитриевы Горы/590-12-197/1899/birth/m76/mother", "feodosija_pavlovna_ipatkina"),
       mention("r1:Дмитриевы Горы/590-12-198/1902/birth/m45/mother", "feodosija_pavlovna_ipatkina"),
       mention("r1:Дмитриевы Горы/590-12-198/1905/birth/m3/mother", "feodosija_pavlovna_ipatkina"),
       mention("r1:Дмитриевы Горы/590-12-198/1909/birth/m10/mother", "feodosija_pavlovna_ipatkina"),
       mention("r1:Дмитриевы Горы/590-12-199/1911/birth/m64/mother", "feodosija_pavlovna_ipatkina"),
       mention("r1:Дмитриевы Горы/590-12-199/1916/birth/f44/mother", "feodosija_pavlovna_lipatova"),
       name=Name(aliases=["Липатова"]))

# ai: Родилась 3.08.1895 (женская № 37), умерла 19.07.1896 (женская № 31), «11 месяцев».
person("natalja_maksimovna_ipatkina_1895",
       mention("r1:Дмитриевы Горы/590-12-197/1895/birth/f37/child", "natalja_maksimovna_ipatkina"),
       mention("r1:Дмитриевы Горы/590-12-197/1896/death/f31/deceased", "natalja_maksimovna"))

# ai: Дважды крестила у брата Максима: 1895 (женская № 37) и 1897 (мужская № 16).
person("lukija_arhippovna_ipatkina",
       mention("r1:Дмитриевы Горы/590-12-197/1895/birth/f37/godmother", "lukija_arhippovna_ipatkina"),
       mention("r1:Дмитриевы Горы/590-12-197/1897/birth/m16/godmother", "lukija_arhippovna_ipatkina"))

# ai: Ипаткин, он же Липатов и Ипатов: родился 22.06.1897 (мужская № 16), жених 1915 года (№ 1),
# ai: «17½» лет; жена Евдокия Егорова.
person("ivan_maksimovich_ipatkin_1897",
       mention("r1:Дмитриевы Горы/590-12-197/1897/birth/m16/child", "ivan_maksimovich_ipatkin"),
       mention("r1:Дмитриевы Горы/590-12-199/1915/marriage/1/groom", "ivan_maksimovich_lipatov"),
       mention("r1:Дмитриевы Горы/590-12-199/1916/birth/f43/father", "ivan_maksimovich_lipatov"),
       mention("r1:Дмитриевы Горы/590-12-199/1918/birth/f38/father", "ivan_maksimovich_ipatov"),
       name=Name(aliases=["Липатов", "Ипатов"]))

# ai: Родился 23.12.1899 (мужская № 76); в 1916 году (женская № 43) крестил у брата Ивана.
person("vasilij_maksimovich_ipatkin_1899",
       mention("r1:Дмитриевы Горы/590-12-197/1899/birth/m76/child", "vasilij_maksimovich_ipatkin"),
       mention("r1:Дмитриевы Горы/590-12-199/1916/birth/f43/godfather", "vasilij_maksimovich_lipatov"),
       name=Name(aliases=["Липатов"]))

# ai: Родился 26.01.1905 (мужская № 3); в 1916 году (женская № 44) крестил свою сестру.
person("fedor_maksimovich_ipatkin_1905",
       mention("r1:Дмитриевы Горы/590-12-198/1905/birth/m3/child", "fedor_maksimovich_ipatkin"),
       mention("r1:Дмитриевы Горы/590-12-199/1916/birth/f44/godfather", "fedor_maksimovich_lipatov"),
       mention("r1:Дмитриевы Горы/590-12-199/1917/birth/f2/godfather", "fedor_maksimovich_ipatkin"),
       mention("r1:Дмитриевы Горы/590-12-199/1918/birth/m23/godfather", "fedor_maksimovich_ipatov"),
       name=Name(aliases=["Липатов", "Ипатов"]))
