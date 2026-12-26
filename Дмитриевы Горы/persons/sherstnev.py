# ai: Дмитриевы Горы: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

# ai: Родилась 12.09.1887 (женская № 60) у Емельяна Евсигнеева Шерстнева и Анны Елисеевой; невеста
# ai: 1908 года, 21 года.
person("ljubov_emeljanovna_sherstneva",
       mention("r1:Дмитриевы Горы/590-12-196/1887/birth/f60/child", "ljubov_emeljanovna_sherstneva"),
       mention("r1:Дмитриевы Горы/590-12-198/1903/birth/f20/godmother", "ljubov_emeljanovna_sherstneva"),
       mention("r1:Дмитриевы Горы/590-12-198/1908/marriage/17/bride", "ljubov_emeljanovna_sherstneva"),
       mention("r1:Дмитриевы Горы/590-12-198/1909/birth/f56/mother", "ljubov_emeljanovna_kikeva"),
       mention("r1:Дмитриевы Горы/590-12-199/1911/birth/f30/mother", "ljubov_emeljanovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-199/1914/birth/f36/mother", "ljubov_emeljanovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-199/1917/birth/f21/mother", "ljubov_emeljanovna_kekeva"),
       name=Name(aliases=["Кекева", "Кикева"]))
