# ai: Дмитриевы Горы: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

# ai: Трижды крестила у Неонилы Максимовой и Козьмы Иосифова Ромашина: Стефан (1878, мужская № 40),
# ai: Марья (1887, женская № 1), Наталья (1892, женская № 30, «Горбачёва»). Вероятно, сестра матери.
person("marfa_maksimovna_gorbacheva",
       mention("r1:Дмитриевы Горы/590-12-195/1878/birth/m40/godmother", "marfa_maksimovna"),
       mention("r1:Дмитриевы Горы/590-12-196/1887/birth/f1/godmother", "marfa_maksimovna"),
       mention("r1:Дмитриевы Горы/590-12-197/1892/birth/f30/godmother", "marfa_maksimovna_gorbacheva"))

# ai: Венчан с Марфой Максимовной Кекевой 27.01.1884 (№ 8). При рождении сына Макария в 1885 году
# ai: (мужская № 34) отец записан «Горячев», по-видимому, по ошибке писца.
person("nikolaj_vasilevich_gorbachev",
       mention("r1:Дмитриевы Горы/590-12-196/1884/marriage/8/groom", "nikolaj_vasilevich_gorbachev"),
       mention("r1:Дмитриевы Горы/590-12-196/1885/birth/m34/father", "nikolaj_vasilevich_gorjachev"),
       mention("r1:Дмитриевы Горы/590-12-196/1885/death/m55/relative1", "nikolaj_vasilevich"),
       mention("r1:Дмитриевы Горы/590-12-196/1888/birth/f59/father", "nikolaj_vasilevich_gorbachev"),
       mention("r1:Дмитриевы Горы/590-12-197/1891/birth/f17/father", "nikolaj_vasilevich_gorbachev"),
       mention("r1:Дмитриевы Горы/590-12-197/1891/death/f21/relative1", "nikolaj_vasilevich_gorbachev"),
       mention("r1:Дмитриевы Горы/590-12-197/1892/birth/f21/father", "nikolaj_vasilevich_gorbachev"),
       mention("r1:Дмитриевы Горы/590-12-197/1892/death/f45/relative1", "nikolaj_vasilevich_gorbachev"),
       mention("r1:Дмитриевы Горы/590-12-197/1893/birth/m53/father", "nikolaj_vasilevich_gorbachev"),
       mention("r1:Дмитриевы Горы/590-12-197/1896/birth/m12/father", "nikolaj_vasilevich_gorbachev"),
       mention("r1:Дмитриевы Горы/590-12-197/1898/birth/m27/father", "nikolaj_vasilevich_gorbachev"),
       mention("r1:Дмитриевы Горы/590-12-197/1899/death/m4/relative1", "nikolaj_vasilevich_gorbachev"),
       mention("r1:Дмитриевы Горы/590-12-198/1902/birth/f45/father", "nikolaj_vasilevich_gorbachev"),
       mention("r1:Дмитриевы Горы/590-12-198/1902/death/f31/relative1", "nikolaj_vasilevich_gorbachev"),
       mention("r1:Дмитриевы Горы/590-12-198/1904/birth/f49/father", "nikolaj_vasilevich_gorbachev"),
       name=Name(surname="Горбачев", aliases=["Горячев"]))

person("marfa_maksimovna_kekeva",
       mention("r1:Дмитриевы Горы/590-12-196/1884/marriage/8/bride", "marfa_maksimovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-196/1885/birth/m34/mother", "marfa_maksimovna_gorjacheva"),
       mention("r1:Дмитриевы Горы/590-12-196/1888/birth/f59/mother", "marfa_maksimovna_gorbacheva"),
       mention("r1:Дмитриевы Горы/590-12-197/1891/birth/f17/mother", "marfa_maksimovna_gorbacheva"),
       mention("r1:Дмитриевы Горы/590-12-197/1892/birth/f21/mother", "marfa_maksimovna_gorbacheva"),
       mention("r1:Дмитриевы Горы/590-12-197/1893/birth/m53/mother", "marfa_maksimovna_gorbacheva"),
       mention("r1:Дмитриевы Горы/590-12-197/1896/birth/m12/mother", "marfa_maksimovna_gorbacheva"),
       mention("r1:Дмитриевы Горы/590-12-197/1898/birth/m27/mother", "marfa_maksimovna_gorbacheva"),
       mention("r1:Дмитриевы Горы/590-12-198/1902/birth/f45/mother", "marfa_maksimovna_gorbacheva"),
       mention("r1:Дмитриевы Горы/590-12-198/1904/birth/f49/mother", "marfa_maksimovna_gorbacheva"),
       name=Name(surname="Горбачева", aliases=["Горячева"]))

# ai: Родилась 17.04.1891 (женская № 17), умерла 9.05.1891 (женская № 21), «3 недели».
person("aleksandra_nikolaevna_gorbacheva_1891",
       mention("r1:Дмитриевы Горы/590-12-197/1891/birth/f17/child", "aleksandra_nikolaevna_gorbacheva"),
       mention("r1:Дмитриевы Горы/590-12-197/1891/death/f21/deceased", "aleksandra_nikolaevna"))

# ai: Родилась 16.05.1892 (женская № 21), умерла 7.11.1892 (женская № 45), «6 месяцев».
person("elena_nikolaevna_gorbacheva_1892",
       mention("r1:Дмитриевы Горы/590-12-197/1892/birth/f21/child", "elena_nikolaevna_gorbacheva"),
       mention("r1:Дмитриевы Горы/590-12-197/1892/death/f45/deceased", "elena_nikolaevna"))

# ai: Дочь Николая Васильевича и Марфы Максимовны, родилась 12.09.1888 (женская № 59); крестила
# ai: своих сестёр Анну (1902, женская № 45), неполных четырнадцати лет, и Наталью (1904, женская №
# ai: 49).
person("ljubov_nikolaevna_gorbacheva_1888",
       mention("r1:Дмитриевы Горы/590-12-196/1888/birth/f59/child", "ljubov_nikolaevna_gorbacheva"),
       mention("r1:Дмитриевы Горы/590-12-198/1902/birth/f45/godmother", "ljubov_nikolaevna_gorbacheva"),
       mention("r1:Дмитриевы Горы/590-12-198/1904/birth/f49/godmother", "ljubov_nikolaevna_gorbacheva"))

# ai: Родился 27.05.1898 (мужская № 27), умер 4.01.1899 (мужская № 4) от кори, «7 месяцев».
person("fedor_nikolaevich_gorbachev_1898",
       mention("r1:Дмитриевы Горы/590-12-197/1898/birth/m27/child", "fedor_nikolaevich_gorbachev"),
       mention("r1:Дмитриевы Горы/590-12-197/1899/death/m4/deceased", "fedor_nikolaevich_gorbachev"))

# ai: Родилась 30.08.1902 (женская № 45), умерла 15.09.1902 (женская № 31), «2 недели».
person("anna_nikolaevna_gorbacheva_1902",
       mention("r1:Дмитриевы Горы/590-12-198/1902/birth/f45/child", "anna_nikolaevna_gorbacheva"),
       mention("r1:Дмитриевы Горы/590-12-198/1902/death/f31/deceased", "anna_nikolaevna"))
