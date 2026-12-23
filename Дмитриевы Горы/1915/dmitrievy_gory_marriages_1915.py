from verso.ru.dsl import (Month, RecordDefaults, Side, marriage, marriage_month, marriage_records,
                          page, person)
from verso.ru.dsl.statuses import PEASANT_DAUGHTER, PEASANT_FEMALE, PEASANT_MALE, PEASANT_SON

# ai: Метрическая книга Покровской церкви с. Димитриевы Горы за 1915 г.,
# ai: часть вторая «О бракосочетавшихся». ГАВО ф.590 оп.12 д.199, лл. 182об–183об.
# ai:
# ai: TARGETED extract: only the КЕКЕВЪ family. Военный год — всего 5 браков за 1915,
# ai: все прочитаны; Кекевы участвуют только в первом.
# ai:
# ai: Вычитано владельцем на странице 12.12.2026 (перенесено server-pull): все записи файла; ни одна не удержана.

DEFAULTS = RecordDefaults(residence="Дмитриевы Горы", status_male=PEASANT_MALE,
                          status_female=PEASANT_FEMALE)

dmitrievy_gory_marriages_1915 = marriage_records(
    "ГАВО", "590", "12", "199", "Дмитриевы Горы", "Покровская",
    1915,
    *page("182об",
          *marriage_month(Month.JANUARY,
                          # ai: По вычитке владельца 12.12.2026: поручитель 1 «Стефанъ Георгіевъ ДОЛГОВЪ» (прежде
                          # ai: «Домов»).
                          # ai: Возвращено 12.12.2026 из комментария первого чтения (убран вычиткой владельца на
                          # ai: странице): «Поручители 1 и 2 — по женихе, 3 и 4 — по невесте, так что Димитрий Максимов
                          # ai: Кекев поручается за невесту. Невеста тремя днями раньше, ещё девицей, была восприемницей
                          # ai: при рождении № м2 (л. 158об)»
                          marriage(1, 9,
                                   groom=person("Иванъ", "Максимовъ", last_name_orig="Липатовъ", status=PEASANT_SON),
                                   groom_marriage_num=1, groom_age="17½",
                                   bride=person("Евдокия", "Георгіева", last_name_orig="Кекева", status=PEASANT_DAUGHTER),
                                   bride_marriage_num=1, bride_age=18,
                                   witness1=person("Стефанъ", "Георгіевъ", last_name_orig="Долговъ", side=Side.GROOM),
                                   witness2=person("Стефанъ", "Михайловъ", last_name_orig="Абашинъ", side=Side.GROOM),
                                   witness3=person("Дмитрій", "Максимовъ", last_name_orig="Кекевъ", side=Side.BRIDE),
                                   witness4=person("Михаилъ", "Ѳеодоровъ", last_name_orig="Костинъ", side=Side.BRIDE)),
                          ),
          ),
    defaults=DEFAULTS,
)
