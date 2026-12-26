# ai: Дмитриевы Горы: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

# ai: Свидетель на свадьбе 1917 года (№ 5). Он же, вероятно, стрелок 46-го Сибирского стрелкового
# ai: полка, раненный в 1915 году: в списке потерь указана только волость.
person("maksim_iosifovich_filatov",
       mention("r1:Дмитриевы Горы/card/wwi/chelovek_donesenie14116140/person", "maksim_iosifovich_filatov"),
       mention("r1:Дмитриевы Горы/590-12-199/1917/marriage/5/witness1", "maksim_iosifovich_filatov"))

# ai: Дочь Фёдора Игнатьева и Феодоры Даниловой, родилась около 1856 года; в переписи 1897 года
# ai: живёт при отце. В 1887 году (женская № 75) крестила у брата Андрея.
person("evdokija_fedorovna_filatova_1856",
       mention("r1:Дмитриевы Горы/301-5-784/1858/household/42/member25", "evdokija_fedorovna"),
       mention("r1:Дмитриевы Горы/590-12-196/1887/birth/f75/godmother", "evdokija_fedorovna_filatova"),
       mention("r1:Дмитриевы Горы/433-1-100/1897/household/4/member22", "evdokija_fedorovna_filatova"))

# ai: Венчан 2.10.1911 (№ 15) с Ириной Михайловной Кекевой, обоим по 19 лет.
person("fedor_iosifovich_filatov",
       mention("r1:Дмитриевы Горы/590-12-199/1911/marriage/15/groom", "fedor_iosifovich_filatov"),
       mention("r1:Дмитриевы Горы/590-12-200/1919/birth/m74/father", "fedor_iosifovich_filatov"))
