# ai: Дмитриевы Горы: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

# ai: Марья Егоровна, родилась 1.07.1886 (женская № 43); девицей крестила в 1901 году (мужская №
# ai: 20), с 1903-го жена Феодора Филипповича Шимарянова.
person("marfa_egorovna_kekeva_1886",
       mention("r1:Дмитриевы Горы/590-12-196/1886/birth/f43/child", "marija_egorovna_kekeva"),
       mention("r1:Дмитриевы Горы/433-1-101/1897/household/5/member15", "marija_egorovna_kikeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1901/birth/m20/godmother", "marija_georgievna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1903/marriage/7/bride", "marija_georgievna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1904/birth/m61/mother", "marija_georgievna_shimarjanova"),
       mention("r1:Дмитриевы Горы/590-12-198/1907/birth/m2/mother", "marija_georgievna_shimarjanova"),
       mention("r1:Дмитриевы Горы/590-12-198/1909/birth/m40/mother", "marija_georgievna_shimarjanova"),
       name=Name(surname="Шимарянова", maiden="Кекева", aliases=["Кикева", "Георгиевна"]))

# ai: Венчан 3.10.1903 (№ 7) с Марьей Егоровной Кекевой; умер 30.07.1910 (мужская № 31), 25 лет.
person("fedor_filippovich_shimarjanov",
       mention("r1:Дмитриевы Горы/590-12-198/1903/marriage/7/groom", "fedor_filippovich_shimarjanov"),
       mention("r1:Дмитриевы Горы/590-12-198/1904/birth/m61/father", "fedor_filippovich_shimarjanov"),
       mention("r1:Дмитриевы Горы/590-12-198/1907/birth/m2/father", "fedor_filippovich_shimarjanov"),
       mention("r1:Дмитриевы Горы/590-12-198/1909/birth/m40/father", "fedor_filippovich_shimarjanov"),
       mention("r1:Дмитриевы Горы/590-12-198/1910/death/m31/deceased", "fedor_filippovich_shimarjanov"))

# ai: Брат Феодора Филипповича, крестил его детей в 1904 (мужская № 61), 1907 (мужская № 2) и 1909
# ai: (мужская № 40) годах, а в 1908-м (женская № 68) — у Петра Георгиевича.
person("pavel_filippovich_shimarjanov",
       mention("r1:Дмитриевы Горы/590-12-198/1904/birth/m61/godfather", "pavel_filippovich_shimarjanov"),
       mention("r1:Дмитриевы Горы/590-12-198/1907/birth/m2/godfather", "pavel_filippovich_shimarjanov"),
       mention("r1:Дмитриевы Горы/590-12-198/1908/birth/f68/godfather", "pavel_filippovich_shamarjanov"),
       mention("r1:Дмитриевы Горы/590-12-198/1909/birth/m40/godfather", "pavel_filippovich_shimarjanov"),
       name=Name(aliases=["Шамарянов"]))

# ai: Венчан 2.10.1905 (№ 8) с Александрой Ивановной Кекевой; фамилию пишут и «Шамарянов».
person("petr_georgievich_shimarjanov",
       mention("r1:Дмитриевы Горы/590-12-198/1905/marriage/8/groom", "petr_georgievich_shimarjanov"),
       mention("r1:Дмитриевы Горы/590-12-198/1908/birth/f68/father", "petr_georgievich_shamarjanov"),
       mention("r1:Дмитриевы Горы/590-12-199/1911/birth/m67/father", "petr_georgievich_shimarjanov"),
       mention("r1:Дмитриевы Горы/590-12-199/1912/death/m1/relative1", "petr_georgievich_shimarjanov"),
       mention("r1:Дмитриевы Горы/590-12-199/1915/birth/m56/father", "petr_georgievich_shimarjanov"),
       mention("r1:Дмитриевы Горы/590-12-199/1915/death/m30/relative1", "petr_georgievich_shimarjanov"),
       mention("r1:Дмитриевы Горы/590-12-200/1919/birth/f71/father", "petr_georgievich_shimarjanov"),
       name=Name(surname="Шимарянов", aliases=["Шамарянов"]))

person("aleksandra_ivanovna_shimarjanova",
       mention("r1:Дмитриевы Горы/590-12-198/1905/marriage/8/bride", "aleksandra_ivanovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1908/birth/f68/mother", "aleksandra_ivanovna_shamarjanova"),
       mention("r1:Дмитриевы Горы/590-12-199/1911/birth/m67/mother", "aleksandra_ivanovna_shimarjanova"),
       mention("r1:Дмитриевы Горы/590-12-199/1915/birth/m56/mother", "aleksandra_ivanovna_shimarjanova"),
       mention("r1:Дмитриевы Горы/590-12-200/1919/birth/f71/mother", "aleksandra_ivanovna_shimarjanova"),
       name=Name(surname="Шимарянова", aliases=["Шамарянова"]))

# ai: Венчан 2.10.1909 (№ 12) с Екатериной Дмитриевной Кекевой; в той записи «Шамарянов».
person("aleksandr_georgievich_shimarjanov",
       mention("r1:Дмитриевы Горы/590-12-198/1909/marriage/12/groom", "aleksandr_georgievich_shamarjanov"),
       mention("r1:Дмитриевы Горы/590-12-198/1910/birth/m63/father", "aleksandr_georgievich_shimarjanov"),
       mention("r1:Дмитриевы Горы/590-12-198/1910/death/m48/relative1", "aleksandr_georgievich_shimarjanov"),
       mention("r1:Дмитриевы Горы/590-12-199/1915/birth/f5/father", "aleksandr_georgievich_shimarjanov"),
       name=Name(aliases=["Шамарянов"]))

# ai: Родился 17.10.1910 (мужская № 63), умер 20.12.1910 (мужская № 48).
person("aleksandr_aleksandrovich_shimarjanov_1910",
       mention("r1:Дмитриевы Горы/590-12-198/1910/birth/m63/child", "aleksandr_aleksandrovich_shimarjanov"),
       mention("r1:Дмитриевы Горы/590-12-198/1910/death/m48/deceased", "aleksandr_aleksandrovich_shimarjanov"))

# ai: Родился 29.12.1911 (мужская № 67), погребён 13.01.1912 (мужская № 1), «2 недели».
person("vasilij_petrovich_shimarjanov_1911",
       mention("r1:Дмитриевы Горы/590-12-199/1911/birth/m67/child", "vasilij_petrovich_shimarjanov"),
       mention("r1:Дмитриевы Горы/590-12-199/1912/death/m1/deceased", "vasilij_petrovich_shimarjanov"))

# ai: Родился 8.08.1915 (мужская № 56), погребён 8.10.1915 (мужская № 30), «2 месяца».
person("ivan_petrovich_shimarjanov_1915",
       mention("r1:Дмитриевы Горы/590-12-199/1915/birth/m56/child", "ivan_petrovich_shimarjanov"),
       mention("r1:Дмитриевы Горы/590-12-199/1915/death/m30/deceased", "ivan_petrovich_shimarjanov"))
