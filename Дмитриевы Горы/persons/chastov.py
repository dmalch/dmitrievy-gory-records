# ai: Дмитриевы Горы: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

# ai: Чистов, он же «Частов»: так в 1888 году (мужская № 79) и в 1891-м, где он поручитель (№ 20) и
# ai: восприемник (мужская № 73).
person("petr_maksimovich_chistov",
       mention("r1:Дмитриевы Горы/590-12-196/1883/birth/f52/father", "petr_maksimovich_chistov"),
       mention("r1:Дмитриевы Горы/590-12-196/1888/birth/m79/father", "petr_maksimovich_chastov"),
       mention("r1:Дмитриевы Горы/590-12-197/1891/marriage/20/witness4", "petr_maksimovich_chastov"),
       mention("r1:Дмитриевы Горы/590-12-197/1891/birth/m73/godfather", "petr_maksimovich_chastov"),
       name=Name(aliases=["Частов"]))
