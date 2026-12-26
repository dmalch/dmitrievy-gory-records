# ai: Дмитриевы Горы: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

# ai: Жена Неонила Максимова; поручитель по невесте 1891 года (№ 20).
person("kuzma_iosifovich_romashin",
       mention("r1:Дмитриевы Горы/590-12-195/1878/birth/m40/father", "kuzma_iosifovich"),
       mention("r1:Дмитриевы Горы/590-12-196/1887/birth/f1/father", "kuzma_iosifovich_romashin"),
       mention("r1:Дмитриевы Горы/590-12-196/1888/birth/m77/father", "kuzma_iosifovich_romashin"),
       mention("r1:Дмитриевы Горы/590-12-197/1891/birth/m15/father", "kuzma_iosifovich_romashin"),
       mention("r1:Дмитриевы Горы/590-12-197/1891/marriage/20/witness3", "kuzma_iosifovich_romashin"),
       mention("r1:Дмитриевы Горы/590-12-197/1892/birth/f30/father", "kuzma_iosifovich_romashin"),
       name=Name(surname="Ромашин", aliases=["Волынин", "Федорович"]))

person("neonilla_maksimovna_romashina",
       mention("r1:Дмитриевы Горы/590-12-195/1878/birth/m40/mother", "neonilla_maksimovna"),
       mention("r1:Дмитриевы Горы/590-12-196/1887/birth/f1/mother", "neonilla_maksimovna_romashina"),
       mention("r1:Дмитриевы Горы/590-12-196/1888/birth/m77/mother", "neonilla_maksimovna_romashina"),
       mention("r1:Дмитриевы Горы/590-12-197/1891/birth/m15/mother", "neonilla_maksimovna_romashina"),
       mention("r1:Дмитриевы Горы/590-12-197/1892/birth/f30/mother", "neonilla_maksimovna_romashina"),
       name=Name(surname="Ромашина", aliases=["Волынина"]))
