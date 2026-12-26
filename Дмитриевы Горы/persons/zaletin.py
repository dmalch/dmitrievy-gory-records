# ai: Дмитриевы Горы: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

# ai: Жена Анастасия Спиридонова. Их дочь Марья родилась 17.07.1882 (женская № 44) и умерла
# ai: 25.11.1882 (женская № 49).
person("aleksej_semenovich_zaletin",
       mention("r1:Дмитриевы Горы/590-12-196/1882/birth/f44/father", "aleksej_semenovich_zaletin"),
       mention("r1:Дмитриевы Горы/590-12-196/1882/death/f49/relative1", "aleksej_semenovich_zaletin"))

person("marija_alekseevna_zaletina_1882",
       mention("r1:Дмитриевы Горы/590-12-196/1882/birth/f44/child", "marija_alekseevna_zaletina"),
       mention("r1:Дмитриевы Горы/590-12-196/1882/death/f49/deceased", "marija_alekseevna"))

# ai: Жена Гавриила Ивановича Залетина.
person("anna_irodionovna_valeshina",
       mention("r1:Дмитриевы Горы/590-12-196/1887/birth/m41/mother", "anna_irodionovna_zaletina"),
       mention("r1:Дмитриевы Горы/590-12-198/1901/birth/m42/mother", "anna_irodionovna_zaletina"))

# ai: Жена Анна Иродионовна; поручитель по невесте 1900 года (№ 26).
person("gavriil_ivanovich_valeshin",
       mention("r1:Дмитриевы Горы/590-12-196/1887/birth/m41/father", "gavriil_ivanovich_zaletin"),
       mention("r1:Дмитриевы Горы/590-12-198/1900/marriage/26/witness3", "gavriil_ivanovich_zaletin"),
       mention("r1:Дмитриевы Горы/590-12-198/1901/birth/m42/father", "gavriil_ivanovich_zaletin"))

# ai: Унтер-офицер в запасе, крестил у Дмитрия Максимовича Кекева (1887, женская № 79) и у Игнатия
# ai: Феодоровича Кекева (1894, мужская № 37). Обе записи отнесены к одному человеку: имя, звание и
# ai: фамилия вместе редки.
person("vladimir_tarasovich_zaletin",
       mention("r1:Дмитриевы Горы/590-12-196/1887/birth/f79/godfather", "vladimir_tarasovich_zaletin"),
       mention("r1:Дмитриевы Горы/590-12-197/1894/birth/m37/godfather", "vladimir_tarasovich_zaletin"))
