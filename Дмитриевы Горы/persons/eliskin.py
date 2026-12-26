# ai: Дмитриевы Горы: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

# ai: Родилась 10.11.1886 (женская № 80) у Михаила Изосимова Елискина и Матроны Максимовой; в 1904
# ai: году (№ 13), 18 лет, венчана с Петром Алексеевичем Кекевым.
person("ekaterina_mihajlovna_eliskina",
       mention("r1:Дмитриевы Горы/590-12-196/1886/birth/f80/child", "ekaterina_mihajlovna_eliskina"),
       mention("r1:Дмитриевы Горы/590-12-198/1904/marriage/13/bride", "ekaterina_mihajlovna_eliskina"))

# ai: Родился 27.10.1900 (мужская № 57), умер 6.01.1901 (мужская № 2), «2 месяца 2 недели».
person("mihail_ivanovich_eliskin_1900",
       mention("r1:Дмитриевы Горы/590-12-198/1900/birth/m57/child", "mihail_ivanovich_eliskin"),
       mention("r1:Дмитриевы Горы/590-12-198/1901/death/m2/deceased", "mihail_ivanovich_eliskin"))

person("ivan_mihajlovich_eliskin",
       mention("r1:Дмитриевы Горы/590-12-198/1900/birth/m57/father", "ivan_mihajlovich_eliskin"),
       mention("r1:Дмитриевы Горы/590-12-198/1901/death/m2/relative1", "ivan_mihajlovich_eliskin"))

# ai: Поручитель по жениху 26.05.1917 (№ 5) и сам жених 15.10.1917 (№ 14), 17¾ лет; жена Александра
# ai: Алексеевна Кекева.
person("ivan_stepanovich_eliskin",
       mention("r1:Дмитриевы Горы/590-12-199/1917/marriage/5/witness2", "ivan_stepanovich_eliskin"),
       mention("r1:Дмитриевы Горы/590-12-199/1917/marriage/14/groom", "ivan_stepanovich_eliskin"))
