# ai: Дмитриевы Горы: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

# ai: Крестил обоих детей Михаила Лазаревича Орехова и Надежды Евфимиевны, в 1917 (женская № 24) и
# ai: 1919 (мужская № 64) годах. Вероятно, сын Ермила Антоновича Майорова.
person("pavel_ermilovich_maiorov",
       mention("r1:Дмитриевы Горы/590-12-199/1917/birth/f24/godfather", "pavel_ermilovich_majorov"),
       mention("r1:Дмитриевы Горы/590-12-200/1919/birth/m64/godfather", "pavel_ermilovich_majorov"))

# ai: Отец Екатерины (1883, женская № 55); в 1891 году (№ 18) поручитель по невесте рядом с Ермилом
# ai: Антоновым, оба Майоровы. Записи сведены по имени, отчеству и фамилии.
person("stepan_sergeevich_majorov",
       mention("r1:Дмитриевы Горы/590-12-196/1883/birth/f55/father", "stepan_sergeevich_majorov"),
       mention("r1:Дмитриевы Горы/590-12-197/1891/marriage/18/witness4", "stepan_sergeevich_majorov"))

# ai: Девицей крестила 25.02.1891 у брата Ермила Антонова (мужская № 12); 2.10.1891 (№ 18), 18½ лет,
# ai: вышла за Фёдора Васильева Залетина.
person("ksenija_antonovna_majorova",
       mention("r1:Дмитриевы Горы/590-12-197/1891/birth/m12/godmother", "ksenija_antonovna_majorova"),
       mention("r1:Дмитриевы Горы/590-12-197/1891/marriage/18/bride", "ksenija_antonovna_majorova"))
