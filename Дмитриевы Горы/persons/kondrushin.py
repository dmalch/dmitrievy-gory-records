# ai: Дмитриевы Горы: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

# ai: Восприемник 1913 года (женская № 19). Родился 13.02.1895, отец Анисим, жена Мария Николаевна.
# ai: В войну 1941–1945 годов был в плену; донесение о его гибели опровергнуто.
person("sergej_onisimovich_kondrushin",
       mention("r1:Дмитриевы Горы/590-12-199/1913/birth/f19/godfather", "sergej_onisimovich_kondrushin"),
       mention("r1:Дмитриевы Горы/card/wwii/memorial-chelovek_plen290040811/person", "sergej_onisimovich_kandrushin"),
       mention("r1:Дмитриевы Горы/card/wwii/memorial-chelovek_plen78324589/person", "sergej_onisimovich_kondrushin"),
       mention("r1:Дмитриевы Горы/card/wwii/memorial-chelovek_donesenie53393658/person", "sergej_onisimovich_kandrjushin"),
       name=Name(aliases=["Кандрюшин", "Кандрушин"]))
