# ai: Дмитриевы Горы: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

# ai: Жена Петра Николаевича; в одной записи 1887 года (мужская № 11) их фамилия «Крайнев», в
# ai: остальных «Кочетков».
person("domnika_andreevna_kochetkova",
       mention("r1:Дмитриевы Горы/590-12-196/1887/birth/m11/mother", "domnika_andreevna_krajneva"),
       mention("r1:Дмитриевы Горы/590-12-196/1888/birth/m54/mother", "domnika_andreevna_kochetkova"),
       name=Name(surname="Кочеткова", aliases=["Крайнева"]))

# ai: Кочетков, в одной записи 1887 года (мужская № 11) «Крайнев»; жена Домника Андреевна.
person("petr_nikolaevich_kochetkov",
       mention("r1:Дмитриевы Горы/590-12-196/1887/birth/m11/father", "petr_nikolaevich_krajnev"),
       mention("r1:Дмитриевы Горы/590-12-196/1888/birth/m54/father", "petr_nikolaevich_kochetkov"),
       name=Name(surname="Кочетков", aliases=["Крайнев"]))

person("anna_ivanovna_volkova",
       mention("r1:Дмитриевы Горы/590-12-195/1876/birth/m16/mother", "anna_ivanovna"),
       mention("r1:Дмитриевы Горы/590-12-196/1890/birth/m31/mother", "anna_ivanovna_kochetkova"))

person("makar_timofeevich_volkov",
       mention("r1:Дмитриевы Горы/590-12-195/1876/birth/m16/father", "makar_timofeevich"),
       mention("r1:Дмитриевы Горы/590-12-196/1890/birth/m31/father", "makar_timofeevich_kochetkov"))

# ai: Поручитель по невесте на двух свадьбах 1913 года (№ 10 и 15).
person("jakov_petrovich_kochetkov",
       mention("r1:Дмитриевы Горы/590-12-199/1913/marriage/10/witness4", "jakov_petrovich_kochetkov"),
       mention("r1:Дмитриевы Горы/590-12-199/1913/marriage/15/witness4", "jakov_petrovich_kochetkov"))
