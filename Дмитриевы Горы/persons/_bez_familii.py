# ai: Дмитриевы Горы: какие записи — об одном человеке.
from verso.ru.dsl.persons import Birth, Date, Name, Reject, implied, mention, person

person("agafja_prokopievna",
       mention("r1:Дмитриевы Горы/590-12-195/1873/birth/f60/mother", "agafja_prokopievna"),
       mention("r1:Дмитриевы Горы/590-12-195/1875/birth/f15/mother", "agafja_prokopievna"),
       mention("r1:Дмитриевы Горы/590-12-195/1877/birth/f19/mother", "agafja_prokopievna"),
       mention("r1:Дмитриевы Горы/590-12-195/1879/birth/f10/mother", "agafja_prokopievna"),
       mention("r1:Дмитриевы Горы/590-12-196/1881/birth/m72/mother", "agafja_prokopievna"))

person("agafja_stepanovna",
       mention("r1:Дмитриевы Горы/556-106-334/1815/birth/f3/mother", "agafja_stepanovna"),
       mention("r1:Дмитриевы Горы/556-106-416/1821/birth/m20/mother", "agafja_stepanovna"),
       mention("r1:Дмитриевы Горы/556-106-572/1834/birth/f36/mother", "agafja_stepanovna"))

person("agrippina_mihajlovna",
       mention("r1:Дмитриевы Горы/556-106-599/1836/marriage/23/bride", "agrippina_mihajlovna"),
       mention("r1:Дмитриевы Горы/556-106-611/1837/birth/m46/mother", "agrippina_mihajlovna"))

person("akilina_porfirevna",
       mention("r1:Дмитриевы Горы/556-107-246/1838/household/53/member246", "akilina_porfirevna"),
       mention("r1:Дмитриевы Горы/556-111-681/1855/household/22/member195", "akilina_porfirevna"),
       mention("r1:Дмитриевы Горы/301-5-784/1858/household/42/member31", "akilina_perfilovna"),
       mention("r1:Дмитриевы Горы/590-5-45/1872/birth/m68/mother", "akilina_porfirevna"),
       mention("r1:Дмитриевы Горы/590-12-195/1873/death/f3/deceased", "akilina_porfirevna"),
       name=Name(aliases=["Перфиловна"]))

person("akilina_terentevna",
       mention("r1:Дмитриевы Горы/556-106-453/1824/birth/m56/mother", "akilina_terentevna"),
       mention("r1:Дмитриевы Горы/556-106-611/1837/birth/f20/mother", "akilina_terentevna"),
       mention("r1:Дмитриевы Горы/556-106-634/1839/death/f39/deceased", "akilina_terentevna"))

person("aleksandr_antonovich",
       mention("r1:Дмитриевы Горы/556-106-487/1827/birth/f53/father", "aleksandr_antonovich"),
       mention("r1:Дмитриевы Горы/556-106-511/1829/birth/f26/father", "aleksandr_antonovich"))

# ai: Отец Катерины (рождение 1876, женская № 68): это та же чета, что венчана в 1869 году (№ 22) и
# ai: крестила Василия в 1873-м. В росписи 1855 года (двор 15) — Алексей, 3 года 7 месяцев, сын
# ai: Степана Меркурьева: жениху 3.10.1869 было 17 лет 8 месяцев, оба возраста ведут примерно к 1852
# ai: году, а Василия крестила Авдотья Меркурьева — так же звали сестру Степана. В ревизии 1858 года
# ai: Алексея и его матери в этой семье нет: он мог перейти в другой двор или умереть до неё. Поэтому
# ai: тождество лишь вероятное, принято по решению составителя.
person("aleksej_stepanovich",
       mention("r1:Дмитриевы Горы/556-111-681/1855/household/15/member86", "aleksej_stepanovich"),
       mention("r1:Дмитриевы Горы/590-5-34/1869/marriage/22/groom", "aleksej_stepanovich"),
       mention("r1:Дмитриевы Горы/590-12-195/1873/birth/m1/father", "aleksej_stepanovich"),
       mention("r1:Дмитриевы Горы/590-12-195/1876/birth/f68/father", "aleksej_stepanovich"))

person("ananij_efimovich",
       mention("r1:Дмитриевы Горы/590-12-195/1874/birth/m71/father", "ananij_efimovich"),
       mention("r1:Дмитриевы Горы/590-12-195/1876/birth/m72/father", "ananij_efimovich"),
       mention("r1:Дмитриевы Горы/590-12-195/1876/birth/m73/father", "ananij_efimovich"),
       mention("r1:Дмитриевы Горы/590-12-195/1876/death/m49/relative1", "ananij_efimovich"))

# ai: Жена кононовского Василия Фокина; при венчании 1874 года — «мещанская девица г. Меленок».
person("anastasija_andreevna",
       mention("r1:Дмитриевы Горы/590-12-195/1874/marriage/1/bride", "anastasija_andreevna"),
       mention("r1:Дмитриевы Горы/590-12-195/1875/birth/m36/mother", "anastasija_andreevna"),
       mention("r1:Дмитриевы Горы/590-12-195/1877/birth/f46/mother", "anastasija_andreevna"),
       mention("r1:Дмитриевы Горы/590-12-195/1879/birth/m74/mother", "anastasija_andreevna"))

person("anastasija_semenovna",
       mention("r1:Дмитриевы Горы/556-106-405/1820/birth/m5/mother", "anastasija_semenovna"),
       mention("r1:Дмитриевы Горы/556-106-476/1826/birth/m23/mother", "anastasija_semenovna"))

person("anisja_petrovna",
       mention("r1:Дмитриевы Горы/556-106-599/1836/marriage/20/bride", "anisja_petrovna"),
       mention("r1:Дмитриевы Горы/556-106-634/1839/birth/f31/mother", "anisja_petrovna"),
       mention("r1:Дмитриевы Горы/556-111-681/1855/household/45/member276", "anisja_petrovna"))

# ai: Дочь Антона Фёдорова и Елены Васильевой, родилась 13.12.1812 (№ 70), жена Тимофея Андреева.
# ai: Узнана по родне среди крёстных: девицей она восприемница у дяди Фоки в 1827 и 1829 годах
# ai: вместе с отцом Антоном, а у её детей крестят брат Осип (1834) и дядя Игнатий (1842).
# ai: Восприемница 1828 года (№ 22), «девица Анна Антонова», вероятно, тоже она, но родни рядом нет,
# ai: и запись не сведена.
person("anna_antonovna",
       mention("r1:Дмитриевы Горы/556-106-297/1812/birth/f70/child", "anna_antonovna"),
       mention("r1:Дмитриевы Горы/556-107-131/1815/household/52/member7", "anna_antonovna"),
       mention("r1:Дмитриевы Горы/301-5-366/1816/household/45/member9", "anna_antonovna"),
       mention("r1:Дмитриевы Горы/556-106-487/1827/birth/f30/godmother", "anna_antonovna"),
       mention("r1:Дмитриевы Горы/556-106-511/1829/birth/f22/godmother", "anna_antonovna"),
       mention("r1:Дмитриевы Горы/556-106-572/1834/birth/f33/mother", "anna_antonovna"),
       mention("r1:Дмитриевы Горы/556-106-611/1837/birth/f6/godmother", "anna_antonovna"),
       mention("r1:Дмитриевы Горы/556-106-611/1837/birth/f40/mother", "anna_antonovna"),
       mention("r1:Дмитриевы Горы/556-106-689/1842/birth/m35/mother", "anna_antonovna"))

person("anna_vasilevna",
       mention("r1:Дмитриевы Горы/590-12-195/1871/birth/f3/mother", "anna_vasilevna"),
       mention("r1:Дмитриевы Горы/590-5-45/1872/birth/m29/mother", "anna_vasilevna"),
       mention("r1:Дмитриевы Горы/590-12-195/1874/birth/m91/mother", "anna_vasilevna"),
       mention("r1:Дмитриевы Горы/590-12-195/1878/birth/f10/mother", "anna_vasilevna"),
       mention("r1:Дмитриевы Горы/590-12-196/1880/birth/f28/mother", "anna_vasilevna"))

person("daniil_aleksandrovich",
       mention("r1:Дмитриевы Горы/590-5-4/1859/marriage/9/groom", "daniil_aleksandrovich"),
       mention("r1:Дмитриевы Горы/590-12-195/1871/birth/f75/father", "daniil_aleksandrovich"))

person("darja_haritonovna",
       mention("r1:Дмитриевы Горы/556-106-557/1833/birth/m31/mother", "darja_haritonovna"),
       mention("r1:Дмитриевы Горы/556-106-599/1836/birth/f16/mother", "darja_haritonovna"))

person("domnika_timofeevna",
       mention("r1:Дмитриевы Горы/590-12-195/1873/marriage/12/bride", "domnika_timofeevna"),
       mention("r1:Дмитриевы Горы/590-12-195/1874/birth/f67/mother", "domnika_timofeevna"))

person("efimija_haritonovna",
       mention("r1:Дмитриевы Горы/301-5-137 А/1782/household/_1/member15", "efimija_haritonovna"),
       mention("r1:Дмитриевы Горы/556-106-181/1803/birth/m9/mother", "efimija_haritonovna"),
       mention("r1:Дмитриевы Горы/556-106-197/1805/birth/m20/mother", "efimija_haritonovna"),
       mention("r1:Дмитриевы Горы/556-111-232/1810/household/56/member10", "efimija_haritonovna"),
       mention("r1:Дмитриевы Горы/556-107-131/1815/household/53/member11", "efimija_haritonovna"))

person("egor_makarovich",
       mention("r1:Дмитриевы Горы/556-106-599/1836/marriage/23/groom", "egor_makarovich"),
       mention("r1:Дмитриевы Горы/556-106-611/1837/birth/m46/father", "egor_makarovich"))

person("egor_maksimovich",
       mention("r1:Дмитриевы Горы/590-12-195/1871/marriage/20/groom", "egor_maksimovich"),
       mention("r1:Дмитриевы Горы/590-12-195/1873/birth/f45/father", "egor_maksimovich"))

person("evdokija_arefievna",
       mention("r1:Дмитриевы Горы/556-106-181/1803/marriage/4/bride", "evdokija_arefievna"),
       mention("r1:Дмитриевы Горы/556-107-91/1804/birth/f1/mother", "evdokija_arefievna"),
       mention("r1:Дмитриевы Горы/556-111-214/1805/household/60/member8", "evdokija_arefievna"),
       mention("r1:Дмитриевы Горы/556-106-208/1806/birth/f19/mother", "evdokija_arefievna"),
       mention("r1:Дмитриевы Горы/556-106-228/1807/birth/m62/mother", "evdokija_arefievna"),
       mention("r1:Дмитриевы Горы/556-111-232/1810/household/55/member2", "evdokija_arefievna"),
       mention("r1:Дмитриевы Горы/556-106-267/1810/birth/f53/mother", "evdokija_arefievna"))

person("evdokija_haritonovna",
       mention("r1:Дмитриевы Горы/301-5-137 А/1782/household/_1/member16", "evdokija_haritonovna"),
       mention("r1:Дмитриевы Горы/556-106-181/1803/birth/f32/mother", "evdokija_haritonovna"),
       mention("r1:Дмитриевы Горы/556-106-208/1806/birth/m33/mother", "evdokija_haritonovna"),
       mention("r1:Дмитриевы Горы/556-106-246/1809/birth/m28/mother", "evdokija_haritonovna"))

person("evgraf_maksimovich",
       mention("r1:Дмитриевы Горы/590-12-195/1876/birth/m49/father", "evgraf_maksimovich"),
       mention("r1:Дмитриевы Горы/590-12-195/1878/birth/m67/father", "evgraf_maksimovich"),
       mention("r1:Дмитриевы Горы/590-12-196/1885/birth/m43/father", "evgraf_maksimovich"))

person("evstignej_fedorovich",
       mention("r1:Дмитриевы Горы/556-106-524/1830/marriage/13/groom", "evstignej_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-572/1834/birth/f29/father", "evstignej_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-634/1839/birth/m41/father", "evstignej_fedorovich"))

person("fedor_egorovich",
       mention("r1:Дмитриевы Горы/556-106-634/1839/birth/m47/father", "fedor_egorovich"),
       mention("r1:Дмитриевы Горы/556-106-689/1842/birth/m14/father", "fedor_egorovich"))

person("fedor_semenovich",
       mention("r1:Дмитриевы Горы/556-106-334/1815/birth/f3/father", "fedor_semenovich"),
       mention("r1:Дмитриевы Горы/556-106-416/1821/birth/m20/father", "fedor_semenovich"),
       mention("r1:Дмитриевы Горы/556-106-572/1834/birth/f36/father", "fedor_semenovich"))

person("feodora_ivanovna",
       mention("r1:Дмитриевы Горы/556-106-466/1825/marriage/7/bride", "feodora_ivanovna"),
       mention("r1:Дмитриевы Горы/556-106-524/1830/birth/f22/mother", "feodora_ivanovna"))

person("feodora_karpovna",
       mention("r1:Дмитриевы Горы/556-111-681/1855/household/45/member279", "feodora_karpovna"),
       mention("r1:Дмитриевы Горы/590-5-34/1869/marriage/22/bride", "feodora_karpovna"),
       mention("r1:Дмитриевы Горы/590-12-195/1873/birth/m1/mother", "feodora_karpovna"),
       mention("r1:Дмитриевы Горы/590-12-195/1876/birth/f68/mother", "feodora_karpovna"))

# ai: Дочь Фоки Фёдорова, жена Сильвестра Алексеева. Родилась около 1832 года: возраст во всех
# ai: ревизиях и росписях 1834–1855 годов согласован.
person("feodosija_fokichna",
       mention("r1:Дмитриевы Горы/301-5-485/1834/household/49/member18", "feodosija_fokichna"),
       mention("r1:Дмитриевы Горы/556-107-246/1838/household/19/member105", "feodosija_fokichna"),
       mention("r1:Дмитриевы Горы/301-5-629/1850/household/45/member25", "feodosija_fokichna"),
       mention("r1:Дмитриевы Горы/556-111-681/1855/household/22/member194", "feodosija_fokichna"),
       mention("r1:Дмитриевы Горы/590-5-4/1859/birth/m43/mother", "feodosija_fokichna"),
       mention("r1:Дмитриевы Горы/590-12-195/1871/birth/m73/mother", "feodosija_fokichna"),
       mention("r1:Дмитриевы Горы/590-12-195/1874/birth/m52/mother", "feodosija_fokichna"))

person("fevronija_stepanovna",
       mention("r1:Дмитриевы Горы/556-106-500/1828/marriage/9/bride", "fevronija_stepanovna"),
       mention("r1:Дмитриевы Горы/556-106-599/1836/birth/m42/mother", "fevronija_stepanovna"))

person("filipp_fokich",
       mention("r1:Дмитриевы Горы/590-12-195/1875/marriage/17/groom", "filipp_fokich"),
       mention("r1:Дмитриевы Горы/590-12-195/1879/birth/f68/father", "filipp_fokich"))

person("flor_antonovich",
       mention("r1:Дмитриевы Горы/556-106-524/1830/marriage/17/groom", "flor_antonovich"),
       mention("r1:Дмитриевы Горы/556-106-611/1837/birth/m31/father", "flor_antonovich"),
       mention("r1:Дмитриевы Горы/556-106-634/1839/death/m19/relative1", "flor_antonovich"),
       mention("r1:Дмитриевы Горы/556-106-689/1842/birth/f1/father", "flor_antonovich"))

# ai: Родился 25.07.1837, крещён 31.07 (мужская № 31), погребён 24.04.1839 (мужская № 19), «1» год:
# ai: отец в обеих записях Флор Антонов.
person("stepan_florovich_1837",
       mention("r1:Дмитриевы Горы/556-106-611/1837/birth/m31/child", "stepan_florovich"),
       mention("r1:Дмитриевы Горы/556-106-634/1839/death/m19/deceased", "stepan_florovich"))

# ai: Сын Фоки Фёдорова из Кононова, родился 22.09.1842 (мужская № 28).
person("hariton_fokich",
       mention("r1:Дмитриевы Горы/556-106-689/1842/birth/m28/child", "hariton_fokich"),
       mention("r1:Дмитриевы Горы/556-111-681/1855/household/200/member788", "hariton_fokich"),
       mention("r1:Дмитриевы Горы/590-12-195/1871/birth/m1/father", "hariton_fokich"),
       mention("r1:Дмитриевы Горы/590-12-195/1874/birth/m44/father", "hariton_fokich"),
       mention("r1:Дмитриевы Горы/590-12-195/1876/birth/f71/father", "hariton_fokich"))

# ai: Сын Игнатия Фёдорова и Авдотьи Ивановой: родился 25.10.1817 (№ 56), погребён 2.09.1818 (№ 18),
# ai: «10 месяцев».
person("dmitrij_ignatievich_1817",
       mention("r1:Дмитриевы Горы/556-106-360/1817/birth/m56/child", "dmitrij_ignatievich"),
       mention("r1:Дмитриевы Горы/556-106-378/1818/death/m18/deceased", "dmitrij_ignatievich"))

# ai: Сын Игнатия Фёдорова и Евдокии Ивановой: родился 25.03.1822 (№ 18), погребён 28.08.1823 (№
# ai: 15), «полтора года».
person("gavriil_ignatievich_1822",
       mention("r1:Дмитриевы Горы/556-106-428/1822/birth/m18/child", "gavriil_ignatievich"),
       mention("r1:Дмитриевы Горы/556-106-437/1823/death/m15/deceased", "gavriil_ignatievich"))

# ai: Сын Игнатия Фёдорова и Евдокии Ивановой: родился 26.04.1824 (№ 21), погребён 13.07.1828 (№
# ai: 21), «4» года.
person("semen_ignatievich_1824",
       mention("r1:Дмитриевы Горы/556-106-453/1824/birth/m21/child", "semen_ignatievich"),
       mention("r1:Дмитриевы Горы/556-106-500/1828/death/m21/deceased", "semen_ignatievich"))

# ai: Сын Варсонофия Фомина и Анны Семёновой: родился 17.04.1836 (мужская № 17), умер 20.12.1836
# ai: (мужская № 40), «осми месяцев».
person("egor_varsonofievich_1836",
       mention("r1:Дмитриевы Горы/556-106-599/1836/birth/m17/child", "egor_varsonofievich"),
       mention("r1:Дмитриевы Горы/556-106-599/1836/death/m40/deceased", "egor_varsonofievich"))

person("varsonofij_fomich_1836",
       mention("r1:Дмитриевы Горы/556-106-599/1836/birth/m17/father", "varsonofij_fomich"),
       mention("r1:Дмитриевы Горы/556-106-599/1836/death/m40/relative1", "varsonofij_fomich"))

# ai: «Крестьянская жёнка», восприемница у двух сыновей Игнатия Фёдорова и Евдокии Ивановой:
# ai: Гавриила (1822 № 18) и Семёна (1824 № 21). Это не Татьяна Фёдорова, 43 лет, из ревизии 1834
# ai: года: та не была замужем. Она ли крестила у Антона в 1818 году (№ 72), не решено.
person("tatjana_fedorovna_gp_1822",
       mention("r1:Дмитриевы Горы/556-106-428/1822/birth/m18/godmother", "tatjana_fedorovna"),
       mention("r1:Дмитриевы Горы/556-106-453/1824/birth/m21/godmother", "tatjana_fedorovna"))

# ai: Восприемница у Василия Гаврилова и Ирины Саввиной, оба раза вместе с Антоном Фёдоровым:
# ai: Тарасий (1817 № 17, «девка») и Пётр (1822 № 33, «жёнка»).
person("anna_mihajlovna_gp_1817",
       mention("r1:Дмитриевы Горы/556-106-360/1817/birth/m17/godmother", "anna_mihajlovna"),
       mention("r1:Дмитриевы Горы/556-106-428/1822/birth/m33/godmother", "anna_mihajlovna"))

# ai: «Девка», восприемница у Кузьмы Григорьева и Ирины Кирилловой, оба раза вместе с Фокой
# ai: Фёдоровым: Дмитрий (1822 № 61) и Пелагея (1824 № 58).
person("feodora_mironovna_gp_1822",
       mention("r1:Дмитриевы Горы/556-106-428/1822/birth/m61/godmother", "feodora_mironovna"),
       mention("r1:Дмитриевы Горы/556-106-453/1824/birth/f58/godmother", "feodora_mironovna"))

# ai: Игнатий Фёдоров и Марья Фёдорова трижды крестили вместе у Ивана Фёдорова и Марьи Евдокимовой:
# ai: Алипий (1817 № 64), Авдий (1822 № 70), Мелания (1827 № 87). С Игнатием, сыном Фёдора
# ai: Харитонова, он не сведён: Иван тем братьям не брат, а «Фёдоров» — самое частое отчество
# ai: прихода.
person("ignatij_fedorovich_gp_1817",
       mention("r1:Дмитриевы Горы/556-106-360/1817/birth/m64/godfather", "ignatij_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-428/1822/birth/m70/godfather", "ignatij_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-487/1827/birth/f87/godfather", "ignatij_fedorovich"))

person("marija_fedorovna_gp_1817",
       mention("r1:Дмитриевы Горы/556-106-360/1817/birth/m64/godmother", "marija_fedorovna"),
       mention("r1:Дмитриевы Горы/556-106-428/1822/birth/m70/godmother", "marija_fedorovna"),
       mention("r1:Дмитриевы Горы/556-106-487/1827/birth/f87/godmother", "marija_fedorovna"))

person("hariton_nikiforovich",
       mention("r1:Дмитриевы Горы/556-106-557/1833/birth/m31/father", "hariton_nikiforovich"),
       mention("r1:Дмитриевы Горы/556-106-599/1836/birth/f16/father", "hariton_nikiforovich"))

# ai: Сын Фёдора Харитонова, брат Антона и Фоки; родился около 1797–1798 годов. В крёстных узнан по
# ai: родне: в 1823 году (№ 41) крестит у брата Фоки вместе с их матерью Феодорой Антоновой, в
# ai: 1842-м (мужская № 2) — у внука, вместе с дочерью Екатериной, и (мужская № 35) вместе с
# ai: племянницей Параскевой Антоновой.
person("ignatij_fedorovich",
       mention("r1:Дмитриевы Горы/556-111-214/1805/household/60/member4", "ignatij_fedorovich"),
       mention("r1:Дмитриевы Горы/556-111-232/1810/household/55/member7", "ignatij"),
       mention("r1:Дмитриевы Горы/556-107-131/1815/household/52/member3", "ignatij"),
       mention("r1:Дмитриевы Горы/301-5-366/1816/household/45/member4", "ignatij_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-360/1817/marriage/2/groom", "ignatij"),
       mention("r1:Дмитриевы Горы/556-106-360/1817/birth/m56/father", "ignatij_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-378/1818/death/m18/relative1", "ignatij_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-428/1822/birth/m18/father", "ignatij_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-437/1823/birth/m41/godfather", "ignatij_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-437/1823/death/m15/relative1", "ignatij_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-453/1824/birth/m21/father", "ignatij_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-500/1828/death/m21/relative1", "ignatij_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-511/1829/birth/m42/father", "ignatij_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-557/1833/birth/m17/father", "ignatij_fedorovich"),
       mention("r1:Дмитриевы Горы/301-5-485/1834/household/49/member10", "ignatij_fedorovich"),
       mention("r1:Дмитриевы Горы/556-107-246/1838/household/20/member95", "ignatij_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-689/1842/birth/m2/godfather", "ignatij_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-689/1842/death/m36/relative1", "ignatij_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-689/1842/death/m38/relative1", "ignatij_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-689/1842/birth/m35/godfather", "ignatij_fedorovich"),
       mention("r1:Дмитриевы Горы/301-5-629/1850/household/45/member16", "ignatij_fedorovich"),
       mention("r1:Дмитриевы Горы/556-111-681/1855/household/23/member113", "ignatij_fedorovich"),
       mention("r1:Дмитриевы Горы/301-5-784/1858/household/42/member18", "ignatij_fedorovich"))

person("irina_daniilovna",
       mention("r1:Дмитриевы Горы/556-106-416/1821/marriage/20/bride", "irina_daniilovna"),
       mention("r1:Дмитриевы Горы/556-106-453/1824/birth/f51/mother", "irina_daniilovna"),
       mention("r1:Дмитриевы Горы/556-106-487/1827/birth/m44/mother", "irina_daniilovna"))

person("irina_ivanovna",
       mention("r1:Дмитриевы Горы/556-106-246/1809/birth/m6/mother", "irina_ivanovna"),
       mention("r1:Дмитриевы Горы/556-106-267/1810/birth/f2/mother", "irina_ivanovna"))

person("irina_kirillovna",
       mention("r1:Дмитриевы Горы/556-106-428/1822/birth/m61/mother", "irina_kirillovna"),
       mention("r1:Дмитриевы Горы/556-106-453/1824/birth/f58/mother", "irina_kirillovna"))

person("irina_nikiforovna",
       mention("r1:Дмитриевы Горы/556-106-634/1839/birth/m47/mother", "irina_nikiforovna"),
       mention("r1:Дмитриевы Горы/556-106-689/1842/birth/m14/mother", "irina_nikiforovna"))

person("irina_savvichna",
       mention("r1:Дмитриевы Горы/556-106-360/1817/birth/m17/mother", "irina_savvichna"),
       mention("r1:Дмитриевы Горы/556-106-428/1822/birth/m33/mother", "irina_savvichna"),
       mention("r1:Дмитриевы Горы/556-106-511/1829/birth/f15/mother", "irina_savvichna"))

person("ivan_fedorovich",
       mention("r1:Дмитриевы Горы/556-106-360/1817/birth/m64/father", "ivan_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-428/1822/birth/m70/father", "ivan_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-487/1827/birth/f87/father", "ivan_fedorovich"))

person("ivan_fokich",
       mention("r1:Дмитриевы Горы/301-5-629/1850/household/45/member27", "ivan_fokich"),
       mention("r1:Дмитриевы Горы/556-111-681/1855/household/22/member110", "ivan"),
       mention("r1:Дмитриевы Горы/301-5-784/1858/household/42/member32", "ivan_fokich"),
       mention("r1:Дмитриевы Горы/590-12-195/1871/birth/f16/father", "ivan_fokich"),
       mention("r1:Дмитриевы Горы/590-12-195/1873/marriage/4/witness1", "ivan_fokich"),
       mention("r1:Дмитриевы Горы/590-12-195/1878/birth/m70/father", "ivan_fokich"),
       mention("r1:Дмитриевы Горы/590-12-196/1881/death/m18/deceased", "ivan_fokich"))

person("ivan_grigorevich",
       mention("r1:Дмитриевы Горы/556-106-405/1820/birth/m5/father", "ivan_grigorevich"),
       mention("r1:Дмитриевы Горы/556-106-476/1826/birth/m23/father", "ivan_grigorevich"))

person("juliana_denisovna",
       mention("r1:Дмитриевы Горы/556-106-453/1824/marriage/23/bride", "juliana_denisovna"),
       mention("r1:Дмитриевы Горы/556-106-476/1826/death/f34/deceased", "juliana_denisovna"))

person("karp_pavlovich",
       mention("r1:Дмитриевы Горы/556-106-599/1836/marriage/20/groom", "karp_pavlovich"),
       mention("r1:Дмитриевы Горы/556-106-634/1839/birth/f31/father", "karp_pavlovich"),
       mention("r1:Дмитриевы Горы/556-111-681/1855/household/45/member186", "karp_pavlovich"))

person("konon_vasilevich",
       mention("r1:Дмитриевы Горы/556-106-416/1821/marriage/20/groom", "konon_vasilevich"),
       mention("r1:Дмитриевы Горы/556-106-453/1824/birth/f51/father", "konon_vasilevich"),
       mention("r1:Дмитриевы Горы/556-106-487/1827/birth/m44/father", "konon_vasilevich"))

person("konstantin_kononovich",
       mention("r1:Дмитриевы Горы/556-106-572/1834/marriage/11/groom", "konstantin_kononovich"),
       mention("r1:Дмитриевы Горы/556-106-611/1837/birth/f4/father", "konstantin_kononovich"))

person("ksenija_mihajlovna",
       mention("r1:Дмитриевы Горы/590-12-195/1871/marriage/20/bride", "ksenija_mihajlovna"),
       mention("r1:Дмитриевы Горы/590-12-195/1873/birth/f45/mother", "ksenija_mihajlovna"))

# ai: Девицей крестила у сестры Домники 23.02.1875 (женская № 12), за семь месяцев до своего
# ai: венчания; Домника крестила у неё в 1879 году (женская № 68).
person("ksenija_prohorovna",
       mention("r1:Дмитриевы Горы/590-12-195/1875/birth/f12/godmother", "ksenija_prohorovna"),
       mention("r1:Дмитриевы Горы/590-12-195/1875/marriage/17/bride", "ksenija_prohorovna"),
       mention("r1:Дмитриевы Горы/590-12-195/1879/birth/f68/mother", "ksenija_prohorovna"))

person("ksenofont_fedorovich",
       mention("r1:Дмитриевы Горы/556-106-511/1829/marriage/3/groom", "ksenofont_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-572/1834/birth/m8/father", "ksenofont_fedorovich"))

# ai: В ревизии 1858 года — незаконнорождённый сын солдатки Екатерины Игнатьевой, «по крёстному отцу
# ai: Ксенофонтов», 5 лет; при венчании 1873 года (№ 12) ему 19 лет 8 месяцев. Других Ксенофонтов
# ai: Ксенофонтовичей в книгах нет.
person("ksenofont_ksenofontovich",
       mention("r1:Дмитриевы Горы/301-5-796/1858/household/2/member2", "ksenofont_ksenofontovich"),
       mention("r1:Дмитриевы Горы/590-12-195/1873/marriage/12/groom", "ksenofont_ksenofontovich"),
       mention("r1:Дмитриевы Горы/590-12-195/1874/birth/f67/father", "ksenofont_ksenofontovich"))

person("kuzma_grigorevich",
       mention("r1:Дмитриевы Горы/556-106-428/1822/birth/m61/father", "kuzma_grigorevich"),
       mention("r1:Дмитриевы Горы/556-106-453/1824/birth/f58/father", "kuzma_grigorevich"))

person("maksim_karpovich",
       mention("r1:Дмитриевы Горы/590-12-195/1871/birth/f3/father", "maksim_karpovich"),
       mention("r1:Дмитриевы Горы/590-5-45/1872/birth/m29/father", "maksim_karpovich"),
       mention("r1:Дмитриевы Горы/590-12-195/1874/birth/m91/father", "maksim_karpovich"),
       mention("r1:Дмитриевы Горы/590-12-195/1874/death/m52/relative1", "maksim_karpovich"),
       mention("r1:Дмитриевы Горы/590-12-195/1878/birth/f10/father", "maksim_karpovich"),
       mention("r1:Дмитриевы Горы/590-12-195/1879/death/m20/relative1", "maksim_karpovich"),
       mention("r1:Дмитриевы Горы/590-12-196/1880/death/f8/relative1", "maksim_karpovich"),
       mention("r1:Дмитриевы Горы/590-12-196/1880/birth/f28/father", "maksim_karpovich"))

# ai: Дочь Максима Карпова и Анны Васильевой: родилась 27.01.1878 (женская № 10), умерла 3.04.1880
# ai: (женская № 8), «2» года.
person("agafja_maksimovna_1878",
       mention("r1:Дмитриевы Горы/590-12-195/1878/birth/f10/child", "agafja_maksimovna"),
       mention("r1:Дмитриевы Горы/590-12-196/1880/death/f8/deceased", "agafja_maksimovna"))

person("maksim_vasilevich",
       mention("r1:Дмитриевы Горы/556-106-229/1808/marriage/10/groom", "maksim"),
       mention("r1:Дмитриевы Горы/556-106-309/1813/birth/m64/father", "maksim_vasilevich"),
       mention("r1:Дмитриевы Горы/556-106-360/1817/birth/m28/father", "maksim_vasilevich"),
       mention("r1:Дмитриевы Горы/556-106-437/1823/birth/f29/father", "maksim_vasilevich"),
       mention("r1:Дмитриевы Горы/556-106-466/1825/birth/m31/father", "maksim_vasilevich"))

# ai: Дочь Фёдора Харитонова, сестра Антона, Игнатия и Фоки; с 29.04.1808 (№ 10) жена Максима
# ai: Васильева. Родство видно и по крестинам: Антон крестит у неё в 1813, 1823 и 1825 годах, Фока —
# ai: в 1817-м, а она у Антона (1812 № 70) и у Фоки (1822 № 34). «Авдотья Харитонова», в 1810 году
# ai: (№ 73) тоже жена Максима Васильева, — скорее всего, она же, записанная по деду, но запись не
# ai: сведена.
person("evdokija_fedorovna_1808",
       mention("r1:Дмитриевы Горы/556-111-214/1805/household/60/member6", "evdokija_fedorovna"),
       mention("r1:Дмитриевы Горы/556-106-229/1808/marriage/10/bride", "evdokija"),
       mention("r1:Дмитриевы Горы/556-106-297/1812/birth/f70/godmother", "evdokija_fedorovna"),
       mention("r1:Дмитриевы Горы/556-106-309/1813/birth/m64/mother", "evdokija_fedorovna"),
       mention("r1:Дмитриевы Горы/556-106-360/1817/birth/m28/mother", "evdokija_fedorovna"),
       mention("r1:Дмитриевы Горы/556-106-428/1822/birth/m34/godmother", "evdokija_fedorovna"),
       mention("r1:Дмитриевы Горы/556-106-437/1823/birth/f29/mother", "evdokija_fedorovna"),
       mention("r1:Дмитриевы Горы/556-106-466/1825/birth/m31/mother", "evdokija_fedorovna"))

person("marija_evdokimovna",
       mention("r1:Дмитриевы Горы/556-106-360/1817/birth/m64/mother", "marija_evdokimovna"),
       mention("r1:Дмитриевы Горы/556-106-428/1822/birth/m70/mother", "marija_evdokimovna"),
       mention("r1:Дмитриевы Горы/556-106-487/1827/birth/f87/mother", "marija_evdokimovna"))

person("marija_semenovna",
       mention("r1:Дмитриевы Горы/556-106-405/1820/marriage/1/bride", "marija_semenovna"),
       mention("r1:Дмитриевы Горы/556-106-428/1822/birth/m34/mother", "marija_semenovna"),
       mention("r1:Дмитриевы Горы/556-106-437/1823/birth/m41/mother", "marija_semenovna"),
       mention("r1:Дмитриевы Горы/556-106-487/1827/birth/f30/mother", "marija_semenovna"),
       mention("r1:Дмитриевы Горы/556-106-511/1829/birth/f22/mother", "marija_semenovna"),
       mention("r1:Дмитриевы Горы/301-5-485/1834/household/49/member17", "marija"),
       mention("r1:Дмитриевы Горы/556-106-572/1834/birth/m12/mother", "marija_semenovna"),
       mention("r1:Дмитриевы Горы/556-106-611/1837/birth/f6/mother", "marija_semenovna"),
       mention("r1:Дмитриевы Горы/556-107-246/1838/household/19/member104", "marija_semenovna"),
       mention("r1:Дмитриевы Горы/301-5-629/1850/household/45/member24", "marija_semenovna"),
       mention("r1:Дмитриевы Горы/556-111-681/1855/household/22/member193", "marija_semenovna"),
       mention("r1:Дмитриевы Горы/301-5-784/1858/household/42/member30", "marija_semenovna"))

person("marina_mihajlovna",
       mention("r1:Дмитриевы Горы/556-106-572/1834/marriage/11/bride", "marina_mihajlovna"),
       mention("r1:Дмитриевы Горы/556-106-611/1837/birth/f4/mother", "marina_mihajlovna"),
       mention("r1:Дмитриевы Горы/556-106-611/1837/death/f5/relative1", "marina_mihajlovna"))

person("matrona_fedorovna",
       mention("r1:Дмитриевы Горы/590-12-195/1876/birth/m49/mother", "matrona_fedorovna"),
       mention("r1:Дмитриевы Горы/590-12-195/1878/birth/m67/mother", "matrona_fedorovna"),
       mention("r1:Дмитриевы Горы/590-12-196/1885/birth/m43/mother", "matrona_fedorovna"))

person("matrona_sergeevna",
       mention("r1:Дмитриевы Горы/556-106-500/1828/birth/f78/mother", "matrona_sergeevna"),
       mention("r1:Дмитриевы Горы/556-106-524/1830/birth/m70/mother", "matrona_sergeevna"))

person("mavra_gavriilovna",
       mention("r1:Дмитриевы Горы/556-106-557/1833/marriage/8/bride", "mavra_gavriilovna"),
       mention("r1:Дмитриевы Горы/556-106-611/1837/death/f23/deceased", "mavra_gavriilovna"))

person("nadezhda_fokichna",
       mention("r1:Дмитриевы Горы/590-12-195/1874/birth/m71/mother", "nadezhda_fokichna"),
       mention("r1:Дмитриевы Горы/590-12-195/1876/birth/m72/mother", "nadezhda_fokichna"),
       mention("r1:Дмитриевы Горы/590-12-195/1876/birth/m73/mother", "nadezhda_fokichna"))

person("natalja_antonovna",
       mention("r1:Дмитриевы Горы/556-106-611/1837/marriage/15/bride", "natalja_antonovna"),
       mention("r1:Дмитриевы Горы/556-106-634/1839/birth/f33/mother", "natalja_antonovna"))

person("onisim_varlaamovich",
       mention("r1:Дмитриевы Горы/556-106-246/1809/birth/m6/father", "onisim_varlaamovich"),
       mention("r1:Дмитриевы Горы/556-106-267/1810/birth/f2/father", "onisim_varlaamovich"))

person("pavel_ignatievich",
       mention("r1:Дмитриевы Горы/556-106-466/1825/marriage/7/groom", "pavel_ignatievich"),
       mention("r1:Дмитриевы Горы/556-106-524/1830/birth/f22/father", "pavel_ignatievich"))

person("porfirij_anikievich",
       mention("r1:Дмитриевы Горы/556-106-453/1824/birth/m56/father", "porfirij_anikievich"),
       mention("r1:Дмитриевы Горы/556-106-611/1837/birth/f20/father", "porfirij_anikievich"),
       mention("r1:Дмитриевы Горы/556-106-634/1839/death/f39/relative1", "porfirij_anikievich"))

person("praskovja_ivanovna",
       mention("r1:Дмитриевы Горы/590-5-34/1869/birth/f75/mother", "praskovja_ivanovna"),
       mention("r1:Дмитриевы Горы/590-5-45/1872/birth/m9/mother", "praskovja_ivanovna"),
       mention("r1:Дмитриевы Горы/590-12-195/1875/birth/f17/mother", "praskovja_ivanovna"),
       mention("r1:Дмитриевы Горы/590-12-195/1876/birth/f54/mother", "praskovja_ivanovna"),
       mention("r1:Дмитриевы Горы/590-12-195/1879/birth/f11/mother", "praskovja_ivanovna"))

person("roman_andreevich",
       mention("r1:Дмитриевы Горы/590-12-195/1873/birth/f60/father", "roman_andreevich"),
       mention("r1:Дмитриевы Горы/590-12-195/1875/birth/f15/father", "roman_andreevich"),
       mention("r1:Дмитриевы Горы/590-12-195/1875/death/f38/relative1", "roman_andreevich"),
       mention("r1:Дмитриевы Горы/590-12-195/1877/birth/f19/father", "roman_andreevich"),
       mention("r1:Дмитриевы Горы/590-12-195/1879/birth/f10/father", "roman_andreevich"),
       mention("r1:Дмитриевы Горы/590-12-196/1881/birth/m72/father", "roman_andreevich"))

person("salomeja_petrovna",
       mention("r1:Дмитриевы Горы/556-107-91/1804/birth/f37/mother", "salomeja_petrovna"),
       mention("r1:Дмитриевы Горы/556-106-208/1806/birth/m26/mother", "salomeja_petrovna"),
       mention("r1:Дмитриевы Горы/556-106-267/1810/birth/m1/mother", "salomeja_petrovna"),
       mention("r1:Дмитриевы Горы/556-106-297/1812/birth/f45/mother", "salomeja_petrovna"),
       mention("r1:Дмитриевы Горы/556-106-360/1817/birth/m7/mother", "salomeja_petrovna"))

person("semen_andreevich",
       mention("r1:Дмитриевы Горы/556-106-500/1828/marriage/9/groom", "semen_andreevich"),
       mention("r1:Дмитриевы Горы/556-106-599/1836/birth/m42/father", "semen_andreevich"))

person("semen_efimovich",
       mention("r1:Дмитриевы Горы/556-106-181/1803/birth/f32/father", "semen_efimovich"),
       mention("r1:Дмитриевы Горы/556-106-208/1806/birth/m33/father", "semen_efimovich"),
       mention("r1:Дмитриевы Горы/556-106-246/1809/birth/m28/father", "semen_efimovich"))

person("silvestr_alekseevich",
       mention("r1:Дмитриевы Горы/556-111-681/1855/household/22/member112", "silvestr_alekseevich"),
       mention("r1:Дмитриевы Горы/590-5-4/1859/birth/m43/father", "silvestr_alekseevich"),
       mention("r1:Дмитриевы Горы/590-12-195/1871/birth/m73/father", "silvestr_alekseevich"),
       mention("r1:Дмитриевы Горы/590-12-195/1874/birth/m52/father", "silvestr_alekseevich"),
       mention("r1:Дмитриевы Горы/590-12-195/1874/death/m23/relative1", "silvestr_alekseevich"))

person("stepanida_haritonovna",
       mention("r1:Дмитриевы Горы/556-106-487/1827/birth/f53/mother", "stepanida_haritonovna"),
       mention("r1:Дмитриевы Горы/556-106-511/1829/birth/f26/mother", "stepanida_haritonovna"))

# ai: Крестины взаимные: в 1834 году (мужская № 8) у её сына крестит кононовский Фока Фёдоров, в
# ai: 1842-м (мужская № 28) она, «солдатка», — у его сына Харитона.
person("stepanida_iosifovna",
       mention("r1:Дмитриевы Горы/556-106-511/1829/marriage/3/bride", "stepanida_iosifovna"),
       mention("r1:Дмитриевы Горы/556-106-572/1834/birth/m8/mother", "stepanida_iosifovna"),
       mention("r1:Дмитриевы Горы/556-106-689/1842/birth/m28/godmother", "stepanida_iosifovna"))

person("timofej_andreevich",
       mention("r1:Дмитриевы Горы/556-106-572/1834/birth/f33/father", "timofej_andreevich"),
       mention("r1:Дмитриевы Горы/556-106-611/1837/birth/f40/father", "timofej_andreevich"),
       mention("r1:Дмитриевы Горы/556-106-689/1842/birth/m35/father", "timofej_andreevich"))

person("trofim_rodionovich",
       mention("r1:Дмитриевы Горы/556-106-181/1803/birth/m9/father", "trofim_rodionovich"),
       mention("r1:Дмитриевы Горы/556-106-197/1805/birth/m20/father", "trofim_rodionovich"),
       mention("r1:Дмитриевы Горы/556-111-232/1810/household/56/member13", "trofim"),
       mention("r1:Дмитриевы Горы/556-107-131/1815/household/53/member14", "trofim"))

person("vasilij_fedorovich",
       mention("r1:Дмитриевы Горы/556-106-500/1828/birth/f78/father", "vasilij_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-524/1830/birth/m70/father", "vasilij_fedorovich"))

person("vasilij_gavriilovich",
       mention("r1:Дмитриевы Горы/556-106-360/1817/birth/m17/father", "vasilij_gavriilovich"),
       mention("r1:Дмитриевы Горы/556-106-428/1822/birth/m33/father", "vasilij_gavriilovich"),
       mention("r1:Дмитриевы Горы/556-106-511/1829/birth/f15/father", "vasilij_gavriilovich"))

# ai: Родился около 1765 года, умер 22.06.1812. Крестил у сестёр: пять раз у Евдокии, жены земского
# ai: Семёна Ефимова, и у Дарьи, жены Акима Евдокимова; другого Василия Харитонова в приходе нет.
# ai: Емельян (1799 № 30) и Григорий (1800 № 45) — дети первого брака; вторая жена — Авдотья
# ai: Арефьева.
person("vasilij_haritonovich",
       mention("r1:Дмитриевы Горы/301-5-137 А/1782/household/_1/member12", "vasilij_haritonovich"),
       mention("r1:Дмитриевы Горы/556-109-6/1785/household/51/member7", "vasilij"),
       mention("r1:Дмитриевы Горы/556-106-145/1798/birth/m30/godfather", "vasilij_haritonovich"),
       mention("r1:Дмитриевы Горы/556-106-145/1799/birth/m30/father", "vasilij_haritonovich"),
       mention("r1:Дмитриевы Горы/556-111-194/1800/birth/m37/godfather", "vasilij_haritonovich"),
       mention("r1:Дмитриевы Горы/556-111-194/1800/birth/m45/father", "vasilij_haritonovich"),
       mention("r1:Дмитриевы Горы/556-106-163/1802/birth/m23/godfather", "vasilij_haritonovich"),
       mention("r1:Дмитриевы Горы/556-106-181/1803/marriage/4/groom", "vasilij_haritonovich"),
       mention("r1:Дмитриевы Горы/556-106-181/1803/birth/f32/godfather", "vasilij_haritonovich"),
       mention("r1:Дмитриевы Горы/556-107-91/1804/birth/f1/father", "vasilij_haritonovich"),
       mention("r1:Дмитриевы Горы/556-107-91/1804/birth/f15/godfather", "vasilij_haritonovich"),
       mention("r1:Дмитриевы Горы/556-107-91/1804/birth/f33/godfather", "vasilij_haritonovich"),
       mention("r1:Дмитриевы Горы/556-111-214/1805/household/60/member7", "vasilij_haritonovich"),
       mention("r1:Дмитриевы Горы/556-106-208/1806/birth/f19/father", "vasilij_haritonovich"),
       mention("r1:Дмитриевы Горы/556-106-208/1806/birth/m33/godfather", "vasilij_haritonovich"),
       mention("r1:Дмитриевы Горы/556-106-208/1806/death/m23/relative1", "vasilij_haritonovich"),
       mention("r1:Дмитриевы Горы/556-106-228/1807/birth/m9/godfather", "vasilij_haritonovich"),
       mention("r1:Дмитриевы Горы/556-106-228/1807/birth/m28/godfather", "vasilij_haritonovich"),
       mention("r1:Дмитриевы Горы/556-106-228/1807/birth/m62/father", "vasilij_haritonovich"),
       mention("r1:Дмитриевы Горы/556-106-246/1809/birth/m6/godfather", "vasilij_haritonovich"),
       mention("r1:Дмитриевы Горы/556-106-246/1809/birth/m28/godfather", "vasilij_haritonovich"),
       mention("r1:Дмитриевы Горы/556-111-232/1810/household/55/member1", "vasilij_haritonovich"),
       mention("r1:Дмитриевы Горы/556-106-267/1810/birth/f2/godfather", "vasilij_haritonovich"),
       mention("r1:Дмитриевы Горы/556-106-267/1810/birth/f53/father", "vasilij_haritonovich"),
       mention("r1:Дмитриевы Горы/556-106-267/1810/birth/m71/godfather", "vasilij_haritonovich"),
       mention("r1:Дмитриевы Горы/556-106-297/1812/death/m8/deceased", "vasilij_haritonovich"),
       mention("r1:Дмитриевы Горы/301-5-366/1816/household/45/member1", "vasilij_haritonovich"),
       mention("r1:Дмитриевы Горы/301-5-485/1834/household/49/member19", "vasilij_haritonovich"))

person("vasilij_pavlovich",
       mention("r1:Дмитриевы Горы/556-106-611/1837/marriage/15/groom", "vasilij_pavlovich"),
       mention("r1:Дмитриевы Горы/556-106-634/1839/birth/f33/father", "vasilij_pavlovich"))

# ai: Восприемница у Василия Родионова дважды: Онисим (1820 № 9, «девка») и Пётр (1826 № 34,
# ai: «жёнка»). По отчеству — вероятно, сестра матери, Евдокии Якимовой. Восприемница 1833 года
# ai: (мужская № 26) у Василия Михайлова не сведена: двор другой.
person("feodosija_jakimovna_gp_1820",
       mention("r1:Дмитриевы Горы/556-106-405/1820/birth/m9/godmother", "feodosija_jakimovna"),
       mention("r1:Дмитриевы Горы/556-106-476/1826/birth/m34/godmother", "feodosija_jakimovna"))

# ai: Третий поручитель на двух свадьбах вотчины: 1824 (№ 27) и 1826 (№ 7) годов. Других взрослых
# ai: Ион в книгах 1810–1840-х годов нет.
person("iona_antonovich_1824",
       mention("r1:Дмитриевы Горы/556-106-453/1824/marriage/27/witness3", "iona_antonovich"),
       mention("r1:Дмитриевы Горы/556-106-476/1826/marriage/7/witness3", "iona_antonovich"))

person("evdokija_jakimovna",
       mention("r1:Дмитриевы Горы/556-106-378/1818/birth/m33/mother", "evdokija_jakimovna"),
       mention("r1:Дмитриевы Горы/556-106-476/1826/birth/m34/mother", "evdokija_jakimovna"))

# ai: Родился 21.03.1873, умер 01.05.1873, «5 недель»; отец в обеих записях «Флоров».
person("ilarion_vasilevich",
       mention("r1:Дмитриевы Горы/590-12-195/1873/birth/m21/child", "ilarion_vasilevich"),
       mention("r1:Дмитриевы Горы/590-12-195/1873/death/m20/deceased", "ilarion_vasilevich"))

# ai: Дважды крестил у Алексея Фокина и Ксении Емельяновой вместе со вдовой Анной Емельяновой:
# ai: Антоний (1877, мужская № 27) и Сергий (1878, мужская № 39). Другого Василия Флорова в книгах
# ai: 1871–1880 годов нет.
person("vasilij_florovich_1873",
       mention("r1:Дмитриевы Горы/590-12-195/1871/birth/f60/father", "vasilij_florovich"),
       mention("r1:Дмитриевы Горы/590-12-195/1873/birth/m21/father", "vasilij_florovich"),
       mention("r1:Дмитриевы Горы/590-12-195/1873/death/m20/relative1", "vasilij_florovich"),
       mention("r1:Дмитриевы Горы/590-12-195/1875/birth/f60/father", "vasilij_florovich"),
       mention("r1:Дмитриевы Горы/590-12-195/1877/birth/m27/godfather", "vasilij_florovich"),
       mention("r1:Дмитриевы Горы/590-12-195/1878/birth/m39/godfather", "vasilij_florovich"),
       mention("r1:Дмитриевы Горы/590-12-195/1878/death/f42/relative1", "vasilij_florovich"),
       mention("r1:Дмитриевы Горы/590-12-196/1880/birth/m39/father", "vasilij_florovich"),
       name=Name(aliases=["Федорович"]))

# ai: Дочь Василия Флорова и Евдокии Кондратьевой: родилась 12.11.1875 (женская № 60), умерла
# ai: 16.12.1878 (женская № 42), «3» года.
person("ekaterina_vasilevna_1875",
       mention("r1:Дмитриевы Горы/590-12-195/1875/birth/f60/child", "ekaterina_vasilevna"),
       mention("r1:Дмитриевы Горы/590-12-195/1878/death/f42/deceased", "ekaterina_vasilevna"))

person("elena_vasilevna",
       mention("r1:Дмитриевы Горы/556-106-267/1810/marriage/9/bride", "elena_vasilevna"),
       mention("r1:Дмитриевы Горы/556-106-297/1812/birth/f70/mother", "elena_vasilevna"),
       mention("r1:Дмитриевы Горы/556-107-131/1815/household/52/member6", "elena_vasilevna"),
       mention("r1:Дмитриевы Горы/556-106-334/1815/birth/f8/mother", "elena_vasilevna"),
       mention("r1:Дмитриевы Горы/301-5-366/1816/household/45/member8", "elena"),
       mention("r1:Дмитриевы Горы/556-106-359/1816/birth/f62/mother", "elena_vasilevna"),
       mention("r1:Дмитриевы Горы/556-106-378/1818/birth/m72/mother", "elena_vasilevna"),
       mention("r1:Дмитриевы Горы/556-106-437/1823/birth/f66/mother", "elena_vasilevna"),
       mention("r1:Дмитриевы Горы/556-106-476/1826/birth/m50/mother", "elena_vasilevna"),
       mention("r1:Дмитриевы Горы/556-106-500/1828/birth/f20/mother", "elena_vasilevna"),
       mention("r1:Дмитриевы Горы/556-106-511/1829/birth/m40/mother", "elena_vasilevna"),
       mention("r1:Дмитриевы Горы/301-5-485/1834/household/49/member4", "elena"),
       mention("r1:Дмитриевы Горы/556-107-246/1838/household/19/member101", "elena_vasilevna"),
       mention("r1:Дмитриевы Горы/301-5-629/1850/household/45/member2", "elena_vasilevna"),
       mention("r1:Дмитриевы Горы/556-111-681/1855/household/21/member190", "elena_vasilevna"))

person("ekaterina_spiridonovna",
       mention("r1:Дмитриевы Горы/556-106-500/1828/birth/f45/mother", "ekaterina_spiridonovna"),
       mention("r1:Дмитриевы Горы/556-106-557/1833/birth/m12/mother", "ekaterina_spiridonovna"),
       mention("r1:Дмитриевы Горы/556-106-611/1837/birth/m6/mother", "ekaterina_spiridonovna"),
       mention("r1:Дмитриевы Горы/556-106-634/1839/birth/f34/mother", "ekaterina_spiridonovna"),
       mention("r1:Дмитриевы Горы/556-106-689/1842/birth/m20/mother", "ekaterina_spiridonovna"))

person("stepan_kuzmich",
       mention("r1:Дмитриевы Горы/556-106-500/1828/birth/f45/father", "stepan_kuzmich"),
       mention("r1:Дмитриевы Горы/556-106-557/1833/birth/m12/father", "stepan_kuzmich"),
       mention("r1:Дмитриевы Горы/556-106-557/1833/death/m30/relative1", "stepan_kuzmich"),
       mention("r1:Дмитриевы Горы/556-106-611/1837/birth/m6/father", "stepan_kuzmich"),
       mention("r1:Дмитриевы Горы/556-106-611/1837/death/m32/relative1", "stepan_kuzmich"),
       mention("r1:Дмитриевы Горы/556-106-634/1839/birth/f34/father", "stepan_kuzmich"),
       mention("r1:Дмитриевы Горы/556-106-689/1842/birth/m20/father", "stepan_kuzmich"))

# ai: Сын Степана Кузьмина: родился 28.04.1833 (мужская № 12), умер 19.07.1833 (мужская № 30), «3
# ai: месяца».
person("jakov_stepanovich_1833",
       mention("r1:Дмитриевы Горы/556-106-557/1833/birth/m12/child", "jakov_stepanovich"),
       mention("r1:Дмитриевы Горы/556-106-557/1833/death/m30/deceased", "jakov_stepanovich"))

# ai: Сын Степана Кузьмина: родился 14.02.1837 (мужская № 6), умер 08.07.1837 (мужская № 32), «пяти
# ai: месяцев».
person("onisim_stepanovich_1837",
       mention("r1:Дмитриевы Горы/556-106-611/1837/birth/m6/child", "onisim_stepanovich"),
       mention("r1:Дмитриевы Горы/556-106-611/1837/death/m32/deceased", "onisim_stepanovich"))

# ai: Подкидыш, найден у крестьянина Ивана Григорьева 24.04.1833 (мужская № 11), умер 26.05.1833
# ai: (мужская № 17), «1 месяц»: «Ивана Григорьева подкинутый младенец». Родителей книга не
# ai: называет.
person("jakov_1833",
       mention("r1:Дмитриевы Горы/556-106-557/1833/birth/m11/child", "jakov"),
       mention("r1:Дмитриевы Горы/556-106-557/1833/death/m17/deceased", "jakov"))

person("evdokija_kondratevna",
       mention("r1:Дмитриевы Горы/590-12-195/1871/birth/f60/mother", "evdokija_kondratevna"),
       mention("r1:Дмитриевы Горы/590-12-195/1873/birth/m21/mother", "evdokija_kondratevna"),
       mention("r1:Дмитриевы Горы/590-12-195/1875/birth/f60/mother", "evdokija_kondratevna"),
       mention("r1:Дмитриевы Горы/590-12-196/1880/birth/m39/mother", "evdokija_kondratevna"))

# ai: Из Кононова; жена Елена Николаевна.
person("aleksej_semenovich",
       mention("r1:Дмитриевы Горы/590-5-45/1872/birth/m3/father", "aleksej_semenovich"),
       mention("r1:Дмитриевы Горы/590-12-195/1876/birth/m37/father", "aleksej_semenovich"))

person("elena_nikolaevna_kononovo",
       mention("r1:Дмитриевы Горы/590-5-45/1872/birth/m3/mother", "elena_nikolaevna"),
       mention("r1:Дмитриевы Горы/590-12-195/1876/birth/m37/mother", "elena_nikolaevna"))

# ai: Крестьянин вотчины Баташева, жена Екатерина Кузьминична. Отец Аггея (1817 № 66) и Егора (1819
# ai: № 3): в обеих записях та же мать и та же пара крёстных, Антон Фёдоров и Матрона Кузьмина.
person("andrej_gavrilovich",
       mention("r1:Дмитриевы Горы/556-106-360/1817/birth/m66/father", "andrej_gavriilovich"),
       mention("r1:Дмитриевы Горы/556-106-390/1819/birth/m3/father", "andrej_gavriilovich"))

# ai: По книгам Ефим Флорович, жена Прасковья Ивановна. Погребение 1872 года («Ефим Фёдоров, 25
# ai: лет») с ним не сведено. В 1876 году (мужская № 47) крестил у сестры Татьяны Флоровны, она у
# ai: него — в 1869 и 1879 годах.
person("efim_fedorovich",
       mention("r1:Дмитриевы Горы/590-5-34/1869/birth/f75/father", "efim_florovich"),
       mention("r1:Дмитриевы Горы/590-5-45/1872/birth/m9/father", "efim_florovich"),
       mention("r1:Дмитриевы Горы/590-12-195/1875/birth/f17/father", "efim_florovich"),
       mention("r1:Дмитриевы Горы/590-12-195/1876/birth/m47/godfather", "efim_florovich"),
       mention("r1:Дмитриевы Горы/590-12-195/1876/birth/f54/father", "efim_florovich"),
       mention("r1:Дмитриевы Горы/590-12-195/1879/birth/f11/father", "efim_florovich"),
       name=Name(aliases=["Федорович"]))

person("elizaveta_makarovna",
       mention("r1:Дмитриевы Горы/556-106-524/1830/marriage/17/bride", "elizaveta_makarovna"),
       mention("r1:Дмитриевы Горы/556-106-611/1837/birth/m31/mother", "elizaveta_ivanovna"),
       mention("r1:Дмитриевы Горы/556-106-689/1842/birth/f1/mother", "elizaveta_makarovna"),
       name=Name(patronymic="Макаровна", aliases=["Ивановна"]))

# ai: Отчество в двух записях разное: «Васильев» в 1820 году (мужская № 3) и «Семёнов» в 1822-м (№
# ai: 47), и оба прочитаны уверенно. Записи сведены только по жене: Дарья Андреева за 1815–1830 годы
# ai: названа матерью лишь в них. Отождествление вероятное, не доказанное.
person("grigorij_vasilevich",
       mention("r1:Дмитриевы Горы/556-106-405/1820/birth/m3/father", "grigorij_vasilevich"),
       mention("r1:Дмитриевы Горы/556-106-428/1822/birth/m47/father", "grigorij_semenovich"),
       name=Name(aliases=["Семенович"]))

# ai: Жена Григория; она и есть единственная связь двух его записей.
person("darja_andreevna_grigorija",
       mention("r1:Дмитриевы Горы/556-106-405/1820/birth/m3/mother", "darja_andreevna"),
       mention("r1:Дмитриевы Горы/556-106-428/1822/birth/m47/mother", "darja_andreevna"))

# ai: Жена Харитона Фокича; отчество пишут «Саввична», а однажды «Савельевна».
person("marina_savvichna",
       mention("r1:Дмитриевы Горы/590-12-195/1871/birth/m1/mother", "marina_savvichna"),
       mention("r1:Дмитриевы Горы/590-12-195/1874/birth/m44/mother", "marina_savvichna"),
       mention("r1:Дмитриевы Горы/590-12-195/1876/birth/f71/mother", "marina_savelevna"),
       name=Name(aliases=["Савельевна"]))

# ai: Жених 1876 года (№ 22) и отец Иосифа (1892, мужская № 16); отчество в обеих записях «Акиллин»,
# ai: от Акилы, жена Стефанида Епифановна.
person("semen__akimmin",
       mention("r1:Дмитриевы Горы/590-12-195/1876/marriage/22/groom", "semen_akilich"),
       mention("r1:Дмитриевы Горы/590-12-197/1892/birth/m16/father", "semen_akilich"))

# ai: Старший из двух Фок Фёдоровых, жена Саломея Петровна: отцом он назван уже в 1804 году, а
# ai: младший венчался первым браком в 1820-м. «Фотий» и «Фока» — одно лицо: у обоих сын Прокопий и
# ai: та же жена. Пять раз крестил детей Антона Фёдорова.
person("foka_fedorovich_1806",
       mention("r1:Дмитриевы Горы/556-107-91/1804/birth/f37/father", "fotij_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-208/1806/birth/m26/father", "foka_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-267/1810/birth/m1/father", "foka_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-267/1810/marriage/9/witness1", "foka_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-297/1812/birth/f45/father", "fotij_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-309/1813/death/m23/relative1", "fotij_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-334/1815/birth/f8/godfather", "fotij_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-359/1816/birth/f62/godfather", "fotij_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-360/1817/birth/m7/father", "fotij_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-378/1818/marriage/12/witness1", "foka_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-378/1818/birth/m72/godfather", "fotij_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-428/1822/marriage/14/witness2", "fotij_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-437/1823/birth/f66/godfather", "fotij_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-511/1829/birth/m40/godfather", "fotij_fedorovich"),
       name=Name(aliases=["Фока"]))

# ai: Младший из двух Фок Фёдоровых, сын Фёдора Харитонова и Феодоры Антоновой, родился около 1801
# ai: года; с 27.08.1820 (№ 1) женат на Марье Семёновой, «оба первым браком», умер в 1847 году.
# ai: Старший тёзка, муж Саломеи Петровны, был отцом уже в 1804 году: ему и отданы поручительства
# ai: 1810, 1818 и 1822 (№ 14) годов. Записи 1834 (мужская № 8) и 1842 (мужская № 28) годов — о
# ai: третьем, кононовском Фоке, муже Анны Ульяновой.
person("foka_fedorovich_1820",
       mention("r1:Дмитриевы Горы/556-111-214/1805/household/60/member5", "fotij_fedorovich"),
       mention("r1:Дмитриевы Горы/556-111-232/1810/household/55/member8", "foka"),
       mention("r1:Дмитриевы Горы/556-107-131/1815/household/52/member4", "fotij"),
       mention("r1:Дмитриевы Горы/301-5-366/1816/household/45/member5", "foka_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-360/1817/birth/m28/godfather", "foka_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-360/1817/birth/m56/godfather", "foka_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-405/1820/marriage/1/groom", "foka"),
       mention("r1:Дмитриевы Горы/556-106-416/1821/marriage/15/witness1", "foka_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-416/1821/birth/f55/godfather", "foka_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-428/1822/birth/m34/father", "foka_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-428/1822/death/m21/relative1", "foka_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-428/1822/birth/m61/godfather", "foka_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-437/1823/birth/m41/father", "foka_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-437/1823/death/m12/relative1", "foka_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-453/1824/birth/f58/godfather", "foka_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-487/1827/birth/f30/father", "foka_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-500/1828/death/f20/relative1", "foka_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-511/1829/birth/f22/father", "foka_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-511/1829/death/f23/relative1", "foka_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-524/1830/marriage/4/witness1", "foka_fedorovich"),
       mention("r1:Дмитриевы Горы/301-5-485/1834/household/49/member16", "foka_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-572/1834/birth/m12/father", "foka_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-611/1837/birth/f6/father", "foka_fedorovich"),
       mention("r1:Дмитриевы Горы/556-107-246/1838/household/19/member89", "foka_fedorovich"),
       mention("r1:Дмитриевы Горы/301-5-629/1850/household/45/member23", "foka_fedorovich"),
       mention("r1:Дмитриевы Горы/301-5-784/1858/household/42/member-1", "foka"))

# ai: Жена Игнатия Фёдорова, брата Фоки; венчаны в 1817 году. К росписи 1855 года умерла.
person("evdokija_ivanovna_1817",
       mention("r1:Дмитриевы Горы/556-106-360/1817/marriage/2/bride", "evdokija_ivanovna"),
       mention("r1:Дмитриевы Горы/556-106-360/1817/birth/m56/mother", "evdokija_ivanovna"),
       mention("r1:Дмитриевы Горы/556-106-428/1822/birth/m18/mother", "evdokija_ivanovna"),
       mention("r1:Дмитриевы Горы/556-106-453/1824/birth/m21/mother", "evdokija_ivanovna"),
       mention("r1:Дмитриевы Горы/556-106-511/1829/birth/m42/mother", "evdokija_ivanovna"),
       mention("r1:Дмитриевы Горы/556-106-557/1833/birth/m17/mother", "evdokija_ivanovna"),
       mention("r1:Дмитриевы Горы/301-5-485/1834/household/49/member11", "evdokija"),
       mention("r1:Дмитриевы Горы/556-107-246/1838/household/20/member106", "evdokija_ivanovna"),
       mention("r1:Дмитриевы Горы/301-5-629/1850/household/45/member17", "evdokija_ivanovna"))

person("ekaterina_kuzminichna",
       mention("r1:Дмитриевы Горы/556-106-360/1817/birth/m66/mother", "ekaterina_kuzminichna"),
       mention("r1:Дмитриевы Горы/556-106-390/1819/birth/m3/mother", "ekaterina_kuzminichna"))

person("marija_ivanovna_1830",
       mention("r1:Дмитриевы Горы/556-106-524/1830/marriage/13/bride", "marija_ivanovna"),
       mention("r1:Дмитриевы Горы/556-106-572/1834/birth/f29/mother", "marija_ivanovna"),
       mention("r1:Дмитриевы Горы/556-106-634/1839/birth/m41/mother", "marija_ivanovna"))

# ai: Жена Фоки Семёнова из Кононова. В записи 1874 года (мужская № 15) муж Марьи Ивановой назван
# ai: «Фока Иванов»; та ли это чета, не доказано, и запись с ними не сведена.
person("marija_ivanovna_1859",
       mention("r1:Дмитриевы Горы/590-5-4/1859/birth/m27/mother", "marija_ivanovna"),
       mention("r1:Дмитриевы Горы/590-12-195/1877/birth/m30/mother", "marija_ivanovna"))

# ai: Из казённой деревни Кононово, муж Марьи Ивановой: отец Трифиллия (1859, мужская № 27) и
# ai: Стефана (1877, мужская № 30). «Фока Иванов» 1874 года (мужская № 15) с той же женой не сведён:
# ai: отчество другое. Возможно, он сын Семёна Андреева, родившийся 22.07.1836 (мужская № 42), но
# ai: это не доказано.
person("foka_semenovich_1859",
       mention("r1:Дмитриевы Горы/590-5-4/1859/birth/m27/father", "foka_semenovich"),
       mention("r1:Дмитриевы Горы/590-12-195/1877/birth/m30/father", "foka_semenovich"))

# ai: Одна женщина в двух браках: 20.04.1859 (№ 9), восемнадцати лет, выдана за Данила Александрова,
# ai: а 15.04.1873 (№ 4) «вдова, вторым браком», 32 лет. Данил погребён в 1872 году.
# ai: В росписи 1855 года (двор 15) ей 14½ лет, при отце Меркурии и брате Николае; они же, «Меркурій
# ai: Савельевъ» и «Николай Меркурьевъ», поручились за неё в 1859-м.
person("evdokija_merkurievna",
       mention("r1:Дмитриевы Горы/556-111-681/1855/household/15/member169", "evdokija_merkurievna"),
       mention("r1:Дмитриевы Горы/590-5-4/1859/marriage/9/bride", "evdokija_merkurievna"),
       mention("r1:Дмитриевы Горы/590-12-195/1871/birth/f75/mother", "evdokija_merkurievna"),
       mention("r1:Дмитриевы Горы/590-12-195/1873/marriage/4/bride", "evdokija_merkurievna"),
       mention("r1:Дмитриевы Горы/590-12-195/1874/birth/f20/mother", "evdokija_merkurievna"),
       mention("r1:Дмитриевы Горы/590-12-195/1876/birth/m70/mother", "evdokija_merkurievna"),
       mention("r1:Дмитриевы Горы/590-12-195/1879/birth/m75/mother", "evdokija_merkurievna"))

# ai: Из Кононова, жена Анастасия Андреевна; венчан в 1874 году восемнадцати лет, первым браком.
person("vasilij_fokich_1874",
       mention("r1:Дмитриевы Горы/590-12-195/1874/marriage/1/groom", "vasilij_fokich"),
       mention("r1:Дмитриевы Горы/590-12-195/1875/birth/m36/father", "vasilij_fokich"),
       mention("r1:Дмитриевы Горы/590-12-195/1877/birth/f46/father", "vasilij_fokich"),
       mention("r1:Дмитриевы Горы/590-12-195/1879/birth/m74/father", "vasilij_fokich"))

# ai: Родилась 15.01.1837, умерла 21.02.1837, «5 недель». Мать в обеих записях вдова: Константин
# ai: Кононов умер до рождения дочери.
person("marija_konstantinovna_1837",
       mention("r1:Дмитриевы Горы/556-106-611/1837/birth/f4/child", "marija_konstantinovna"),
       mention("r1:Дмитриевы Горы/556-106-611/1837/death/f5/deceased", "marija"))

# ai: Дочь Алексея Фокина: родилась 28.08.1874, умерла 2.11.1875.
person("marfa_alekseevna_kekeva_1874",
       mention("r1:Дмитриевы Горы/590-12-195/1874/birth/f50/child", "marfa_alekseevna"),
       mention("r1:Дмитриевы Горы/590-12-195/1875/death/f49/deceased", "marfa_alekseevna"))

person("anton_alekseevich_kekev_1877",
       mention("r1:Дмитриевы Горы/590-12-195/1877/birth/m27/child", "anton_alekseevich"),
       mention("r1:Дмитриевы Горы/590-12-195/1877/death/m25/deceased", "anton_alekseevich"))

# ai: Венчан первым браком с девицей Анной Васильевой 10.11.1837 (№ 22); их сын Николай родился в
# ai: 1859 году (мужская № 3). Второй Фёдор Петров того же села венчан в 1834 году (№ 7) с Марфой
# ai: Павловой.
person("fedor_petrovich_1837",
       mention("r1:Дмитриевы Горы/556-106-611/1837/marriage/22/groom", "fedor_petrovich"),
       mention("r1:Дмитриевы Горы/590-5-4/1859/birth/m3/father", "fedor_petrovich"))

person("anna_vasilevna_1837",
       mention("r1:Дмитриевы Горы/556-106-611/1837/marriage/22/bride", "anna_vasilevna"),
       mention("r1:Дмитриевы Горы/590-5-4/1859/birth/m3/mother", "anna_vasilevna"))

# ai: Старший Фёдор Игнатьев, жена Улита Васильева; дочери Екатерина (1830, женская № 65) и Ульяния
# ai: (1834, женская № 38). Его тёзка, сын Игната Фёдорова, родился только в 1833 году. Не сведены,
# ai: потому что общее у них только имя: отец Дарьи, погребённой в 1839 году (женская № 34), и
# ai: поручитель на свадьбе 1834 года (№ 4).
person("fedor_ignatievich_1830",
       mention("r1:Дмитриевы Горы/556-106-524/1830/birth/f65/father", "fedor_ignatievich"),
       mention("r1:Дмитриевы Горы/556-106-572/1834/birth/f38/father", "fedor_ignatievich"))

person("iulitta_vasilevna_1830",
       mention("r1:Дмитриевы Горы/556-106-524/1830/birth/f65/mother", "iulitta_vasilevna"),
       mention("r1:Дмитриевы Горы/556-106-572/1834/birth/f38/mother", "iulitta_vasilevna"))

# ai: Из Кононова, родился около 1860 года. Ещё «крестьянским сыном» трижды крестит в июне 1876 года
# ai: (мужские № 36 и 37, женская № 43) и в 1877-м (женская № 46); жених 1879 года (№ 2), «18 лет 2½
# ai: месяца».
person("grigorij_fokich_1860",
       mention("r1:Дмитриевы Горы/590-12-195/1876/birth/m36/godfather", "grigorij_fokich"),
       mention("r1:Дмитриевы Горы/590-12-195/1876/birth/m37/godfather", "grigorij_fokich"),
       mention("r1:Дмитриевы Горы/590-12-195/1876/birth/f43/godfather", "grigorij_fokich"),
       mention("r1:Дмитриевы Горы/590-12-195/1877/birth/f46/godfather", "grigorij_fokich"),
       mention("r1:Дмитриевы Горы/590-12-195/1879/marriage/2/groom", "grigorij_fokich"))

# ai: Дочь Игнатия Фёдорова и Евдокии Тимофеевой: родилась 14.09.1878 (женская № 52), умерла
# ai: 23.09.1881 (женская № 54), «3» года.
person("nadezhda_ignatievna_1878",
       mention("r1:Дмитриевы Горы/590-12-195/1878/birth/f52/child", "nadezhda_ignatievna"),
       mention("r1:Дмитриевы Горы/590-12-196/1881/death/f54/deceased", "nadezhda_ignatievna"))

# ai: Дочь Игнатия Фёдорова и Евдокии Тимофеевой: родилась 29.10.1882 (женская № 62), умерла
# ai: 6.08.1883 (женская № 38), «Митрона», 9½ месяцев.
person("matrona_ignatievna_1882",
       mention("r1:Дмитриевы Горы/590-12-196/1882/birth/f62/child", "matrona_ignatievna"),
       mention("r1:Дмитриевы Горы/590-12-196/1883/death/f38/deceased", "matrona_ignatievna"))

# ai: Близнец Григория, сын Анания Ефимова и Надежды Фокиной: родился 17.11.1876 (мужская № 73),
# ai: умер 5.12.1876 (мужская № 49), «2 недели».
person("aleksej_ananievich_1876",
       mention("r1:Дмитриевы Горы/590-12-195/1876/birth/m73/child", "aleksej_ananievich"),
       mention("r1:Дмитриевы Горы/590-12-195/1876/death/m49/deceased", "aleksej_ananievich"))

person("vasilij_rodionovich",
       mention("r1:Дмитриевы Горы/556-106-378/1818/birth/m33/father", "vasilij_rodionovich"),
       mention("r1:Дмитриевы Горы/556-106-476/1826/birth/m34/father", "vasilij_rodionovich"))

person("vasilij_timofeevich",
       mention("r1:Дмитриевы Горы/556-106-453/1824/marriage/23/groom", "vasilij_timofeevich"),
       mention("r1:Дмитриевы Горы/556-106-476/1826/death/f34/relative1", "vasilij_timofeevich"))

person("emeljan_alekseevich",
       mention("r1:Дмитриевы Горы/556-106-557/1833/marriage/8/groom", "emeljan_alekseevich"),
       mention("r1:Дмитриевы Горы/556-106-611/1837/death/f23/relative1", "emeljan_alekseevich"))

# ai: Жена Семёна Акиловича; в обеих записях, 1876 и 1892 годов, «Стефанида Епифанова».
person("stepanida_stepanovna_akimmina",
       mention("r1:Дмитриевы Горы/590-12-195/1876/marriage/22/bride", "stepanida_epifanovna"),
       mention("r1:Дмитриевы Горы/590-12-197/1892/birth/m16/mother", "stepanida_epifanovna"))

# ai: Глава двора, родился около 1761 года, умер в 1810-м; жена Феодора Антонова. В ревизии 1782
# ai: года ему 21 год. Первенец Алексей родился в 1780-м (№ 6), за ним Григорий, Авдотья, Антон,
# ai: Игнатий и Фока. Фёдор Харитонов 1874 года (мужская № 44) — младенец, другой человек.
person("fedor_haritonovich_1761",
       mention("r1:Дмитриевы Горы/556-106-34/1780/birth/m6/father", "fedor_haritonovich"),
       mention("r1:Дмитриевы Горы/301-5-137 А/1782/household/_1/member11", "fedor_haritonovich"),
       mention("r1:Дмитриевы Горы/556-109-6/1785/household/51/member6", "fedor"),
       mention("r1:Дмитриевы Горы/556-106-145/1799/birth/m15/godfather", "fedor_haritonovich"),
       mention("r1:Дмитриевы Горы/556-111-194/1800/birth/m43/godfather", "fedor_haritonovich"),
       mention("r1:Дмитриевы Горы/556-106-181/1803/birth/f16/godfather", "fedor_haritonovich"),
       mention("r1:Дмитриевы Горы/556-111-214/1805/household/60/member1", "fedor_haritonovich"),
       mention("r1:Дмитриевы Горы/556-106-228/1807/birth/m25/godfather", "fedor_haritonovich"),
       mention("r1:Дмитриевы Горы/556-106-228/1807/marriage/5/witness2", "fedor_haritonovich"),
       mention("r1:Дмитриевы Горы/556-106-229/1808/marriage/10/relative1", "fedor_haritonovich"),
       mention("r1:Дмитриевы Горы/556-106-246/1809/birth/m10/godfather", "fedor_haritonovich"),
       mention("r1:Дмитриевы Горы/556-106-246/1809/marriage/9/witness2", "fedor_haritonovich"),
       mention("r1:Дмитриевы Горы/556-111-232/1810/household/55/member9", "fedor_haritonovich"),
       mention("r1:Дмитриевы Горы/556-106-267/1810/death/m4/deceased", "fedor_haritonovich"),
       mention("r1:Дмитриевы Горы/556-106-267/1810/marriage/9/relative1", "fedor_haritonovich"),
       mention("r1:Дмитриевы Горы/556-107-131/1815/household/52/member8", "fedor_haritonovich"),
       mention("r1:Дмитриевы Горы/301-5-366/1816/household/45/member2", "fedor_haritonovich"),
       implied("r1:Дмитриевы Горы/301-5-629/1850/household/45", "head", "anton_fedorovich"),
       mention("r1:Дмитриевы Горы/301-5-784/1858/household/42/member-3", "fedor"))

# ai: Родился около 1769 года; в 1812 году (№ 70) восприемник, «московской мещанин».
person("tihon_haritonovich_1769",
       mention("r1:Дмитриевы Горы/301-5-137 А/1782/household/_1/member13", "tihon_haritonovich"),
       mention("r1:Дмитриевы Горы/556-106-297/1812/birth/f70/godfather", "tihon_haritonovich"))

# ai: Родилась около 1772 года, жена Акима Евдокимова, мать Феодосьи (1804 № 15) и Мартына (1807 №
# ai: 28). Дарья Харитонова, мать в записях 1833 и 1836 годов, — другого поколения.
person("darja_haritonovna_1772",
       mention("r1:Дмитриевы Горы/301-5-137 А/1782/household/_1/member14", "darja_haritonovna"),
       mention("r1:Дмитриевы Горы/556-107-91/1804/birth/f15/mother", "darja_haritonovna"),
       mention("r1:Дмитриевы Горы/556-106-228/1807/birth/m28/mother", "darja_haritonovna"))

person("iakim_evdokimovich",
       mention("r1:Дмитриевы Горы/556-107-91/1804/birth/f15/father", "iakim_evdokimovich"),
       mention("r1:Дмитриевы Горы/556-106-228/1807/birth/m28/father", "iakim_evdokimovich"))

# ai: Жена, с 1810 года вдова Фёдора Харитонова. Родилась около 1759 года: на это указывают ревизия
# ai: 1782 года, росписи 1785–1838 годов и «80» лет при погребении в 1839-м. Ревизии 1816 и 1834
# ai: годов убавляют ей лет семь.
person("feodora_antonovna_1760",
       mention("r1:Дмитриевы Горы/301-5-137 А/1782/household/_1/member18", "feodora_antonovna"),
       mention("r1:Дмитриевы Горы/556-109-6/1785/household/51/member9", "feodora_antonovna"),
       mention("r1:Дмитриевы Горы/556-111-214/1805/household/60/member2", "feodora_antonovna"),
       mention("r1:Дмитриевы Горы/556-111-232/1810/household/55/member5", "feodora_antonovna"),
       mention("r1:Дмитриевы Горы/556-107-131/1815/household/52/member1", "feodora_antonovna"),
       mention("r1:Дмитриевы Горы/301-5-366/1816/household/45/member7", "feodora_antonovna"),
       mention("r1:Дмитриевы Горы/556-106-360/1817/marriage/2/relative1", "feodora_antonovna"),
       mention("r1:Дмитриевы Горы/556-106-405/1820/marriage/1/relative1", "feodora_antonovna"),
       mention("r1:Дмитриевы Горы/556-106-437/1823/birth/m41/godmother", "feodora_antonovna"),
       mention("r1:Дмитриевы Горы/556-106-453/1824/birth/f51/godmother", "feodora_antonovna"),
       mention("r1:Дмитриевы Горы/556-106-511/1829/birth/m42/godmother", "feodora_antonovna"),
       mention("r1:Дмитриевы Горы/301-5-485/1834/household/49/member2", "feodora_antonovna"),
       mention("r1:Дмитриевы Горы/556-107-246/1838/household/19/member100", "feodora_antonovna"),
       mention("r1:Дмитриевы Горы/556-106-634/1839/death/f10/deceased", "feodora_antonovna"),
       reject=[Reject(Birth(Date(1759, 5, circa=True)))])

# ai: Родился 3.07.1806 (№ 26), отец «Фока»; умер 16.11.1813 (№ 23), «8 лет», отец «Фотий».
person("prokopij_fotievich_1806",
       mention("r1:Дмитриевы Горы/556-106-208/1806/birth/m26/child", "prokopij_fokich"),
       mention("r1:Дмитриевы Горы/556-106-309/1813/death/m23/deceased", "prokopij_fotievich"),
       name=Name(patronymic="Фотиевич", aliases=["Фокич"]))

# ai: Родился 24.06.1822 (№ 34), умер 9.07.1822 (№ 21).
person("ivan_fokich_1822",
       mention("r1:Дмитриевы Горы/556-106-428/1822/birth/m34/child", "ivan_fokich"),
       mention("r1:Дмитриевы Горы/556-106-428/1822/death/m21/deceased", "ivan_fokich"))

# ai: Родился 19.06.1823 (№ 41), умер 3.08.1823 (№ 12), «2 месяца».
person("matvej_fokich_1823",
       mention("r1:Дмитриевы Горы/556-106-437/1823/birth/m41/child", "matvej_fokich"),
       mention("r1:Дмитриевы Горы/556-106-437/1823/death/m12/deceased", "matvej_fokich"))

# ai: Родилась 10.06.1827 (№ 30), умерла 24.06.1828 (№ 20). В записи о смерти ей «6 месяцев», но она
# ai: прожила год и две недели: ошибся писец.
person("anna_fokichna_1827",
       mention("r1:Дмитриевы Горы/556-106-487/1827/birth/f30/child", "anna_fokichna"),
       mention("r1:Дмитриевы Горы/556-106-500/1828/death/f20/deceased", "anna_fokichna"))

# ai: Родилась 1.06.1829 (№ 22), умерла 6.08.1829 (№ 23), «2 месяца».
person("akilina_fokichna_1829",
       mention("r1:Дмитриевы Горы/556-106-511/1829/birth/f22/child", "akilina_fokichna"),
       mention("r1:Дмитриевы Горы/556-106-511/1829/death/f23/deceased", "akilina_fokichna"))

# ai: Сын солдата Павла Фокина: родился 24.12.1872 (мужская № 68), умер 8.01.1873 (мужская № 3),
# ai: двух недель.
person("vasilij_pavlovich_1872",
       mention("r1:Дмитриевы Горы/590-5-45/1872/birth/m68/child", "vasilij_pavlovich"),
       mention("r1:Дмитриевы Горы/590-12-195/1873/death/m3/deceased", "vasilij_pavlovich"))

# ai: Отец Варвары (1797 № 32) и Сильвестра (1809 № 90), муж Ксении Кондратьевой. Семёнов Васильевых
# ai: в селе было двое; что Варвара — его дочь, показывает исповедная роспись 1810 года.
person("semen_vasilevich_1779",
       mention("r1:Дмитриевы Горы/556-106-132/1797/birth/f32/father", "semen_vasilevich"),
       mention("r1:Дмитриевы Горы/556-106-246/1809/birth/m90/father", "semen_vasilevich"),
       mention("r1:Дмитриевы Горы/556-111-232/1810/household/51/member1", "semen_vasilevich"),
       mention("r1:Дмитриевы Горы/556-107-131/1815/household/50/member1", "semen_vasilevich"),
       mention("r1:Дмитриевы Горы/301-5-366/1816/household/38/member1", "semen_vasilevich"))

person("ksenija_kondratevna_1779",
       mention("r1:Дмитриевы Горы/556-106-246/1809/birth/m90/mother", "ksenija_kondratevna"),
       mention("r1:Дмитриевы Горы/556-111-232/1810/household/51/member4", "ksenija_kondratevna"),
       mention("r1:Дмитриевы Горы/556-107-131/1815/household/50/member2", "ksenija_kondratevna"),
       mention("r1:Дмитриевы Горы/301-5-366/1816/household/38/member5", "ksenija"))

# ai: Родился 30.12.1809 (№ 90).
person("silvestr_semenovich_1809",
       mention("r1:Дмитриевы Горы/556-106-246/1809/birth/m90/child", "silvestr_semenovich"),
       mention("r1:Дмитриевы Горы/556-107-131/1815/household/50/member3", "silvestr_semenovich"),
       mention("r1:Дмитриевы Горы/301-5-366/1816/household/38/member2", "silvestr_semenovich"))

# ai: Отец Семёна, Петра и Ивана; сказка 1816 года его не называет, имя известно из отчества
# ai: сыновей.
person("vasilij_rs38_1816",
       implied("r1:Дмитриевы Горы/556-111-232/1810/household/51", "head", "semen_vasilevich"),
       implied("r1:Дмитриевы Горы/556-107-131/1815/household/50", "head", "semen_vasilevich"),
       implied("r1:Дмитриевы Горы/301-5-366/1816/household/38", "head", "semen_vasilevich"),
       fixed=[Name(given="Василий")])

# ai: Отец Фёдора и Василия Харитоновых; умер между ревизией 1782 года и росписью 1785-го, где его
# ai: жена Марфа Гаврилова уже вдова.
person("hariton_petrovich_1742",
       mention("r1:Дмитриевы Горы/301-5-137 А/1782/household/_1/member9", "hariton_petrovich"),
       mention("r1:Дмитриевы Горы/556-109-6/1785/household/51/member12", "hariton_petrovich"),
       implied("r1:Дмитриевы Горы/556-111-214/1805/household/60", "head", "fedor_haritonovich"))

# ai: Дочь Антона Фёдорова: родилась 21.01.1815 (№ 8), умерла 28.02.1819 (№ 3), «5 лет». Ей было
# ai: четыре года, но другой Ксении у Антона нет: ревизия 1816 года называет двух дочерей, Анну и
# ai: Аксинью.
person("ksenija_antonovna_1815",
       mention("r1:Дмитриевы Горы/556-106-334/1815/birth/f8/child", "ksenija_antonovna"),
       mention("r1:Дмитриевы Горы/301-5-366/1816/household/45/member10", "ksenija_antonovna"),
       mention("r1:Дмитриевы Горы/556-106-390/1819/death/f3/deceased", "ksenija_antonovna"))

# ai: Дочь Антона Фёдорова и Елены Васильевой: родилась 11.11.1816 (№ 62), умерла 14.08.1818 (№ 13),
# ai: «2» года.
person("stepanida_antonovna_1816",
       mention("r1:Дмитриевы Горы/556-106-359/1816/birth/f62/child", "stepanida_antonovna"),
       mention("r1:Дмитриевы Горы/556-106-378/1818/death/f13/deceased", "stepanida_antonovna"))

# ai: Дочь Антона Фёдорова и Елены Васильевой: родилась 15.03.1828 (№ 20), умерла 25.01.1829 (№ 3),
# ai: «10 месяцев».
person("darja_antonovna_1828",
       mention("r1:Дмитриевы Горы/556-106-500/1828/birth/f20/child", "darja_antonovna"),
       mention("r1:Дмитриевы Горы/556-106-511/1829/death/f3/deceased", "darja_antonovna"))

# ai: Сын Василия Харитонова от первой жены: родился 30.09.1800 (№ 45), умер 9.10.1806 (№ 23), «6
# ai: лет».
person("grigorij_vasilevich_1800",
       mention("r1:Дмитриевы Горы/556-111-194/1800/birth/m45/child", "grigorij_vasilevich"),
       mention("r1:Дмитриевы Горы/556-111-214/1805/household/60/member9", "grigorij_vasilevich"),
       mention("r1:Дмитриевы Горы/556-106-208/1806/death/m23/deceased", "grigorij_vasilevich"))

# ai: Дважды восприемник у Фотия Фёдорова и Саломеи Петровой: Анна (1804 № 37) и Прокопий (1806 №
# ai: 26).
person("pamfil_ivanovich",
       mention("r1:Дмитриевы Горы/556-107-91/1804/birth/f37/godfather", "pamfil_ivanovich"),
       mention("r1:Дмитриевы Горы/556-106-208/1806/birth/m26/godfather", "pamfil_ivanovich"))

# ai: Родилась 4.12.1797 (№ 32), умерла 11.03.1814 девицей, «16 лет». Дочь Семёна Васильева и Ксении
# ai: Кондратьевой: так её называет исповедная роспись 1810 года.
person("varvara_semenovna_1797",
       mention("r1:Дмитриевы Горы/556-106-132/1797/birth/f32/child", "varvara_semenovna"),
       mention("r1:Дмитриевы Горы/556-111-232/1810/household/51/member5", "varvara_semenovna"),
       mention("r1:Дмитриевы Горы/556-106-321/1814/death/f3/deceased", "varvara_semenovna"))

# ai: Брат Семёна и Петра Васильевых: в росписи 1810 года ему 26 лет. Сказка 1816 года его уже не
# ai: называет, он известен в ней только по отчеству сына, Нестора Иванова.
person("ivan_vasilevich_1784",
       mention("r1:Дмитриевы Горы/556-111-232/1810/household/51/member2", "ivan_vasilevich"),
       mention("r1:Дмитриевы Горы/301-5-366/1816/household/38/member9", "ivan"))

# ai: Родился около 1807 года, умер в 1813-м.
person("nestor_ivanovich_1807",
       mention("r1:Дмитриевы Горы/556-111-232/1810/household/51/member8", "nestor_ivanovich"),
       mention("r1:Дмитриевы Горы/301-5-366/1816/household/38/member4", "nestor_ivanovich"))

person("petr_vasilevich_1794",
       mention("r1:Дмитриевы Горы/556-111-232/1810/household/51/member3", "petr_vasilevich"),
       mention("r1:Дмитриевы Горы/556-107-131/1815/household/50/member5", "petr_vasilevich"),
       mention("r1:Дмитриевы Горы/301-5-366/1816/household/38/member3", "petr_vasilevich"))

# ai: Жена Петра Васильева; отчество известно из исповедной росписи 1815 года.
person("marija_terentevna_1794",
       mention("r1:Дмитриевы Горы/556-107-131/1815/household/50/member6", "marija_terentevna"),
       mention("r1:Дмитриевы Горы/301-5-366/1816/household/38/member7", "marija"))

# ai: Дочь Семёна Васильева, родилась около 1801 года. Возможно, она и есть Марья Семёнова, вышедшая
# ai: в 1820 году за Фоку Фёдорова, но, кроме имени, отчества и близкого возраста, их ничто не
# ai: связывает, и записи не сведены.
person("marija_semenovna_1801",
       mention("r1:Дмитриевы Горы/556-111-232/1810/household/51/member6", "marija_semenovna"),
       mention("r1:Дмитриевы Горы/556-107-131/1815/household/50/member4", "marija_semenovna"),
       mention("r1:Дмитриевы Горы/301-5-366/1816/household/38/member6", "marija_semenovna"))

# ai: Сын Василия Харитонова и Авдотьи Арефьевой, родился 8.11.1807 (№ 62).
person("rodion_vasilevich_1807",
       mention("r1:Дмитриевы Горы/556-106-228/1807/birth/m62/child", "rodion_vasilevich"),
       mention("r1:Дмитриевы Горы/556-111-232/1810/household/55/member3", "rodion_vasilevich"))

# ai: Родился около 1749 года. Отец Иосифа, жениха 1807 года (№ 5): в росписи 1810 года Иосиф с
# ai: женой Анной Тимофеевой живут в его дворе.
person("rodion_kondratevich_1749",
       mention("r1:Дмитриевы Горы/556-106-228/1807/marriage/5/relative1", "rodion_kondratevich"),
       mention("r1:Дмитриевы Горы/556-106-246/1809/marriage/9/witness3", "rodion_kondratevich"),
       mention("r1:Дмитриевы Горы/556-111-232/1810/household/56/member1", "rodion_kondratevich"),
       mention("r1:Дмитриевы Горы/556-107-131/1815/household/53/member1", "rodion_kondratevich"))

# ai: Жена Родиона Кондратьева. Возраст в росписях расходится: 53 года в 1810-м и 65 в 1815-м.
person("evdokija_petrovna_1755",
       mention("r1:Дмитриевы Горы/556-111-232/1810/household/56/member2", "evdokija_petrovna"),
       mention("r1:Дмитриевы Горы/556-107-131/1815/household/53/member2", "evdokija_petrovna"))

# ai: Родился около 1779 года; поручитель 1808 года, «Иуда Иродионов», — он же.
person("iuda_rodionovich_1779",
       mention("r1:Дмитриевы Горы/556-106-229/1808/marriage/10/witness2", "iuda_irodionovich"),
       mention("r1:Дмитриевы Горы/556-111-232/1810/household/56/member3", "iuda_rodionovich"),
       mention("r1:Дмитриевы Горы/556-107-131/1815/household/53/member3", "iuda_rodionovich"),
       name=Name(patronymic="Родионович", aliases=["Иродионович"]))

person("melanija_petrovna_1779",
       mention("r1:Дмитриевы Горы/556-111-232/1810/household/56/member6", "melanija_petrovna"),
       mention("r1:Дмитриевы Горы/556-107-131/1815/household/53/member6", "melanija_petrovna"))

person("afanasij_iudich_1805",
       mention("r1:Дмитриевы Горы/556-111-232/1810/household/56/member7", "afanasij_iudich"),
       mention("r1:Дмитриевы Горы/556-107-131/1815/household/53/member9", "afanasij_iudich"))

person("anna_iudichna_1807",
       mention("r1:Дмитриевы Горы/556-111-232/1810/household/56/member8", "anna_iudichna"),
       mention("r1:Дмитриевы Горы/556-107-131/1815/household/53/member10", "anna_iudichna"))

# ai: Жених 24.04.1807 (№ 5); родился около 1791 года.
person("iosif_rodionovich_1791",
       mention("r1:Дмитриевы Горы/556-106-228/1807/marriage/5/groom", "iosif_rodionovich"),
       mention("r1:Дмитриевы Горы/556-111-232/1810/household/56/member4", "iosif_rodionovich"),
       mention("r1:Дмитриевы Горы/556-107-131/1815/household/53/member4", "iosif_rodionovich"))

# ai: Жена Иосифа Родионова, невеста 1807 года (№ 5).
person("anna_timofeevna_1791",
       mention("r1:Дмитриевы Горы/556-106-228/1807/marriage/5/bride", "anna_timofeevna"),
       mention("r1:Дмитриевы Горы/556-111-232/1810/household/56/member9", "anna_timofeevna"),
       mention("r1:Дмитриевы Горы/556-107-131/1815/household/53/member7", "anna_timofeevna"))

person("petr_rodionovich_1795",
       mention("r1:Дмитриевы Горы/556-111-232/1810/household/56/member5", "petr_rodionovich"),
       mention("r1:Дмитриевы Горы/556-107-131/1815/household/53/member5", "petr_rodionovich"))

# ai: Сын Трофима Родионова и Ефимии Харитоновой, родился 11.02.1803 (№ 9).
person("fedor_trofimovich_1803",
       mention("r1:Дмитриевы Горы/556-106-181/1803/birth/m9/child", "fedor_trofimovich"),
       mention("r1:Дмитриевы Горы/556-111-232/1810/household/56/member11", "fedor"),
       mention("r1:Дмитриевы Горы/556-107-131/1815/household/53/member12", "fedor"))

# ai: Дочь Трофима Родионова, родилась около 1800 года. Восприемница 1815–1816 годов, «Евдокия
# ai: Трофимова», может быть ею, но не сведена.
person("evdokija_trofimovna_1800",
       mention("r1:Дмитриевы Горы/556-111-232/1810/household/56/member12", "evdokija"),
       mention("r1:Дмитриевы Горы/556-107-131/1815/household/53/member13", "evdokija"))

# ai: Сын Антона Фёдорова, родился 2.11.1818 (№ 72); в 1838 году уже женат, в 1840-м отдан в
# ai: рекруты.
person("iosif_antonovich_1818",
       mention("r1:Дмитриевы Горы/556-106-378/1818/birth/m72/child", "iosif_antonovich"),
       mention("r1:Дмитриевы Горы/301-5-485/1834/household/49/member6", "iosif_antonovich"),
       mention("r1:Дмитриевы Горы/556-107-246/1838/household/19/member90", "iosif_antonovich"),
       mention("r1:Дмитриевы Горы/301-5-629/1850/household/45/member3", "iosif_antonovich"),
       mention("r1:Дмитриевы Горы/556-111-681/1855/household/21/member-1", "iosif"),
       mention("r1:Дмитриевы Горы/301-5-784/1858/household/42/member-2", "iosif"))

# ai: Дочь Антона Фёдорова, родилась 6.10.1823 (№ 66). Девицей крестила в 1842 году (мужская № 35)
# ai: вместе с дядей Игнатием.
person("praskovja_antonovna_1823",
       mention("r1:Дмитриевы Горы/556-106-437/1823/birth/f66/child", "praskovja_antonovna"),
       mention("r1:Дмитриевы Горы/301-5-485/1834/household/49/member5", "praskovja_antonovna"),
       mention("r1:Дмитриевы Горы/556-107-246/1838/household/19/member102", "praskovja_antonovna"),
       mention("r1:Дмитриевы Горы/556-106-689/1842/birth/m35/godmother", "praskovja_antonovna"))

# ai: Сын Игнатия Фёдорова, родился 13.08.1829 (№ 42); крестила бабка Феодора Антонова.
person("flor_ignatievich_1829",
       mention("r1:Дмитриевы Горы/556-106-511/1829/birth/m42/child", "flor_ignatievich"),
       mention("r1:Дмитриевы Горы/301-5-485/1834/household/49/member14", "flor_ignatievich"),
       mention("r1:Дмитриевы Горы/556-107-246/1838/household/20/member96", "flor_ignatievich"),
       mention("r1:Дмитриевы Горы/301-5-629/1850/household/45/member18", "flor_ignatievich"),
       mention("r1:Дмитриевы Горы/556-111-681/1855/household/23/member114", "flor_ignatievich"),
       mention("r1:Дмитриевы Горы/301-5-784/1858/household/42/member19", "flor_ignatievich"))

# ai: Дочь Василия Харитонова от первой жены, родилась около 1791 года; незамужняя, в росписи 1838
# ai: года «слепая девка». Братьям Фёдоровым двоюродная сестра; жила в их дворе, и писец ревизии
# ai: 1834 года дал ей их отчество. Дважды крестила вместе с Фокой Фёдоровым (1817 № 28 и 1821 № 55)
# ai: и у Антона в 1826 году (№ 50). Замужняя «Татьяна Фёдорова» 1818–1824 годов — другая.
person("tatjana_vasilevna_1791",
       mention("r1:Дмитриевы Горы/556-111-214/1805/household/60/member10", "tatjana_vasilevna"),
       mention("r1:Дмитриевы Горы/556-111-232/1810/household/55/member4", "tatjana_vasilevna"),
       mention("r1:Дмитриевы Горы/556-107-131/1815/household/52/member5", "tatjana_vasilevna"),
       mention("r1:Дмитриевы Горы/301-5-366/1816/household/45/member6", "tatjana_vasilevna"),
       mention("r1:Дмитриевы Горы/556-106-360/1817/birth/m28/godmother", "tatjana_vasilevna"),
       mention("r1:Дмитриевы Горы/556-106-416/1821/birth/f55/godmother", "tatjana_vasilevna"),
       mention("r1:Дмитриевы Горы/556-106-476/1826/birth/m50/godmother", "tatjana_vasilevna"),
       mention("r1:Дмитриевы Горы/301-5-485/1834/household/49/member3", "tatjana_fedorovna"),
       mention("r1:Дмитриевы Горы/556-107-246/1838/household/20/member109", "tatjana_vasilevna"),
       reject=[Reject(Name(patronymic="Федоровна"))])

# ai: Родилась 6.06.1842 (женская № 10), умерла 6.12.1842 (женская № 52), «полугоду»: дочь «после
# ai: умершего крестьянина Илариона Яковлева».
person("akilina_ilarionovna_1842",
       mention("r1:Дмитриевы Горы/556-106-689/1842/birth/f10/child", "akilina_ilarionovna"),
       mention("r1:Дмитриевы Горы/556-106-689/1842/death/f52/deceased", "akilina_ilarionovna"))

# ai: Отец Акилины (рождение 1842, женская № 10); умер 5.09.1842 (мужская № 34), 27 лет, «от
# ai: опухоли». Вдова Марья Степанова, вышедшая замуж в том же году (№ 23), не сведена с его женой:
# ai: запись брака не называет первого мужа.
person("ilarion_jakovlevich_1815",
       mention("r1:Дмитриевы Горы/556-106-689/1842/birth/f10/father", "ilarion_jakovlevich"),
       mention("r1:Дмитриевы Горы/556-106-689/1842/death/m34/deceased", "ilarion_jakovlevich"),
       mention("r1:Дмитриевы Горы/556-106-689/1842/death/f52/relative1", "ilarion_jakovlevich"))

# ai: Дочь Игнатия Фёдорова, в ревизии 1834 года ей 7 лет. Девицей крестила в 1842 году (мужская №
# ai: 2) вместе с отцом у сестры Ефимии.
person("ekaterina_ignatievna_1827",
       mention("r1:Дмитриевы Горы/301-5-485/1834/household/49/member13", "ekaterina_ignatievna"),
       mention("r1:Дмитриевы Горы/556-107-246/1838/household/20/member108", "ekaterina_ignatievna"),
       mention("r1:Дмитриевы Горы/556-106-689/1842/birth/m2/godmother", "ekaterina_ignatievna"))

# ai: Старшая дочь Игнатия Фёдорова, в ревизии 1834 года ей 14 лет. В 1842 году — жена Алексея
# ai: Артемьева, мать Евфимия (мужская № 2): крестят её отец и сестра Екатерина.
person("efimija_ignatievna_1820",
       mention("r1:Дмитриевы Горы/301-5-485/1834/household/49/member12", "efimija_ignatievna"),
       mention("r1:Дмитриевы Горы/556-106-572/1834/birth/m12/godmother", "efimija_ignatievna"),
       mention("r1:Дмитриевы Горы/556-107-246/1838/household/20/member107", "efimija_ignatievna"),
       mention("r1:Дмитриевы Горы/556-106-689/1842/birth/m2/mother", "efimija_ignatievna"))

# ai: Отец Феодоры (рождение 1834, женская № 32) и невесты Софьи (1842 № 12); жена Акилина
# ai: Терентьева.
person("andrej_denisovich",
       mention("r1:Дмитриевы Горы/556-106-572/1834/birth/f32/father", "andrej_denisovich"),
       mention("r1:Дмитриевы Горы/556-106-689/1842/marriage/12/relative1", "andrej_denisovich"))

# ai: Трижды крестила у Степана Кузьмина и Екатерины Спиридоновой: в 1833 (мужская № 12), 1837
# ai: (мужская № 6) и 1842 годах (мужская № 20). В 1836 году (мужская № 65) крестила вместе с самим
# ai: Степаном у солдатки Марины Кузьминой. По отчеству — вероятно, сестра Екатерины.
person("marina_spiridonovna",
       mention("r1:Дмитриевы Горы/556-106-557/1833/birth/m12/godmother", "marina_spiridonovna"),
       mention("r1:Дмитриевы Горы/556-106-599/1836/birth/m65/godmother", "marina_spiridonovna"),
       mention("r1:Дмитриевы Горы/556-106-611/1837/birth/m6/godmother", "marina_spiridonovna"),
       mention("r1:Дмитриевы Горы/556-106-689/1842/birth/m20/godmother", "marina_spiridonovna"))

# ai: Из Кононова, родился около 1802 года, умер 15.03.1872 (мужская № 14), «70» лет; жена Параскева
# ai: Иванова.
person("foka_mitrofanovich_1802",
       mention("r1:Дмитриевы Горы/556-106-689/1842/birth/m19/father", "foka_mitrofanovich"),
       mention("r1:Дмитриевы Горы/556-111-681/1855/household/195/member764", "foka_mitrofanovich"),
       mention("r1:Дмитриевы Горы/590-5-45/1872/death/m14/deceased", "foka_mitrofanovich"))

person("ekaterina_ivanovna_1830",
       mention("r1:Дмитриевы Горы/301-5-629/1850/household/45/member19", "ekaterina_ivanovna"),
       mention("r1:Дмитриевы Горы/556-111-681/1855/household/23/member196", "ekaterina_ivanovna"),
       mention("r1:Дмитриевы Горы/301-5-784/1858/household/42/member20", "ekaterina_ivanovna"))

person("vasilij_florovich_1849",
       mention("r1:Дмитриевы Горы/301-5-629/1850/household/45/member20", "vasilij_florovich"),
       mention("r1:Дмитриевы Горы/556-111-681/1855/household/23/member117", "vasilij_florovich"),
       mention("r1:Дмитриевы Горы/301-5-784/1858/household/42/member21", "vasilij_florovich"))

person("vasilij_ignatievich_1839",
       mention("r1:Дмитриевы Горы/301-5-629/1850/household/45/member22", "vasilij_ignatievich"),
       mention("r1:Дмитриевы Горы/556-111-681/1855/household/23/member116", "vasilij_ignatievich"),
       mention("r1:Дмитриевы Горы/301-5-784/1858/household/42/member26", "vasilij_ignatievich"))

person("praskovja_ivanovna_1805",
       mention("r1:Дмитриевы Горы/556-106-689/1842/birth/m19/mother", "praskovja_ivanovna"),
       mention("r1:Дмитриевы Горы/556-111-681/1855/household/195/member841", "praskovja_ivanovna"))

# ai: Сын Флора Игнатьева, родился в 1851 году. С «Иваном Флоровым» 1872 года не сведён: Флоров в
# ai: селе два рода.
person("ivan_florovich_1851",
       mention("r1:Дмитриевы Горы/556-111-681/1855/household/23/member118", "ivan_florovich"),
       mention("r1:Дмитриевы Горы/301-5-784/1858/household/42/member22", "ivan_florovich"))

# ai: Сестра Ксении; в ревизии 1858 года ей 13 лет, при матери, солдатке Матрёне Михайловой. Трижды
# ai: крестила у Ксении и Алексея Фокина: в 1872 году (мужская № 1) вместе с братом Иваном, в 1877-м
# ai: (мужская № 27) и 1878-м (мужская № 39), уже вдовой, — с Василием Флоровым.
person("anna_emeljanovna_1844",
       mention("r1:Дмитриевы Горы/301-5-629/1850/household/44/member12", "anna_emeljanovna"),
       mention("r1:Дмитриевы Горы/301-5-784/1858/household/41/member13", "anna_emeljanovna"),
       mention("r1:Дмитриевы Горы/590-5-45/1872/birth/m1/godmother", "anna_emeljanovna"),
       mention("r1:Дмитриевы Горы/590-12-195/1877/birth/m27/godmother", "anna_emeljanovna"),
       mention("r1:Дмитриевы Горы/590-12-195/1878/birth/m39/godmother", "anna_emeljanovna"))

# ai: Венчан с Еленой Павловой 20.07.1830 (№ 16), оба первым браком; один из поручителей — Пётр
# ai: Максимов, но братом он не назван, и среди сыновей Максима Ефремова в росписи 1838 года его
# ai: нет. В ревизии 1858 года «Максима Ефремова другой сын Тихон», 43 лет.
person("tihon_maksimovich_1814",
       mention("r1:Дмитриевы Горы/556-106-524/1830/marriage/16/groom", "tihon_maksimovich"),
       mention("r1:Дмитриевы Горы/556-107-246/1838/household/53/member232", "tihon_maksimovich"),
       mention("r1:Дмитриевы Горы/301-5-784/1858/household/21/member6", "tihon_maksimovich"))

person("elena_pavlovna_1814",
       mention("r1:Дмитриевы Горы/556-106-524/1830/marriage/16/bride", "elena_pavlovna"),
       mention("r1:Дмитриевы Горы/556-107-246/1838/household/53/member247", "elena_pavlovna"),
       mention("r1:Дмитриевы Горы/301-5-784/1858/household/21/member12", "elena_pavlovna"))

# ai: Сын Игнатия Фёдорова: в росписи 1838 года ему 2 года, погребён в 1842-м (мужская № 38), «6»
# ai: лет.
person("stepan_ignatievich_1836",
       mention("r1:Дмитриевы Горы/556-107-246/1838/household/20/member98", "stepan_ignatievich"),
       mention("r1:Дмитриевы Горы/556-106-689/1842/death/m38/deceased", "stepan_ignatievich"))

# ai: Умер в 1851 году. В росписи 1838 года ему 60 лет, в девятой ревизии 66.
person("maksim_efremovich_1780",
       mention("r1:Дмитриевы Горы/556-106-390/1819/birth/f42/father", "maksim_efremovich"),
       mention("r1:Дмитриевы Горы/556-107-246/1838/household/53/member230", "maksim_efremovich"),
       mention("r1:Дмитриевы Горы/301-5-784/1858/household/21/member1", "maksim_efremovich"))

person("marija_filippovna_1783",
       mention("r1:Дмитриевы Горы/556-106-390/1819/birth/f42/mother", "marija_filippovna"),
       mention("r1:Дмитриевы Горы/556-107-246/1838/household/53/member242", "marija_filippovna"))

# ai: Дочь Максима Ефремова, родилась 12.10.1819 (№ 42); 02.04.1839 (№ 8) венчана с Никитой
# ai: Фёдоровым, поручитель — брат Тихон. Ефимия Максимова, венчанная в том же году с Михаилом
# ai: Матвеевым (№ 25), — другая.
person("efimija_maksimovna_1819",
       mention("r1:Дмитриевы Горы/556-106-390/1819/birth/f42/child", "efimija_maksimovna"),
       mention("r1:Дмитриевы Горы/556-107-246/1838/household/53/member243", "efimija_maksimovna"),
       mention("r1:Дмитриевы Горы/556-106-634/1839/marriage/8/bride", "efimija_maksimovna"))

# ai: Порфирий, он же Перфил, сын Максима Ефремова; венчан в 1827 году (№ 6). Дети в ревизии 1858
# ai: года те же, что в метриках названы Порфирьевыми.
person("porfirij_maksimovich_1811",
       mention("r1:Дмитриевы Горы/556-106-487/1827/marriage/6/groom", "porfirij_maksimovich"),
       mention("r1:Дмитриевы Горы/556-107-246/1838/household/53/member231", "porfirij_maksimovich"),
       mention("r1:Дмитриевы Горы/556-106-689/1842/birth/f1/godfather", "porfirij_maksimovich"),
       mention("r1:Дмитриевы Горы/301-5-784/1858/household/21/member2", "perfil_maksimovich"))

person("anisja_semenovna_1811",
       mention("r1:Дмитриевы Горы/556-106-487/1827/marriage/6/bride", "anisja_semenovna"),
       mention("r1:Дмитриевы Горы/556-107-246/1838/household/53/member245", "anisja_semenovna"),
       mention("r1:Дмитриевы Горы/301-5-784/1858/household/21/member10", "anisja_semenovna"))

# ai: Дочь Максима Ефремова. В росписи 1838 года «после беглого Марка Васильева жена», при ней
# ai: незаконнорождённый сын Платон; в ревизии 1858 года «вдова», 50 лет.
person("marina_maksimovna_1807",
       mention("r1:Дмитриевы Горы/556-107-246/1838/household/53/member248", "marina_maksimovna"),
       mention("r1:Дмитриевы Горы/301-5-784/1858/household/21/member9", "marina_maksimovna"))

# ai: Сын Порфирия. В 1872 году — рядовой в отпуску, жена Ненила Васильева; у их сына Симеона
# ai: (мужская № 19) крёстный — Павел Фокин, муж сестры Ивана Акилины.
person("ivan_porfirevich_1844",
       mention("r1:Дмитриевы Горы/301-5-784/1858/household/21/member3", "ivan_perfilovich"),
       mention("r1:Дмитриевы Горы/590-5-45/1872/birth/m19/father", "ivan_porfirevich"),
       name=Name(aliases=["Перфилович"]))

# ai: Сын Порфирия; в 1872 году (мужская № 68) крестил у сестры Акилины.
person("makar_porfirevich_1847",
       mention("r1:Дмитриевы Горы/301-5-784/1858/household/21/member4", "makar_perfilovich"),
       mention("r1:Дмитриевы Горы/590-5-45/1872/birth/m68/godfather", "makar_porfirevich"),
       name=Name(aliases=["Перфилович"]))

# ai: Дочь Порфирия; в 1872 году (мужская № 19) крестила у брата Ивана.
person("anastasija_porfirevna_1852",
       mention("r1:Дмитриевы Горы/301-5-784/1858/household/21/member11", "anastasija_perfilovna"),
       mention("r1:Дмитриевы Горы/590-5-45/1872/birth/m19/godmother", "anastasija_porfirevna"),
       name=Name(aliases=["Перфиловна"]))

# ai: Из Кононова, сын Фёдора Мартынова, родился около 1815 года. Не путать с сельским Фокой
# ai: Фёдоровым, который умер в 1847 году. Жёны: Анна Ульянова, мать Харитона (рождение 1842,
# ai: мужская № 28), и Матрона Степанова, названная при нём в росписи 1855 года и матерью Марьи в
# ai: 1874-м (женская № 12).
person("foka_fedorovich_1815",
       mention("r1:Дмитриевы Горы/556-106-572/1834/birth/m8/godfather", "foka_fedorovich"),
       mention("r1:Дмитриевы Горы/556-106-689/1842/birth/m28/father", "foka_fedorovich"),
       mention("r1:Дмитриевы Горы/556-111-681/1855/household/200/member787", "foka_fedorovich"),
       mention("r1:Дмитриевы Горы/590-12-195/1874/birth/f12/father", "foka_fedorovich"))

# ai: Вторая жена Фоки Фёдорова из Кононова; в росписи 1855 года ей 19 лет.
person("matrona_stepanovna_1836",
       mention("r1:Дмитриевы Горы/556-111-681/1855/household/200/member868", "matrona_stepanovna"),
       mention("r1:Дмитриевы Горы/590-12-195/1874/birth/f12/mother", "matrona_stepanovna"))

# ai: Первая жена Фоки Фёдорова из Кононова, мать Харитона; к росписи 1855 года её уже нет.
person("anna_julianovna_1842",
       mention("r1:Дмитриевы Горы/556-106-689/1842/birth/m28/mother", "anna_julianovna"),
       mention("r1:Дмитриевы Горы/556-111-681/1855/household/200/member-1", "anna_julianovna"))

# ai: Сын Сильвестра Алексеева и Феодосии Фокиной: родился 21.06.1874 (мужская № 52), умер
# ai: 27.07.1874 (мужская № 23), «5 недель».
person("pavel_silvestrovich_1874",
       mention("r1:Дмитриевы Горы/590-12-195/1874/birth/m52/child", "pavel_silvestrovich"),
       mention("r1:Дмитриевы Горы/590-12-195/1874/death/m23/deceased", "pavel_silvestrovich"))

# ai: Сын Максима Карпова и Анны Васильевой: родился 7.12.1874 (мужская № 91), умер 12.12.1874
# ai: (мужская № 52).
person("spiridon_maksimovich_1874",
       mention("r1:Дмитриевы Горы/590-12-195/1874/birth/m91/child", "spiridon_maksimovich"),
       mention("r1:Дмитриевы Горы/590-12-195/1874/death/m52/deceased", "spiridon_maksimovich"))

# ai: Дочь солдата Павла Фокина; девицей крестила у него самого (1874, женская № 20) и у его брата
# ai: Алексея (женская № 50). «Мария Павлова, крестьянская жёнка» 1876 года (мужская № 70) не
# ai: сведена.
person("marija_pavlovna_1874",
       mention("r1:Дмитриевы Горы/590-12-195/1874/birth/f20/godmother", "marija_pavlovna"),
       mention("r1:Дмитриевы Горы/590-12-195/1874/birth/f50/godmother", "marija_pavlovna"))

# ai: Дочь Романа Андреева и Агафьи Прокопьевой: родилась 26.11.1873 (женская № 60), умерла
# ai: 26.09.1875 (женская № 38), «1 год 10 месяцев».
person("varvara_romanovna_1873",
       mention("r1:Дмитриевы Горы/590-12-195/1873/birth/f60/child", "varvara_romanovna"),
       mention("r1:Дмитриевы Горы/590-12-195/1875/death/f38/deceased", "varvara_romanovna"))

# ai: Муж Домники Прохоровой: отец в записи 22.02.1875 (женская № 12) и поручитель по невесте
# ai: 3.10.1875 (№ 17), на венчании её сестры Ксении с Филиппом Фокиным.
person("gavriil_ionich_1875",
       mention("r1:Дмитриевы Горы/590-12-195/1875/birth/f12/father", "gavriil_ionich"),
       mention("r1:Дмитриевы Горы/590-12-195/1875/marriage/17/witness4", "gavriil_ionovich"),
       name=Name(aliases=["Ионович"]))

# ai: Жена Петра Васильева, мать Андрея (рождение 1876, мужская № 47), где крестит Ефим Флоров; сама
# ai: крестила у него в 1869 (женская № 75) и 1879 (женская № 11) годах.
person("tatjana_florovna",
       mention("r1:Дмитриевы Горы/590-5-34/1869/birth/f75/godmother", "tatjana_florovna"),
       mention("r1:Дмитриевы Горы/590-12-195/1876/birth/m47/mother", "tatjana_florovna"),
       mention("r1:Дмитриевы Горы/590-12-195/1879/birth/f11/godmother", "tatjana_florovna"))

# ai: Жена Гавриила Ионина, мать Марины (рождение 1875, женская № 12); в 1879 году (женская № 68)
# ai: крестила у сестры Ксении, жены Филиппа Фокина.
person("domnika_prohorovna",
       mention("r1:Дмитриевы Горы/590-12-195/1875/birth/f12/mother", "domnika_prohorovna"),
       mention("r1:Дмитриевы Горы/590-12-195/1879/birth/f68/godmother", "domnika_prohorovna"))

# ai: Из Нижней Вереи; 26.01.1879 (№ 2), 17 лет, вышла за кононовского Григория Фокина, а 9.12.1879
# ai: (мужская № 74) крестила у Василия Фокина.
person("anastasija_aleksandrovna_1861",
       mention("r1:Дмитриевы Горы/590-12-195/1879/marriage/2/bride", "anastasija_aleksandrovna"),
       mention("r1:Дмитриевы Горы/590-12-195/1879/birth/m74/godmother", "anastasija_aleksandrovna"))

# ai: Кононовский «крестьянский сын», трижды при тамошних Фокиных: крестил у Харитона 4.06.1874
# ai: (мужская № 44) и у Василия 9.12.1879 (мужская № 74), поручитель по жениху у Григория
# ai: 26.01.1879 (№ 2).
person("emeljan_afanasievich",
       mention("r1:Дмитриевы Горы/590-12-195/1874/birth/m44/godfather", "emeljan_afanasievich"),
       mention("r1:Дмитриевы Горы/590-12-195/1879/marriage/2/witness2", "emeljan_afanasievich"),
       mention("r1:Дмитриевы Горы/590-12-195/1879/birth/m74/godfather", "emeljan_afanasievich"))

# ai: Девицей трижды крестила у Алексея Фокина и Ксении Емельяновой: Анисия (1880, женская № 68),
# ai: Василий (1883, мужская № 11), Пётр (1885, мужская № 24). Родство не сказано. Евдокия Алексеева
# ai: 1884 года (мужская № 76), у Андрея Иванова Кекева, не сведена: двор другой.
person("evdokija_alekseevna_1880",
       mention("r1:Дмитриевы Горы/590-12-196/1880/birth/f68/godmother", "evdokija_alekseevna"),
       mention("r1:Дмитриевы Горы/590-12-196/1883/birth/m11/godmother", "evdokija_alekseevna"),
       mention("r1:Дмитриевы Горы/590-12-196/1885/birth/m24/godmother", "evdokija_alekseevna"))

# ai: Девицей дважды крестила у Максима Карпова и Анны Васильевой: Агафья (1878, женская № 10) и
# ai: Пелагея (1880, женская № 28). Родство не сказано.
person("anastasija_maksimovna_1878",
       mention("r1:Дмитриевы Горы/590-12-195/1878/birth/f10/godmother", "anastasija_maksimovna"),
       mention("r1:Дмитриевы Горы/590-12-196/1880/birth/f28/godmother", "anastasija_maksimovna"))

# ai: Жена, к 1785 году вдова Симиона Петрова: «Матрёна Савельева», 49 лет, в ревизии 1782 года и
# ai: «вдова Матрена Савинова», 66 лет, в росписи 1785-го. Возрасты расходятся на 14 лет; записи
# ai: связывает сын Григорий.
person("matrona_savelevna_1733",
       mention("r1:Дмитриевы Горы/301-5-137 А/1782/household/_1/member4", "matrona_savelevna"),
       mention("r1:Дмитриевы Горы/556-109-6/1785/household/51/member1", "matrona_savinovna"),
       name=Name(aliases=["Савиновна"]))

# ai: Сын Симиона и Матрёны.
person("grigorij_semenovich_1769",
       mention("r1:Дмитриевы Горы/301-5-137 А/1782/household/_1/member8", "grigorij_semenovich"),
       mention("r1:Дмитриевы Горы/556-109-6/1785/household/51/member2", "grigorij_semenovich"))

# ai: Жена Харитона Петрова. Возрасты расходятся: 46 лет в ревизии 1782 года и 41 в росписи 1785-го;
# ai: ревизский, видимо, завышен, младшей дочери тогда был год.
person("marfa_gavriilovna",
       mention("r1:Дмитриевы Горы/301-5-137 А/1782/household/_1/member10", "marfa_gavriilovna"),
       mention("r1:Дмитриевы Горы/556-109-6/1785/household/51/member5", "marfa_gavriilovna"))

person("grigorij_fedorovich_1781",
       mention("r1:Дмитриевы Горы/301-5-137 А/1782/household/_1/member19", "grigorij_fedorovich"),
       mention("r1:Дмитриевы Горы/556-109-6/1785/household/51/member10", "grigorij_fedorovich"))

# ai: Первая жена Василия Харитонова, мать Григория и старшей Татьяны; умерла до 1803 года, в
# ai: метриках не названа.
person("ksenija_nikiforovna_1764",
       mention("r1:Дмитриевы Горы/301-5-137 А/1782/household/_1/member20", "ksenija_nikiforovna"),
       mention("r1:Дмитриевы Горы/556-109-6/1785/household/51/member11", "ksenija_nikiforovna"),
       mention("r1:Дмитриевы Горы/556-111-214/1805/household/60/member12", "ksenija_nikiforovna"),
       mention("r1:Дмитриевы Горы/556-111-232/1810/household/55/member10", "ksenija_nikiforovna"))

# ai: Дочь Василия Харитонова и Авдотьи Арефьевой, родилась 5.01.1804 (№ 1); к росписи 1810 года её
# ai: уже нет. Старшая Татьяна того же двора — от первой жены.
person("tatjana_vasilevna_1804",
       mention("r1:Дмитриевы Горы/556-107-91/1804/birth/f1/child", "tatjana_vasilevna"),
       mention("r1:Дмитриевы Горы/556-111-214/1805/household/60/member11", "tatjana_vasilevna"))

# ai: Вдова: 49 лет в ревизии 1782 года и 63 в росписи 1785-го. Возрасты расходятся на 11 лет, но
# ai: сын, сноха и внук те же.
person("ekaterina_markovna_1733",
       mention("r1:Дмитриевы Горы/301-5-137 А/1782/household/_b/member1", "ekaterina_markovna"),
       mention("r1:Дмитриевы Горы/556-109-6/1785/household/65/member1", "ekaterina_markovna"))

person("dmitrij_savelevich_1755",
       mention("r1:Дмитриевы Горы/301-5-137 А/1782/household/_b/member2", "dmitrij_savelevich"),
       mention("r1:Дмитриевы Горы/556-109-6/1785/household/65/member2", "dmitrij_savelevich"))

person("agafja_markovna_1749",
       mention("r1:Дмитриевы Горы/301-5-137 А/1782/household/_b/member5", "agafja_markovna"),
       mention("r1:Дмитриевы Горы/556-109-6/1785/household/65/member3", "agafja_markovna"))

# ai: Родился около 1776–1777 годов, умер в 1828-м. Отец Тимофея, Емельяна и Осипа; ревизия 1834
# ai: года (семья 48) называет семью вместе, в ревизии 1858 года (двор 41) это двор Осипа Ефремова.
person("efrem_dmitrievich_1776",
       mention("r1:Дмитриевы Горы/301-5-137 А/1782/household/_b/member6", "efrem_dmitrievich"),
       mention("r1:Дмитриевы Горы/556-109-6/1785/household/65/member4", "efrem_dmitrievich"),
       mention("r1:Дмитриевы Горы/556-106-145/1798/birth/m6/father", "efrem_dmitrievich"),
       mention("r1:Дмитриевы Горы/301-5-485/1834/household/48/member1", "efrem_dmitrievich"),
       implied("r1:Дмитриевы Горы/301-5-629/1850/household/44", "head", "timofej_efremovich"),
       implied("r1:Дмитриевы Горы/301-5-784/1858/household/41", "head", "iosif_efremovich"))

# ai: Старший сын Ефрема Дмитриева, родился 21.02.1798 (№ 6), умер в 1844 году; отец Трофима, Якова
# ai: и Ефима. В ревизии 1858 года (двор 41) они записаны при дяде Осипе, Трофим — уже выбывшим:
# ai: отдан в рекруты в 1852 году.
person("timofej_efremovich_1798",
       mention("r1:Дмитриевы Горы/556-106-145/1798/birth/m6/child", "timofej_efremovich"),
       mention("r1:Дмитриевы Горы/301-5-485/1834/household/48/member2", "timofej_efremovich"),
       mention("r1:Дмитриевы Горы/301-5-629/1850/household/44/member1", "timofej_efremovich"),
       mention("r1:Дмитриевы Горы/301-5-784/1858/household/41/member-1", "timofej"))

# ai: Из Кононова. В росписях 1810 и 1815 годов это один и тот же двор, но во второй уже нет брата
# ai: Мины с женой.
person("leontij_semenovich_1768",
       mention("r1:Дмитриевы Горы/556-111-232/1810/household/135/member1", "leontij_semenovich"),
       mention("r1:Дмитриевы Горы/556-107-131/1815/household/124/member1", "leontij_semenovich"))

person("fekla_vlasovna_1775",
       mention("r1:Дмитриевы Горы/556-111-232/1810/household/135/member3", "fekla_vlasovna"),
       mention("r1:Дмитриевы Горы/556-107-131/1815/household/124/member2", "fekla_vlasovna"))

person("anton_leontievich_1794",
       mention("r1:Дмитриевы Горы/556-111-232/1810/household/135/member4", "anton_leontievich"),
       mention("r1:Дмитриевы Горы/556-107-131/1815/household/124/member3", "anton_leontievich"))

person("samuil_leontievich_1804",
       mention("r1:Дмитриевы Горы/556-111-232/1810/household/135/member5", "samuil_leontievich"),
       mention("r1:Дмитриевы Горы/556-107-131/1815/household/124/member4", "samuil_leontievich"))

person("fedor_leontievich_1807",
       mention("r1:Дмитриевы Горы/556-111-232/1810/household/135/member6", "fedor_leontievich"),
       mention("r1:Дмитриевы Горы/556-107-131/1815/household/124/member5", "fedor_leontievich"))

person("efimija_leontievna_1798",
       mention("r1:Дмитриевы Горы/556-111-232/1810/household/135/member7", "efimija_leontievna"),
       mention("r1:Дмитриевы Горы/556-107-131/1815/household/124/member6", "efimija_leontievna"))

person("ksenija_leontievna_1800",
       mention("r1:Дмитриевы Горы/556-111-232/1810/household/135/member8", "ksenija_leontievna"),
       mention("r1:Дмитриевы Горы/556-107-131/1815/household/124/member7", "ksenija_leontievna"))

# ai: Жена Антона Леонтьева из Кононова: «Васса Евдокимова», 16 лет, в росписи 1810 года и «Василиса
# ai: Евдокимова», 21 года, в росписи 1815-го.
person("vasilisa_evdokimovna_1794",
       mention("r1:Дмитриевы Горы/556-111-232/1810/household/135/member10", "vassa_evdokimovna"),
       mention("r1:Дмитриевы Горы/556-107-131/1815/household/124/member8", "vasilisa_evdokimovna"),
       name=Name(given="Василиса", aliases=["Васса"]))

person("irina_vlasovna_1763",
       mention("r1:Дмитриевы Горы/556-111-232/1810/household/135/member11", "irina_vlasovna"),
       mention("r1:Дмитриевы Горы/556-107-131/1815/household/124/member9", "irina_vlasovna"))

person("trofim_timofeevich_1829",
       mention("r1:Дмитриевы Горы/301-5-485/1834/household/48/member3", "trofim_timofeevich"),
       mention("r1:Дмитриевы Горы/301-5-629/1850/household/44/member2", "trofim_timofeevich"),
       mention("r1:Дмитриевы Горы/301-5-784/1858/household/41/member7", "trofim_timofeevich"))

person("jakov_timofeevich_1833",
       mention("r1:Дмитриевы Горы/301-5-485/1834/household/48/member4", "jakov_timofeevich"),
       mention("r1:Дмитриевы Горы/301-5-629/1850/household/44/member3", "jakov_timofeevich"),
       mention("r1:Дмитриевы Горы/301-5-784/1858/household/41/member8", "jakov_timofeevich"))

# ai: Жена Тимофея: Настасья, 34 лет, в ревизии 1834 года, и Наталья Иванова, 57 лет, сноха Осипа
# ai: Ефремова, в ревизии 1858-го. Возраст сходится, сыновья Трофим и Яков те же; ревизия 1850 года
# ai: зовёт её Настасьей.
person("nastasja_ivanovna_1800",
       mention("r1:Дмитриевы Горы/301-5-485/1834/household/48/member8", "anastasija"),
       mention("r1:Дмитриевы Горы/301-5-629/1850/household/44/member5", "anastasija_ivanovna"),
       mention("r1:Дмитриевы Горы/301-5-784/1858/household/41/member11", "natalja_ivanovna"),
       name=Name(aliases=["Наталья"]))

# ai: Сын Ефрема Дмитриева: 19 лет в ревизии 1834 года и 42 в ревизии 1858-го, с племянниками
# ai: Трофимом и Яковом.
person("iosif_efremovich_1815",
       mention("r1:Дмитриевы Горы/301-5-485/1834/household/48/member6", "iosif_efremovich"),
       mention("r1:Дмитриевы Горы/301-5-629/1850/household/44/member6", "iosif_efremovich"),
       mention("r1:Дмитриевы Горы/301-5-784/1858/household/41/member1", "iosif_efremovich"))

# ai: Сын Ефрема Дмитриева, родился около 1811 года; жених 15.02.1826 (№ 8), в 1828 году отдан в
# ai: рекруты. Жена Матрёна Михайлова в 1858 году «солдатка» в доме его брата Осипа.
person("emeljan_efremovich_1811",
       mention("r1:Дмитриевы Горы/301-5-485/1834/household/48/member5", "emeljan_efremovich"),
       mention("r1:Дмитриевы Горы/301-5-629/1850/household/44/member-1", "emeljan"),
       mention("r1:Дмитриевы Горы/556-106-476/1826/marriage/8/groom", "emeljan_efremovich"))

person("matrona_mihajlovna_1808",
       mention("r1:Дмитриевы Горы/556-106-476/1826/marriage/8/bride", "matrona_mihajlovna"),
       mention("r1:Дмитриевы Горы/556-107-246/1838/household/2/member12", "matrona_mihajlovna"),
       mention("r1:Дмитриевы Горы/301-5-629/1850/household/44/member-2", "matrona_mihajlovna"),
       mention("r1:Дмитриевы Горы/301-5-784/1858/household/41/member12", "matrona_mihajlovna"))

# ai: Сын Михаила Андреева; жена Акилина Родионова, сын Абрам (рождение 1820 № 56).
person("nikifor_mihajlovich_1800",
       mention("r1:Дмитриевы Горы/556-106-405/1820/birth/m56/father", "nikifor_mihajlovich"),
       mention("r1:Дмитриевы Горы/301-5-485/1834/household/8/member2", "nikifor_mihajlovich"),
       mention("r1:Дмитриевы Горы/556-107-246/1838/household/2/member2", "nikifor_mihajlovich"))

person("akilina_rodionovna_1804",
       mention("r1:Дмитриевы Горы/556-106-405/1820/birth/m56/mother", "akilina_rodionovna"),
       mention("r1:Дмитриевы Горы/301-5-485/1834/household/8/member10", "akilina"),
       mention("r1:Дмитриевы Горы/556-107-246/1838/household/2/member6", "akilina_irodionovna"),
       name=Name(aliases=["Иродионовна"]))

# ai: Отец Никифора, Максима, Ивана, Родиона, Матрёны, Варвары, Марфы и Натальи; в росписи 1838 года
# ai: (двор 2) вдовец.
person("mihail_andreevich_1781",
       mention("r1:Дмитриевы Горы/301-5-485/1834/household/8/member1", "mihail_andreevich"),
       mention("r1:Дмитриевы Горы/556-107-246/1838/household/2/member1", "mihail_andreevich"))

# ai: Сын Михаила Андреева; жена Лукерья Федотова.
person("ivan_mihajlovich_1805",
       mention("r1:Дмитриевы Горы/301-5-485/1834/household/8/member4", "ivan_mihajlovich"),
       mention("r1:Дмитриевы Горы/556-107-246/1838/household/2/member3", "ivan_mihajlovich"))

# ai: Жена Ивана Михайлова.
person("glikerija_fedotovna_1806",
       mention("r1:Дмитриевы Горы/301-5-485/1834/household/8/member14", "glikerija"),
       mention("r1:Дмитриевы Горы/556-107-246/1838/household/2/member8", "glikerija_fedotovna"))

# ai: Сын Михаила Андреева, «Родионъ» в ревизии 1834 года и «Иродіонъ» в росписи 1838-го; венчан
# ai: 31.01.1837 (№ 4) с Екатериной Ефимовой.
person("irodion_mihajlovich_1819",
       mention("r1:Дмитриевы Горы/301-5-485/1834/household/8/member5", "rodion_mihajlovich"),
       mention("r1:Дмитриевы Горы/556-107-246/1838/household/2/member4", "irodion_mihajlovich"))

# ai: Дочь Михаила Андреева.
person("marfa_mihajlovna_1821",
       mention("r1:Дмитриевы Горы/301-5-485/1834/household/8/member8", "marfa_mihajlovna"),
       mention("r1:Дмитриевы Горы/556-107-246/1838/household/2/member5", "marfa_mihajlovna"))

# ai: Дочь Никифора Михайлова: 1 год в ревизии 1834 года и 9 лет в росписи 1838-го, где ждали бы 4–5.
# ai: Возраст подошёл бы её сестре Екатерине (4 года в 1834-м), которой в росписи нет; сведено по имени.
person("pelageja_nikiforovna_1833",
       mention("r1:Дмитриевы Горы/301-5-485/1834/household/8/member13", "pelageja_nikiforovna"),
       mention("r1:Дмитриевы Горы/556-107-246/1838/household/2/member7", "pelageja_nikiforovna"))

# ai: Жена Осипа Ефремова.
person("praskovja_vasilevna_1815",
       mention("r1:Дмитриевы Горы/301-5-629/1850/household/44/member7", "praskovja_vasilevna"),
       mention("r1:Дмитриевы Горы/301-5-784/1858/household/41/member2", "praskovja_vasilevna"))

# ai: Сын Осипа Ефремова.
person("dmitrij_iosifovich_1839",
       mention("r1:Дмитриевы Горы/301-5-629/1850/household/44/member8", "dmitrij_iosifovich"),
       mention("r1:Дмитриевы Горы/301-5-784/1858/household/41/member3", "dmitrij_iosifovich"))

# ai: Сын Осипа Ефремова; умер в 1857 году.
person("nikon_iosifovich_1850",
       mention("r1:Дмитриевы Горы/301-5-629/1850/household/44/member9", "nikon_iosifovich"),
       mention("r1:Дмитриевы Горы/301-5-784/1858/household/41/member4", "nikon_iosifovich"))

# ai: Дочь Осипа Ефремова.
person("anna_iosifovna_1841",
       mention("r1:Дмитриевы Горы/301-5-629/1850/household/44/member10", "anna_iosifovna"),
       mention("r1:Дмитриевы Горы/301-5-784/1858/household/41/member6", "anna_iosifovna"))

# ai: Сын Тимофея Ефремова; в ревизии 1858 года — при дяде Осипе.
person("efim_timofeevich_1838",
       mention("r1:Дмитриевы Горы/301-5-629/1850/household/44/member4", "efim_timofeevich"),
       mention("r1:Дмитриевы Горы/301-5-784/1858/household/41/member10", "efim_timofeevich"))

# ai: Дочь Карпа Павлова и Анисьи Петровой.
person("matrona_karpovna_1839",
       mention("r1:Дмитриевы Горы/556-106-634/1839/birth/f31/child", "matrona_karpovna"),
       mention("r1:Дмитриевы Горы/556-111-681/1855/household/45/member278", "matrona_karpovna"))

# ai: Отец Евдокии и Николая; поручитель по дочери 20.04.1859 (№ 9). Отчество писано по-разному:
# ai: «Савельевъ» в 1859 году, а в росписи 1855-го (двор 15) отец его — Савва.
person("merkurij_savelevich_1805",
       mention("r1:Дмитриевы Горы/556-111-681/1855/household/15/member82", "merkurij_savvich"),
       mention("r1:Дмитриевы Горы/590-5-4/1859/marriage/9/witness3", "merkurij_savelevich"),
       name=Name(patronymic="Савельевич", aliases=["Саввич"]))

# ai: Сын Меркурия, брат Евдокии; поручитель по сестре 20.04.1859 (№ 9).
person("nikolaj_merkurievich_1837",
       mention("r1:Дмитриевы Горы/556-111-681/1855/household/15/member85", "nikolaj_merkurievich"),
       mention("r1:Дмитриевы Горы/590-5-4/1859/marriage/9/witness4", "nikolaj_merkurievich"))
