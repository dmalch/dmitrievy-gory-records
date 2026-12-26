# ai: Дмитриевы Горы: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

person("akilina_nikolaevna_kuzina",
       mention("r1:Дмитриевы Горы/590-12-196/1886/birth/f25/mother", "akilina_nikolaevna_kuzina"),
       mention("r1:Дмитриевы Горы/590-12-196/1888/birth/m53/mother", "akilina_nikolaevna_kuzina"))

# ai: В 1885 году крестил у Алексея Фокина Кекева (мужская № 24), своего поручителя на свадьбе 1881
# ai: года (№ 26), и у брата Николая (женская № 47) вместе с сестрой Стефанидой. Вторая жена — Елена
# ai: Дионисиева.
person("ivan_daniilovich_kuzin",
       mention("r1:Дмитриевы Горы/590-12-196/1881/marriage/26/groom", "ivan_daniilovich_kuzin"),
       mention("r1:Дмитриевы Горы/590-12-196/1884/birth/f56/father", "ivan_daniilovich_kuzin"),
       mention("r1:Дмитриевы Горы/590-12-196/1885/birth/m24/godfather", "ivan_daniilovich_kuzin"),
       mention("r1:Дмитриевы Горы/590-12-196/1885/birth/f47/godfather", "ivan_daniilovich_kuzin"),
       mention("r1:Дмитриевы Горы/590-12-196/1887/birth/m52/father", "ivan_daniilovich_kuzin"),
       mention("r1:Дмитриевы Горы/590-12-196/1888/birth/f17/godfather", "ivan_daniilovich_kuzin"),
       mention("r1:Дмитриевы Горы/590-12-196/1889/death/m14/relative1", "ivan_daniilovich_kuzin"),
       mention("r1:Дмитриевы Горы/590-12-197/1891/birth/m49/father", "ivan_daniilovich_kuzin"))

person("nikolaj_daniilovich_kuzin",
       mention("r1:Дмитриевы Горы/590-12-196/1884/marriage/22/groom", "nikolaj_daniilovich_kuzin"),
       mention("r1:Дмитриевы Горы/590-12-196/1885/birth/f47/father", "nikolaj_daniilovich_kuzin"),
       mention("r1:Дмитриевы Горы/590-12-196/1887/birth/m41/godfather", "nikolaj_daniilovich_kuzin"),
       mention("r1:Дмитриевы Горы/590-12-196/1887/birth/m63/godfather", "nikolaj_daniilovich_kuzin"),
       mention("r1:Дмитриевы Горы/590-12-196/1887/birth/m67/father", "nikolaj_daniilovich_kuzin"),
       mention("r1:Дмитриевы Горы/590-12-196/1888/birth/m54/godfather", "nikolaj_daniilovich_kuzin"))

person("varvara_pavlovna_kuzina",
       mention("r1:Дмитриевы Горы/590-12-196/1881/marriage/26/bride", "varvara_pavlovna"),
       mention("r1:Дмитриевы Горы/590-12-196/1884/birth/f56/mother", "varvara_pavlovna_kuzina"),
       mention("r1:Дмитриевы Горы/590-12-196/1887/birth/m52/mother", "varvara_pavlovna_kuzina"),
       mention("r1:Дмитриевы Горы/590-12-196/1889/death/f41/deceased", "varvara_pavlovna_kuzina"))

person("vasilij_avksentievich_kuzin",
       mention("r1:Дмитриевы Горы/590-12-196/1886/birth/f25/father", "vasilij_avksentievich_kuzin"),
       mention("r1:Дмитриевы Горы/590-12-196/1886/death/f51/relative1", "vasilij_avksentievich_kuzin"),
       mention("r1:Дмитриевы Горы/590-12-196/1887/death/f26/relative1", "vasilij_avksentievich_kuzin"),
       mention("r1:Дмитриевы Горы/590-12-196/1888/birth/m53/father", "vasilij_avksentievich_kuzin"),
       mention("r1:Дмитриевы Горы/590-12-196/1888/marriage/15/witness3", "vasilij_avksentievich_kuzin"))

person("elizaveta_vlasievna_polshikova",
       mention("r1:Дмитриевы Горы/590-12-196/1884/marriage/22/bride", "elizaveta_vlasievna_polshkova"),
       mention("r1:Дмитриевы Горы/590-12-196/1885/birth/f47/mother", "elizaveta_vlasovna_kuzina"),
       mention("r1:Дмитриевы Горы/590-12-196/1887/birth/m67/mother", "elizaveta_vlasovna_kuzina"),
       name=Name(aliases=["Власиевна"]))

# ai: Родилась 15.04.1886 (женская № 25), умерла 25.07.1886 (женская № 51); «3½» в записи о смерти —
# ai: это месяцы.
person("aleksandra_vasilevna_kuzina",
       mention("r1:Дмитриевы Горы/590-12-196/1886/birth/f25/child", "aleksandra_vasilevna_kuzina"),
       mention("r1:Дмитриевы Горы/590-12-196/1886/death/f51/deceased", "aleksandra_vasilevna"))

# ai: «Кузин, тож Кекев»: родился 18.12.1879, жених 3.10.1897, 17 лет 10 месяцев.
person("stepan_pavlovich_kuzin",
       mention("r1:Дмитриевы Горы/590-12-195/1879/birth/m75/child", "stepan_pavlovich"),
       mention("r1:Дмитриевы Горы/433-1-101/1897/household/6/member3", "stepan_pavlovich_kikev"),
       mention("r1:Дмитриевы Горы/590-12-197/1897/marriage/19/groom", "stepan_pavlovich_kuzin"),
       mention("r1:Дмитриевы Горы/590-12-198/1902/birth/m14/father", "stepan_pavlovich_kuzin"),
       mention("r1:Дмитриевы Горы/590-12-198/1909/marriage/3/witness4", "stepan_pavlovich_kuzin"),
       mention("r1:Дмитриевы Горы/590-12-198/1909/birth/m19/godfather", "stepan_pavlovich_kuzin"),
       mention("r1:Дмитриевы Горы/590-12-198/1909/death/f54/relative1", "stepan_pavlovich_kuzin"),
       mention("r1:Дмитриевы Горы/590-12-199/1911/marriage/6/witness1", "stepan_pavlovich_kuzin"),
       mention("r1:Дмитриевы Горы/card/wwi/chelovek_donesenie12318488/person", "stepan_pavlovich_kuzin"),
       name=Name(maiden="Кузин", aliases=["Кикев", "Кекев"]))

# ai: Родился 15.08.1888 (мужская № 53), отец Василий Авксентьев. Служил в 313-м Балашовском полку,
# ai: пропал без вести 26.07.1916.
person("andrej_vasilevich_kuzin",
       mention("r1:Дмитриевы Горы/590-12-196/1888/birth/m53/child", "andrej_vasilevich_kuzin"),
       mention("r1:Дмитриевы Горы/card/wwi/chelovek_donesenie14070613/person", "andrej_vasilevich_kuzin"))

# ai: Жених 1917 года (№ 5), жена Мария Николаевна Кекева; в том же году крестил у Алексея
# ai: Николаевича Кекева (женская № 21). Пропал без вести в октябре 1943 года.
person("pavel_fedorovich_kuzin",
       mention("r1:Дмитриевы Горы/590-12-199/1917/marriage/5/groom", "pavel_fedorovich_kuzin"),
       mention("r1:Дмитриевы Горы/590-12-199/1917/birth/f21/godfather", "pavel_fedorovich_kuzin"),
       mention("r1:Дмитриевы Горы/card/wwii/memorial-chelovek_dopolnitelnoe_donesenie57043917/person", "pavel_fedorovich_kuzin"))

# ai: Дважды крестил у Василия Авксентьева Кузина и Акилины Николаевой, оба раза с девицей Анной
# ai: Фёдоровой Кандрюшиной: Александру (1886, женская № 25) и Андрея (1888, мужская № 53).
person("fedor_vasilevich_kuzin",
       mention("r1:Дмитриевы Горы/590-12-196/1886/birth/f25/godfather", "fedor_vasilevich"),
       mention("r1:Дмитриевы Горы/590-12-196/1888/birth/m53/godfather", "fedor_vasilevich_kuzin"))

# ai: Венчан 2.10.1889 (№ 8) с Татьяной Емельяновной Кочетковой, а через три недели крестил её брата
# ai: Михаила (мужская № 82).
person("ivan_vasilevich_kuzin_1889",
       mention("r1:Дмитриевы Горы/590-12-196/1889/marriage/8/groom", "ivan_vasilevich_kuzin"),
       mention("r1:Дмитриевы Горы/590-12-196/1889/birth/m82/godfather", "ivan_vasilevich_kuzin"))

# ai: Девица, в 1892 году «солдатская». Крестила в 1891 году (мужская № 49) вместе со Стефаном
# ai: Васильевым Кандрюшиным, а в 1892-м (женская № 14) — его дочь Александру.
person("feodosija_pavlovna_kuzina_gp",
       mention("r1:Дмитриевы Горы/590-12-197/1891/birth/m49/godmother", "feodosija_pavlovna_kuzina"),
       mention("r1:Дмитриевы Горы/590-12-197/1892/birth/f14/godmother", "feodosija_pavlovna_kuzina"))
