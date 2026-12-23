from verso.ru.dsl import (Month, RecordDefaults, Side, marriage, marriage_month, marriage_records,
                          page, person)
from verso.ru.dsl.statuses import PEASANT_DAUGHTER, PEASANT_FEMALE, PEASANT_MALE, PEASANT_SON

# ai: Метрическая книга Покровской церкви с. Димитриевы Горы за 1916 г.,
# ai: часть вторая «О бракосочетавшихся». ГАВО ф.590 оп.12 д.199, лл. 216об–218об.
# ai:
# ai: TARGETED extract: only the КЕКЕВЪ family. Все 10 браков 1916 г. прочитаны;
# ai: в двух из них НЕВЕСТА — Кекева, жениха Кекева в этом году нет.
# ai: Иоанн Михайлов Кекев стоит поручителем по женихе в браке № 2 (20 января) —
# ai: это записано в ../../regional-rules/dmitrievy-gory/README.md, не здесь.
# ai:
# ai: Вычитано владельцем на странице 14.12.2026 (перенесено руками): все записи файла.

DEFAULTS = RecordDefaults(residence="Дмитриевы Горы", status_male=PEASANT_MALE,
                          status_female=PEASANT_FEMALE)

dmitrievy_gory_marriages_1916 = marriage_records(
    "ГАВО", "590", "12", "199", "Дмитриевы Горы", "Покровская",
    1916,
    *page("216об",
          *marriage_month(Month.JANUARY,
                          # ai: [До вычитки 14.12.2026, снято ею — см. ниже:] ⚠ отчество невесты в роду больше нигде не отзывается: Ипполита Кекева корпус не
                          # ai: знает. Прежде её считали сестрой «Феодора Ипполитова Кексева» (МК 1919, д. 200 л.
                          # ai: 5об), но то чтение отозвано — тот Феодор Игнатіевъ Кекевъ, см. запись 1919 г. Чья
                          # ai: она дочь, открыто. Фамилия первого поручителя читалась неуверенно
                          # ai: («Юдовъ»/«Юровъ») и разрешена по записи о рождении № м28 1913 г. (л. 85об), где
                          # ai: тот же человек — «Косьма Григорьевъ ЮРОВЪ»
                          # ai: По вычитке владельца 14.12.2026: невеста «Марія ИГНАТІЕВА Кекева» (прежде «Ипполитова» — и
                          # ai: сказанное выше об Ипполите к ней больше не относится), первый поручитель «Косма Григоріевъ
                          # ai: ЮДЕВЪ» (прежде «Юров»); поручители 1–2 — по женихе, 3–4 — по невесте.
                          marriage(1, 8,
                                   groom=person("Іоаннъ", "Тимофеевъ", last_name_orig="Савинъ", status=PEASANT_SON),
                                   groom_marriage_num=1, groom_age=18,
                                   bride=person("Марія", "Игнатіева", last_name_orig="Кекева", status=PEASANT_DAUGHTER),
                                   bride_marriage_num=1, bride_age=19,
                                   witness1=person("Косма", "Григоріевъ", last_name_orig="Юдевъ", side=Side.GROOM),
                                   witness2=person("Петръ", "Павловъ", last_name_orig="Мирошкинъ", side=Side.GROOM),
                                   witness3=person("Максимъ", "Архиповъ", last_name_orig="Липатовъ", side=Side.BRIDE),
                                   witness4=person("Стефанъ", "Михайловъ", last_name_orig="Абашинъ", side=Side.BRIDE)),
                          ),
          ),
    *page("218об",
          *marriage_month(Month.OCTOBER,
                          # ai: ПОРУЧИТЕЛИ НЕ ЗАПИСАНЫ: л. 218об — последняя левая страница части второй, а
                          # ai: обращённый к ней л. 219 занят печатным титулом «Часть третья, о умершихъ», так что
                          # ai: графы поручителей для записей № 7–10 в книге нет. Невеста сведена 12.12.2026 (решение
                          # ai: владельца) с Евфросинией Иоанновной, р. 1899 (№ ж23, отец Іоаннъ Михайловъ Кекевъ). Прежняя
                          # ai: догадка — сестра Евфимия и Андрея Иоанновых Кекевых (рождения № 17 и № 25 за тот же год) —
                          # ai: не проверена: их отец не установлен. По вычитке владельца 14.12.2026 жених — «Николай
                          # ai: ФИЛИППОВЪ Кандрушинъ» (прежде «Евфимов»).
                          marriage(10, 23,
                                   groom=person("Николай", "Филипповъ", last_name_orig="Кандрушинъ", status=PEASANT_SON),
                                   groom_marriage_num=1, groom_age=21,
                                   bride=person("Евфросинія", "Іоаннова", last_name_orig="Кекева", status=PEASANT_DAUGHTER),
                                   bride_marriage_num=1, bride_age=17),
                          ),
          ),
    defaults=DEFAULTS,
)
