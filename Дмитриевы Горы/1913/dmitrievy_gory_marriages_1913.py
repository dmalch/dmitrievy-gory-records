from verso.ru.dsl import (Month, RecordDefaults, Side, marriage, marriage_month, marriage_records,
                          page, person)
from verso.ru.dsl.statuses import (PEASANT_DAUGHTER, PEASANT_FEMALE, PEASANT_MALE, PEASANT_SON,
                                   PEASANT_WIDOW)

# ai: Метрическая книга Покровской церкви с. Димитриевы Горы за 1913 г.,
# ai: часть вторая «О бракосочетавшихся». ГАВО ф.590 оп.12 д.199, лл. 106об–110об.
# ai:
# ai: Прочитаны все 27 браков года на ОБЕ фамилии. Кекевы в трёх — невеста, жених и
# ai: поручитель, — и здесь же **ПЕРВЫЙ ЗЕМСКИЙ, найденный в метрических книгах**.
# ai:
# ai: Ещё раз Кекев поручителем: Иаков Сильвестров Кекев по невесте в браке № 5
# ai: (21 апреля, л. 107об) — записано в ../../regional-rules/dmitrievy-gory/README.md.
# ai:
# ai: Вычитано владельцем на странице 12.12.2026 (перенесено server-pull); ни одна запись не удержана.

DEFAULTS = RecordDefaults(residence="Дмитриевы Горы", status_male=PEASANT_MALE,
                          status_female=PEASANT_FEMALE)

dmitrievy_gory_marriages_1913 = marriage_records(
    "ГАВО", "590", "12", "199", "Дмитриевы Горы", "Покровская",
    1913,
    *page("107об",
          *marriage_month(Month.JUNE,
                          # ai: возвращено 12.12.2026 из комментария первого чтения (убран вычиткой владельца на
                          # ai: странице): оба поручителя по невесте — Кекевы; у первого отчество не записано.
                          # ai: По вычитке владельца 12.12.2026: жених и первые два поручителя — «Пышонинъ» (прежде
                          # ai: фамилия читалась неуверенно и была принята «Полтонин» по «Аннѣ Абрамовой Полтониной»
                          # ai: записи о смерти № ж9, л. 115об — этот довод теперь не держится); невеста «Анастасія
                          # ai: Георгіева» (прежде «Феодорова»); второй поручитель «Евсигніевъ» (вычитка написала без
                          # ai: ера — NOR001, дописан «ъ»).
                          marriage(8, 3,
                                   groom=person("Павелъ", "Тимоѳеевъ", last_name_orig="Пышонинъ", status=PEASANT_SON),
                                   groom_marriage_num=1, groom_age="17½",
                                   bride=person("Анастасія", "Георгіева", last_name_orig="Кекева", status=PEASANT_DAUGHTER),
                                   bride_marriage_num=1, bride_age=19,
                                   witness1=person("Максимъ", "Тимоѳеевъ", last_name_orig="Пышонинъ", side=Side.GROOM),
                                   witness2=person("Николай", "Евсигніевъ", last_name_orig="Пышонинъ", side=Side.GROOM),
                                   witness3=person("Іоаннъ", last_name_orig="Кекевъ", side=Side.BRIDE),
                                   witness4=person("Дмитрій", "Максимовъ", last_name_orig="Кекевъ", side=Side.BRIDE)),
                          ),
          *marriage_month(Month.SEPTEMBER,
                          # ai: ВТОРОЙ БРАК ОБОИХ. Это венчание той пары, что в 1914 г. крестит сына Иоанна (л.
                          # ai: 138об) и в 1919 г. значится «Ѳедоръ Іоанновъ + Ѳеодосія Иванова» (д.200 л. 13об).
                          # ai: За четыре месяца до свадьбы у жениха умер сын Василий, 2 лет (запись о смерти №
                          # ai: м18, л. 117об) — от первого брака. Фамилия невесты — по первому мужу.
                          # ai: По вычитке владельца 12.12.2026: невеста «Пупкова» (прежде «Пуркова»; «Пупкова» — и в 1907 г.),
                          # ai: третий поручитель «Стефанъ Георгіевъ Долговъ» (прежде «Домов»), четвёртый «Яковъ Петровъ
                          # ai: Кочетковъ» (прежде «Иаков»); стороны поручителей по книге. Те же четверо и в браке № 15;
                          # ai: Долгов сведён в stepan_georgievich_dolgov, Романов и Кочетков — по одному человеку на оба
                          # ai: брака (решения владельца 12.12.2026)
                          marriage(10, 25,
                                   groom=person("Ѳеодоръ", "Іоанновъ", last_name_orig="Кекевъ"),
                                   groom_marriage_num=2, groom_age=41,
                                   bride=person("Ѳеодосія", "Іоаннова", last_name_orig="Пупкова", status=PEASANT_WIDOW),
                                   bride_marriage_num=2, bride_age=27,
                                   witness1=person("Алексій", "Никифоровъ", last_name_orig="Романовъ", side=Side.GROOM),
                                   witness2=person("Прокопій", "Тимоѳеевъ", last_name_orig="Гуленкинъ", side=Side.GROOM),
                                   witness3=person("Стефанъ", "Георгіевъ", last_name_orig="Долговъ", side=Side.BRIDE),
                                   witness4=person("Яковъ", "Петровъ", last_name_orig="Кочетковъ", side=Side.BRIDE),
                                   page="108об"),
                          ),
          ),
    *page("109об",
          *marriage_month(Month.OCTOBER,
                          # ai: ПЕРВЫЙ ЗЕМСКОВ, найденный в метрических книгах. Фамилия в МК стоит в
                          # ai: прилагательной форме «Земскій» (перепись 1897 г. пишет «Земсковъ»); по отчеству
                          # ai: жених — сын Игната Феодорова Земскова, главы двора 4 той переписи. Четыре
                          # ai: поручителя в октябре 1913 г. одни и те же во всех браках месяца — это дежурные
                          # ai: свидетели, не родня. По вычитке владельца 12.12.2026: третий поручитель «Долговъ» (прежде
                          # ai: «Домов»), четвёртый «Яковъ» (прежде «Иаков»); стороны поручителей по книге
                          marriage(15, 2,
                                   groom=person("Андрей", "Игнатіевъ", last_name_orig="Земскій", status=PEASANT_SON),
                                   groom_marriage_num=1, groom_age=21,
                                   bride=person("Татіана", "Іоаннова", last_name_orig="Маслихина", status=PEASANT_DAUGHTER),
                                   bride_marriage_num=1, bride_age=20,
                                   witness1=person("Алексій", "Никифоровъ", last_name_orig="Романовъ", side=Side.GROOM),
                                   witness2=person("Прокопій", "Тимоѳеевъ", last_name_orig="Гуленкинъ", side=Side.GROOM),
                                   witness3=person("Стефанъ", "Георгіевъ", last_name_orig="Долговъ", side=Side.BRIDE),
                                   witness4=person("Яковъ", "Петровъ", last_name_orig="Кочетковъ", side=Side.BRIDE)),
                          ),
          ),
    defaults=DEFAULTS,
)
