# ai: Дмитриевы Горы: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

# ai: Запасной солдат, жених 1914 года (№ 12), жена Мария Михайловна Кекева. Умер 4.03.1917 (мужская
# ai: № 10), 22 лет; младшая дочь родилась уже после его смерти.
person("pavel_ippolitovich_kuznetsov",
       mention("r1:Дмитриевы Горы/590-12-199/1914/marriage/12/groom", "pavel_ippolitovich_kuznetsov"),
       mention("r1:Дмитриевы Горы/590-12-199/1916/birth/f9/father", "pavel_ippolitovich_kuznetsov"),
       mention("r1:Дмитриевы Горы/590-12-199/1916/death/f16/relative1", "pavel_ippolitovich_kuznetsov"),
       mention("r1:Дмитриевы Горы/590-12-199/1917/death/m10/deceased", "pavel_ippolitovich_kuznetsov"),
       mention("r1:Дмитриевы Горы/590-12-199/1917/birth/f30/father", "pavel_ippolitovich_kuznetsov"))

person("marija_mihajlovna_kuznetsova",
       mention("r1:Дмитриевы Горы/590-12-199/1914/marriage/12/bride", "marija_mihajlovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-199/1916/birth/f9/mother", "marija_mihajlovna_kuznetsova"),
       mention("r1:Дмитриевы Горы/590-12-199/1917/birth/f2/godmother", "marija_mihajlovna_kuznetsova"),
       mention("r1:Дмитриевы Горы/590-12-199/1917/birth/f30/mother", "marija_mihajlovna_kuznetsova"))

# ai: Родилась 20.02.1916 (женская № 9), погребена 25.06.1916 (женская № 16), «3 месяца».
person("evdokija_pavlovna_kuznetsova_1916",
       mention("r1:Дмитриевы Горы/590-12-199/1916/birth/f9/child", "evdokija_pavlovna_kuznetsova"),
       mention("r1:Дмитриевы Горы/590-12-199/1916/death/f16/deceased", "evdokija_pavlovna"))
