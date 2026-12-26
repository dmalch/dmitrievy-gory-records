# ai: Дмитриевы Горы: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

# ai: Пришлый из села Истобенского Орловского уезда Вятской губернии; восприемник 1907 (женская №
# ai: 64) и 1910 (женская № 38) годов.
person("ivan_ivanovich_kovjazin",
       mention("r1:Дмитриевы Горы/590-12-198/1907/birth/f64/godfather", "ivan_ivanovich_kovjazin"),
       mention("r1:Дмитриевы Горы/590-12-198/1910/birth/f38/godfather", "ivan_ivanovich_kovjazin"))
