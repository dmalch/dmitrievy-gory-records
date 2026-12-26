from corpus.statuses import BATASHEV_PEASANT, BATASHEV_PEASANT_FEMALE
from verso.ru.dsl import (CONFESSION_LIST, CensusRole, RecordDefaults, census_records, household,
                          member, page, person)
from verso.ru.dsl.marital_status import WIDOW
from verso.ru.dsl.statuses import KAZENNYJ_PEASANT_FEMALE, KAZENNYJ_PEASANT_MALE

# ai: Исповедная роспись 1810 г., с. Дмитриевы Горы, церковь Покрова Пресвятыя Богородицы.
# ai: **ГАВО ф. 556 оп. 111 д. 232, лл. 473–491об** (заказ № 5003, получен 28.10.2026; Photos
# ai: «Дмитриевы Горы 1810 ИР (ГАВО 556-111-232)», pk 3758). Раздел кончается итогом на л. 491об —
# ai: заказанные лл. 492–492об к нему не относятся.
# ai:
# ai: Взяты (`../families/Кикеевы.md`):
# ai: - двор 51 (л. 478) — Васильевы, вопрос 69. 🏆 **БРАТ, КОТОРОГО РС-7 1816 Г. НЕ НАЗЫВАЕТ:**
# ai:   «Семіонъ 35, Иванъ 26, Петръ 16 — Васильевы; у Семіона жена Оксинья Кондратьева 34, дѣти
# ai:   ихъ Варвара 11, Марья 9; у Ивана жена Овдотья Макарова 26, сынъ ихъ Несторъ 2,5». Отец
# ai:   Нестора, восстановленный в сказке 1816 г. (чл. 9, hidden), — **Иванъ Васильевъ**, жена его
# ai:   **Авдотья Макарова**; Несторъ род. ок. 1807–08 (как по РС-7 1816 г.: 4 в 1811 г.).
# ai:   🆕 У Семёна есть и старшая дочь **Варвара**.
# ai:   Марья 9 ⇒ ок. 1801, как в РС-7 1816 г. (14) и ИР 1815 г. (14).
# ai: - двор 55 (л. 478об) — Василій Харитоновъ с женой Овдотьей Арефьевой и детьми, а с ними
# ai:   «вдова Ѳедора Антонова» с сыновьями (младший — «Ѳокей»): **Ѳедоръ Харитоновъ уже умер**
# ai:   (погр. 10.05.1810).
# ai: - двор 56 — Родіонъ Кондратьевъ; «у Родіона сноха вдова Офимья Харитонова» с детьми.
# ai:
# ai: Вычитано в Verso 03.11.2026 (прочитано 28.10.2026 по кадрам 530 и 540 при ~1.6×).

census = census_records(
    "ГАВО", "556", "111", "232", "Дмитриевы Горы", 1810,
    *page("478",
          household("51",
                    member(1, person("Семіонъ", "Васильевъ"), CensusRole.HEAD, age=35, source_number=202),
                    member(2, person("Иванъ", "Васильевъ"), CensusRole.BROTHER, ref_member=1, age=26, source_number=203),
                    member(3, person("Петръ", "Васильевъ"), CensusRole.BROTHER, ref_member=1, age=16, source_number=204),
                    member(4, person("Оксинья", "Кондратьева"), CensusRole.WIFE, ref_member=1, age=34, source_number=224),
                    member(5, person("Варвара"), CensusRole.DAUGHTER, ref_member=1, age=11, source_number=225),
                    member(6, person("Марья"), CensusRole.DAUGHTER, ref_member=1, age=9, source_number=226),
                    member(7, person("Овдотья", "Макарова"), CensusRole.WIFE, ref_member=2, age=26, source_number=227),
                    member(8, person("Несторъ"), CensusRole.SON, ref_member=2, age="2,5", source_number=205),
                    ),
          ),
    *page("478об",
          household("55",
                    member(1, person("Василій", "Харитоновъ"), CensusRole.HEAD, age=44, source_number=221),
                    member(2, person("Овдотья", "Арефьева"), CensusRole.WIFE, ref_member=1, age=31, source_number=244),
                    member(3, person("Родіонъ"), CensusRole.SON, ref_member=1, age=2, source_number=222),
                    # ai: Татіана (ок. 1793) родилась до венчания Василия с Овдотьей Арефьевой (17.04.1803) — дочь
                    # ai: первой жены, Аксиньи Никиѳоровой (10), как в ИР 1805 г.; secondary_* закрывает ей союз с
                    # ai: Овдотьей (m2) — иначе у ребёнка две матери
                    member(4, person("Татіана"), CensusRole.DAUGHTER, ref_member=1, parent_member=10, age=17,
                           secondary_role=CensusRole.DAUGHTER, secondary_ref_member=10, source_number=245),
                    member(5, person("Ѳедора", "Антонова"), CensusRole.LODGER, ref_member=1, age=52, marital_status=WIDOW,
                           comment="жена Ѳедора Харитонова, брата главы", source_number=246),
                    member(6, person("Антонъ"), CensusRole.SON, ref_member=5, age=16, source_number=223),
                    member(7, person("Игнатій"), CensusRole.SON, ref_member=5, age=13, source_number=224),
                    member(8, person("Ѳокей"), CensusRole.SON, ref_member=5, age=9, source_number=225),
                    # ai: В росписи его нет — погребёнъ 10.05.1810; восстановлен по «вдова Ѳедора Антонова»
                    member(9, person("Ѳедоръ", "Харитоновъ"), None, ref_member=5, spouse_member=5, hidden=True),
                    # ai: В росписи её нет — умерла до 1803 г.; восстановлена, как в ИР 1805 г., по ревизии 1782 г.
                    # ai: и по венчанію 1803 г. Василия «вторымъ бракомъ»
                    member(10, person("Аксинья", "Никиѳорова"), None, ref_member=1, spouse_member=1, hidden=True),
                    ),
          household("56",
                    member(1, person("Родіонъ", "Кондратьевъ"), CensusRole.HEAD, age=61, source_number=226),
                    member(2, person("Овдотья", "Петрова"), CensusRole.WIFE, ref_member=1, age=53, source_number=247),
                    member(3, person("Іуда"), CensusRole.SON, ref_member=1, age=31, source_number=227),
                    member(4, person("Осипъ"), CensusRole.SON, ref_member=1, age=19, source_number=228),
                    member(5, person("Петръ"), CensusRole.SON, ref_member=1, age=15, source_number=229),
                    member(6, person("Маланья", "Петрова"), CensusRole.WIFE, ref_member=3, age=31, source_number=248),
                    member(7, person("Афонасій"), CensusRole.SON, ref_member=3, age=5, source_number=230),
                    member(8, person("Анна"), CensusRole.DAUGHTER, ref_member=3, age=2, source_number=249),
                    member(9, person("Анна", "Тимоѳѣева"), CensusRole.WIFE, ref_member=4, age=19, source_number=250),
                    member(10, person("Офимья", "Харитонова"), CensusRole.DAUGHTER_IN_LAW, ref_member=1, age=33,
                           marital_status=WIDOW, comment="«у Родіона сноха вдова»; вдова Трофима Родіонова († 13.03.1806)", source_number=251),
                    member(11, person("Федоръ"), CensusRole.SON, ref_member=10, age=7, source_number=231),
                    member(12, person("Овдотья"), CensusRole.DAUGHTER, ref_member=10, age=10, source_number=252),
                    # ai: В росписи его нет — умер 13.03.1806; восстановлен по «у Родіона сноха вдова»
                    member(13, person("Трофимъ"), None, ref_member=10, spouse_member=10, parent_member=1, hidden=True),
                    ),
          ),
    *page("486об",
          # ai: «Казеннаго вѣдомства деревни Кононова крестьяне:» — с двора 135 (низ л. 486об) до итога.
          # ai: 🏆 **СЕМЬЯ АКСИНЬИ ЛЕОНТЬЕВОЙ** (Нижняя Верея, линия Гусевых: жена Ипполита Ефимова,
          # ai: венч. 4.02.1819, «деревни Коннова», ГАВО 556-106-390 л. 94об). Тот же двор в ИР 1815 г. —
          # ai: № 124, где та же деревня написана «Коннова»: Конново книг Степанькова = Кононово прихода
          # ai: Дмитриевых Гор. Возрасты двух росписей сходятся (+4…+5 за пять лет, у Ѳеклы +9).
          # ai: Двор продолжается на л. 487 (вдова Ирина Власова с сыном) — до двора 136.
          # ai: Прочитано 21.12.2026 сессией ИИ (свип при 0.3×, имена при 1×, цифры при 3×); вычитано
          # ai: владельцем на странице 25.12.2026.
          household("135",
                    member(1, person("Леонтій", "Семіоновъ", status=KAZENNYJ_PEASANT_MALE, residence="Кононово"),
                           CensusRole.HEAD, age=42, source_number=550),
                    member(2, person("Мина", "Семіоновъ", status=KAZENNYJ_PEASANT_MALE, residence="Кононово"),
                           CensusRole.BROTHER, ref_member=1, age=32,
                           comment="«Леонтій, Мина — Семіоновы»: братья по общей скобке, слова «братъ» в строке нет", source_number=551),
                    member(3, person("Ѳекла", "Власова", status=KAZENNYJ_PEASANT_FEMALE, residence="Кононово"),
                           CensusRole.WIFE, ref_member=1, age=35, source_number=616),
                    member(4, person("Антонъ", status=KAZENNYJ_PEASANT_MALE, residence="Кононово"),
                           CensusRole.SON, ref_member=1, age=16, source_number=552),
                    member(5, person("Самуилъ", status=KAZENNYJ_PEASANT_MALE, residence="Кононово"),
                           CensusRole.SON, ref_member=1, age=6, source_number=553),
                    member(6, person("Ѳедоръ", status=KAZENNYJ_PEASANT_MALE, residence="Кононово"),
                           CensusRole.SON, ref_member=1, age=3, source_number=554),
                    member(7, person("Офимья", status=KAZENNYJ_PEASANT_FEMALE, residence="Кононово"),
                           CensusRole.DAUGHTER, ref_member=1, age=12, source_number=617),
                    # ai: Аксинья Леонтьева, венч. 1819 в Степанькове за Ипполита Ефимова (НВ). Здесь 10 ⇒ ок. 1800;
                    # ai: в ИР 1815 г. 15 ⇒ ок. 1800; сказки НВ 1834/1850/1857 дают ок. 1805 — ИР ближе к
                    # ai: венчанию (19 лет в 1819 г.)
                    member(8, person("Оксинья", status=KAZENNYJ_PEASANT_FEMALE, residence="Кононово"),
                           CensusRole.DAUGHTER, ref_member=1, age=10, source_number=618),
                    member(9, person("Марья", "Абрамова", status=KAZENNYJ_PEASANT_FEMALE, residence="Кононово"),
                           CensusRole.WIFE, ref_member=2, age=30, source_number=619),
                    member(10, person("Васса", "Евдокимова", status=KAZENNYJ_PEASANT_FEMALE, residence="Кононово"),
                           CensusRole.WIFE, ref_member=4, age=16,
                           comment="в ИР 1815 г. она же «Василиса Евдокимова», 21", source_number=620),
                    # ai: Строки 11–12 стоят уже на л. 487: «вдова Ирина Власова 47, сынъ ея Василій 18». Как она
                    # ai: связана с главой, строка не говорит; в ИР 1815 г. у неё дочь «солдатка Настасья Сергѣева» ⇒
                    # ai: муж — Сергѣй, не из Семіоновых; одно отчество с Ѳеклой Власовой — может быть, её сестра (догадка)
                    member(11, person("Ирина", "Власова", status=KAZENNYJ_PEASANT_FEMALE, residence="Кононово"),
                           CensusRole.LODGER, ref_member=1, age=47, marital_status=WIDOW, source_number=621),
                    member(12, person("Василій", status=KAZENNYJ_PEASANT_MALE, residence="Кононово"),
                           CensusRole.SON, ref_member=11, age=18, source_number=555)),
          ),
    defaults=RecordDefaults(residence="Дмитриевы Горы", status_male=BATASHEV_PEASANT,
                            status_female=BATASHEV_PEASANT_FEMALE),
    **CONFESSION_LIST,
)
