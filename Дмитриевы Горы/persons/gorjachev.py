# ai: Дмитриевы Горы: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

# ai: Родилась 25.08.1888 (женская № 51) у Дамиана Горячева и Акулины Васильевой; 3.10.1907 (№ 18)
# ai: вышла за Григория Алексеевича Кекева, в записи венчания она «Анисия Дамианова», 19 лет. При
# ai: рождении детей мать — «Анна Дамианова» (1909, женская № 79) и «Анна Дометианова» (1913,
# ai: мужская № 70): это одна женщина, муж в обеих записях тот же.
person("anna_demjanovna_kekeva",
       mention("r1:Дмитриевы Горы/590-12-196/1888/birth/f51/child", "anna_demjanovna_gorjacheva"),
       mention("r1:Дмитриевы Горы/590-12-198/1907/marriage/18/bride", "anisja_demjanovna_gorjacheva"),
       mention("r1:Дмитриевы Горы/590-12-198/1909/birth/f79/mother", "anna_demjanovna_kekeva"),
       mention("r1:Дмитриевы Горы/590-12-199/1913/birth/m70/mother", "anna_dometianovna_kekeva"),
       name=Name(aliases=["Дометиановна", "Анисия"]))

# ai: Поручитель жениха на свадьбе 1907 года (№ 18) и восприемник 1914 года (мужская № 15). Он же
# ai: рядовой 176-го пехотного Переволоченского полка, 35 лет, из Дмитриевых Гор: 22.07.1915 ранен в
# ai: правую лопатку; полковой список того же дня числит его пропавшим без вести, но 30.07.1915 он
# ai: принят в лазарет в Муроме.
person("efim_vasilevich_gorjachev",
       mention("r1:Дмитриевы Горы/590-12-198/1907/marriage/18/witness1", "efim_vasilevich_gorjachev"),
       mention("r1:Дмитриевы Горы/590-12-199/1914/birth/m15/godfather", "efim_vasilevich_gorjachev"),
       mention("r1:Дмитриевы Горы/card/wwi/chelovek_donesenie12395384/person", "efim_vasilevich_gorjachev"),
       mention("r1:Дмитриевы Горы/card/wwi/chelovek_gospital383548/person", "efim_vasilevich_gorjachev"))

# ai: Родился 20.07.1885 (мужская № 34), умер 5.11.1885 (мужская № 55), «3 месяца 2 недели».
person("makar_nikolaevich_gorbachev_1885",
       mention("r1:Дмитриевы Горы/590-12-196/1885/birth/m34/child", "makar_nikolaevich_gorjachev"),
       mention("r1:Дмитриевы Горы/590-12-196/1885/death/m55/deceased", "makar_nikolaevich"))
