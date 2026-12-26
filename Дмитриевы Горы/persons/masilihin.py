# ai: Дмитриевы Горы: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

# ai: Урождённая Маслихина, жена Стефана Павловича Кузина, невеста 1897 года, 18 лет 6 месяцев.
# ai: Вероятно, она родилась 28.01.1879 (женская № 5) у Николая Петрова и Прасковьи Максимовой:
# ai: фамилии та запись не даёт, но других Анн Николаевых в 1878–1879 годах нет.
person("anna_nikolaevna_masilihina",
       mention("r1:Дмитриевы Горы/590-12-195/1879/birth/f5/child", "anna_nikolaevna"),
       mention("r1:Дмитриевы Горы/590-12-197/1897/marriage/19/bride", "anna_nikolaevna_maslihina"),
       mention("r1:Дмитриевы Горы/590-12-198/1902/birth/m14/mother", "anna_nikolaevna_kuzina"),
       name=Name(aliases=["Кузина"]))
