from verso.ru.dsl import (Month, RecordDefaults, Side, marriage, marriage_month, marriage_records,
                          page, person)
from verso.ru.dsl.statuses import PEASANT_DAUGHTER, PEASANT_FEMALE, PEASANT_MALE, PEASANT_SON

# ai: Метрическая книга Покровской церкви с. Димитриевы Горы за 1917 г.,
# ai: часть вторая «О бракосочетавшихся». ГАВО ф.590 оп.12 д.199, лл. 242об–247об.
# ai:
# ai: TARGETED extract: only the КЕКЕВЪ family. All 21 marriages of 1917 were read;
# ai: in two of them the BRIDE is a Кекева. No Кекевъ is a groom. (Several stand as
# ai: поручители — Павелъ Кекевъ at №№ 10, 12, 13 and Михаилъ Кекевъ at № 15 — those
# ai: are recorded in ../../regional-rules/dmitrievy-gory/README.md, not here.)
# ai:
# ai: Вычитано владельцем на странице 14.12.2026 (обе записи файла).

DEFAULTS = RecordDefaults(residence="Дмитриевы Горы", status_male=PEASANT_MALE,
                          status_female=PEASANT_FEMALE)

dmitrievy_gory_marriages_1917 = marriage_records(
    "ГАВО", "590", "12", "199", "Дмитриевы Горы", "Покровская",
    1917,
    *page("243об",
          *marriage_month(Month.MAY,
                          # ai: возраст невесты в графе «Лѣта невѣсты» не заполнен. Жених Павел Феодоров Кузин — восприемник
                          # ai: при рождении № 21 (л. 237об). По вычитке владельца 14.12.2026 второй поручитель «Іоаннъ
                          # ai: Стефановъ Елискинъ» (прежде «Есикин»); стороны поручителей по книге
                          marriage(5, 26,
                                   groom=person("Павелъ", "Ѳедоровъ", last_name_orig="Кузинъ", status=PEASANT_SON), groom_marriage_num=1, groom_age="17½",
                                   bride=person("Марія", "Николаева", last_name_orig="Кекева", status=PEASANT_DAUGHTER), bride_marriage_num=1,
                                   witness1=person("Максимъ", "Іосифовъ", last_name_orig="Филатовъ", side=Side.GROOM),
                                   witness2=person("Іоаннъ", "Стефановъ", last_name_orig="Елискинъ", side=Side.GROOM),
                                   witness3=person("Игнатій", "Павловъ", last_name_orig="Козловъ", side=Side.BRIDE),
                                   witness4=person("Антоній", "Іоанновъ", last_name_orig="Легковъ", side=Side.BRIDE)),
                          ),
          ),
    *page("245об",
          *marriage_month(Month.OCTOBER,
                          # ai: месяц перенесён с л. 244об («Октябрь»); на л. 245об заголовка месяца нет. По вычитке
                          # ai: владельца 14.12.2026: жених и второй поручитель «Елискинъ» (прежде «Есикин»), невеста
                          # ai: «Алексіева», первый поручитель «Стефанъ Георгіевъ Долговъ» (прежде «Домов»), как в
                          # ai: 1912, 1913 и 1915 гг.; стороны поручителей по книге
                          marriage(14, 15,
                                   groom=person("Іоаннъ", "Стефановъ", last_name_orig="Елискинъ", status=PEASANT_SON), groom_marriage_num=1, groom_age="17¾",
                                   bride=person("Александра", "Алексіева", last_name_orig="Кекева", status=PEASANT_DAUGHTER), bride_marriage_num=1, bride_age=19,
                                   witness1=person("Стефанъ", "Георгіевъ", last_name_orig="Долговъ", side=Side.GROOM),
                                   witness2=person("Василій", "Тарасовъ", last_name_orig="Елискинъ", side=Side.GROOM),
                                   witness3=person("Михаилъ", "Николаевъ", last_name_orig="Борисовъ", side=Side.BRIDE),
                                   witness4=person("Ѳедоръ", "Андреевъ", last_name_orig="Царевъ", side=Side.BRIDE)),
                          ),
          ),
    defaults=DEFAULTS,
)
