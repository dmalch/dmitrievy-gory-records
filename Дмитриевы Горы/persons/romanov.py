# ai: Дмитриевы Горы: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

# ai: Поручитель по жениху на двух свадьбах 1913 года (№ 10 и 15).
person("aleksej_nikiforovich_romanov",
       mention("r1:Дмитриевы Горы/590-12-199/1913/marriage/10/witness1", "aleksej_nikiforovich_romanov"),
       mention("r1:Дмитриевы Горы/590-12-199/1913/marriage/15/witness1", "aleksej_nikiforovich_romanov"))
