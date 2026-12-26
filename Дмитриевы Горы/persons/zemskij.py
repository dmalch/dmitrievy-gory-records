# ai: Дмитриевы Горы: какие записи — об одном человеке.
from verso.ru.dsl.persons import Birth, Date, Name, Reject, mention, person

# ai: Сын Игнатия Феодоровича Кекева, родился 8.08.1894 (мужская № 37); в переписи 1897 года ему 2
# ai: года. Жених 1913 года (№ 15), «Земский»: запись даёт ему 21 год, на два года больше. Умерший
# ai: 6.12.1894 (мужская № 53) — не он, а его брат Алексей.
person("andrej_ignatievich_zemskij",
       mention("r1:Дмитриевы Горы/590-12-197/1894/birth/m37/child", "andrej_ignatievich_kekev"),
       mention("r1:Дмитриевы Горы/433-1-100/1897/household/4/member9", "andrej_ignatievich_zemskov"),
       mention("r1:Дмитриевы Горы/590-12-199/1912/marriage/4/witness3", "andrej_ignatievich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-199/1913/marriage/15/groom", "andrej_ignatievich_zemskij"),
       mention("r1:Дмитриевы Горы/590-12-199/1915/birth/m69/father", "andrej_ignatievich_kekev"),
       mention("r1:Дмитриевы Горы/card/wwi/chelovek_plen30350486/person", "andrej_ignatievich_kikev"),
       name=Name(maiden="Земский", aliases=["Земсков", "Кикев"]),
       reject=[Reject(Birth(Date(1892, circa=True)))])
