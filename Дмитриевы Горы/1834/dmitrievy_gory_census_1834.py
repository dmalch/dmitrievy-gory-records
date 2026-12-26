from corpus.statuses import SHEPELEV_PEASANT, SHEPELEV_PEASANT_FEMALE
from verso.ru.dsl import (CensusRole, Month, RecordDefaults, census_records, household, member,
                          page, person)

# ai: Ревизская сказка 8-й ревизии, 1834 г., с. Дмитриевы Горы.
# ai: **ГАВО ф. 301 оп. 5 д. 485, л. 128об** (скан ЭЧЗ 0130), сказка от 1 апреля 1834 г.
# ai:
# ai: Дело — «Ревизские сказки 8-ой ревизии помещичьих крестьян Меленковского уезда»
# ai: (без литер в заголовке). Раздел села — сканы **0105–0178**; порядок селений в деле:
# ai: Шиморское (л.16об) → Казнево (л.56об) → Санчуры (л.96об) → **Дмитриевы Горы** →
# ai: Урваново → … → Мотмос, Песочная, Черная → Железницкий завод.
# ai:
# ai: 🔴 **ЭТО ВОСЬМОЕ КОЛЕНО РОДА КИКЕЕВЫХ.** Двор 49 — тот же, что № 45 ревизии 1850 г. и
# ai: № 42 ревизии 1858 г.: соседний двор 50 «Данила Максимовъ» стоит в 1850 г. под № 46,
# ai: то есть порядок дворов между ревизиями сохранён со сдвигом на 4.
# ai:
# ai: ✅ **ВСЕ ВОЗРАСТЫ СХОДЯТСЯ С РЕВИЗИЕЙ 1850 г. БЕЗ ЕДИНОГО ИСКЛЮЧЕНИЯ**: Антонъ 38→54,
# ai: Игнатъ 36→52, Ѳока 32 (умеръ 1847), Осипъ 15 (рекрутъ 1840), Петръ 12→28, Андрей 8→24,
# ai: Максимъ 4→20, Фролъ 4→20, Ѳедоръ полгода→16½, Елена 38→54.
# ai:
# ai: Прочитано один раз при 3×; скан этого дела заметно чище, чем 1858 г.
# ai: Вычитано в Verso 09.10.2026.
# ai:
# ai: Позже добавлены семья 48 (лл. 125об-126, скан 0129) и семья 8 (лл. 111об-112, скан 0115),
# ai: вычитаны 25.12.2026.

census = census_records(
    "ГАВО",
    "301",
    "5",
    "485",
    "Дмитриевы Горы",
    1834,
    *page("128об",
          household("49",
                    member(1, person("Антонъ", "Федоровъ"), CensusRole.HEAD, age=38, previous_age=20),
                    # ai: 🔴🔴🔴 «Антона Ѳедорова МАТЬ» — вдова Ѳедора, родоначальника двора; род. ок. 1766. Её
                    # ai: отчество АНТОНОВА объясняет, почему старший внук назван Антономъ. Восьмое колено рода
                    # ai: Кикеевых
                    member(2, person("Федора", "Антонова"), CensusRole.MOTHER, ref_member=1, age=68),
                    # ai: «Егоже сестра» — ДВОЮРОДНАЯ (09.10.2026): это «Татьяна, Василья Харитонова дочь, 25»
                    # ai: ревизии 1816 г. того же двора — род. ок. 1791 по обеим сказкам, и родной сестры того
                    # ai: же года там нет. Писец дал ей отчество братьев. Незамужняя «Татьяна Васильева,
                    # ai: дѣвка» — кума с Ѳокой 1817 № 28 и 1821 № 55 и у Антона 1826 № 50; замужняя
                    # ai: «Татьяна Ѳедорова, женка» 1818–1824 гг. — другая. Отец — скрытый член 19
                    member(3, person("Татьяна", "Федорова"), CensusRole.SISTER, ref_member=1, age=43,
                           parent_member=19),
                    # ai: в 1850 г. «Елена Васильева, 54» — сходится
                    member(4, person("Елена"), CensusRole.WIFE, ref_member=1, age=38),
                    member(5, person("Праскева"), CensusRole.DAUGHTER, ref_member=1, age=10),
                    # ai: в 1850 г. «15, отданъ въ рекруты въ 1840»; его сынъ Макаръ растёт в дворе деда (ИР
                    # ai: 1855, двор 21)
                    member(6, person("Осипъ"), CensusRole.SON, ref_member=1, age=15),
                    # ai: в 1850 г. 12 → 28
                    member(7, person("Петръ"), CensusRole.SON, ref_member=1, age=12,
                           comment="по прошлой (7-й) ревизии новорожденный"),
                    # ai: в 1850 г. 8 → 24; отданъ въ рекруты въ 1853 г. (РС 1858)
                    member(8, person("Андрей"), CensusRole.SON, ref_member=1, age=8,
                           comment="по прошлой (7-й) ревизии новорожденный"),
                    # ai: в 1850 г. 4 → 20. Мужъ Ѳедоры Петровой, пара МК 1859 и 1869 гг.
                    member(9, person("Максимъ"), CensusRole.SON, ref_member=1, age=4,
                           comment="по прошлой (7-й) ревизии новорожденный"),
                    # ai: 🔴 «Антона Ѳедорова братъ». ЛИНИЯ ДВОРА 3 (1897) идёт НЕ через него, а через третьего брата
                    # ai: Ѳоку — см. families/Кикеевы.md
                    member(10, person("Игнатъ", "Федоровъ"), CensusRole.BROTHER, ref_member=1,
                           age=36, previous_age=18),
                    # ai: в 1850 г. «Авдотья Иванова»; к 1855 г. Игнатій уже вдовъ
                    member(11, person("Авдотья"), CensusRole.WIFE, ref_member=10, age=33),
                    member(12, person("Афимья"), CensusRole.DAUGHTER, ref_member=10, age=14),
                    member(13, person("Екатерина"), CensusRole.DAUGHTER, ref_member=10, age=7),
                    # ai: в 1850 г. 4 → 20; «Игнатовъ сынъ» — как в РС 1850 и 1858 гг.
                    member(14, person("Фролъ"), CensusRole.SON, ref_member=10, age=4),
                    # ai: «новорожденный» ⇒ род. ок. середины 1833 г.; в 1850 г. ½ → 16½, погребён 1909 в 76
                    # ai: л. Хозяин двора 4 переписи 1897 г.
                    member(15, person("Федоръ"), CensusRole.SON, ref_member=10, age="полгода"),
                    # ai: 🔴🔴🔴 «Антона Ѳедорова вторый братъ». СЕДЬМОЕ КОЛЕНО РОДА КИКЕЕВЫХ: его сын Алексій (род. ок.
                    # ai: 1845, здесь ещё не родился) — хозяин двора 3 переписи 1897 г. Умеръ въ 1847 г. (РС-9
                    # ai: 1850)
                    member(16, person("Фока", "Федоровъ"), CensusRole.BROTHER, ref_member=1,
                           age=32, previous_age=14),
                    # ai: в 1850 г. «Марья Семенова»; в ИР 1855 г. вдова, 51 год, глава двора 22
                    member(17, person("Марья"), CensusRole.WIFE, ref_member=16, age=31),
                    # ai: 🔴 «Ѳедосья Ѳокина» МК 1859 г., жена Сильвестра Алексѣева; в ИР 1855 г. ей 26 при 2 годах
                    # ai: здесь — расхождение в три года
                    member(18, person("Федосья"), CensusRole.DAUGHTER, ref_member=16, age=2),
                    # ai: В сказке его нет: дядя братьев, умеръ 22.06.1812 (МК 1812 ч. 3 № 8). Восстановлен
                    # ai: отцом Татьяны (чл. 3) по ревизии 1816 г., где она «Василья Харитонова дочь».
                    # ai: ref_member не ставится: у скрытого родителя он назвал бы мать его детей
                    member(19, person("Василій", "Харитоновъ"), CensusRole.UNCLE, hidden=True),
                    ),
          ),
    *page("125об-126",
          # ai: --- Семья 48: Ефремъ Дмитріевъ — ОТЕЦ ЕМЕЛЬЯНА, деда линии Ксеніи Емельяновой (21.12.2026) ---
          # ai: Скан ЭЧЗ 0129, обе половины разворота. Вычитано владельцем на странице 25.12.2026. Та же
          # ai: семья — № 44 ревизии 1816 г. (л. 262об: Ефремъ Дмитріевъ 35, сыновья Тимоѳей 14, Андрей 11
          # ai: † 1814, Емельянъ 1, Іосифъ новорожд.; жена Софья 38) и № 44 ревизии 1850 г. (л. 1021об:
          # ai: Тимоѳей † 1844, братъ Осипъ, «Тимоѳея Ефремова племянницы — а Солдатки Матрены Михайловой
          # ai: дочери: Анна, Аксинья Емельяновы»), № 41 ревизии 1858 г. 🔴 Емельянъ «отданъ въ рекруты въ
          # ai: 1828 году» ⇒ он и есть солдат, отец Анны (ок. 1844) и Ксеніи (ок. 1847), чьё отчество пишет
          # ai: женская страница 1858 г. Матрена Михайлова — его жена: сказки прямо этого не говорят, но
          # ai: они венчаны 15.02.1826 (ч. 2 № 8)
          household("48",
                    member(1, person("Ефремъ", "Дмитріевъ"), CensusRole.HEAD,
                           previous_age=39, departure_year=1828, departure_reason="умер"),
                    member(2, person("Тимофей"), CensusRole.SON, ref_member=1,
                           age=36, previous_age=18),
                    member(3, person("Трафимъ"), CensusRole.SON, ref_member=2, age=5,
                           comment="по прошлой (7-й) ревизии новорожденный"),
                    member(4, person("Яковъ"), CensusRole.SON, ref_member=2,
                           age="5 мес",
                           comment="по прошлой (7-й) ревизии новорожденный"),
                    member(5, person("Емельянъ"), CensusRole.SON, ref_member=1,
                           previous_age=5, departure_year=1828, departure_reason="отдан в рекруты"),
                    member(6, person("Осипъ"), CensusRole.SON, ref_member=1,
                           age=19, previous_age=1),
                    member(7, person("Софья"), CensusRole.WIFE, ref_member=1, age=56),
                    member(8, person("Настасья"), CensusRole.WIFE, ref_member=2, age=34),
                    member(9, person("Настасья"), CensusRole.DAUGHTER, ref_member=2, age=8)),
          ),
    # ai: Семья 8 — родительский дом Матрены Михайловой, жены Емельяна Ефремова (семья 48; венчаны
    # ai: 15.02.1826, ч. 2 № 8). Записана 21.12.2026 после семьи 48, чтобы ключи союзов не сдвинулись.
    # ai: Скан 0115. Вычитано владельцем на странице 25.12.2026. Матрены в семье нет: в 1826 г. она
    # ai: вышла замуж, а жён рекрутов сказка не пишет. В РС-7 1816 г. это семья 7 (Андрей Гавриловъ,
    # ai: †1813, и его сыновья Иванъ, Михайла, Дмитрій): «Михайлы Андреева … дочери Матрена 8»
    *page("111об-112",
          household("8",
                    member(1, person("Михаила", "Андрѣевъ"), CensusRole.HEAD, age=52, previous_age=34),
                    member(2, person("Никифоръ"), CensusRole.SON, ref_member=1, age=34, previous_age=16),
                    member(3, person("Максимъ"), CensusRole.SON, ref_member=1, previous_age=14,
                           departure_year=1827, departure_reason="отдан в рекруты"),
                    member(4, person("Иванъ"), CensusRole.SON, ref_member=1, age=30, previous_age=12),
                    member(5, person("Родіонъ"), CensusRole.SON, ref_member=1, age=14,
                           comment="по прошлой (7-й) ревизии новорожденный"),
                    # ai: ⚠ 47 лет ⇒ ок. 1787: Никифору (34), Максиму (ок. 1802) и Ивану (30) она по возрасту
                    # ai: едва ли мать — вторая жена или ошибка в возрасте. Другой жены Михаила документы не
                    # ai: называют, поэтому связь пока общая, по главе двора
                    member(6, person("Анна"), CensusRole.WIFE, ref_member=1, age=47),
                    member(7, person("Варвара"), CensusRole.DAUGHTER, ref_member=1, age=18),
                    member(8, person("Марфа"), CensusRole.DAUGHTER, ref_member=1, age=12),
                    member(9, person("Наталья"), CensusRole.DAUGHTER, ref_member=1, age=3),
                    member(10, person("Акулина"), CensusRole.WIFE, ref_member=2, age=30),
                    member(11, person("Варвара"), CensusRole.DAUGHTER, ref_member=2, age=7),
                    member(12, person("Екатерина"), CensusRole.DAUGHTER, ref_member=2, age=4),
                    # ai: в графе — «году»
                    member(13, person("Пелагея"), CensusRole.DAUGHTER, ref_member=2, age=1),
                    member(14, person("Лукерья"), CensusRole.WIFE, ref_member=4, age=27)),
          ),
    record_day=1,
    record_month=Month.APRIL,
    prev_revision_year=1816,
    defaults=RecordDefaults(residence="Дмитриевы Горы", status_male=SHEPELEV_PEASANT,
                            status_female=SHEPELEV_PEASANT_FEMALE),
)
