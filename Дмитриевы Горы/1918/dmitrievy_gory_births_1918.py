from verso.ru.dsl import (Gender, Month, RecordDefaults, birth, birth_month, birth_records, page,
                          person)
from verso.ru.dsl.statuses import (PEASANT_DAUGHTER, PEASANT_FEMALE, PEASANT_MAIDEN, PEASANT_MALE,
                                   PEASANT_SON, PEASANT_SPOUSE, PEASANT_WIFE)

# ai: «Метрическая опись о родившихся … за 1918 годъ», Покровская церковь
# ai: с. Димитриевы Горы. ГАВО ф.590 оп.12 д.199, лл. 259об–274об.
# ai:
# ai: TARGETED extract: only the КЕКЕВЪ family (= Кикевъ/Кексевъ, see the 1919
# ai: files — the same man is written both ways there). Every birth page of 1918
# ai: was read; these three are the entries where a Кекевъ is a PARENT.
# ai:
# ai: ⚠ This is NOT the printed consistory form but a hand-ruled register, and the
# ai: leaves are torn — dark areas on the scans are missing paper. Some entries are
# ai: certainly lost, so absence here is weaker evidence than in the 1919 book.
# ai:
# ai: The family is much more visible as восприемники than as parents in 1918.
# ai: Recorded in ../CLAUDE.md rather than invented into records: Илья Егоровъ,
# ai: Ѳедоръ Димитріевъ, Марія Иванова, Евфросинія Сергіева, Евдокія Сергіева,
# ai: Димитрій Алексѣевъ and Григорій Андреевъ Кекевы all stand as godparents to
# ai: other families' children.
# ai:
# ai: Вычитано владельцем на странице 16.12.2026 (все записи файла).

DEFAULTS = RecordDefaults(residence="Дмитриевы Горы", status_male=PEASANT_MALE,
                          status_female=PEASANT_FEMALE, status_mother=PEASANT_FEMALE)

dmitrievy_gory_births_1918 = birth_records(
    "ГАВО", "590", "12", "199", "Дмитриевы Горы", "Покровская",
    1918,
    *page("260об",
          *birth_month(Month.APRIL,
                       # ai: Оба восприемника Кекевы и, судя по отчеству, брат и сестра отца. Первое чтение сочло отчество
                       # ai: матери утраченным (разрыв листа); вычитка владельца 16.12.2026 читает «Андреева» — мать, по
                       # ai: всему, Екатерина Андреевна Романшина (брак 1912 № 24).
                       birth(15, Gender.FEMALE, 20, 21,
                             child=person("Анна"),
                             father=person("Александръ", "Дмитріевъ", last_name_orig="Кекевъ"),
                             mother=person("Екатерина", "Андреева", status=PEASANT_WIFE, comment="отчество плохо видно из-за состояния страницы"),
                             god_parent1=person("Петръ", "Дмитріевъ", last_name_orig="Кекевъ", status=PEASANT_SON),
                             god_parent2=person("Елена", "Дмитріева", last_name_orig="Кекева", status=PEASANT_DAUGHTER)),
                       ),
          ),
    *page("261об",
          *birth_month(Month.JUNE,
                       # ai: По вычитке владельца 16.12.2026: восприемница «Христина Романова Ѳедюнина» (прежде «Кристина …
                       # ai: Федюнина»).
                       birth(19, Gender.MALE, 2, 3,
                             child=person("Дмитрій"),
                             father=person("Косьма", "Романовъ", last_name_orig="Кекевъ"),
                             mother=person("Параскева", "Антоніева", status=PEASANT_WIFE),
                             god_parent1=person("Іаковъ", "Григорьевъ", last_name_orig="Рыбкинъ", status=PEASANT_SON),
                             god_parent2=person("Христина", "Романова", last_name_orig="Ѳедюнина", status=PEASANT_SPOUSE),
                             comment="восприемница Кристина Романова — по отчеству сестра отца"),
                       ),
          ),
    *page("262об",
          *birth_month(Month.JULY,
                       # ai: этот младенец умер 10 апреля 1919 в возрасте 10 мес — запись о смерти № 14, л. 45об д.200.
                       # ai: Евфимий и Федор Ивановы Кекевы — братья. По вычитке владельца 16.12.2026 восприемник
                       # ai: «Ѳеодоръ Максимовъ Ипатовъ» (прежде «Игнатов»).
                       birth(23, Gender.MALE, 1, 2,
                             child=person("Іоаннъ"),
                             father=person("Евфимій", "Ивановъ", last_name_orig="Кекевъ"),
                             mother=person("Марія", "Васильева", status=PEASANT_WIFE),
                             god_parent1=person("Ѳеодоръ", "Максимовъ", last_name_orig="Ипатовъ", status=PEASANT_SON),
                             god_parent2=person("Анна", "Васильева", last_name_orig="Гуленкина", status=PEASANT_SPOUSE)),
                       ),
          ),
    # ai: Вторая волна (09.11.2026): дети замужних дочерей Кекевых, найденные по имени мужа.
    # ai: Вычитано владельцем 16.12.2026.
    *page("260об",
          *birth_month(Month.MARCH,
                       # ai: мать — Матрона Романовна Кекева (брак 1899 № 18 с Иоанном Евфимиевичем Юкачевым); восприемники — дети
                       # ai: её сестры Дарьи Романовны Рыбкиной (Гавриил род. 1899)
                       birth(12, Gender.MALE, 24, 25,
                             child=person("Гавріилъ"),
                             father=person("Иванъ", "Евфиміевъ", last_name_orig="Юкачевъ"),
                             mother=person("Матрона", "Романова", status=PEASANT_WIFE),
                             god_parent1=person("Гавріилъ", "Григорьевъ", last_name_orig="Рыбкинъ", status=PEASANT_SON),
                             god_parent2=person("Евдокія", "Григорьева", last_name_orig="Рыбкина", status=PEASANT_MAIDEN)),
                       ),
          ),
    *page("261об",
          *birth_month(Month.APRIL,
                       # ai: мать — Мария Иоанновна Кекева (брак 1912 № 33 с Павлом Михайловичем Мирошкиным); восприемница — её
                       # ai: сестра Анна Ивановна Кекева
                       birth(15, Gender.MALE, 24, 25,
                             child=person("Николай"),
                             father=person("Павелъ", "Михайловъ", last_name_orig="Мирошкинъ"),
                             mother=person("Марія", "Иванова", status=PEASANT_WIFE),
                             god_parent1=person("Василій", "Ивановъ", last_name_orig="Мирошкинъ", status=PEASANT_SON),
                             god_parent2=person("Анна", "Иванова", last_name_orig="Кекева", status=PEASANT_MAIDEN)),
                       ),
          ),
    *page("266об",
          *birth_month(Month.SEPTEMBER,
                       # ai: мать — Евдокия Георгиевна Кекева (брак 1915 № 1 с Иоанном Максимовичем Липатовым = Ипаткиным; здесь
                       # ai: «Ипатовъ», мать «Егорова»). Фамилию восприемника «Мухинъ» первое чтение сочло неуверенной;
                       # ai: вычитка владельца 16.12.2026 её оставляет.
                       birth(38, Gender.FEMALE, 13, 14,
                             child=person("Анна"),
                             father=person("Иванъ", "Максимовъ", last_name_orig="Ипатовъ"),
                             mother=person("Евдокія", "Егорова", status=PEASANT_WIFE),
                             god_parent1=person("Василій", "Никифоровъ", last_name_orig="Мухинъ"),
                             god_parent2=person("Евдокія", "Сергіева", last_name_orig="Кекева", status=PEASANT_SPOUSE)),
                       ),
          ),
    defaults=DEFAULTS,
)
