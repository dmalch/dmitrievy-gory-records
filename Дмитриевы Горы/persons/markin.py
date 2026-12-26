# ai: Дмитриевы Горы: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

# ai: Жена Надежда Филипповна. В 1892 году (мужская № 54) он «Маркин», в 1888-м (мужская № 23)
# ai: фамилия читается как «Пыкин», неуверенно; отчество и жена совпадают.
person("ivan_platonovich_pykin",
       mention("r1:Дмитриевы Горы/590-12-196/1888/birth/m23/father", "ivan_platonovich_pykin"),
       mention("r1:Дмитриевы Горы/590-12-197/1892/birth/m54/father", "ivan_platonovich_markin"),
       name=Name(surname="Маркин", aliases=["Пыкин"]))

# ai: Жена Ивана Платоновича; «Маркина» — фамилия мужа, не девичья.
person("nadezhda_filippovna_markina",
       mention("r1:Дмитриевы Горы/590-12-196/1888/birth/m23/mother", "nadezhda_filippovna_pykina"),
       mention("r1:Дмитриевы Горы/590-12-197/1892/birth/m54/mother", "nadezhda_filippovna_markina"),
       name=Name(surname="Маркина", aliases=["Пыкина"]))
