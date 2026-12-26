# ai: Дмитриевы Горы: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

# ai: Урождённая Романшина, в записи венчания 1912 года (№ 24) «Ромашина»; родилась 8.11.1893
# ai: (женская № 47) у Андрея Филиппова и Ирины Васильевой.
person("ekaterina_andreevna_romanshina",
       mention("r1:Дмитриевы Горы/590-12-197/1893/birth/f47/child", "ekaterina_andreevna_romanshina"),
       mention("r1:Дмитриевы Горы/590-12-199/1912/marriage/24/bride", "ekaterina_andreevna_romashina"),
       mention("r1:Дмитриевы Горы/590-12-199/1914/birth/m14/mother", "ekaterina_andreevna_kikeeva"),
       mention("r1:Дмитриевы Горы/590-12-199/1918/birth/f15/mother", "ekaterina_andreevna_kekeva"),
       name=Name(surname="Кикева", aliases=["Кекева", "Кикеева", "Ромашина"]))
