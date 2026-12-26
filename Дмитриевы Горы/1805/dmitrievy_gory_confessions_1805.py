from corpus.statuses import BATASHEV_PEASANT, BATASHEV_PEASANT_FEMALE
from verso.ru.dsl import (CONFESSION_LIST, CensusRole, RecordDefaults, census_records, household,
                          member, page, person)

# ai: Исповедная роспись 1805 г., с. Дмитриевы Горы, церковь Покрова Пресвятыя Богородицы.
# ai: **ГАВО ф. 556 оп. 111 д. 214, лл. 702–715об** (заказ № 5003, получен 28.10.2026; Photos
# ai: «Дмитриевы Горы 1805 ИР (ГАВО 556-111-214)», pk 3757). Раздел целый, от заголовка до итога.
# ai:
# ai: Взят двор 60 (л. 706об) — оба сына Харитона Петрова одним хозяйством
# ai: (`../families/Кикеевы.md`): «Федоръ Харитоновъ 48, жена его Федора Антонова 47,
# ai: дѣти ихъ Антонъ 11, Игнатій 8, Фотій 4, Авдотья 17; Василій Харитоновъ 39, жена его Авдотья
# ai: Арефьева 27, дѣти ихъ Григорій 4, Татьяна 12 и Татьяна 1». Василій уже женат на Авдотьѣ Арефьевой
# ai: (венчание 17.04.1803, 1803 ч. 2 № 4); Григорій — сын от первой жены (†09.10.1806, 6 лѣтъ).
# ai: 🆕 Авдотья Ѳедорова 17 ⇒ род. ок. 1788 — та, что вышла за Максима Васильева 29.04.1808.
# ai:
# ai: Не взяты, но стоят рядом: двор 55 на л. 706 — Семенъ, Иванъ, Петръ Васильевы с женами
# ai: (вопрос 69, Марья Семенова), возрасты не прочитаны; двор 61 — Родіонъ Кондратьевъ с сыномъ
# ai: Трофимомъ, мужемъ Офимьи Харитоновой.
# ai:
# ai: ⚠ Цифры стоят на полстроки ВЫШЕ своей строки; разложены по этому правилу (оно даёт
# ai: Родіону Кондратьеву 51, ИР 1810 — 61, ИР 1815 — 66).
# ai: ⚠ После Татьяны (женский № 309) стоит ещё строка «310 Татьяна» с цифрой «1» — вычиткой
# ai: внесена в двор № 11 (дочь Василия, «Татьяна же», 1 год): две Татьяны одного отца, 12 и 1.
# ai: Нумерация граф в ИР — по полу отдельно, поэтому номера членов двора здесь — сквозной счёт,
# ai: а номера граф — в `source_number=` (вычитаны 26.12.2026).
# ai:
# ai: Вычитано в Verso 29.10.2026 (прочитано 28.10.2026 по кадру 1820 при ~1.6–2×).

census = census_records(
    "ГАВО", "556", "111", "214", "Дмитриевы Горы", 1805,
    *page("706об",
          household("60",
                    member(1, person("Федоръ", "Харитоновъ"), CensusRole.HEAD, age=48, source_number=311),
                    member(2, person("Федора", "Антонова"), CensusRole.WIFE, ref_member=1, age=47, source_number=306),
                    member(3, person("Антонъ"), CensusRole.SON, ref_member=1, age=11, source_number=312),
                    member(4, person("Игнатій"), CensusRole.SON, ref_member=1, age=8, source_number=313),
                    member(5, person("Фотій"), CensusRole.SON, ref_member=1, age=4,
                           comment="в метриках — Ѳока Ѳедоровъ", source_number=314),
                    member(6, person("Авдотья"), CensusRole.DAUGHTER, ref_member=1, age=17, source_number=307),
                    member(7, person("Василій", "Харитоновъ"), CensusRole.BROTHER, ref_member=1, age=39, source_number=315),
                    member(8, person("Авдотья", "Арефьева"), CensusRole.WIFE, ref_member=7, age=27, source_number=308),
                    # ai: Григорій (†1806, 6 лѣтъ ⇒ род. 1800) и старшая Татьяна (ок. 1793) родились до венчания
                    # ai: Василия с Авдотьей Арефьевой (17.04.1803) — это дети его первой жены, Аксиньи Никифоровой
                    # ai: (12). Роспись пишет «дѣти ихъ» одной строкой; в союз они входят через parent_member=12, а
                    # ai: secondary_* закрывает им союз с Авдотьей (m8) — иначе у ребёнка две матери
                    member(9, person("Григорій"), CensusRole.SON, ref_member=7, parent_member=12, age=4,
                           secondary_role=CensusRole.SON, secondary_ref_member=12, source_number=316),
                    member(10, person("Татьяна"), CensusRole.DAUGHTER, ref_member=7, parent_member=12, age=12,
                           secondary_role=CensusRole.DAUGHTER, secondary_ref_member=12, source_number=309),
                    # ai: Младшая — дочь Авдотьи: род. 5.01.1804 (1804 № 1), ей 1 год
                    member(11, person("Татьяна"), CensusRole.DAUGHTER, ref_member=7, age=1, comment="Татьяна же", source_number=310),
                    # ai: В росписи её нет — умерла до 1803 г.; восстановлена по ревизии 1782 г. («Аксинья
                    # ai: Никиѳорова», жена Василія) и по венчанію 1803 г. Василия «вторымъ бракомъ»
                    member(12, person("Аксинья", "Никиѳорова"), None, ref_member=7, spouse_member=7, hidden=True),
                    ),
          ),
    defaults=RecordDefaults(residence="Дмитриевы Горы", status_male=BATASHEV_PEASANT,
                            status_female=BATASHEV_PEASANT_FEMALE),
    **CONFESSION_LIST,
)
