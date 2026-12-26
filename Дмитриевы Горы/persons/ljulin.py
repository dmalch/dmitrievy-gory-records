# ai: Дмитриевы Горы: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

# ai: «Солдатская жёнка», дважды крестила у Мирошкиных: 1895 (мужская № 14) и 1896 (мужская № 69).
person("elizaveta_andreevna_ljulina",
       mention("r1:Дмитриевы Горы/590-12-197/1895/birth/m14/godmother", "elizaveta_andreevna_ljulina"),
       mention("r1:Дмитриевы Горы/590-12-197/1896/birth/m69/godmother", "elizaveta_andreevna_ljulina"))
