from verso.ru.dsl import (CONFESSION_LIST, CensusRole, RecordDefaults, census_records, household,
                          member, page, person)
from verso.ru.dsl.marital_status import WIDOW
from verso.ru.dsl.statuses import (PEASANT_DAUGHTER, PEASANT_FEMALE, PEASANT_MALE, PEASANT_SON,
                                   PEASANT_SPOUSE)

# ai: Исповедная роспись 1785 г., с. Дмитриевы Горы, церковь Покрова Пресвятыя Богородицы.
# ai: **ГАВО ф. 556 оп. 109 д. 6, лл. 165–177об** (заказ № 5003, получен 28.10.2026; Photos
# ai: «Дмитриевы Горы 1785 ИР (ГАВО 556-109-6)», pk 3756). Раздел прихода целый — от заголовка на
# ai: л. 165 до итога на л. 177об. Владельца села в шапке я не читал, поэтому статус не задан.
# ai:
# ai: Взят двор 51 (л. 170) — дом, где после смерти Харитона Петрова живут его вдова и сыновья
# ai: (`../families/Кикеевы.md`).
# ai: 🏆🏆 **ХАРИТОНЪ УМЕРЪ МЕЖДУ ИЮНЕМ 1782 И 1785 ГОДОМ.** В сказке 1782 г. он ещё глава ветви
# ai: в дворе Петра Андреева; здесь вместо него «сноха вдова Марѳа Гаврилова, 41» — жена Харитона по
# ai: сказке 1782 г. — и «дѣти ея: Федоръ, Василей, Евдокея». Пропавшего в 30 книгах Харитона
# ai: (умер «до 1803 г.») роспись отодвигает на двадцать лет назад.
# ai: Главой двора записана «вдова Матрена Савинова, 66» с сыном **Григорей Симіоновъ** —
# ai: в сказке 1782 г. это Матрёна Савельева, жена Симиона Петрова, брата Харитона, и их сын
# ai: Григорей 13. Ни Петра Андреева, ни Симиона в росписи нет ⇒ оба тоже умерли к 1785 г.
# ai: Марѳа названа «у нея сноха», хотя для Матрены она невестка (жена деверя); слово оставлено
# ai: как в подлиннике.
# ai:
# ai: ⚠ Цифры в графах стоят на строку НИЖЕ имени (видно по мужской графе: «20» стоит против
# ai: Евдокеи). Разложены по этому правилу, оно сходится с соседними дворами.
# ai: ⚠ «Евдокея 14» не сходится со сказкой 1782 г. (там Евдокея 3, Дарья 10): возможно, это
# ai: Дарья под другим именем или ошибка росписи — не сведено.
# ai: Нумерация граф в ИР — по полу отдельно (мужчины 263–266, женщины 264–270), поэтому номера
# ai: членов двора здесь — сквозной счёт, а номера граф — в `source_number=` (вычитаны 26.12.2026).
# ai:
# ai: Вычитано в Verso 29.10.2026 (прочитано 28.10.2026 по кадру 330 при ~1.6×).

census = census_records(
    "ГАВО", "556", "109", "6", "Дмитриевы Горы", 1785,
    *page("170",
          household("51",
                    member(1, person("Матрена", "Савинова", status=PEASANT_FEMALE), CensusRole.HEAD, age=66,
                           marital_status=WIDOW, source_number=264),
                    member(2, person("Григорей", "Симіоновъ", status=PEASANT_MALE), CensusRole.SON, ref_member=1, age=20, source_number=263),
                    member(3, person("Прасковія", "Іванова", status=PEASANT_FEMALE), CensusRole.WIFE, ref_member=2, age=19, source_number=265),
                    member(4, person("Евдокея", status=PEASANT_DAUGHTER), CensusRole.DAUGHTER, ref_member=2, age="полгода", source_number=266),
                    member(5, person("Марфа", "Гаврілова", status=PEASANT_FEMALE), CensusRole.DAUGHTER_IN_LAW, ref_member=1, age=41,
                           marital_status=WIDOW, comment="«у нея сноха вдова»; жена Харитона Петрова по сказке 1782 г.", source_number=267),
                    member(6, person("Федоръ", status=PEASANT_MALE), CensusRole.SON, ref_member=5, age=26, source_number=264),
                    member(7, person("Василей", status=PEASANT_MALE), CensusRole.SON, ref_member=5, age=20, source_number=265),
                    member(8, person("Евдокея", status=PEASANT_DAUGHTER), CensusRole.DAUGHTER, ref_member=5, age=14, source_number=268),
                    member(9, person("Феодора", "Антонова", status=PEASANT_SPOUSE), CensusRole.WIFE, ref_member=6, age=26, source_number=269),
                    member(10, person("Григорей", status=PEASANT_SON), CensusRole.SON, ref_member=6, age=6, source_number=266),
                    member(11, person("Ѯенія", "Никифорова", status=PEASANT_SPOUSE), CensusRole.WIFE, ref_member=7, age=18, source_number=270),
                    # ai: В росписи его нет — умер между июнем 1782 и 1785 г.; восстановлен по «сноха вдова
                    # ai: Марфа Гаврілова» и сказке 1782 г., где она — жена Харитона Петрова
                    member(12, person("Харитонъ", "Петровъ"), None, ref_member=5, spouse_member=5, hidden=True),
                    ),
          ),
    # ai: Двор 65 (л. 171, кадр 0007, правая страница) — вдова Екатерина Маркова с сыном Дмитреем
    # ai: Савельевым и его сыном Ефремомъ: Ефремъ Дмитріевъ РС-8 1834 г. (семья 48), дед Ксении
    # ai: Емельяновны. Записан 21.12.2026 после двора 51, чтобы ключи союзов не сдвинулись.
    # ai: Та же семья — РС-4 1782 г., л. 860 (Катерина Маркова 49, Дмитрей 27, Агафья 33, Ефремъ 6,
    # ai: Устинъ 3 — там сын, вычитка 25.12.2026; с Устиніей не сведён). Роспись старит двоих:
    # ai: Екатерине 63 против 52, Дмитрею 36 против 30.
    # ai: ⚠ В верхних строках двора цифры стоят на строку НИЖЕ имени (как в дворе 51): «6» в мужской
    # ai: графе — против Устиніи, «2» в женской — против Григорея. Разложены по этому правилу; с
    # ai: «у него племянника» цифры встают вровень с именами.
    # ai: Григорей записан «у него племянникъ». Чей он племянник, роспись не говорит («у него» — у
    # ai: Дмитрея); родство не приписано.
    # ai: Прочитано 21.12.2026. Вычитано владельцем на странице 25.12.2026: отчества племянника и его
    # ai: жены — Никоновъ и Фадеѣва (первое чтение, «Ипатовъ» и «Ѳаддѣева», было неуверенным).
    *page("171",
          household("65",
                    member(1, person("Екатеріна", "Маркова", status=PEASANT_FEMALE), CensusRole.HEAD, age=63,
                           marital_status=WIDOW, source_number=336),
                    member(2, person("Дмитрей", "Савелевъ", status=PEASANT_MALE), CensusRole.SON, ref_member=1, age=36, source_number=344),
                    member(3, person("Агафія", "Маркова", status=PEASANT_SPOUSE), CensusRole.WIFE, ref_member=2, age=36, source_number=337),
                    member(4, person("Ефремъ", status=PEASANT_SON), CensusRole.SON, ref_member=2, age=6, source_number=345),
                    member(5, person("Устинія", status=PEASANT_DAUGHTER), CensusRole.DAUGHTER, ref_member=2, age=2, source_number=338),
                    member(6, person("Григорей", "Никоновъ", status=PEASANT_MALE), CensusRole.NEPHEW, ref_member=2, age=46, source_number=346),
                    member(7, person("Евдокея", "Фадеѣва", status=PEASANT_SPOUSE), CensusRole.WIFE, ref_member=6, age=46, source_number=339),
                    member(8, person("Тимофей", status=PEASANT_SON), CensusRole.SON, ref_member=6, age=26, source_number=347),
                    member(9, person("Праскевія", "Григорева", status=PEASANT_SPOUSE), CensusRole.WIFE, ref_member=8, age=26, source_number=340),
                    member(10, person("Евдокея", status=PEASANT_DAUGHTER), CensusRole.DAUGHTER, ref_member=8, age=10, source_number=341)),
          ),
    defaults=RecordDefaults(residence="Дмитриевы Горы"),
    **CONFESSION_LIST,
)
