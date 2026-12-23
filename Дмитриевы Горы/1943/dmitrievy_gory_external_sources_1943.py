from verso.ru.dsl import (EventDate, Month, WwiiDocumentType, external_source_records, person,
                          wwii_record)
from verso.ru.dsl.marital_status import MARRIED

# ai: ВОВ — pamyat-naroda.ru, события 1943 г. Внесены только люди, найденные в корпусе
# ai: (реестр всех карточек села — EXTERNAL_SOURCES.md и external_sources/vov_pamyat.tsv).
dmitrievy_gory_external_sources_1943 = external_source_records(
    "Дмитриевы Горы",
    wwii_record(
        person("Сергей", "Анисимович", "Кандрюшин", residence="Дмитриевы Горы"),
        source_url="https://pamyat-naroda.ru/heroes/memorial-chelovek_donesenie53393658/",
        scan_file="scans/pamyat_058-0018001-0914_00000346.jpg",
        birth_date=EventDate(1895),
        rank="красноармеец",
        military_unit="132 стрелковая дивизия",
        marital_status=MARRIED,
        # ai: Донесение пишет «убит», но это опровергнуто (см. comment) — причина
        # ai: выбытия НЕ перенесена в поле: транслятор поставил бы ложную смерть.
        document_type=WwiiDocumentType.CASUALTY_REPORT,
        draft_board="Ляховский РВК, Горьковская обл., Ляховский р-н",
        date=EventDate(1943, Month.JULY, 7),
        archive="ЦАМО",
        fund="58",
        inventory="18001",
        case="914",
        comment=(
            "В донесении (строка 12, графы 4–7 знаками повтора от строки 11): красноармеец, "
            "стрелок, беспартийный; «убит 7.7.43»; похоронен — д. Гнилец Курской обл. (в листе — "
            "«Хомутовского р-на», в указателе — Троснянский р-н, Гнилецкий с/с). Жена — "
            "Кандрюшина Мария Николаевна, Горьковская обл., Ляховский р-н, с. Дмитриевы Горы. "
            "Гибель опровергнута: две карточки "
            "военнопленного (взят в плен 06.07.1943 под Орлом, шталаг IV B) и документ, "
            "уточняющий потери (ЦАМО 58-977526-33: «жив»). "
            "Место рождения в донесении: д. Дмитриевы горы Горьковской обл., Ляховского р-на. "
            "Корпус: восприемник «Сергий Онисимов Кондрушин», МК 1913 № 19."
        ), reviewed=False,
    ),
    wwii_record(
        person("Сергей", "Анисимович", "Кандрушин", residence="Дмитриевы Горы", occupation="крестьянин"),
        source_url="https://pamyat-naroda.ru/heroes/memorial-chelovek_plen290040811/",
        scan_file=[
            "scans/pamyat_058-0018003-1532_00000144.jpg",
            "scans/pamyat_058-0018003-1532_00000145.jpg",
        ],
        birth_date=EventDate(1895, Month.FEBRUARY, 13),
        rank="рядовой",
        military_unit="498 стрелковый полк",
        marital_status=MARRIED,
        casualty_reason="попал в плен",
        document_type=WwiiDocumentType.POW_CARD,
        place_of_casualty="под Орлом",
        date=EventDate(1943, Month.JULY, 6),
        archive="ЦАМО",
        fund="58",
        inventory="18003",
        case="1532",
        comment=(
            "Немецкая персональная карта военнопленного, шталаг IV B, лагерный № 282957. "
            "Родился 13.2.1895 в д. «Dimitrjewa Gora», Ляховский р-н, Горьковская обл.; "
            "православный; отец — Анисим, девичья фамилия матери — Захарова; рост 162, "
            "волосы светлые. Сообщить: жена Кандрушина Мария, д. Дмитриева Гора. "
            "Оборот: 24.7.1944 переведён из Dul. 130 Wartendorf, 10.8.1944 — в шталаг IV C; "
            "рабочие команды Waldthor, Trun VII."
        ), reviewed=False,
    ),
    wwii_record(
        person("Сергей", "Анисимович", "Кондрушин", residence="Дмитриевы Горы"),
        source_url="https://pamyat-naroda.ru/heroes/memorial-chelovek_plen78324589/",
        scan_file="scans/pamyat_058-0018003-1510_00000118.jpg",
        birth_date=EventDate(1895),
        rank="красноармеец",
        military_unit="498 стрелковый полк 132 стрелковой дивизии",
        marital_status=MARRIED,
        casualty_reason="попал в плен",
        document_type=WwiiDocumentType.CASUALTY_REPORT,
        date=EventDate(1943, Month.JULY, 6, date_range="before"),
        archive="ЦАМО",
        fund="58",
        inventory="18003",
        case="1510",
        comment=(
            "Именной список безвозвратных потерь (форма № 2/БП; полк, дивизия и период в шапке "
            "не заполнены), строка 868: красноармеец, «498 сп»; «Горьков. обл., Ляховск. р-н, "
            "д. Дмитр. гора»; выбыл 6.7.43; графа призыва пуста. Жена — Мария Кондрушина, "
            "«по м. р.» (по месту рождения). Указатель относит документ к военнопленным: "
            "пленение не позднее 06.07.1943, лагерь — Австрия, Баден."
        ), reviewed=False,
    ),
    wwii_record(
        person("Павел", "Федорович", "Кузин", residence="Дмитриевы Горы"),
        source_url="https://pamyat-naroda.ru/heroes/memorial-chelovek_dopolnitelnoe_donesenie57043917/",
        scan_file="scans/pamyat_058-0018004-0172_00000106.jpg",
        birth_date=EventDate(1899),
        rank="красноармеец",
        military_unit="1093 стрелковый полк 324 стрелковой дивизии (п/п 20761)",
        marital_status=MARRIED,
        casualty_reason="пропал без вести",
        document_type=WwiiDocumentType.CASUALTY_CLARIFICATION,
        draft_board="Меленковский РВК, Владимирская обл., Меленковский р-н",
        draft_date=EventDate(1941, Month.OCTOBER),
        casualty_date=EventDate(1943, Month.OCTOBER, 7),
        date=EventDate(1943, Month.OCTOBER),
        archive="ЦАМО",
        fund="58",
        inventory="18004",
        case="172",
        comment=(
            "Именной список на военнослужащих, связь с которыми прекратилась, по Меленковскому "
            "р-ну Владимирской обл. (Меленковский РВК), строка 4: красноармеец, стрелок, "
            "беспартийный; «Владимир. обл., Ляховский р-н, д. Дм. Горы»; призван в октябре 1941 г.; "
            "связь прекратилась 7.10.1943, ПП 20761; «пропал без вести в октябре 43 г.». "
            "Жена — Кузина Мария Николаевна, г. Меленки, ул. Кирова, д. 28. "
            "Корпус: венчание 1917, брак № 5 — «Павел Феодоров Кузин» с «Марией Николаевой "
            "Кекевой» (та же жена); восприемник 1917 № 21."
        ), reviewed=False,
    ),
    wwii_record(
        person("Александр", "Иванович", "Кикеев", residence="Дмитриевы Горы"),
        source_url="https://pamyat-naroda.ru/heroes/podvig-chelovek_kartoteka1503974298/",
        birth_date=EventDate(1911),
        rank="сержант",
        document_type=WwiiDocumentType.AWARD_CARD,
        award=(
            "Медаль «За боевые заслуги» (24.08.1943); Орден Красной Звезды (05.08.1944); "
            "Орден Красной Звезды (10.10.1945); Медаль «За победу над Германией в Великой "
            "Отечественной войне 1941–1945 гг.» (09.05.1945)"
        ),
        draft_date=EventDate(1941),
        date=EventDate(1943, Month.AUGUST, 24),
        archive="ЦАМО",
        archive_location="шкаф 39, ящик 1",
        comment=(
            "Картотека награждений, дата — первой награды. "
            "Место рождения на карточке: Владимирская обл., Ляховский р-н, Дм.-Горы. "
            "Наградные приказы: 58 мсбр 2 тк (ЦАМО 33-686044-365), 28 гв. мсбр 8 гв. тк "
            "(33-690155-5830, 33-686196-4491); призыв — Выксунский РВК/ГВК, 1941. "
            "Картотека моряков (Архив ВМФ) — сержант, зсп ССБО, место рождения "
            "«Горьковская обл., Ляховский р-н, д. Дми. Горы». "
            "Корпус: метрика 11.03.1911 (МК 1911 № 16), отец Иоанн Димитриев Кекев."
        ), reviewed=False,
    ),
    wwii_record(
        person("Александр", "Иванович", "Кикеев", residence="Дмитриевы Горы"),
        source_url="https://pamyat-naroda.ru/heroes/podvig-chelovek_nagrazhdenie17736858/",
        scan_file=[
            "scans/pamyat_033-0686044-0365_00000443.jpg",
            "scans/pamyat_033-0686044-0365_00000549.jpg",
        ],
        birth_date=EventDate(1911),
        rank="сержант",
        military_unit="артдивизион 58 мотострелковой бригады 2 танкового корпуса",
        document_type=WwiiDocumentType.AWARD_ORDER,
        award="Медаль «За боевые заслуги»",
        award_number="23/н",
        draft_board="Выксунский ГВК, Горьковская обл., г. Выкса",
        draft_date=EventDate(1941),
        date=EventDate(1943, Month.AUGUST, 14),
        archive="ЦАМО",
        fund="33",
        inventory="686044",
        case="365",
        comment=(
            "Приказ 58 мсбр 2 тк № 23/н от 14.08.1943 (строка 9: «сержанта Кикеева Александра Ивановича — орудийного мастера артиллерийского дивизиона») и наградной лист. По листу: сержант, орудийный мастер артдивизиона; "
            "1911 г. р., русский, беспартийный; на Западном фронте с 1.02.1943; ранений нет; в РККА с 1941 г.; призван Выксунским РВК "
            "Горьковской обл.; ранее не награждался. Подвиг: после зимних боёв 1942–43 гг. с другими артмастерами произвёл капитальный ремонт "
            "8 орудий; в боях 8–27.07.1943 восстановил под огнём противника 3 подбитых орудия. Домашний адрес в листе закрыт архивом. "
            "Связь с ДГ — через картотеку награждений (podvig-chelovek_kartoteka1503974298, место рождения «Ляховский р-н, Дм.-Горы»), "
            "где эта медаль значится; последующие наградные листы ссылаются на неё. Корпус: метрика 11.03.1911 (МК 1911 № 16), отец Иоанн Димитриев Кекев."
        ), reviewed=False,
    ),
)
