# ai: Дмитриевы Горы: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

# ai: Жена Ермила Антоновича.
person("evdokija_andreevna_mazorova",
       mention("r1:Дмитриевы Горы/590-12-196/1889/birth/m24/mother", "evdokija_andreevna_majorova"),
       mention("r1:Дмитриевы Горы/590-12-197/1891/birth/m12/mother", "evdokija_andreevna_majorova"))

# ai: Майоров, жена Евдокия Андреевна. Крестят у него сёстры, Феодора в 1889 году (мужская № 24) и
# ai: Ксения в 1891-м (мужская № 12); он же поручитель по невесте на свадьбе Ксении (1891, № 18).
person("ermil_antonovich_mazorov",
       mention("r1:Дмитриевы Горы/590-12-196/1889/birth/m24/father", "ermil_antonovich_majorov"),
       mention("r1:Дмитриевы Горы/590-12-196/1889/birth/f18/godfather", "ermil_antonovich_majorov"),
       mention("r1:Дмитриевы Горы/590-12-197/1891/birth/m12/father", "ermil_antonovich_majorov"),
       mention("r1:Дмитриевы Горы/590-12-197/1891/marriage/18/witness3", "ermil_antonovich_majorov"))
