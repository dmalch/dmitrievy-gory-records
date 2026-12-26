# ai: Дмитриевы Горы: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

# ai: Свидетель на двух свадьбах одного дня 1908 года (№ 15 и 17). Рядовой 147-го Самарского полка,
# ai: 1881 года рождения, 15.09.1915 взят в плен под Козловом.
person("petr_varlaamovich_usov",
       mention("r1:Дмитриевы Горы/590-12-198/1908/marriage/15/witness2", "petr_varlaamovich_usov"),
       mention("r1:Дмитриевы Горы/590-12-198/1908/marriage/17/witness3", "petr_varlaamovich_usov"),
       mention("r1:Дмитриевы Горы/card/wwi/chelovek_plen30164386/person", "petr_varlaamovich_usov"),
       mention("r1:Дмитриевы Горы/card/wwi/chelovek_donesenie12322119/person", "petr_varlaamovich_usov"))
