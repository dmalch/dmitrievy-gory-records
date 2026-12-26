# ai: Дмитриевы Горы: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

# ai: Восприемник 1905 года (женская № 62). Гренадер 10-го Малороссийского полка, холост, пропал без
# ai: вести 23.06.1915. В списке потерь — «села Горек» Дмитриевской волости; такого села в волости
# ai: нет, и это, по-видимому, Дмитриевы Горы.
person("aleksej_ilarionovich_schegolev",
       mention("r1:Дмитриевы Горы/590-12-198/1905/birth/f62/godfather", "aleksej_ilarionovich_schegolev"),
       mention("r1:Дмитриевы Горы/card/wwi/chelovek_donesenie10017485/person", "aleksej_ilarionovich_schegolev"))

# ai: Дочь Максима Антонова, жена Илариона Иосифова Щеголева. Дважды крестила у брата Егора: Марью
# ai: (1886, женская № 43) и Евдокию (1896, женская № 41), и у племянника Ивана Михайловича —
# ai: Стефана (1892, мужская № 59).
person("ekaterina_maksimovna_schegoleva",
       mention("r1:Дмитриевы Горы/590-12-196/1886/birth/f43/godmother", "ekaterina_maksimovna"),
       mention("r1:Дмитриевы Горы/590-12-196/1890/birth/f53/mother", "ekaterina_maksimovna_schegoleva"),
       mention("r1:Дмитриевы Горы/590-12-197/1892/birth/m59/godmother", "ekaterina_maksimovna_schegoleva"),
       mention("r1:Дмитриевы Горы/590-12-197/1896/birth/f41/godmother", "ekaterina_maksimovna_schegoleva"),
       name=Name(surname="Щеголева", aliases=["Щеглева"]))
