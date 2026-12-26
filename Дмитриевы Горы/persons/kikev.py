# ai: Дмитриевы Горы: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

person("vasilij_mihajlovich_akimmin_1900",
       mention("r1:Дмитриевы Горы/590-12-198/1900/birth/m7/child", "vasilij_mihajlovich_akillin"),
       mention("r1:Дмитриевы Горы/590-12-198/1901/death/m44/deceased", "vasilij_mihajlovich_kikev"),
       name=Name(surname="Кикев", aliases=["Акиллин"]))

# ai: Сын Антона Фёдорова, родился 8.08.1829, погребён 1.04.1901 (мужская № 9), «72» лет; день
# ai: смерти записан неясно: «3 марта», вероятно, недописанное 30 или 31. Жена Феодора Петрова.
# ai: Других Максимов Антоновых в книгах нет.
person("maksim_antonovich_kekev",
       mention("r1:Дмитриевы Горы/556-106-511/1829/birth/m40/child", "maksim_antonovich"),
       mention("r1:Дмитриевы Горы/301-5-485/1834/household/49/member9", "maksim_antonovich"),
       mention("r1:Дмитриевы Горы/556-107-246/1838/household/19/member93", "maksim_antonovich"),
       mention("r1:Дмитриевы Горы/301-5-629/1850/household/45/member14", "maksim_antonovich"),
       mention("r1:Дмитриевы Горы/556-111-681/1855/household/21/member104", "maksim_antonovich"),
       mention("r1:Дмитриевы Горы/301-5-784/1858/household/42/member12", "maksim_antonovich_kikeev"),
       mention("r1:Дмитриевы Горы/590-5-4/1859/birth/f61/father", "maksim_antonovich"),
       mention("r1:Дмитриевы Горы/590-5-34/1869/birth/m1/father", "maksim_antonovich"),
       mention("r1:Дмитриевы Горы/433-1-101/1897/household/5/member1", "maksim_antonovich_kikev"),
       mention("r1:Дмитриевы Горы/590-12-198/1901/death/m9/deceased", "maksim_antonovich_kekev"),
       name=Name(surname="Кикев", aliases=["Кикеев", "Кекев"]))

# ai: Младший сын Павла Фокина, в переписи 1897 года (двор 6) ему 14 лет. Крестил племянницу
# ai: Екатерину, дочь брата Григория (1897, женская № 47), и сына сестры Феодосии Ипаткиной (1902,
# ai: мужская № 45), там он «Кузин».
person("matvej_pavlovich_kekev_1883",
       mention("r1:Дмитриевы Горы/433-1-101/1897/household/6/member4", "matvej_pavlovich_kikev"),
       mention("r1:Дмитриевы Горы/590-12-197/1897/birth/f47/godfather", "matvej_pavlovich_kekev"),
       mention("r1:Дмитриевы Горы/590-12-198/1902/birth/m45/godfather", "matvej_pavlovich_kuzin"),
       name=Name(aliases=["Кикев", "Кузин"]))
