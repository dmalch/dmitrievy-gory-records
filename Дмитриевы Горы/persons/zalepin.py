# ai: Дмитриевы Горы: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

# ai: Урождённая Залетина: родилась 15.11.1882 (женская № 63) у Василия Алексеева Залетина и
# ai: Феодосии Семёновой; невеста 1903 года (№ 11), 21 года, жена Григория Андреевича Кекева. Девица
# ai: Екатерина Васильева Залетина, которая крестит у неё в 1909 году (женская № 51), — тёзка.
person("ekaterina_vasilevna_zalepina",
       mention("r1:Дмитриевы Горы/590-12-196/1882/birth/f63/child", "ekaterina_vasilevna_zaletina"),
       mention("r1:Дмитриевы Горы/590-12-198/1903/marriage/11/bride", "ekaterina_vasilevna_zaletina"),
       mention("r1:Дмитриевы Горы/590-12-198/1904/birth/m42/mother", "ekaterina_vasilevna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1906/birth/m54/mother", "ekaterina_vasilevna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-198/1909/birth/f51/mother", "ekaterina_vasilevna_kikeva"),
       mention("r1:Дмитриевы Горы/590-12-199/1911/birth/f63/mother", "ekaterina_vasilevna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-199/1913/birth/f61/mother", "ekaterina_vasilevna_kekeva"),
       name=Name(maiden="Залепина", aliases=["Кикева", "Залетина"]))
