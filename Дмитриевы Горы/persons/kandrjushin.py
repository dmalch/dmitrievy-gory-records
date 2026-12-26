# ai: Дмитриевы Горы: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

# ai: Невеста 2.10.1878 (№ 16), 18 лет 10 месяцев, и мать в 1887 году; муж Михаил Андреевич
# ai: Кандрюшин. Невеста 1888 года (№ 23), Анна Филиппова, — другая женщина: она выходит первым
# ai: браком за Михаила Фёдорова Абашина.
person("anna_maksimovna_kandrjushina",
       mention("r1:Дмитриевы Горы/590-12-195/1878/marriage/16/bride", "anna_maksimovna"),
       mention("r1:Дмитриевы Горы/590-12-196/1887/birth/m17/mother", "anna_maksimovna_kandrjushina"))

# ai: Венчан в 1878 году (№ 16), 22 лет, первым браком; отец в 1887 году (мужская № 17), жена в
# ai: обеих записях Анна Максимова.
person("mihail_andreevich_kandrjushin",
       mention("r1:Дмитриевы Горы/590-12-195/1878/marriage/16/groom", "mihail_andreevich"),
       mention("r1:Дмитриевы Горы/590-12-196/1887/birth/m17/father", "mihail_andreevich_kandrjushin"))

person("anna_fedorovna_kandrjushina",
       mention("r1:Дмитриевы Горы/590-12-196/1886/birth/f25/godmother", "anna_fedorovna"),
       mention("r1:Дмитриевы Горы/590-12-196/1888/birth/m53/godmother", "anna_fedorovna_kandrjushina"))
