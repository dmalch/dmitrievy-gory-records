from corpus.statuses import SHEPELEV_PEASANT, SHEPELEV_PEASANT_FEMALE
from verso.ru.dsl import (CensusRole, Month, RecordDefaults, census_records, household, member,
                          page, person)

# ai: Ревизская сказка 9-й ревизии, 1850 г., с. Дмитриевы Горы.
# ai: **ГАВО ф. 301 оп. 5 д. 629, лл. 1021об–1022об** (сканы ЭЧЗ 1074–1075).
# ai: Дело — «Ревизские сказки 9-й ревизии помещичьих крестьян Меленковского уезда
# ai: с литера «Р» по «Я»»; село лежит на сканах 1055–1120, сказка от 7 сентября 1850 г.
# ai:
# ai: ⚠ Помещичьи сказки подшиты ПО ФАМИЛИИ ВЛАДЕЛЬЦА, не по селению. Дмитриевы Горы —
# ai: за Шепелевыми (литера «Ш»), что подтверждает и МК 1859 г.: «крестьянинъ отчины
# ai: Гг. Шепелевыхъ».
# ai:
# ai: ⚠ В этом деле каждый двор — отдельная сказка, мужская и женская страницы стоят
# ai: рядом на одном скане, поэтому жёны и дочери названы сразу.
# ai:
# ai: Двор прочитан один раз, при зуме 2.6–5.5×, обратной сверки не было.
# ai: Вычитано в Verso 10.10.2026.

census = census_records(
    "ГАВО",
    "301",
    "5",
    "629",
    "Дмитриевы Горы",
    1850,
    *page("1021об-1022об",
          household("45",
                    # ai: Родоначальникъ двора — Ѳедоръ; у него трое сыновей: Антонъ, Игнатъ и Ѳока. В ревизии
                    # ai: 1858 г. этот же двор идёт под № 42 (по 9-й ревизии — 45), и там на строке Антона
                    # ai: стоит фамилия «Кикеевъ»
                    member(1, person("Антонъ", "Федоровъ"), CensusRole.HEAD, age=54, previous_age=38),
                    member(2, person("Елена", "Васильева"), CensusRole.WIFE, ref_member=1, age=54),
                    member(3, person("Осипъ"), CensusRole.SON, ref_member=1, previous_age=15,
                           departure_year=1840, departure_reason="отдан в рекруты"),
                    # ai: в графе прошлой ревизии — «новорожденный»
                    member(4, person("Макаръ"), CensusRole.SON, ref_member=3, age=10,
                           comment="«Осиповъ сынъ»"),
                    member(5, person("Петръ"), CensusRole.SON, ref_member=1, age=28, previous_age=12),
                    member(6, person("Ольга", "Никифорова"), CensusRole.WIFE, ref_member=5, age=27),
                    member(7, person("Авдотья"), CensusRole.DAUGHTER, ref_member=5, age=6),
                    # ai: «Настасья» — несомненно: перечитано 12.10.2026 при 9× (л. 1074), круглое «с» после «На» и
                    # ai: перед «ья», «л» нет (ср. «Елена», «Васильева» той же руки). ИР 1855 г. и РС 1858 г. зовут
                    # ai: её «Наталья» (10 и 12 лет) — одна девочка, имя расходится в источниках; свод —
                    # ai: natalja_petrovna_1845
                    member(8, person("Настасья"), CensusRole.DAUGHTER, ref_member=5, age=5),
                    member(9, person("Андрей"), CensusRole.SON, ref_member=1, age=24, previous_age=8),
                    member(10, person("Василиса", "Никитина"), CensusRole.WIFE, ref_member=9, age=27),
                    # ai: первое чтение при 4.2× — «Сосипатра»; вычитка дала «Секлетея»
                    member(11, person("Секлетея"), CensusRole.DAUGHTER, ref_member=9, age=3),
                    # ai: в графе прошлой ревизии — «новорожденный»
                    member(12, person("Иванъ"), CensusRole.SON, ref_member=9, age=4),
                    # ai: в графе прошлой ревизии — «новорожденный». С Романомъ Андреевичемъ, погребённымъ в
                    # ai: 1913 г. «61» (⇒ ок. 1852), не сведён: возрасты расходятся
                    member(13, person("Раманъ"), CensusRole.SON, ref_member=9, age=1),
                    member(14, person("Максимъ"), CensusRole.SON, ref_member=1, age=20, previous_age=4),
                    # ai: 🔴 та самая пара из МК 1859 и 1869 гг. Ревизия решает спор корпуса «Максимъ vs Мемнонъ» в
                    # ai: пользу Максима
                    member(15, person("Федора", "Петрова"), CensusRole.WIFE, ref_member=14, age=20),
                    member(16, person("Игнатъ", "Федоровъ"), CensusRole.BROTHER, ref_member=1,
                           age=52, previous_age=36, comment="«Антона Федорова братъ»"),
                    member(17, person("Авдотья", "Иванова"), CensusRole.WIFE, ref_member=16,
                           age=49),
                    # ai: 🔴 «Игнатовъ сынъ Фролъ». Ревизия 1858 г. пишет так же, и на женской странице — «Фрола
                    # ai: Игнатова жена». ⇒ Фролъ ИГНАТОВИЧЪ. Чтение метрики 1883 г. «Флор назван сам =
                    # ai: Иоанновичъ» надо перепроверить по скану
                    member(18, person("Фролъ"), CensusRole.SON, ref_member=16, age=20, previous_age=4),
                    # ai: В корпусе «Екатерина Ивановна» погребена в 1911 г. 79 лет ⇒ род. ок. 1832, что к
                    # ai: Фролу подходит; не сведена
                    member(19, person("Екатерина", "Иванова"), CensusRole.WIFE, ref_member=18,
                           age=20),
                    # ai: в графе прошлой ревизии — «новорожденный»
                    member(20, person("Василій"), CensusRole.SON, ref_member=18, age=1),
                    # ai: 🔴 «Ѳедоръ Игнатьевъ» корпуса: погребён 1909 в 76 л. ⇒ ок. 1833
                    member(21, person("Федоръ"), CensusRole.SON, ref_member=16, age="16½",
                           previous_age="½"),
                    # ai: в графе прошлой ревизии — «новорожденный»; тёзка племянника (чл. 20)
                    member(22, person("Василій"), CensusRole.SON, ref_member=16, age=11),
                    # ai: 🔴🔴🔴 СЕЛЬСКІЙ ѲОКА НАЗВАН. Проход по метрикам знал его только по отчествам детей. Не
                    # ai: путать с Ѳокой Митрофановымъ казённой деревни Кононовой (†1872)
                    member(23, person("Фока", "Федоровъ"), CensusRole.BROTHER, ref_member=1,
                           previous_age=32, departure_year=1847, departure_reason="умер"),
                    member(24, person("Марья", "Семенова"), CensusRole.WIFE, ref_member=23,
                           age=47),
                    # ai: 🔴 «Ѳедосья Ѳокина» МК 1859 г., жена Селиверста Алексѣева (двор 145/135 ревизии 1858 г.).
                    # ai: Возраст не читается
                    member(25, person("Федосья"), CensusRole.DAUGHTER, ref_member=23, age=18),
                    # ai: 🔴 «Павелъ Ѳокинъ Кекевъ» МК 1880 г.; погребён 1901 в 61 г.
                    member(26, person("Павелъ"), CensusRole.SON, ref_member=23, age=14),
                    # ai: 🔴 погребён 1881 в 42 г. ⇒ род. 1839 — сходится день в день
                    member(27, person("Иванъ"), CensusRole.SON, ref_member=23, age=11),
                    # ai: 🔴 «Алексій Ѳокинъ» МК 1872 г. (сын Сильвестръ), хозяин двора 3 переписи 1897 г. (53 г.),
                    # ai: **погребён 20 мая 1897 г. пятидесяти четырёх лет** (д.197 л. 253об). ✅ **ТРОЕ СЫНОВЕЙ —
                    # ai: И ЭТО ВЕРНО** (проверено 16.09.2026). Прежде здесь стояла тревога: «Аникиты Ѳокина,
                    # ai: погребённого в 1897 г. 54 лет, в дворе НЕТ, а Ѳока умер в 1847 и позже зачать его не
                    # ai: мог». Тревога снята — **никакого Аникиты не было**: имя в записи 1897 г. перечитано как
                    # ai: **«Аликсѣй»**, то есть это сам Алексѣй, третий из троих. Ревизия и метрика согласны, и
                    # ai: лишний сын из рода уходит
                    member(28, person("Алексей"), CensusRole.SON, ref_member=23, age=5)),
          ),
    # ai: Двор 44 — на том же развороте выше двора 45 (скан 1074, верх листа). Записан 21.12.2026 после двора 45,
    # ai: чтобы ключи уже выложенных союзов не сдвинулись. Вычитан владельцем 26.12.2026.
    # ai: Тот же двор: РС-8 1834 г. семья 48 (Ефремъ Дмитріевъ) и РС-10 1858 г. двор 41 (Осипъ Ефремовъ).
    *page("1021об-1022",
          household("44",
                    member(1, person("Тимофей", "Ефремовъ"), CensusRole.HEAD, previous_age=36,
                           departure_year=1844, departure_reason="умер"),
                    # ai: в 1834 г. — «Ефрема Дмитріева сына Тимоѳея сынъ Трафимъ» 5 лѣтъ
                    member(2, person("Трафимъ"), CensusRole.SON, ref_member=1, age=21, previous_age=5),
                    member(3, person("Яковъ"), CensusRole.SON, ref_member=1, age="16 лет 5 мес",
                           previous_age="5 мес"),
                    # ai: в графе прошлой ревизии — «новорожденный». Вторая цифра возраста похожа и на «9»; РС-10
                    # ai: 1858 г. даёт ему по 9-й ревизии 12
                    member(4, person("Ефимъ"), CensusRole.SON, ref_member=1, age=12),
                    member(5, person("Настасья", "Иванова"), CensusRole.WIFE, ref_member=1, age=50,
                           comment="в РС-10 1858 г. «Осипа Ефремова сноха» названа «Наталья Иванова», 57"),
                    member(6, person("Осипъ", "Ефремовъ"), CensusRole.BROTHER, ref_member=1, age=35,
                           previous_age=19, comment="«Тимофея Ефремова братъ»"),
                    member(7, person("Прасковья", "Васильева"), CensusRole.WIFE, ref_member=6, age=35),
                    # ai: Дмитрій и Никонъ — под одной скобкой «новорожденные» в графе прошлой ревизии
                    member(8, person("Дмитрій"), CensusRole.SON, ref_member=6, age=11),
                    # ai: имя при 2.5× — «Никонъ» (РС-10 1858 г.: «Никонъ», по 9-й ревизии «0,5», умер 1857)
                    member(9, person("Никонъ"), CensusRole.SON, ref_member=6, age="½"),
                    member(10, person("Анна"), CensusRole.DAUGHTER, ref_member=6, age=9),
                    member(11, person("Федора"), CensusRole.DAUGHTER, ref_member=6, age=5),
                    # ai: 🔴 Линия Ксении Емельяновны Кекевой. Первоначально: «Тимофея Ефремова племянницы
                    # ai: Анна, Аксинья — Емельяновы». Поздней рукой вписано «а Солдатки Матрены Михайловой
                    # ai: дочери» и сбоку «по пред. Палаты 17 февр. 1861 г. № 1694». Их отец — Емельянъ, сын
                    # ai: Ефрема Дмитріева, отданный в рекруты в 1828 г. (РС-8 1834 г. семья 48). Возрасты
                    # ai: (поверх них приписка) прочла вычитка владельца 26.12.2026: 6 и 3
                    member(12, person("Анна", "Емельянова"), CensusRole.NIECE, ref_member=1,
                           age=6,
                           parent_member=-1,
                           comment="«Тимофея Ефремова племянницы, а Солдатки Матрены Михайловой дочери»"),
                    member(13, person("Аксинья", "Емельянова"), CensusRole.NIECE, ref_member=1,
                           age=3,
                           parent_member=-1,
                           comment="«Тимофея Ефремова племянницы, а Солдатки Матрены Михайловой дочери»"),
                    # ai: Емельянъ — братъ Тимофея (племянницы с отчеством «Емельяновы»), во дворе его нет:
                    # ai: отданъ въ рекруты в 1828 г. (РС-8 1834 г. семья 48, чл. 5)
                    member(-1, person("Емельянъ"), CensusRole.BROTHER, hidden=True),
                    member(-2, person("Матрона", "Міхайлова"), CensusRole.WIFE, ref_member=-1, hidden=True)),
          ),
    record_day=7,
    record_month=Month.SEPTEMBER,
    prev_revision_year=1834,
    defaults=RecordDefaults(residence="Дмитриевы Горы", status_male=SHEPELEV_PEASANT,
                            status_female=SHEPELEV_PEASANT_FEMALE),
)
