from corpus.statuses import BATASHEV_PEASANT, BATASHEV_PEASANT_FEMALE
from verso.ru.dsl import (CONFESSION_LIST, CensusRole, RecordDefaults, census_records, household,
                          member, page, person)
from verso.ru.dsl.marital_status import WIDOW
from verso.ru.dsl.statuses import KAZENNYJ_PEASANT_FEMALE, KAZENNYJ_PEASANT_MALE, SOLDIER_WIFE

# ai: Исповедная роспись 1815 г., с. Дмитриевы Горы, церковь Покрова Пресвятыя Богородицы.
# ai: **ГАВО ф. 556 оп. 107 д. 131, лл. 227–242об** (заказ № 5003, получен 28.10.2026; Photos
# ai: «Дмитриевы Горы 1815 ИР (ГАВО 556-107-131)», pk 3759). Раздел целый, от заголовка до итога.
# ai:
# ai: Взяты три двора с л. 231об (`../families/Кикеевы.md`):
# ai: - двор 50 — Семенъ Васильевъ, вопрос 69: «Семенъ Васильевъ 40, жена его Оксинья Кондратьева 39,
# ai:   дѣти ихъ Силвестръ 6, Марья 14; Петръ Васильевъ 21, жена его Марья Терентьева 22». Тот же
# ai:   двор, что семья 38 РС-7 1816 г.; 🆕 отчество жены Петра — **Терентьева**. Варвары (11 в
# ai:   1810 г.) и Ивана Васильева с семьёй здесь уже нет.
# ai: - двор 52 — «вдова Ѳедора Антонова 57; дѣти ихъ Антонъ 21, Игнатій 18, Ѳотій 14». Над «у Антона
# ai:   жена Татіяна Васильева, 27» писец надписал «сестра» и не зачеркнул «жена»: это **Татьяна
# ai:   Васильевна, дочь Василія Харитонова** (25 в РС-7 1816 г.) — двоюродная Антону. Далее «у Антона
# ai:   жена Елена Васильева 21, дочь ихъ Анна 3». Самого Василія Харитонова в этих дворах нет.
# ai: - двор 53 — Родіонъ Кондратьевъ с сыновьями и «вдова Офимья Харитонова» с детьми.
# ai:
# ai: Вычитано в Verso 03.11.2026 (прочитано 28.10.2026 по кадру 1050 при ~1.8×).

census = census_records(
    "ГАВО", "556", "107", "131", "Дмитриевы Горы", 1815,
    *page("231об",
          household("50",
                    member(1, person("Семенъ", "Васильевъ"), CensusRole.HEAD, age=40),
                    member(2, person("Оксинья", "Кондратьева"), CensusRole.WIFE, ref_member=1, age=39),
                    member(3, person("Силвестръ"), CensusRole.SON, ref_member=1, age=6),
                    member(4, person("Марья"), CensusRole.DAUGHTER, ref_member=1, age=14),
                    member(5, person("Петръ", "Васильевъ"), CensusRole.BROTHER, ref_member=1, age=21),
                    member(6, person("Марья", "Терентьева"), CensusRole.WIFE, ref_member=5, age=22),
                    ),
          household("52",
                    member(1, person("Ѳедора", "Антонова"), CensusRole.HEAD, age=57, marital_status=WIDOW),
                    member(2, person("Антонъ"), CensusRole.SON, ref_member=1, age=21),
                    member(3, person("Игнатій"), CensusRole.SON, ref_member=1, age=18),
                    member(4, person("Ѳотій"), CensusRole.SON, ref_member=1, age=14,
                           comment="в метриках — Ѳока Ѳедоровъ"),
                    member(5, person("Татіяна", "Васильева"), CensusRole.LODGER, ref_member=2, age=27,
                           comment="«у Антона жена», над строкой надписано «сестра»"),
                    member(6, person("Елена", "Васильева"), CensusRole.WIFE, ref_member=2, age=21),
                    member(7, person("Анна"), CensusRole.DAUGHTER, ref_member=2, age=3),
                    # ai: В росписи его нет — погребёнъ 10.05.1810; восстановлен по «вдова Ѳедора Антонова»,
                    # ai: как в ИР 1810 г.
                    member(8, person("Ѳедоръ", "Харитоновъ"), None, ref_member=1, spouse_member=1, hidden=True),
                    ),
          household("53",
                    member(1, person("Родіонъ", "Кондратьевъ"), CensusRole.HEAD, age=66),
                    member(2, person("Овдотья", "Петрова"), CensusRole.WIFE, ref_member=1, age=65),
                    member(3, person("Іуда"), CensusRole.SON, ref_member=1, age=36),
                    member(4, person("Осипъ"), CensusRole.SON, ref_member=1, age=24),
                    member(5, person("Петръ"), CensusRole.SON, ref_member=1, age=21),
                    member(6, person("Меланья", "Петрова"), CensusRole.WIFE, ref_member=3, age=34),
                    member(7, person("Анна", "Тимоѳева"), CensusRole.WIFE, ref_member=4, age=22),
                    member(8, person("Офимья", "Петрова"), CensusRole.WIFE, ref_member=5, age=20),
                    member(9, person("Афонасій"), CensusRole.SON, ref_member=3, age=10),
                    member(10, person("Анна"), CensusRole.DAUGHTER, ref_member=3, age=9),
                    member(11, person("Офимья", "Харитонова"), CensusRole.DAUGHTER_IN_LAW, ref_member=1, age=41,
                           marital_status=WIDOW, comment="«вдова»; вдова Трофима Родіонова"),
                    member(12, person("Ѳедоръ"), CensusRole.SON, ref_member=11, age=11),
                    member(13, person("Овдотья"), CensusRole.DAUGHTER, ref_member=11, age=14),
                    # ai: В росписи его нет — умер 13.03.1806; восстановлен по «вдова Офимья Харитонова»
                    member(14, person("Трофимъ"), None, ref_member=11, spouse_member=11, parent_member=1, hidden=True),
                    ),
          ),
    *page("238об",
          # ai: «Казеннаго вѣдомства деревни Коннова крестьяне:» — так, «Коннова», как в книгах Степанькова
          # ai: (венчанія 1819, 1821, 1830); в ИР 1810 г. тот же раздел — «деревни Кононова». ⇒ Конново
          # ai: невест Нижней Вереи = Кононово прихода Дмитриевых Гор. Раздел — с двора 124 до итога.
          # ai: 🏆 **СЕМЬЯ АКСИНЬИ ЛЕОНТЬЕВОЙ** (НВ, линия Гусевых: жена Ипполита Ефимова, венч. 4.02.1819,
          # ai: ГАВО 556-106-390 л. 94об). Тот же двор — ИР 1810 г. № 135 (с братом Леонтія Миной); все
          # ai: возрасты +4…+5 к 1810 г. Мины с женой в этом дворе уже нет.
          # ai: reviewed=False: прочитано 21.12.2026 сессией ИИ (свип при 0.3×, имена при 1×, цифры при 3×),
          # ai: ждёт вычитки владельцем.
          household("124",
                    member(1, person("Леонтій", "Семіоновъ", status=KAZENNYJ_PEASANT_MALE, residence="Кононово"),
                           CensusRole.HEAD, age=46),
                    member(2, person("Ѳекла", "Власова", status=KAZENNYJ_PEASANT_FEMALE, residence="Кононово"),
                           CensusRole.WIFE, ref_member=1, age=44),
                    member(3, person("Антонъ", status=KAZENNYJ_PEASANT_MALE, residence="Кононово"),
                           CensusRole.SON, ref_member=1, age=21),
                    # ai: «11»: первая единица с крючком похожа на 7; ИР 1810 г. — 6 ⇒ 11
                    member(4, person("Самуилъ", status=KAZENNYJ_PEASANT_MALE, residence="Кононово"),
                           CensusRole.SON, ref_member=1, age=11),
                    member(5, person("Ѳедоръ", status=KAZENNYJ_PEASANT_MALE, residence="Кононово"),
                           CensusRole.SON, ref_member=1, age=8),
                    # ai: Офимья — вероятно «Офимья Леонтьева», жена кононовскаго Степана Никифорова, † 1825
                    # ai: 25 лет (ДГ МК 1825 ч. 3); здесь 17 ⇒ ок. 1798
                    member(6, person("Офимья", status=KAZENNYJ_PEASANT_FEMALE, residence="Кононово"),
                           CensusRole.DAUGHTER, ref_member=1, age=17),
                    member(7, person("Оксинья", status=KAZENNYJ_PEASANT_FEMALE, residence="Кононово"),
                           CensusRole.DAUGHTER, ref_member=1, age=15),
                    member(8, person("Василиса", "Евдокимова", status=KAZENNYJ_PEASANT_FEMALE, residence="Кононово"),
                           CensusRole.WIFE, ref_member=3, age=21),
                    # ai: «Вдова Ирина Власова 52, дочь ея солдатка Настасья Сергѣева 21» — родство с главой не
                    # ai: сказано (в ИР 1810 г. при ней сын Василій 18)
                    member(9, person("Ирина", "Власова", status=KAZENNYJ_PEASANT_FEMALE, residence="Кононово"),
                           CensusRole.LODGER, ref_member=1, age=52, marital_status=WIDOW),
                    member(10, person("Настасья", "Сергѣева", status=SOLDIER_WIFE, residence="Кононово"),
                           CensusRole.DAUGHTER, ref_member=9, age=21, comment="«солдатка»"),
                    reviewed=False),
          ),
    defaults=RecordDefaults(residence="Дмитриевы Горы", status_male=BATASHEV_PEASANT,
                            status_female=BATASHEV_PEASANT_FEMALE),
    **CONFESSION_LIST,
)
