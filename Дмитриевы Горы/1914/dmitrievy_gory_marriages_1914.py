from verso.ru.dsl import (Month, RecordDefaults, Side, marriage, marriage_month, marriage_records,
                          page, person)
from verso.ru.dsl.statuses import PEASANT_DAUGHTER, PEASANT_FEMALE, PEASANT_MALE, PEASANT_SON

# ai: Метрическая книга Покровской церкви с. Димитриевы Горы за 1914 г.,
# ai: часть вторая «О бракосочетавшихся». ГАВО ф.590 оп.12 д.199, лл. 143об–147об.
# ai:
# ai: Прочитаны все 19 браков 1914 г. на ОБЕ фамилии — Кикев/Кекев и Земсков.
# ai: В двух браках НЕВЕСТА — Кекева; жениха Кекева в году нет; Земсковых нет вовсе.
# ai: Кекевы-поручители, не имеющие своей записи, перечислены в
# ai: ../../regional-rules/dmitrievy-gory/README.md.
# ai:
# ai: Вычитано владельцем на странице 12.12.2026 (перенесено server-pull): все записи файла; ни одна не удержана.

DEFAULTS = RecordDefaults(residence="Дмитриевы Горы", status_male=PEASANT_MALE,
                          status_female=PEASANT_FEMALE)

dmitrievy_gory_marriages_1914 = marriage_records(
    "ГАВО", "590", "12", "199", "Дмитриевы Горы", "Покровская",
    1914,
    *page("146об",
          *marriage_month(Month.OCTOBER,
                          # ai: По вычитке владельца 12.12.2026 (перенесено руками: месяц у записи меняется): венчание —
                          # ai: 1 ОКТЯБРЯ (прежде читалось 1 ноября); поручитель 1 «Махняевъ» (прежде «Махнев»), поручитель 4
                          # ai: «Стефанъ Ивановъ» (прежде «Иоаннов»).
                          # ai: Возвращено 12.12.2026 из комментария первого чтения (убран вычиткой владельца на странице):
                          # ai: «поручители 1 и 2 — по женихе, 3 и 4 — по невесте. Иоанн Михайлов Кекев по отчеству — брат
                          # ai: невесты; он же поручитель в браках № 8, 9, 10 и 13 этого года и в браке № 2 1916 г.»
                          marriage(12, 1,
                                   groom=person("Павелъ", "Ипполитовъ", last_name_orig="Кузнецовъ", status=PEASANT_SON),
                                   groom_marriage_num=1, groom_age=20,
                                   bride=person("Мария", "Михайлова", last_name_orig="Кекева", status=PEASANT_DAUGHTER),
                                   bride_marriage_num=1, bride_age=18,
                                   witness1=person("Дмитрій", "Спиридоновъ", last_name_orig="Махняевъ", side=Side.GROOM),
                                   witness2=person("Іоаннъ", "Михайловъ", last_name_orig="Кекевъ", side=Side.GROOM),
                                   witness3=person("Николай", "Максимовъ", last_name_orig="Мирошкинъ", side=Side.BRIDE),
                                   witness4=person("Стефанъ", "Ивановъ", last_name_orig="Никитаевъ", side=Side.BRIDE)),
                          ),
          *marriage_month(Month.NOVEMBER,
                          # ai: По вычитке владельца 12.12.2026: жених «Михаилъ ЛАЗАРЕВЪ Орѣховъ» (прежде «Феодоров»),
                          # ai: поручитель 1 «Махняевъ» (прежде «Махнев»).
                          # ai: Возвращено 12.12.2026 из комментария первого чтения (убран вычиткой владельца на
                          # ai: странице): «Невеста семью неделями раньше была восприемницей при рождении № м53 (л.
                          # ai: 137об), где её имя написано неразборчиво и читается по этой записи»
                          marriage(13, 5,
                                   groom=person("Михаилъ", "Лазаревъ", last_name_orig="Орѣховъ", status=PEASANT_SON),
                                   groom_marriage_num=1, groom_age="17½",
                                   bride=person("Надежда", "Евфиміева", last_name_orig="Кекева", status=PEASANT_DAUGHTER),
                                   bride_marriage_num=1, bride_age=19,
                                   witness1=person("Дмитрій", "Спиридоновъ", last_name_orig="Махняевъ", side=Side.GROOM),
                                   witness2=person("Іоаннъ", "Михайловъ", last_name_orig="Кекевъ", side=Side.GROOM),
                                   witness3=person("Михаилъ", "Васильевъ", last_name_orig="Кондрушинъ", side=Side.BRIDE),
                                   witness4=person("Стефанъ", "Іоанновъ", last_name_orig="Никитаевъ", side=Side.BRIDE)),
                          ),
          ),
    defaults=DEFAULTS,
)
