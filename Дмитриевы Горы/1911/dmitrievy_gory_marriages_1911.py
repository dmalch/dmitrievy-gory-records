from verso.ru.dsl import (Month, RecordDefaults, Side, marriage, marriage_month, marriage_records,
                          page, person)
from verso.ru.dsl.statuses import (PEASANT_DAUGHTER, PEASANT_FEMALE, PEASANT_MALE, PEASANT_SON,
                                   PEASANT_WIDOW, RETIRED_SOLDIER, UNTER_OFFICER)

# ai: Метрическая книга Покровской церкви с. Димитриевы Горы за 1911 г.,
# ai: часть вторая «О бракосочетавшихся». ГАВО ф.590 оп.12 д.199, лл. 23об–27об
# ai: (титул части — л. 23, титул части третьей — л. 28).
# ai:
# ai: Прочитаны все 22 брака года на ОБЕ фамилии. Кекевы в двух — жених и невеста;
# ai: Земсковых нет. Четырнадцать из двадцати двух венчаны в один день, 2 октября.
# ai:
# ai: Proofread by the owner on the review page (server); carried back 07.12.2026.

DEFAULTS = RecordDefaults(residence="Дмитриевы Горы", status_male=PEASANT_MALE,
                          status_female=PEASANT_FEMALE)

dmitrievy_gory_marriages_1911 = marriage_records(
    "ГАВО", "590", "12", "199", "Дмитриевы Горы", "Покровская",
    1911,
    *page("24об",
          *marriage_month(Month.APRIL,
                          # ai: ВТОРОЙ брак жениха, ТРЕТИЙ невесты; ему 52, ей 47. Невеста — «Нижегородской
                          # ai: губернии Ардатовского уезда … д. Онтоновки крестьянская вдова» (место — по
                          # ai: вычитке 07.12.2026; прежде читалось «села Селикова(?) деревни Ситановки(?)»; село
                          # ai: прихода — в comment= невесты). И поручитель по невесте —
                          # ai: отставной солдат Димитрий Максимов Кекев, тот самый, что в 1897 г. со всей семьёй
                          # ai: жил сторожем частного леса в АРДАТОВСКОМ УЕЗДЕ Нижегородской губ. (двор 5
                          # ai: переписи): первое документальное касание двух концов той связи. Второй поручитель
                          # ai: по жениху, Стефан Егоров Долгов (прежде читался «Фомин»), — из д. Сидоровки, прихода
                          # ai: с. Ильинского (прежде читалось «Ивинского»); третий, по невесте, — Феодор Михайлов
                          # ai: Кекев (вычиткой 07.12.2026; прежде читалось, что фамилия не записана). 7 ноября
                          # ai: того же года умерла «Ардатовского уезда … крестьянская девица
                          # ai: Пелагия Никифорова Козакова», 16 лет (запись о смерти № ж23, л. 33об) —
                          # ai: однофамилица невесты
                          marriage(6, 17,
                                   groom=person("Василій", "Ермолаевъ", last_name_orig="Кекевъ", comment="вдовый крестьянин"),
                                   groom_marriage_num=2, groom_age=52,
                                   bride=person("Елизавета", "Петрова", last_name_orig="Казакова", residence="Онтоновка", status=PEASANT_WIDOW, comment="Нижегородская губ. Ардатовский уезд, села Семилова д. Онтоновки"),
                                   bride_marriage_num=3, bride_age=47,
                                   witness1=person("Стефанъ", "Павловъ", last_name_orig="Кузинъ", side=Side.GROOM),
                                   witness2=person("Стефанъ", "Егоровъ", last_name_orig="Долговъ", residence="Сидорово", side=Side.GROOM, comment="Судогоцкого? уезда с. Ильинского д. Сидоровки"),
                                   witness3=person("Ѳеодоръ", "Михайловъ", last_name_orig="Кекевъ", side=Side.BRIDE),
                                   witness4=person("Дмитрій", "Максимовъ", last_name_orig="Кекевъ", status=RETIRED_SOLDIER, side=Side.BRIDE)),
                          ),
          ),
    *page("26об",
          *marriage_month(Month.OCTOBER,
                          # ai: невеста по отчеству — сестра Иоанна Михайлова Кекева, отца записи о рождении 1912
                          # ai: г. № м20 (л. 43об). За шесть недель до свадьбы, 21 августа, она была восприемницей
                          # ai: у Феодора Игнатиева Кекева (запись о рождении № м54, л. 14об) — там ещё
                          # ai: «крестьянская девица». Ни у одного из четырёх поручителей отчество не записано.
                          # ai: Фамилию жениха владелец при вычитке 07.12.2026 прочёл «Филатовъ» (прежде —
                          # ai: «Абашовъ»); фамилия четвёртого поручителя читается как «Абашин?»
                          marriage(15, 2,
                                   groom=person("Ѳеодоръ", "Іосифовъ", last_name_orig="Филатовъ", status=PEASANT_SON),
                                   groom_marriage_num=1, groom_age=19,
                                   bride=person("Ирина", "Михайлова", last_name_orig="Кекева", status=PEASANT_DAUGHTER),
                                   bride_marriage_num=1, bride_age=19,
                                   witness1=person("Василій", last_name_orig="Шуяновъ", side=Side.GROOM),
                                   witness2=person("Павелъ", last_name_orig="Захаровъ", side=Side.GROOM),
                                   witness3=person("Косма", last_name_orig="Хохловъ", status=UNTER_OFFICER, side=Side.BRIDE, comment="запасный унтер-офицер"),
                                   witness4=person("Петръ", last_name_orig="Абашин?", side=Side.BRIDE)),
                          ),
          ),
    defaults=DEFAULTS,
)
