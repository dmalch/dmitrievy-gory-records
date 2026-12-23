from verso.ru.dsl import (Gender, Month, RecordDefaults, birth, birth_month, birth_records, page,
                          person)
from verso.ru.dsl.statuses import (PEASANT_FEMALE, PEASANT_MAIDEN, PEASANT_MALE, PEASANT_SON,
                                   PEASANT_WIDOW, PEASANT_WIFE, PEASANT_ZHONKA, SOLDIER,
                                   SOLDIER_LEGAL_WIFE, SOLDIER_WIFE)

# ai: Метрическая книга Покровской церкви с. Димитриевы Горы за 1917 г.,
# ai: часть первая «О родившихся». ГАВО ф.590 оп.12 д.199, лл. 230об–241об.
# ai:
# ai: TARGETED extract: only the КЕКЕВЪ family (= Кикевъ/Кексевъ; the 1919 book
# ai: writes one man both ways). The whole 1917 birth section was read; these two
# ai: are the entries where a Кекевъ is a parent.
# ai:
# ai: Вычитано владельцем на странице 14.12.2026 (все записи файла).

DEFAULTS = RecordDefaults(residence="Дмитриевы Горы", status_male=PEASANT_MALE,
                          status_female=PEASANT_FEMALE, status_mother=PEASANT_FEMALE)

dmitrievy_gory_births_1917 = birth_records(
    "ГАВО", "590", "12", "199", "Дмитриевы Горы", "Покровская",
    1917,
    *page("237об",
          *birth_month(Month.JULY,
                       # ai: дочь умерла 17 августа 1917 в возрасте 3 недель — запись о смерти № 24, л. 253об.
                       # ai: По вычитке владельца 14.12.2026: мать «Емеліанова», «законная жена солдата»; восприемник
                       # ai: «Павелъ Ѳедоровъ Кузинъ», восприемница «Александра Ѳеодорова Кекева».
                       birth(21, Gender.FEMALE, 29, 30,
                             child=person("Наталія"),
                             father=person("Алексій", "Николаевъ", last_name_orig="Кекевъ", status=SOLDIER),
                             mother=person("Любовь", "Емеліанова", status=SOLDIER_LEGAL_WIFE),
                             god_parent1=person("Павелъ", "Ѳедоровъ", last_name_orig="Кузинъ"),
                             god_parent2=person("Александра", "Ѳеодорова", last_name_orig="Кекева", status=PEASANT_MAIDEN)),
                       ),
          ),
    *page("238об",
          *birth_month(Month.AUGUST,
                       # ai: Запись исправлена писцом надстрочно: «Ѳеодоръ»→«Іоаннъ», «Горячевъ»→«Кекевъ»,
                       # ai: «Васильева»→«Онисимова». Первое чтение сочло отчество отца «Андреевъ» густо зачёркнутым без
                       # ai: замены и не вписало его; вычитка владельца 14.12.2026 его ставит: «Іоаннъ Андреевъ Кекевъ».
                       # ai: Восприемники по вычитке — «Илія Іоанновъ Мокевъ» (прежде «Моисеев») и «Наталія Петрова Цецина»
                       # ai: (прежде «Щецина»); мать — «законная жена солдата».
                       birth(18, Gender.MALE, 5, 6,
                             child=person("Іоаннъ"),
                             father=person("Іоаннъ", "Андреевъ", last_name_orig="Кекевъ", status=SOLDIER),
                             mother=person("Татіана", "Онисимова", status=SOLDIER_LEGAL_WIFE),
                             god_parent1=person("Илія", "Іоанновъ", last_name_orig="Мокевъ", status=PEASANT_SON),
                             god_parent2=person("Наталія", "Петрова", last_name_orig="Цецина", status=PEASANT_MAIDEN)),
                       ),
          ),
    # ai: Вторая волна (09.11.2026): дети замужних дочерей Кекевых, найденные по имени мужа.
    # ai: Вычитано владельцем 14.12.2026. Л. 231 в нумерации пропущен: за 230об сразу 232.
    *page("230об",
          *birth_month(Month.JANUARY,
                       # ai: мать — Дарья Романовна Кекева (брак 1894 № 34 с Григорием Петровичем Рыбкиным)
                       # ai: По вычитке владельца 14.12.2026: сын «Алексій» (прежде «Алексѣй»), восприемник «Шуралевъ»
                       # ai: (прежде «Журавлевъ»), мать — «законная жена солдата».
                       birth(4, Gender.MALE, 19, 20,
                             child=person("Алексій"),
                             father=person("Григорій", "Петровъ", last_name_orig="Рыбкинъ", status=SOLDIER),
                             mother=person("Дарія", "Романова", status=SOLDIER_LEGAL_WIFE),
                             god_parent1=person("Николай", "Михайловъ", last_name_orig="Шуралевъ", status=SOLDIER),
                             god_parent2=person("Елена", "Васильева", last_name_orig="Рыбкина", status=SOLDIER_WIFE)),
                       # ai: мать — по всему Мария Кекева (брак 1916 № 1 с Иоанном Тимофеевичем Савиным); здесь отчество ясно
                       # ai: «Игнатіева», и вычитка 1916 г. (14.12.2026) читает там так же (прежде «Ипполитова»). Восприемница — Мария Михайловна
                       # ai: Кузнецова (Кекева), восприемник — Феодор Максимович Ипаткин (в 1916 г. «Липатовъ»)
                       birth(2, Gender.FEMALE, 28, 29,
                             child=person("Евдокія"),
                             father=person("Іоаннъ", "Тимофеевъ", last_name_orig="Савинъ", status=SOLDIER),
                             mother=person("Марія", "Игнатіева", status=SOLDIER_LEGAL_WIFE),
                             god_parent1=person("Ѳеодоръ", "Максимовъ", last_name_orig="Ипаткинъ", status=PEASANT_SON),
                             god_parent2=person("Марія", "Михайлова", last_name_orig="Кузнецова", status=PEASANT_ZHONKA)),
                       ),
          ),
    *page("239об",
          *birth_month(Month.AUGUST,
                       # ai: мать — Надежда Евфимиевна Кекева (брак 1914 № 13). Отец здесь «Михаилъ Лазаревъ Орѣховъ», восприемница —
                       # ai: его сестра Наталия Лазаревна; в записи о браке 1914 г. (л. 146об) тоже «Лазаревъ» (вычитка владельца
                       # ai: 12.12.2026; первая волна читала «Феодоров»), с женихом которой отец и сведён. По вычитке
                       # ai: владельца 14.12.2026: восприемник «Маіоровъ», мать — «законная жена крестьянина».
                       birth(24, Gender.FEMALE, 24, 25,
                             child=person("Анна"),
                             father=person("Михаилъ", "Лазаревъ", last_name_orig="Орѣховъ"),
                             mother=person("Надежда", "Евфиміева", status=PEASANT_WIFE),
                             god_parent1=person("Павелъ", "Ермиловъ", last_name_orig="Маіоровъ", last_name_modern_orth="Майоров", status=PEASANT_SON),
                             god_parent2=person("Наталія", "Лазарева", last_name_orig="Орѣхова", status=PEASANT_MAIDEN)),
                       ),
          ),
    # ai: Л. 273об: обрывок печатного бланка 1917 г. (октябрь — ноябрь, № ж29–32; подпись свящ. Фортунатова),
    # ai: наклеенный поверх рукописной описи 1918 г. Счёт продолжает л. 240об (сентябрь, № ж28). Первое чтение
    # ai: восприемников к нему не нашло (на л. 274 — графа восприемников описи 1918 г.); вычитка владельца 14.12.2026
    # ai: их вписала (ниже).
    *page("273об",
          *birth_month(Month.OCTOBER,
                       # ai: мать — Мария Михайловна Кекева (брак 1914 № 12), вдова Павла Ипполитовича Кузнецова (†4.03.1917).
                       # ai: Первое чтение: «вдова Марія Михайлова Кузнецова отъ умершаго мужа Павла Ипполитова»; вычитка
                       # ai: владельца 14.12.2026 фамилии матери не пишет. Восприемники по вычитке — «Николай Ѳедоровъ
                       # ai: Шимаряновъ» и крестьянская женка «Евдокія Петрова Кандрушина».
                       birth(30, Gender.FEMALE, 15, 16,
                             child=person("Марія"),
                             father=person("Павелъ", "Ипполитовъ", last_name_orig="Кузнецовъ", comment="умерший муж матери"),
                             mother=person("Марія", "Михайлова", status=PEASANT_WIDOW),
                             god_parent1=person("Николай", "Ѳедоровъ", last_name_orig="Шимаряновъ"),
                             god_parent2=person("Евдокія", "Петрова", last_name_orig="Кандрушина", status=PEASANT_ZHONKA)),
                       ),
          ),
    defaults=DEFAULTS,
)
