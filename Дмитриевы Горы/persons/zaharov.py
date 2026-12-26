# ai: Дмитриевы Горы: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

# ai: Восприемник 1910 года (мужская № 11). Служил в 205-м Шемахинском полку, холост, ранен
# ai: 17.07.1917; в списке потерь указана только волость.
person("petr_nikolaevich_zaharov",
       mention("r1:Дмитриевы Горы/590-12-198/1910/birth/m11/godfather", "petr_nikolaevich_zaharov"),
       mention("r1:Дмитриевы Горы/card/wwi/chelovek_donesenie13484876/person", "petr_nikolaevich_zaharov"))
