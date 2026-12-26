# ai: Дмитриевы Горы: какие записи — об одном человеке.
from verso.ru.dsl.persons import Date, Death, Known, Name, mention, person

# ai: «Кикеев» — современная форма фамилии; в метриках он «Кекев», в переписи 1897 года «Кикев».
person("sergej_alekseevich_kekev",
       mention("r1:Дмитриевы Горы/590-12-195/1878/birth/m39/child", "sergej_alekseevich"),
       mention("r1:Дмитриевы Горы/590-12-197/1895/birth/f38/godfather", "sergej_alekseevich_kekev"),
       mention("r1:Дмитриевы Горы/433-1-100/1897/household/3/member4", "sergej_alekseevich_kikev"),
       mention("r1:Дмитриевы Горы/590-12-197/1897/marriage/22/groom", "sergej_alekseevich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1899/birth/f9/father", "sergej_alekseevich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1904/birth/f27/father", "sergej_alekseevich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1907/birth/m29/father", "sergej_alekseevich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1910/birth/m1/father", "sergej_alekseevich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-199/1912/birth/f49/father", "sergej_alekseevich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-199/1912/death/m27/relative1", "sergej_alekseevich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-199/1915/birth/f22/father", "sergej_alekseevich_kekev"),
       name=Name(surname="Кикеев", aliases=["Кекев", "Кикев"]))

# ai: Сын Фёдора Харитонова и Феодоры Антоновой, глава двора, родился около 1795 года, умер в
# ai: 1857-м; жена Елена Васильева. С 1813 по 1837 год десятки раз восприемник и поручитель; узнан
# ai: по родне и повторяющимся парам: сестра Авдотья, брат Фока, Фотий Фёдоров. Отец 1809 года
# ai: (мужская № 80), муж Татьяны Васильевой, — другой Антон.
person("anton_fedorovich",
       mention("r1:Дмитриевы Горы/556-111-214/1805/household/60/member3", "anton_fedorovich"),
       mention("r1:Дмитриевы Горы/556-111-232/1810/household/55/member6", "anton"),
       mention("r1:Дмитриевы Горы/556-106-267/1810/marriage/9/groom", "anton"),
       mention("r1:Дмитриевы Горы/556-106-297/1812/birth/f70/father", "anton_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-309/1813/birth/m64/godfather", "anton_fedorovich"),
       mention("r1:Дмитриевы Горы/556-107-131/1815/household/52/member2", "anton"),
       mention("r1:Дмитриевы Горы/556-106-334/1815/birth/f3/godfather", "anton_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-334/1815/birth/f8/father", "anton_fedorovich"),
       mention("r1:Дмитриевы Горы/301-5-366/1816/household/45/member3", "anton_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-359/1816/birth/m49/godfather", "anton_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-359/1816/birth/f62/father", "anton_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-360/1817/birth/m7/godfather", "anton_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-360/1817/birth/m17/godfather", "anton_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-360/1817/birth/m66/godfather", "anton_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-378/1818/birth/m50/godfather", "anton_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-378/1818/death/f13/relative1", "anton_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-378/1818/birth/m68/godfather", "anton_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-378/1818/birth/m72/father", "anton_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-390/1819/birth/m3/godfather", "anton_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-390/1819/death/f3/relative1", "anton_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-390/1819/birth/f42/godfather", "anton_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-405/1820/birth/m3/godfather", "anton_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-405/1820/birth/m5/godfather", "anton_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-405/1820/birth/m6/godfather", "anton_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-405/1820/birth/f7/godfather", "anton_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-405/1820/birth/m9/godfather", "anton_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-405/1820/birth/m56/godfather", "anton_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-416/1821/birth/m20/godfather", "anton_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-416/1821/marriage/20/witness3", "anton_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-416/1821/marriage/22/witness2", "anton_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-428/1822/birth/m33/godfather", "anton_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-428/1822/birth/m47/godfather", "anton_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-428/1822/birth/m56/godfather", "anton_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-428/1822/marriage/14/witness1", "anton_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-437/1823/marriage/5/witness1", "anton_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-437/1823/birth/f29/godfather", "anton_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-437/1823/birth/f66/father", "anton_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-453/1824/marriage/6/witness1", "anton_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-453/1824/birth/m27/godfather", "anton_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-453/1824/birth/m56/godfather", "anton_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-453/1824/marriage/27/witness1", "anton_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-466/1825/marriage/4/witness1", "anton_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-466/1825/birth/m31/godfather", "anton_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-466/1825/marriage/6/witness1", "anton_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-476/1826/birth/m5/godfather", "anton_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-476/1826/birth/f6/godfather", "anton_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-476/1826/birth/m23/godfather", "anton_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-476/1826/birth/m50/father", "anton_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-476/1826/marriage/18/witness1", "anton_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-487/1827/birth/f30/godfather", "anton_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-487/1827/birth/m34/godfather", "anton_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-487/1827/marriage/6/witness1", "anton_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-500/1828/birth/f20/father", "anton_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-500/1828/marriage/7/witness3", "anton_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-511/1829/death/f3/relative1", "anton_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-511/1829/birth/f22/godfather", "anton_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-511/1829/birth/m40/father", "anton_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-524/1830/marriage/6/witness2", "anton_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-524/1830/marriage/15/witness1", "anton_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-524/1830/marriage/16/witness1", "anton_fedorovich"),
       mention("r1:Дмитриевы Горы/301-5-485/1834/household/49/member1", "anton_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-611/1837/birth/f20/godfather", "anton_fedorovich"),
       mention("r1:Дмитриевы Горы/556-107-246/1838/household/19/member88", "anton_fedorovich"),
       mention("r1:Дмитриевы Горы/301-5-629/1850/household/45/member1", "anton_fedorovich"),
       mention("r1:Дмитриевы Горы/556-111-681/1855/household/21/member103", "anton_fedorovich"),
       mention("r1:Дмитриевы Горы/301-5-784/1858/household/42/member1", "anton_fedorovich_kikeev"))

# ai: Сын Михаила Симеоновича и Марии Иларионовны: родился 14.01.1908 (мужская № 6), умер 25.07.1908
# ai: (мужская № 24), «полгода».
person("pavel_mihajlovich_kikeev_1908",
       mention("r1:Дмитриевы Горы/590-12-198/1908/birth/m6/child", "pavel_mihajlovich_kikeev"),
       mention("r1:Дмитриевы Горы/590-12-198/1908/death/m24/deceased", "pavel_mihajlovich_kikev"),
       name=Name(aliases=["Кикев"]))

# ai: Урождённая Блинова из Кононова, жена Михаила Симеоновича; невеста 1896 года (№ 23), 17 лет 6
# ai: месяцев. Вероятно, она родилась 25.03.1879 (женская № 15) у Илариона Трофимова и Евдокии
# ai: Гордеевой: место, отец и год сходятся, фамилии та запись не даёт.
person("marija_ilarionovna_belikova",
       mention("r1:Дмитриевы Горы/590-12-195/1879/birth/f15/child", "marija_ilarionovna"),
       mention("r1:Дмитриевы Горы/590-12-197/1896/marriage/23/bride", "marija_ilarionovna_blinova"),
       mention("r1:Дмитриевы Горы/590-12-198/1900/birth/m7/mother", "marija_ilarionovna_akillina"),
       mention("r1:Дмитриевы Горы/590-12-198/1902/birth/f47/mother", "marija_ilarionovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1905/birth/f47/mother", "marija_ilarionovna_kikeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1908/birth/m6/mother", "marija_ilarionovna_kikeeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1909/birth/f26/mother", "marija_ilarionovna_kikeeva"),
       name=Name(surname="Кикеева", aliases=["Акиллина", "Кекева", "Кикева"]))

# ai: Кикеев, Кекев, Кикев, Килеев и Акиллин: пять написаний фамилии одного человека, жена Мария
# ai: Иларионовна. В 1908 году (мужская № 6) писец назвал его «Стефанов», в остальных записях, в том
# ai: числе при венчании 1896 года (№ 23), он «Симеонов» или «Семёнов».
person("mihail_semenovich_kikeev",
       mention("r1:Дмитриевы Горы/590-12-197/1892/birth/m42/godfather", "mihail_semenovich_kileev"),
       mention("r1:Дмитриевы Горы/590-12-197/1896/marriage/23/groom", "mihail_semenovich_kikeev"),
       mention("r1:Дмитриевы Горы/590-12-198/1900/birth/m7/father", "mihail_semenovich_akillin"),
       mention("r1:Дмитриевы Горы/590-12-198/1901/death/m44/relative1", "mihail_semenovich_kikev"),
       mention("r1:Дмитриевы Горы/590-12-198/1902/birth/f47/father", "mihail_semenovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1905/birth/f47/father", "mihail_semenovich_kikev"),
       mention("r1:Дмитриевы Горы/590-12-198/1908/birth/m6/father", "mihail_stepanovich_kikeev"),
       mention("r1:Дмитриевы Горы/590-12-198/1908/death/m24/relative1", "mihail_semenovich_kikev"),
       mention("r1:Дмитриевы Горы/590-12-198/1909/birth/f26/father", "mihail_semenovich_kikeev"),
       mention("r1:Дмитриевы Горы/590-12-198/1909/death/f13/relative1", "mihail_semenovich_kekev"),
       name=Name(surname="Кикеев", aliases=["Акиллин", "Кекев", "Кикев", "Степанович"]))

person("marija_mihajlovna_kikeeva_1909",
       mention("r1:Дмитриевы Горы/590-12-198/1909/birth/f26/child", "marija_mihajlovna_kikeeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1909/death/f13/deceased", "marija_mihajlovna"),
       name=Name(aliases=["Кекева"]))

# ai: Сын Максима, родился около 1856 года; солдат, с 1880-х годов в запасе. В 1904 году (женская №
# ai: 49) «отставной солдат», крестил у сестры Марфы Горбачёвой, в 1915-м (№ 1) поручитель по
# ai: племяннице Евдокии.
person("dmitrij_maksimovich_kikeev",
       mention("r1:Дмитриевы Горы/301-5-784/1858/household/42/member16", "dmitrij_maksimovich_kikeev"),
       mention("r1:Дмитриевы Горы/590-12-195/1875/marriage/25/groom", "dmitrij_maksimovich_kikeev"),
       mention("r1:Дмитриевы Горы/590-12-196/1883/death/f53/relative1", "dmitrij_maksimovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-196/1884/birth/m4/father", "dmitrij_maksimovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-196/1887/birth/f79/father", "dmitrij_maksimovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-196/1888/birth/m90/father", "dmitrij_maksimovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-197/1891/birth/m73/father", "dmitrij_maksimovich_kekev"),
       mention("r1:Дмитриевы Горы/433-1-101/1897/household/5/member3", "dmitrij_maksimovich_kikev"),
       mention("r1:Дмитриевы Горы/590-12-198/1904/birth/f49/godfather", "dmitrij_maksimovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-199/1915/marriage/1/witness3", "dmitrij_maksimovich_kekev"),
       name=Name(maiden="Кикеев", aliases=["Кикев"]))

# ai: Родился в июне 1907 года (мужская № 29), «Кекев»; жил и умер под фамилией Кикеев. Год смерти,
# ai: 1960, известен не из этих книг.
person("ivan_sergeevich_kekev_1907",
       mention("r1:Дмитриевы Горы/590-12-198/1907/birth/m29/child", "ivan_sergeevich_kekev"),
       name=Name(surname="Кикеев", aliases=["Кекев"]),
       known=[Known(Death(Date(1960)))])

# ai: Родился 11.03.1911, отец Иван Дмитриевич; награждён в 1941–1945 годах.
person("aleksandr_ivanovich_kekev_1911",
       mention("r1:Дмитриевы Горы/590-12-199/1911/birth/m16/child", "aleksandr_ivanovich_kekev"),
       mention("r1:Дмитриевы Горы/card/wwii/podvig-chelovek_nagrazhdenie17736858/person", "aleksandr_ivanovich_kikeev"),
       mention("r1:Дмитриевы Горы/card/wwii/podvig-chelovek_kartoteka1503974298/person", "aleksandr_ivanovich_kikeev"),
       mention("r1:Дмитриевы Горы/card/wwii/podvig-chelovek_nagrazhdenie35240542/person", "aleksandr_ivanovich_kikeev"),
       mention("r1:Дмитриевы Горы/card/wwii/podvig-chelovek_nagrazhdenie25861775/person", "aleksandr_ivanovich_kikeev"),
       mention("r1:Дмитриевы Горы/card/wwii/podvig-chelovek_yubileinaya_kartoteka1523023848/person", "aleksandr_ivanovich_kikeev"),
       name=Name(aliases=["Кикеев"]))

# ai: Родился 1.03.1899 (мужская № 12), отец Андрей Иванович; жена Мария Егоровна жила в Сноведи.
# ai: Пропал без вести в феврале 1942 года.
person("vasilij_andreevich_kekev_1899",
       mention("r1:Дмитриевы Горы/590-12-197/1899/birth/m12/child", "vasilij_andreevich_kekev"),
       mention("r1:Дмитриевы Горы/card/wwii/memorial-chelovek_dopolnitelnoe_donesenie57409306/person", "vasilij_andreevich_kikeev"),
       mention("r1:Дмитриевы Горы/card/wwii/memorial-chelovek_dopolnitelnoe_donesenie58508152/person", "vasilij_andreevich_kikeev"),
       name=Name(aliases=["Кикеев"]))

# ai: Родился 8.03.1914 (мужская № 15), отец Алексей Флорович; участник войны 1941–1945 годов, был
# ai: ранен, награждён.
person("ivan_alekseevich_kikeev_1914",
       mention("r1:Дмитриевы Горы/590-12-199/1914/birth/m15/child", "ivan_alekseevich_kikeev"),
       mention("r1:Дмитриевы Горы/card/wwii/podvig-chelovek_nagrazhdenie20311059/person", "ivan_alekseevich_kikeev"),
       mention("r1:Дмитриевы Горы/card/wwii/podvig-chelovek_nagrazhdenie35257035/person", "ivan_alekseevich_kikeev"),
       mention("r1:Дмитриевы Горы/card/wwii/podvig-chelovek_kartoteka1503978913/person", "ivan_alekseevich_kiksev"),
       mention("r1:Дмитриевы Горы/card/wwii/podvig-chelovek_kartoteka1503974363/person", "ivan_alekseevich_kikiev"),
       mention("r1:Дмитриевы Горы/card/wwii/podvig-chelovek_nagrazhdenie34331889/person", "ivan_alekseevich_kikiev"),
       mention("r1:Дмитриевы Горы/card/wwii/kld-card_ran9136023/person", "ivan_alekseevich_kikeev"),
       name=Name(aliases=["Кикиев", "Киксев"]))

# ai: Родился 7.11.1913, отец Григорий Алексеевич; служил в 70-й танковой бригаде, награждён.
person("mihail_grigorevich_kekev_1913",
       mention("r1:Дмитриевы Горы/590-12-199/1913/birth/m70/child", "mihail_grigorevich_kekev"),
       mention("r1:Дмитриевы Горы/card/wwii/podvig-chelovek_kartoteka1503974417/person", "mihail_grigorevich_kikeev"),
       mention("r1:Дмитриевы Горы/card/wwii/podvig-chelovek_nagrazhdenie33075284/person", "mihail_grigorevich_kikeev"),
       name=Name(aliases=["Кикеев"]))

# ai: Сын Антона Фёдорова, родился 7.08.1826 (№ 50); в 1853 году отдан в рекруты.
person("andrej_antonovich_1826",
       mention("r1:Дмитриевы Горы/556-106-476/1826/birth/m50/child", "andrej_antonovich"),
       mention("r1:Дмитриевы Горы/301-5-485/1834/household/49/member8", "andrej_antonovich"),
       mention("r1:Дмитриевы Горы/556-107-246/1838/household/19/member92", "andrej_antonovich"),
       mention("r1:Дмитриевы Горы/301-5-629/1850/household/45/member9", "andrej_antonovich"),
       mention("r1:Дмитриевы Горы/556-111-681/1855/household/21/member-2", "andrej"),
       mention("r1:Дмитриевы Горы/301-5-784/1858/household/42/member9", "andrej_antonovich_kikeev"))

# ai: Сын Андрея Антонова: 4 года в ревизии 1850 года и 11 лет в ревизии 1858-го. С Иваном
# ai: Андреевым, погребённым в 1903 году, не сведён: возраст, 46 лет, даёт рождение на десять лет
# ai: позже.
person("ivan_andreevich_1846",
       mention("r1:Дмитриевы Горы/301-5-629/1850/household/45/member12", "ivan_andreevich"),
       mention("r1:Дмитриевы Горы/556-111-681/1855/household/21/member107", "ivan_andreevich"),
       mention("r1:Дмитриевы Горы/301-5-784/1858/household/42/member10", "ivan_andreevich_kikeev"))

# ai: Сын Андрея Антонова, родился около 1849 года; поручитель по невесте 1899 года (№ 14). С
# ai: Романом Андреевым, погребённым в 1913 году шестидесяти одного года, не сведён.
person("roman_andreevich_1849",
       mention("r1:Дмитриевы Горы/301-5-629/1850/household/45/member13", "roman_andreevich"),
       mention("r1:Дмитриевы Горы/556-111-681/1855/household/21/member108", "roman_andreevich"),
       mention("r1:Дмитриевы Горы/301-5-784/1858/household/42/member11", "roman_andreevich_kikeev"),
       mention("r1:Дмитриевы Горы/590-12-197/1899/marriage/14/witness3", "roman_andreevich_kekev"),
       name=Name(aliases=["Кикеев"]))

# ai: Второй сын Антона Фёдорова, младше Осипа, родился около 1822 года; в росписи 1855 года живёт
# ai: своим хозяйством.
person("petr_antonovich_1822",
       mention("r1:Дмитриевы Горы/301-5-485/1834/household/49/member7", "petr_antonovich"),
       mention("r1:Дмитриевы Горы/556-107-246/1838/household/19/member91", "petr_antonovich"),
       mention("r1:Дмитриевы Горы/301-5-629/1850/household/45/member5", "petr_antonovich"),
       mention("r1:Дмитриевы Горы/556-111-681/1855/household/20/member101", "petr_antonovich"),
       mention("r1:Дмитриевы Горы/301-5-784/1858/household/42/member2", "petr_antonovich_kikeev"))

person("olga_nikiforovna",
       mention("r1:Дмитриевы Горы/301-5-629/1850/household/45/member6", "olga_nikiforovna"),
       mention("r1:Дмитриевы Горы/556-111-681/1855/household/20/member186", "olga_nikiforovna"),
       mention("r1:Дмитриевы Горы/301-5-784/1858/household/42/member3", "olga_nikiforovna_kikeeva"))

person("evdokija_petrovna_1844",
       mention("r1:Дмитриевы Горы/301-5-629/1850/household/45/member7", "evdokija_petrovna"),
       mention("r1:Дмитриевы Горы/556-111-681/1855/household/20/member187", "evdokija_petrovna"),
       mention("r1:Дмитриевы Горы/301-5-784/1858/household/42/member4", "evdokija_petrovna_kikeeva"))

# ai: Сын Осипа, отданного в рекруты, рос при деде Антоне Фёдорове.
person("makar_iosifovich_1840",
       mention("r1:Дмитриевы Горы/301-5-629/1850/household/45/member4", "makar_iosifovich"),
       mention("r1:Дмитриевы Горы/556-111-681/1855/household/21/member106", "makar_iosifovich"),
       mention("r1:Дмитриевы Горы/301-5-784/1858/household/42/member34", "makar_iosifovich_kikeev"))

# ai: Дочь Петра Антонова. Ревизия 1850 года называет её «Настасья», роспись 1855-го и ревизия 1858
# ai: года «Наталья»; место во дворе и возраст те же.
person("natalja_petrovna_1845",
       mention("r1:Дмитриевы Горы/301-5-629/1850/household/45/member8", "anastasija_petrovna"),
       mention("r1:Дмитриевы Горы/556-111-681/1855/household/20/member188", "natalja_petrovna"),
       mention("r1:Дмитриевы Горы/301-5-784/1858/household/42/member5", "natalja_petrovna_kikeeva"),
       name=Name(given="Наталья", aliases=["Анастасия"]))

person("marija_petrovna_1854",
       mention("r1:Дмитриевы Горы/556-111-681/1855/household/20/member189", "marija_petrovna"),
       mention("r1:Дмитриевы Горы/301-5-784/1858/household/42/member6", "marija_petrovna_kikeeva"))

# ai: Сын Петра Антонова, родился около 1852 года. В 1873 году у него родилась дочь Евдокия (женская
# ai: № 39), крестил её Егор Максимов, по-видимому, его двоюродный брат. Другого Тараса Петрова в
# ai: книгах нет.
person("taras_petrovich_1852",
       mention("r1:Дмитриевы Горы/556-111-681/1855/household/20/member102", "taras_petrovich"),
       mention("r1:Дмитриевы Горы/301-5-784/1858/household/42/member7", "taras_petrovich_kikeev"),
       mention("r1:Дмитриевы Горы/590-12-195/1873/birth/f39/father", "taras_petrovich"))

# ai: Дочь Максима Антонова, родилась около 1853 года. С Неонилой Максимовной Ромашиной не сведена:
# ai: Максимов в селе много.
person("neonilla_maksimovna_1853",
       mention("r1:Дмитриевы Горы/556-111-681/1855/household/21/member192", "neonilla_maksimovna"),
       mention("r1:Дмитриевы Горы/301-5-784/1858/household/42/member14", "neonilla_maksimovna_kikeeva"))
