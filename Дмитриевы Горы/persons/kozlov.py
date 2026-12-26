# ai: Дмитриевы Горы: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

# ai: Свидетель на свадьбе 1917 года (№ 5). Подпрапорщик 218-го Горбатовского полка, объездчик в
# ai: казённом лесу, ранен под Ловичем 14.11.1914, 36 лет.
person("ignatij_pavlovich_kozlov",
       mention("r1:Дмитриевы Горы/card/wwi/chelovek_gospital20884741/person", "ignatij_pavlovich_kozlov"),
       mention("r1:Дмитриевы Горы/590-12-199/1917/marriage/5/witness3", "ignatij_pavlovich_kozlov"))
