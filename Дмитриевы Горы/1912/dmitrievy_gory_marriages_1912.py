from verso.ru.dsl import (Month, RecordDefaults, Side, marriage, marriage_month, marriage_records,
                          page, person)
from verso.ru.dsl.statuses import (MESHCHANIN, PEASANT_DAUGHTER, PEASANT_FEMALE, PEASANT_MALE,
                                   PEASANT_SON, SOLDIER)

# ai: Метрическая книга Покровской церкви с. Димитриевы Горы за 1912 г.,
# ai: часть вторая «О бракосочетавшихся». ГАВО ф.590 оп.12 д.199, лл. 61об–68об.
# ai:
# ai: Прочитаны все 33 брака года на ОБЕ фамилии. Кекевы в пяти — три жениха, две
# ai: невесты; Земсковых нет. Три из пяти венчаны в один день, 3 октября: на селе
# ai: это единый осенний свадебный день, и поручители браков № 20 и 24 одни и те же
# ai: четверо (Николай Максимов Мирошкин, мещанин г. Меленки Александр Иванов Евдокимов,
# ai: Стефан Георгиев Долгов, Даниил Петров Афонин) — дежурные свидетели, не родня.
# ai: У № 33 вычитка поручителей не записала (прежнее чтение давало ему тех же четверых;
# ai: прежде читались «Домов» вместо «Долгов»).
# ai:
# ai: Proofread by the owner on the review page (server); carried back 10.12.2026.
# ai: Заметки `#` над записями — перекрёстные ссылки первого чтения, убранные вычиткой; возвращены по слову
# ai: владельца 10.12.2026.

DEFAULTS = RecordDefaults(residence="Дмитриевы Горы", status_male=PEASANT_MALE,
                          status_female=PEASANT_FEMALE)

dmitrievy_gory_marriages_1912 = marriage_records(
    "ГАВО", "590", "12", "199", "Дмитриевы Горы", "Покровская",
    1912,
    *page("61об",
          *marriage_month(Month.JANUARY,
                          # ai: Иоанн Андреев по отчеству — брат жениха, и он же отец записи о рождении № м52 этого года
                          # ai: (л. 53об); Андрей Игнатиев — отец записи 1915 г. (л. 176об)
                          marriage(4, 27,
                                   groom=person("Василій", "Андрѣевъ", last_name_orig="Кекевъ", status=PEASANT_SON),
                                   groom_marriage_num=1, groom_age=18,
                                   bride=person("Анастасія", "Артеміева", last_name_orig="Шерстнева", status=PEASANT_DAUGHTER),
                                   bride_marriage_num=1, bride_age=19,
                                   witness1=person("Михаилъ", "Николаевъ", last_name_orig="Филатовъ", side=Side.GROOM),
                                   witness2=person("Евфимій", "Стефановъ", last_name_orig="Шишковъ", side=Side.GROOM),
                                   witness3=person("Андрей", "Игнатіевъ", last_name_orig="Кекевъ", side=Side.BRIDE),
                                   witness4=person("Іоаннъ", "Андрѣевъ", last_name_orig="Кекевъ", side=Side.BRIDE)),
                          ),
          *marriage_month(Month.APRIL,
                          # ai: невеста — Екатерина Андреевна, род. 1891 (№ ж15), дочь Андрея Иванова Кекева и Стефаниды
                          # ai: Егоровой (двор 7 переписи 1897 г.); поручитель по невесте Евфимий Иоаннов — её дядя, брат
                          # ai: отца (там же, № 8). Первое чтение называло её сестрой Василия, Иоанна и Варвары Андреевых
                          # ai: — догадка по отчеству: в дворе 7 их нет. У первого поручителя отчество не записано
                          marriage(6, 4,
                                   groom=person("Ѳеодоръ", "Евфиміевъ", last_name_orig="Бельчихинъ", status=PEASANT_SON),
                                   groom_marriage_num=1, groom_age=19,
                                   bride=person("Екатерина", "Андрѣева", last_name_orig="Кекева", status=PEASANT_DAUGHTER),
                                   bride_marriage_num=1, bride_age=20,
                                   witness1=person("Косма", last_name_orig="Шуяновъ", side=Side.GROOM),
                                   witness2=person("Николай", "Максимовъ", last_name_orig="Мирошкинъ", side=Side.GROOM),
                                   witness3=person("Евфимій", "Іоанновъ", last_name_orig="Кекевъ", status=SOLDIER, side=Side.BRIDE, comment="запасный солдат"),
                                   witness4=person("Стефанъ", "Георгіевъ", last_name_orig="Долговъ", side=Side.BRIDE),
                                   page="62об"),
                          ),
          ),
    *page("65об",
          *marriage_month(Month.OCTOBER,
                          # ai: ЭТО ВЕНЧАНИЕ ИМЕНУЕТ ЖЕНУ: далее она «Марія Іоаннова» и в 1914 г. (л. 134об), а «Наталія
                          # ai: Іоаннова» записи 1913 г. (л. 87об) — описка писца
                          marriage(20, 3,
                                   groom=person("Іаковъ", "Сильверстровъ", last_name_orig="Кекевъ", status=PEASANT_SON),
                                   groom_marriage_num=1, groom_age=20,
                                   bride=person("Марія", "Іоаннова", last_name_orig="Орѣхова", status=PEASANT_DAUGHTER),
                                   bride_marriage_num=1, bride_age="17½",
                                   witness1=person("Николай", "Максимовъ", last_name_orig="Мирошкинъ", side=Side.GROOM),
                                   witness2=person("Александръ", "Ивановъ", last_name_orig="Евдокимовъ", residence="Меленки", status=MESHCHANIN, side=Side.GROOM),
                                   witness3=person("Стефанъ", "Георгіевъ", last_name_orig="Долговъ", side=Side.BRIDE),
                                   witness4=person("Даніилъ", "Петровъ", last_name_orig="Афонинъ", side=Side.BRIDE),
                                   comment="На поле поздняя приписка синим: «брак расторгнут, книга 1927 год №1»"),
                          # ai: в графе звания «крестьянскій сынъ» зачёркнуто и надписано «зап. солдатъ». Это венчание той
                          # ai: пары, что крестит Алексия в 1914 г. (л. 128об, там фамилия писана «Кикеевъ» — по вычитке
                          # ai: владельца 12.12.2026; прежде читалась «Кикевъ») и стоит в
                          # ai: книге 1918 г. (л. 260об); в метрике невесты 1893 г. девичья фамилия — «Романшина»
                          marriage(24, 3,
                                   groom=person("Александръ", "Дмитріевъ", last_name_orig="Кекевъ", status=SOLDIER, comment="запасный солдат"),
                                   groom_marriage_num=1, groom_age="25½",
                                   bride=person("Екатерина", "Андреева", last_name_orig="Ромашина", status=PEASANT_DAUGHTER),
                                   bride_marriage_num=1, bride_age=19,
                                   witness1=person("Александръ", "Ивановъ", last_name_orig="Евдокимовъ", residence="Меленки", status=MESHCHANIN, side=Side.GROOM),
                                   witness2=person("Николай", "Максимовъ", last_name_orig="Мирошкинъ", side=Side.GROOM),
                                   witness3=person("Стефанъ", "Георгіевъ", last_name_orig="Долговъ", side=Side.BRIDE),
                                   witness4=person("Даніилъ", "Петровъ", last_name_orig="Афонинъ", side=Side.BRIDE),
                                   page="66об"),
                          ),
          ),
    *page("68об",
          *marriage_month(Month.OCTOBER,
                          # ai: после этого венчания невеста и становится той «кр. жёнкой Маріей Іоанновой Кекевой», что
                          # ai: восприемница в 1913 г. (л. 87об) и дважды в 1915 г. (лл. 205об, 212об) — фамилию она
                          # ai: сохраняет девичью, как это принято в здешних записях. Родилась 1895 г. (№ ж16)
                          marriage(33, 3,
                                   groom=person("Павелъ", "Михайловъ", last_name_orig="Мирошкинъ", status=PEASANT_SON),
                                   groom_marriage_num=1, groom_age="18½",
                                   bride=person("Марія", "Іоаннова", last_name_orig="Кекева", status=PEASANT_DAUGHTER),
                                   bride_marriage_num=1, bride_age=17),
                          ),
          ),
    defaults=DEFAULTS,
)
