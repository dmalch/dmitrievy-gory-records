# ai: Дмитриевы Горы: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

# ai: Жених 8.01.1916 (№ 1), жена Мария Игнатьевна Кекева; 21.02.1916 восприемник (женская № 9).
person("ivan_timofeevich_savin",
       mention("r1:Дмитриевы Горы/590-12-199/1916/marriage/1/groom", "ivan_timofeevich_savin"),
       mention("r1:Дмитриевы Горы/590-12-199/1916/birth/f9/godfather", "ivan_timofeevich_savin"),
       mention("r1:Дмитриевы Горы/590-12-199/1917/birth/f2/father", "ivan_timofeevich_savin"),
       mention("r1:Дмитриевы Горы/590-12-200/1919/birth/m5/father", "ivan_timofeevich_savin"),
       mention("r1:Дмитриевы Горы/590-12-200/1919/death/m25/relative1", "ivan_timofeevich_savin"))

# ai: Родился 17.01.1919 (мужская № 5), умер 8.07.1919 (мужская № 25). В записи «7 месяцев», но
# ai: прожил он около пяти с половиной: ошибка писца.
person("grigorij_ivanovich_savin_1919",
       mention("r1:Дмитриевы Горы/590-12-200/1919/birth/m5/child", "grigorij_ivanovich_savin"),
       mention("r1:Дмитриевы Горы/590-12-200/1919/death/m25/deceased", "grigorij_ivanovich_savin"))
