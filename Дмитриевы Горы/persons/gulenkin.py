# ai: Дмитриевы Горы: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

# ai: Девица, восприемница 1895 (женская № 38) и 1896 (мужская № 74) годов у Сильвестра Алексеевича
# ai: Кекева. У него же в 1905 году (женская № 13) крестит девица Наталья Елеазарова Гуленкина; одна
# ai: это женщина или две, не установлено.
person("natalja_elizarovna_gulenkina",
       mention("r1:Дмитриевы Горы/590-12-197/1895/birth/f38/godmother", "natalja_elizarovna_gulenkina"),
       mention("r1:Дмитриевы Горы/590-12-197/1896/birth/m74/godmother", "natalja_elizarovna_gulenkina"))

# ai: Девица Наталья Елеазарова Гуленкина, восприемница 1905 года (женская № 13) у Сильвестра
# ai: Алексеевича Кекева. Та ли это Наталья Гуленкина, что крестила у него в 1895 и 1896 годах, не
# ai: установлено.
person("natalja_eleazarovna_erminkina",
       mention("r1:Дмитриевы Горы/590-12-198/1905/birth/f13/godmother", "natalja_elizarovna_gulenkina"))

# ai: Поручитель на свадьбах 1904, 1909 (№ 3) и 1913 годов.
person("prokopij_timofeevich_gulenkin",
       mention("r1:Дмитриевы Горы/590-12-198/1904/marriage/6/witness2", "prokopij_timofeevich_gulenkin"),
       mention("r1:Дмитриевы Горы/590-12-198/1904/marriage/13/witness1", "prokopij_timofeevich_gulenkin"),
       mention("r1:Дмитриевы Горы/590-12-198/1909/marriage/3/witness2", "prokopij_timofeevich_gulenkin"),
       mention("r1:Дмитриевы Горы/590-12-199/1913/marriage/10/witness2", "prokopij_timofeevich_gulenkin"),
       mention("r1:Дмитриевы Горы/590-12-199/1913/marriage/15/witness2", "prokopij_timofeevich_gulenkin"))
