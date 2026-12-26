# ai: Дмитриевы Горы: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

# ai: Урождённая Мирошкина, жена Ивана Дмитриевича, невеста 1906 года.
person("marfa_matveevna_kekeva",
       mention("r1:Дмитриевы Горы/590-12-198/1906/marriage/5/bride", "marfa_matveevna_miroshkina"),
       mention("r1:Дмитриевы Горы/590-12-199/1911/birth/m16/mother", "marfa_matveevna_kekeva"))

person("darja_ivanovna_kekeva",
       mention("r1:Дмитриевы Горы/590-12-196/1887/birth/m70/godmother", "darja_ivanovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-196/1888/birth/m23/godmother", "darja_ivanovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-196/1888/birth/f19/godmother", "darja_ivanovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-196/1888/birth/m49/godmother", "darja_ivanovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-196/1888/marriage/14/bride", "darja_ivanovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-196/1890/birth/m16/mother", "darja_ivanovna_miroshkina"),
       mention("r1:Дмитриевы Горы/590-12-197/1891/birth/f64/mother", "darja_ivanovna_miroshkina"),
       mention("r1:Дмитриевы Горы/590-12-197/1893/birth/f35/mother", "darja_ivanovna_miroshkina"),
       mention("r1:Дмитриевы Горы/590-12-197/1895/birth/m14/mother", "darja_ivanovna_miroshkina"),
       mention("r1:Дмитриевы Горы/590-12-197/1896/birth/m69/mother", "darja_ivanovna_miroshkina"),
       mention("r1:Дмитриевы Горы/590-12-197/1899/birth/f6/mother", "darja_ivanovna_miroshkina"),
       mention("r1:Дмитриевы Горы/590-12-198/1901/birth/f26/godmother", "darja_ivanovna_miroshkina"),
       mention("r1:Дмитриевы Горы/590-12-198/1903/birth/m5/mother", "darja_ivanovna_miroshkina"),
       mention("r1:Дмитриевы Горы/590-12-198/1903/birth/m6/mother", "darja_ivanovna_miroshkina"),
       mention("r1:Дмитриевы Горы/590-12-198/1905/birth/m7/mother", "darja_ivanovna_miroshkina"),
       mention("r1:Дмитриевы Горы/590-12-198/1907/birth/f28/mother", "darja_ivanovna_miroshkina"),
       mention("r1:Дмитриевы Горы/590-12-198/1909/birth/m30/mother", "darja_ivanovna_miroshkina"),
       name=Name(aliases=["Мирошкина", "Тюрюкина"]))

# ai: Дочь Николая Максимовича и Дарьи Ивановны, родилась 22.10.1891 (женская № 64). Крестила трёх
# ai: братьев и сестру: в 1903 (мужская № 6), одиннадцати лет, 1905 (мужская № 7), 1907 (женская №
# ai: 28) и 1909 (мужская № 30) годах. «Параскева Николаева Маслихина, жёнка», восприемница декабря
# ai: 1909 года (женская № 79), — возможно, она же замужем, но не сведена.
person("praskovja_nikolaevna_miroshkina_1891",
       mention("r1:Дмитриевы Горы/590-12-197/1891/birth/f64/child", "praskovja_nikolaevna_miroshkina"),
       mention("r1:Дмитриевы Горы/590-12-198/1903/birth/m6/godmother", "praskovja_nikolaevna_miroshkina"),
       mention("r1:Дмитриевы Горы/590-12-198/1905/birth/m7/godmother", "praskovja_nikolaevna_miroshkina"),
       mention("r1:Дмитриевы Горы/590-12-198/1907/birth/f28/godmother", "praskovja_nikolaevna_miroshkina"),
       mention("r1:Дмитриевы Горы/590-12-198/1909/birth/m30/godmother", "praskovja_nikolaevna_miroshkina"))

# ai: Муж Дарьи Ивановны. При погребении сына Василия в 1903 году (мужская № 29) назван «Николай
# ai: Михайлов»: сын тот же, а другого Николая Михайловича Мирошкина в книгах нет.
person("nikolaj_maksimovich_miroshkin",
       mention("r1:Дмитриевы Горы/590-12-196/1888/marriage/14/groom", "nikolaj_maksimovich_miroshkin"),
       mention("r1:Дмитриевы Горы/590-12-196/1890/birth/m16/father", "nikolaj_maksimovich_miroshkin"),
       mention("r1:Дмитриевы Горы/590-12-196/1890/death/m29/relative1", "nikolaj_maksimovich_miroshkin"),
       mention("r1:Дмитриевы Горы/590-12-197/1891/birth/f64/father", "nikolaj_maksimovich_miroshkin"),
       mention("r1:Дмитриевы Горы/590-12-197/1893/birth/f35/father", "nikolaj_maksimovich_miroshkin"),
       mention("r1:Дмитриевы Горы/590-12-197/1894/death/f19/relative1", "nikolaj_maksimovich_miroshkin"),
       mention("r1:Дмитриевы Горы/590-12-197/1895/birth/m14/father", "nikolaj_maksimovich_miroshkin"),
       mention("r1:Дмитриевы Горы/590-12-197/1895/death/m24/relative1", "nikolaj_maksimovich_miroshkin"),
       mention("r1:Дмитриевы Горы/590-12-197/1896/birth/m69/father", "nikolaj_maksimovich_miroshkin"),
       mention("r1:Дмитриевы Горы/590-12-197/1898/death/m35/relative1", "nikolaj_maksimovich_miroshkin"),
       mention("r1:Дмитриевы Горы/590-12-197/1899/birth/f6/father", "nikolaj_maksimovich_miroshkin"),
       mention("r1:Дмитриевы Горы/590-12-198/1901/birth/f27/godfather", "nikolaj_maksimovich_miroshkin"),
       mention("r1:Дмитриевы Горы/590-12-198/1903/birth/m5/father", "nikolaj_maksimovich_miroshkin"),
       mention("r1:Дмитриевы Горы/590-12-198/1903/birth/m6/father", "nikolaj_maksimovich_miroshkin"),
       mention("r1:Дмитриевы Горы/590-12-198/1903/death/m29/relative1", "nikolaj_mihajlovich_miroshkin"),
       mention("r1:Дмитриевы Горы/590-12-198/1904/marriage/6/witness3", "nikolaj_maksimovich_miroshkin"),
       mention("r1:Дмитриевы Горы/590-12-198/1904/death/m18/relative1", "nikolaj_maksimovich_miroshkin"),
       mention("r1:Дмитриевы Горы/590-12-198/1905/birth/m7/father", "nikolaj_maksimovich_miroshkin"),
       mention("r1:Дмитриевы Горы/590-12-198/1907/birth/f28/father", "nikolaj_maksimovich_miroshkin"),
       mention("r1:Дмитриевы Горы/590-12-198/1909/birth/m30/father", "nikolaj_maksimovich_miroshkin"),
       mention("r1:Дмитриевы Горы/590-12-198/1909/marriage/21/witness1", "nikolaj_maksimovich_miroshkin"),
       mention("r1:Дмитриевы Горы/590-12-198/1909/marriage/21/witness3", "nikolaj_maksimovich_miroshkin"),
       mention("r1:Дмитриевы Горы/590-12-199/1912/marriage/6/witness2", "nikolaj_maksimovich_miroshkin"),
       mention("r1:Дмитриевы Горы/590-12-199/1912/marriage/20/witness1", "nikolaj_maksimovich_miroshkin"),
       mention("r1:Дмитриевы Горы/590-12-199/1912/marriage/24/witness2", "nikolaj_maksimovich_miroshkin"),
       name=Name(maiden="Мирошкин", aliases=["Михайлович"]))

# ai: Жених 1912 года (№ 33). В Первую мировую служил в 175-м Батуринском полку, ранен в 1915 году,
# ai: и младшим унтер-офицером в 88-м Петровском, ранен 20.02.1917.
person("pavel_mihajlovich_miroshkin",
       mention("r1:Дмитриевы Горы/590-12-199/1912/marriage/33/groom", "pavel_mihajlovich_miroshkin"),
       mention("r1:Дмитриевы Горы/590-12-199/1914/birth/f40/father", "pavel_mihajlovich_miroshkin"),
       mention("r1:Дмитриевы Горы/590-12-199/1918/birth/m15/father", "pavel_mihajlovich_miroshkin"),
       mention("r1:Дмитриевы Горы/card/wwi/chelovek_donesenie12809131/person", "pavel_mihajlovich_miroshkin"),
       mention("r1:Дмитриевы Горы/card/wwi/chelovek_gospital22351473/person", "pavel_mihajlovich_miroshkin"))

# ai: Восприемник 1907 года (женская № 2). Ратник 10-го гренадерского Малороссийского полка, холост,
# ai: убит 22.06.1915; в печатном списке «Миршкин».
person("gavriil_matveevich_miroshkin",
       mention("r1:Дмитриевы Горы/590-12-198/1907/birth/f2/godfather", "gavriil_matveevich_miroshkin"),
       mention("r1:Дмитриевы Горы/card/wwi/chelovek_donesenie10016292/person", "gavriil_matveevich_mirshkin"),
       name=Name(aliases=["Миршкин"]))

# ai: Родился 1.04.1890 (мужская № 16), умер 27.06.1890 (мужская № 29), «3 месяца».
person("fedor_nikolaevich_miroshkin_1890",
       mention("r1:Дмитриевы Горы/590-12-196/1890/birth/m16/child", "fedor_nikolaevich_miroshkin"),
       mention("r1:Дмитриевы Горы/590-12-196/1890/death/m29/deceased", "fedor_nikolaevich_miroshkin"))

# ai: Родилась 25.09.1893 (женская № 35), умерла 16.02.1894 (женская № 19), «4 месяца 15 дней».
person("pelageja_nikolaevna_miroshkina_1893",
       mention("r1:Дмитриевы Горы/590-12-197/1893/birth/f35/child", "pelageja_nikolaevna_miroshkina"),
       mention("r1:Дмитриевы Горы/590-12-197/1894/death/f19/deceased", "pelageja_nikolaevna"))

person("efrosinija_maksimovna_miroshkina",
       mention("r1:Дмитриевы Горы/590-12-196/1890/birth/m16/godmother", "efrosinija_maksimovna_miroshkina"),
       mention("r1:Дмитриевы Горы/590-12-197/1893/birth/f35/godmother", "efrosinija_maksimovna_miroshkina"))

# ai: Из двойни, родился 17.03.1911 (мужская № 21), погребён 31.07.1911 (мужская № 14), «4½ месяца».
person("vasilij_maksimovich_miroshkin_1911",
       mention("r1:Дмитриевы Горы/590-12-199/1911/birth/m21/child", "vasilij_maksimovich_miroshkin"),
       mention("r1:Дмитриевы Горы/590-12-199/1911/death/m14/deceased", "vasilij_maksimovich_miroshkin"))

# ai: Венчан 3.10.1908 (№ 15) с Натальей Симеоновной Кикеевой.
person("maksim_mihajlovich_miroshkin",
       mention("r1:Дмитриевы Горы/590-12-198/1908/marriage/15/groom", "maksim_mihajlovich_miroshkin"),
       mention("r1:Дмитриевы Горы/590-12-198/1910/birth/m12/father", "maksim_mihajlovich_miroshkin"),
       mention("r1:Дмитриевы Горы/590-12-199/1911/birth/m20/father", "maksim_mihajlovich_miroshkin"),
       mention("r1:Дмитриевы Горы/590-12-199/1911/birth/m21/father", "maksim_mihajlovich_miroshkin"),
       mention("r1:Дмитриевы Горы/590-12-199/1911/death/m14/relative1", "maksim_mihajlovich_miroshkin"))

# ai: Урождённая Кикеева, жена Максима Михайловича Мирошкина. В 1909 году (женская № 26) крестила у
# ai: брата Михаила Кикеева вместе с братом Иосифом.
person("natalja_semenovna_miroshkina",
       mention("r1:Дмитриевы Горы/590-12-198/1908/marriage/15/bride", "natalja_semenovna_kikeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1909/birth/f26/godmother", "natalja_semenovna_miroshkina"),
       mention("r1:Дмитриевы Горы/590-12-198/1910/birth/m12/mother", "natalja_semenovna_miroshkina"),
       mention("r1:Дмитриевы Горы/590-12-199/1911/birth/m20/mother", "natalja_semenovna_miroshkina"),
       mention("r1:Дмитриевы Горы/590-12-199/1911/birth/m21/mother", "natalja_semenovna_miroshkina"))

# ai: Родился 1.04.1895 (мужская № 14), умер 18.07.1895 (мужская № 24), «3½ месяца».
person("georgij_nikolaevich_miroshkin_1895",
       mention("r1:Дмитриевы Горы/590-12-197/1895/birth/m14/child", "georgij_nikolaevich_miroshkin"),
       mention("r1:Дмитриевы Горы/590-12-197/1895/death/m24/deceased", "georgij_nikolaevich_miroshkin"))

# ai: Родился 2.12.1896 (мужская № 69), умер 1.09.1898 (мужская № 35). Погребение пишет «1 год 3
# ai: месяца», прошло на полгода больше; другого Николая у пары нет.
person("nikolaj_nikolaevich_miroshkin_1896",
       mention("r1:Дмитриевы Горы/590-12-197/1896/birth/m69/child", "nikolaj_nikolaevich_miroshkin"),
       mention("r1:Дмитриевы Горы/590-12-197/1898/death/m35/deceased", "nikolaj_nikolaevich_miroshkin"))

# ai: Из двойни с Тимофеем: родился 21.02.1903 (мужская № 6), умер 16.08.1903 (мужская № 29), «6
# ai: месяцев».
person("vasilij_nikolaevich_miroshkin_1903",
       mention("r1:Дмитриевы Горы/590-12-198/1903/birth/m6/child", "vasilij_nikolaevich_miroshkin"),
       mention("r1:Дмитриевы Горы/590-12-198/1903/death/m29/deceased", "vasilij_nikolaevich_miroshkin"))

person("timofej_nikolaevich_miroshkin_1903",
       mention("r1:Дмитриевы Горы/590-12-198/1903/birth/m5/child", "timofej_nikolaevich_miroshkin"),
       mention("r1:Дмитриевы Горы/590-12-198/1904/death/m18/deceased", "timofej_nikolaevich_miroshkin"))
