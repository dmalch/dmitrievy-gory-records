# ai: Дмитриевы Горы: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

# ai: Поручитель 1911–1917 годов; в одной записи, 1911 года (№ 6), он «Егоров», в остальных
# ai: «Георгиев»: это одно имя.
person("stepan_georgievich_dolgov",
       mention("r1:Дмитриевы Горы/590-12-199/1911/marriage/6/witness2", "stepan_egorovich_dolgov"),
       mention("r1:Дмитриевы Горы/590-12-199/1912/marriage/6/witness4", "stepan_georgievich_dolgov"),
       mention("r1:Дмитриевы Горы/590-12-199/1912/marriage/20/witness3", "stepan_georgievich_dolgov"),
       mention("r1:Дмитриевы Горы/590-12-199/1912/marriage/24/witness3", "stepan_georgievich_dolgov"),
       mention("r1:Дмитриевы Горы/590-12-199/1913/marriage/10/witness3", "stepan_georgievich_dolgov"),
       mention("r1:Дмитриевы Горы/590-12-199/1913/marriage/15/witness3", "stepan_georgievich_dolgov"),
       mention("r1:Дмитриевы Горы/590-12-199/1915/marriage/1/witness1", "stepan_georgievich_dolgov"),
       mention("r1:Дмитриевы Горы/590-12-199/1917/marriage/14/witness1", "stepan_georgievich_dolgov"),
       name=Name(patronymic="Георгиевич", aliases=["Егорович"]))
