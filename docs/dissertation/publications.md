# Issue 5 — Список публикаций (финальный рабочий документ)

Автор: Григорьев Семён Вячеславович / Semyon V. Grigorev
Дата сверки: 2026-12-16
Подзадачи: **S2** (составление), **S3** (проверка согласованности) —
«Актуализировать список публикаций» (issue #5)

## 1. Назначение и методология

### Назначение

Настоящий документ — **рабочий документ** issue 5: верифицированный список
публикаций автора (2013–2026) с логической группировкой по темам. Он **НЕ
является разделом диссертации** и **НЕ заменяет** `../../biblio/author.bib`
(канонический список в репо) — обновление `author.bib` — отдельная задача
(соотношение групп с полями `author.bib` — в разделе 7).

Данные: верифицированный мастер-список S1 (55 пронумерованные строки + 15 FP +
4 NP = 74 строки инвентаризации) + 5 строк, добавленных в S7 (issue 14,
2026-12-16: \#56–\#59 — публикации, найденные в выгрузке eLibrary
пользователя, \#60 — русскоязычная версия \#46 в Труды ИСП РАН) = 60
пронумерованных строк + 15 FP + 4 NP = 79 строк инвентаризации; статусы
выведены заново в S1 (не перенесены из черновиков). Последующая подзадача S3 —
проверка согласованности.

### Источники и их роли

- **ORCID** (0000-0002-7966-0698) — **основной** источник: DOI, названия
  (46 сырых записей → 38 уникальных работ после дедупликации зеркал
  Scopus/Crossref).
- **Google Scholar** (профиль `kP4dqUAAAAAJ`, 4 страницы, 79 записей) —
  **основной** источник: заполнение позиций, отсутствующих в ORCID, и
  подтверждение изданий.
- **Crossref API** — проверка/получение DOI, точных названий, авторов,
  изданий, страниц.
- **OpenAlex API** — дополнительная проверка.
- **eLibrary** (authorid=714797) — **дополнительный** источник,
  **только ручной кросс-чек**: автоматизированный доступ заблокирован
  (session-wall), а аккаунт объединён с аккаунтом физика из соседней
  лаборатории → каждая запись eLibrary требует построчной проверки
  (раздел 6).
- **Кандидатская диссертация** (автореферат, `Synopsis` bibitem 1–7) —
  **граница исключения**: исключаются только эти 7 публикаций.

Недоступны/ненадёжны: dblp (Anubis anti-bot), websearch (403), DuckDuckGo
(captcha), Semantic Scholar (403), Bing (мусор), Yandex (verification wall).

### Правила

- **Препринты (arXiv) НЕ считаются**; учитываются только журнальные и
  конференционные печатные работы (у препринта с печатной версией учитывается
  печатная версия).
- **RU/EN версии одной статьи = ОДНА физическая публикация.**
- **Тематическое пересечение с кандидатской диссертацией допускается** —
  исключаются только 7 физически перечисленных в автореферате публикаций
  (раздел 2); все остальные реальные публикации Григорьева (2013–2026)
  зачётные, если они не препринт, не ложная атрибуция и не не-публикация.

### Легенда статусов

| Статус | Значение |
|---|---|
| `COUNTABLE` | Зачётная публикация докторской. У каждой записи **обязательна** ссылка (предпочтительно `https://doi.org/<doi>`). |
| `EXCLUDED` | Одна из 7 «основных публикаций» кандидатской (автореферат, bibitem 1–7) — не входит в зачёт докторской. |
| `PREPRINT` | arXiv-препринт; не считается зачётной. |
| `FP` | Ложная атрибуция: Григорьев **не** является реальным автором. |
| `NP` | Не публикация: дипломная/курсовая работа, оргкомитет и т. п. |
| `TALK` | Просто доклад: конференционный доклад без опубликованных (или не
  индексируемых нигде) материалов; не считается зачётной (§5.3). |

Номера `#` во всех разделах ссылаются на строки мастер-списка S1.

## 2. Исключённые (7)

Семь публикаций, перечисленных в автореферате кандидатской диссертации как
«все результаты диссертации» (bibitem 1–7; `phd/Synopsis_content.tex`,
строки 238–254). Эти работы **НЕ входят** в зачётный набор докторской.
Названия и издания приведены в формулировке автореферата.

| bibitem | # | Год | Полное название (как в автореферате) | Авторы | Издание | Ссылка | Примечание |
|---|---|---|---|---|---|---|---|
| 1 | \#50 | 2013 | Разработка синтаксических анализаторов в проектах по автоматизированному реинжинирингу информационных систем | Кириленко Я. А., Григорьев С. В., Авдюхин Д. А. | Научно-технические ведомости СПбГПУ. Информатика, телекоммуникации, управление, 2013, Т. 3, № 174, С. 94–98 | — | |
| 2 | \#51 | 2014 | Инструментальная поддержка встроенных языков в интегрированных средах разработки | Григорьев С. В., Вербицкая Е. А., Полубелова М. И. и др. | Моделирование и анализ информационных систем, 2014, Т. 21, № 6, С. 131–143 | https://www.mathnet.ru/mais418 | Полный список авторов (мастер-список): Grigorev, Verbitskaia, Polubelova, Ivanov, Mavchun. |
| 3 | \#6 | 2015 | Обобщенный табличный LL-анализ | Григорьев С. В., Рагозина А. К. | Системы и средства информатики, 2015, Т. 25, № 1, С. 89–107 | — | |
| 4 | \#1 | 2013 | GLR-based abstract parsing | Grigorev S., Kirilenko I. | CEE-SECR '13 (9th Central & Eastern European Software Engineering Conference in Russia), 2013, P. 1–9 | https://doi.org/10.1145/2556610.2556616 | |
| 5 | \#2 | 2014 | String-embedded language support in integrated development environment | Grigorev S., Verbitskaia E., Ivanov A. et al. | CEE-SECR '14 (10th), 2014, P. 1–11 | https://doi.org/10.1145/2687233.2687247 | Полный список авторов (мастер-список): Grigorev, Verbitskaia, Ivanov, Polubelova, Mavchun. |
| 6 | \#3 | 2014 | From Abstract Parsing to Abstract Translation | Grigorev S., Kirilenko I. | Spring/Summer Young Researchers' Colloquium on Software Engineering, 2014, P. 1–5 | — | |
| 7 | \#4 | 2015 | Relaxed Parsing of Regular Approximations of String-Embedded Languages | Verbitskaia E., Grigorev S., Avdyukhin D. | PSI 2015 (10th International Andrei Ershov Memorial Conference), preliminary proceedings, 2015, P. 1–12 | https://doi.org/10.1007/978-3-319-41579-6_22 | Мастер-список (\#4) цитирует финальную LNCS-версию той же статьи (pp. 291–302; том LNCS опубликован в 2016) — та же физическая публикация. |

## 3. Зачётный набор (46)

Логическая группировка по темам. Каждая запись: полное название, авторы, год,
издание, ссылка (ссылки — из мастер-списка S1). Записи \#56–\#60 добавлены в
S7 (issue 14, 2026-12-16) по выгрузке eLibrary пользователя (comment
7774551154): 4 публикации, отсутствовавшие в мастер-списке, + русскоязычная
версия \#46 (Труды ИСП РАН 2020; отдельная запись по решению пользователя).
Сверка с кандидатской: ни одна из пяти не входит в 7 «результатов
диссертации» (§2) и не цитируется в библиографии кандидатской (106
наименований; проверено 2026-12-16).

### 3.1. Ядро CFPQ/FLPQ (формальные языки как ограничения на пути) — 24

| # | Год | Полное название | Авторы | Издание | Ссылка | Источник | Примечание |
|---|---|---|---|---|---|---|---|
| 5 | 2015 | On development of static analysis tools for string-embedded languages | Khabibullin, Ivanov, Grigorev | CEE-SECR 2015 (11th), pp. 1–10 | https://doi.org/10.1145/2855667.2855672 | ORCID+Crossref | |
| 7 | 2016 | Certified grammar transformation to Chomsky normal form in F# | Polubelova, Bozhko, Grigorev | Труды ИСП РАН 28(2) | https://doi.org/10.15514/ispras-2016-28(2)-8 | ORCID+Crossref | |
| 8 | 2016 | Lexical analysis of dynamically generated string expressions | Polubelova, Grigor'ev | Systems and Means of Informatics 26(2) | https://doi.org/10.14357/08696527160203 | ORCID+Crossref | |
| 9 | 2017 | Context-free path querying with structural representation of result | Grigorev, Ragozina | CEE-SECR 2017 (13th), pp. 1–7 | https://doi.org/10.1145/3166094.3166104 | ORCID+Crossref | |
| 11 | 2017 | Extended context-free grammars parsing with generalized LL | Gorokhov, Grigorev | CCIS (Tools and Methods of Program Analysis), pp. 24–37 | https://doi.org/10.1007/978-3-319-71734-0_3 | ORCID+Crossref | |
| 12 | 2018 | Context-free path querying by matrix multiplication | Azimov, Grigorev | GRADES/NDA 2018 (1st ACM SIGMOD Joint Int'l Workshop, GDMM), pp. 1–10 | https://doi.org/10.1145/3210259.3210264 | ORCID+Crossref | Печатная версия препринта \#10. |
| 13 | 2018 | Parser combinators for context-free path querying | Verbitskaia, Kirillov, Nozkin, Grigorev | Scala 2018 (9th ACM SIGPLAN Int'l Symposium on Scala), pp. 13–23 | https://doi.org/10.1145/3241653.3241655 | ORCID+Crossref | |
| 14 | 2018 | Path querying using conjunctive grammars (Синтаксический анализ графов с использованием конъюнктивных грамматик) | Azimov, Grigorev | Труды ИСП РАН 30(2), pp. 149–166 | https://doi.org/10.15514/ispras-2018-30(2)-8 | ORCID+Crossref | |
| 15 | 2019 | Path Querying with Conjunctive Grammars by Matrix Multiplication | Grigorev, Azimov | Programming and Computer Software 45(7), pp. 357–364 | https://doi.org/10.1134/S0361768819070041 | author.bib+Crossref | |
| 16 | 2019 | Evaluation of the CFPQ algorithm based on matrix multiplication | Mishin, Sokolov, Spirin, Kutuev, Nemchinov, Gorbatyuk, Grigorev | GDMM 2019 | https://doi.org/10.1145/3327964.3328503 | ORCID+Crossref | |
| 17 | 2019 | Задача поиска путей в ациклических графах с ограничениями в терминах булевых грамматик | Shemetova, Grigorev | Труды ИСП РАН 31(4) | https://doi.org/10.15514/ispras-2019-31(4)-14 | ORCID+Crossref | |
| 18 | 2020 | Context-free path querying with single-path semantics by matrix multiplication | Terekhov, Khoroshev, Azimov, Grigorev | GDMM 2020 | https://doi.org/10.1145/3398682.3399163 | ORCID+Crossref | |
| 19 | 2020 | Context-Free Path Querying by Kronecker Product | Orachev, Epelbaum, Azimov, Grigorev | ADBIS 2020 (LNCS) | https://doi.org/10.1007/978-3-030-54832-2_6 | ORCID+Crossref | |
| 20 | 2020 | Recursive Expressions for SPARQL Property Paths | Medeiros, Costa, Grigorev, Musicante | ADBIS, TPDL and EDA 2020 Common Workshops and Doctoral Consortium (CCIS 1260), pp. 72–84 | https://doi.org/10.1007/978-3-030-55814-7_6 | ORCID+Crossref | Одна статья (две записи Scholar = одна физическая работа). |
| 21 | 2021 | Path Querying on Acyclic Graphs Using Boolean Grammars | Grigorev, Shemetova | Programming and Computer Software 47(1) | https://doi.org/10.1134/S036176882008006X | author.bib+Crossref | |
| 22 | 2021 | Context-free path querying with all-path semantics by matrix multiplication | Azimov, Epelbaum, Grigorev | GDMM 2021 | https://doi.org/10.1145/3461837.3464513 | ORCID+Crossref | |
| 23 | 2021 | Context-free path querying with all-path semantics using matrices with sets of intermediate vertices | Grigorev, Azimov | НТВИМО 21(4), pp. 499–505 | https://doi.org/10.17586/2226-1494-2021-21-4-499-505 | author.bib+Crossref | RU/EN версии = одна физическая публикация. |
| 24 | 2021 | Multiple-source context-free path querying in terms of Linear Algebra | Terekhov, Pogozhelskaya, Abzalov, Zinnatulin, Grigorev | EDBT 2021 | https://doi.org/10.5441/002/edbt.2021.56 | ORCID+Crossref | |
| 26 | 2023 | Multiple context-free path querying by matrix multiplication | Grigorev, Azimov, Epelbaum | НТВИМО 23(2), pp. 271–278 | https://doi.org/10.17586/2226-1494-2023-23-2-271-278 | author.bib+Crossref | |
| 27 | 2026 | GLL-based Context-Free Path Querying for Neo4j | Abzalov, Pogozhelskaya, Kutuev, Bachishche, Grigorev | Lobachevskii Journal of Mathematics 47(6) | https://doi.org/10.1134/s1995080226616723 | ORCID+Crossref | Одна работа в двух формах (arXiv:2312.11925, 2023 + журнал, 2026); учтена один раз по журнальной версии. |
| 29 | 2025 | Universal High-Performance CFL-Reachability via Matrix Multiplication | Muravev, Grigorev | SOAP 2025 | https://doi.org/10.1145/3735544.3735585 | ORCID+Crossref | |
| 30 | 2026 | FastMatrixCFPQ: an efficient linear-algebra-based approach to CFL-reachability | Muravev, Grigorev | Software Tools for Technology Transfer (STTT) | https://doi.org/10.1007/s10009-026-00864-y | ORCID+Crossref | |
| 55 | 2021 | Context-Free Path Querying In Terms of Linear Algebra | Azimov, Grigorev | PhD@VLDB 2021 (CEUR Vol-2971, paper04) | https://ceur-ws.org/Vol-2971/paper04.pdf | ORCID+CEUR | PhD-симпозиум (VLDB 2021); первый автор — Azimov, Grigorev — научрук (в ORCID — соавтор); Scopus EID 2-s2.0-85117032976; переклассифицировано из FP в COUNTABLE по решению пользователя (issue 14, 2026-12-16, ORCID-подтверждение) |
| 59 | 2017 | Синтаксический анализ графов и задача генерации строк с ограничениями | Azimov, Grigorev | «Языки программирования и компиляторы-2017» (труды конференции, ред. Д.В. Дубров, Южный федеральный университет, Ростов-на-Дону), pp. 24–27 | https://www.elibrary.ru/item.asp?id=29440268 | eLibrary | РИНЦ ✓, ядро ✗ (eLibrary, 2026-12-16); найдена в выгрузке eLibrary пользователя (issue 14, comment 7774551154) |

### 3.2. Теория грамматик — 3

| # | Год | Полное название | Авторы | Издание | Ссылка | Источник | Примечание |
|---|---|---|---|---|---|---|---|
| 32 | 2022 | Rational Index of Languages with Bounded Dimension of Parse Trees | Shemetova, Okhotin, Grigorev | DLT 2022 (LNCS) | https://doi.org/10.1007/978-3-031-05578-2_21 | ORCID+Crossref | |
| 33 | 2024 | Rational Index of Languages Defined by Grammars with Bounded Dimension of Parse Trees | Shemetova, Okhotin, Grigorev | Theoretical Computer Science | https://doi.org/10.1007/s00224-023-10159-3 | author.bib+Crossref | Онлайн-публикация 2023, номер журнала 2024. |
| 35 | 2019 | Bar-Hillel Theorem Mechanization in Coq | Bozhko, Khatbullina, Grigorev | LLIWC 2019 (LNCS) | https://doi.org/10.1007/978-3-662-59533-6_17 | ORCID+Crossref | |

### 3.3. Оптимизация / суперкомпиляция / частичная вычислительная специализация — 2

| # | Год | Полное название | Авторы | Издание | Ссылка | Источник | Примечание |
|---|---|---|---|---|---|---|---|
| 36 | 2020 | Optimizing GPU programs by partial evaluation | Tyurin, Berezun, Grigorev | PPoPP 2020 | https://doi.org/10.1145/3332466.3374507 | ORCID+Crossref | |
| 37 | 2021 | Viterbi algorithm specialization using linear algebra | Tyulyandin, Berezun, Grigorev | SEIM 2021 (CEUR Vol-2953) | https://ceur-ws.org/Vol-2953/SEIM_2021_paper_24.pdf | Scholar+CEUR | DOI отсутствует. |

### 3.4. Высокопроизводительная линейная алгебра / GPGPU — 5

| # | Год | Полное название | Авторы | Издание | Ссылка | Источник | Примечание |
|---|---|---|---|---|---|---|---|
| 39 | 2021 | SPbLA: The Library of GPGPU-Powered Sparse Boolean Linear Algebra Operations | Orachev, Karpenko, Khoroshev, Grigorev | IPDPSW 2021 | https://doi.org/10.1109/IPDPSW52791.2021.00049 | ORCID+Crossref | |
| 40 | 2022 | SPbLA: The Library of GPGPU-powered Sparse Boolean Linear Algebra Operations | Grigorev, Orachev, Karpenko, Alimov | JOSS 7(76) | https://doi.org/10.21105/joss.03743 | author.bib+Crossref | |
| 41 | 2025 | Brahma.FSharp: Power of Functional Programming to Create Portable GPGPU-Enabled .NET Applications | Ponomarev, Kutuev, Grigorev | PCT 2025 (LNCS) | https://doi.org/10.1007/978-3-032-06751-7_4 | ORCID+Crossref | |
| 42 | 2026 | GraphBLAS-like API Design in Functional Style | Garbar, Erin, Chernikov, Panfilyonok, Grigorev | Computer Tools in Education (Компьютерные инструменты в образовании) 2026(1), pp. 105–114 | https://doi.org/10.32603/2071-2340-2026-1-105-114 | ORCID+Crossref | |
| 43 | 2026 | Preliminary Study of Interaction Nets Applicability for Sparse Linear Algebra Based Graph Analysis | Zaripov, Kubyshkin, Ponomarev, Sichkar, Zaikin, Grigorev | **издание уточнить** | https://scholar.google.com/citations?user=kP4dqUAAAAAJ&hl=en | Scholar | **Издание уточнить**: не индексирована в Crossref/OpenAlex; ссылка — профиль Scholar. |

### 3.5. Прикладное / смежное (биомедицина, статический анализ, графовые БД, динамически формируемый код) — 12

| # | Год | Полное название | Авторы | Издание | Ссылка | Источник | Примечание |
|---|---|---|---|---|---|---|---|
| 44 | 2019 | The composition of dense neural networks and formal grammars for secondary structure analysis | Grigorev, Lunina | BIOSYSTEMS 2019 (12th Int'l Joint Conf. on Biomedical Engineering Systems and Technologies), pp. 234–241 | https://doi.org/10.5220/0007472302340241 | ORCID+Crossref | |
| 45 | 2020 | On secondary structure analysis by using formal grammars and artificial neural networks | Lunina, Grigorev | CMBB 2020 (LNCS), pp. 193–203 | https://doi.org/10.1007/978-3-030-63061-4_18 | ORCID+Crossref | |
| 46 | 2020 | Modification of Valiant's parsing algorithm for the string-searching problem | Susanina, Yaveyn, Grigorev | CMBB 2020 (LNCS), pp. 180–192 | https://doi.org/10.1007/978-3-030-63061-4_17 | ORCID+Crossref | |
| 47 | 2019 | Improved Architecture of Artificial Neural Network for Secondary Structure Analysis | Grigorev, Lunina | BMC Bioinformatics 20, Suppl 17 (BiATA 2019), abstract P2 | https://doi.org/10.1186/s12859-019-3122-9 | Scholar+BMC | DOI указывает на сборник-супплемент; конкретный абстракт — P2. |
| 48 | 2020 | Secondary structure prediction by combination of formal grammars and neural networks | Grigorev, Kutlenkov, Lunina | BMC Bioinformatics 21, Suppl 20 (BiATA 2020), abstract P1 | https://doi.org/10.1186/s12859-020-03838-2 | Scholar+BMC | DOI указывает на сборник-супплемент; конкретный абстракт — P1. |
| 49 | 2025 | PySymGym: An Infrastructure to Train AI-Powered Navigation Assistant for Symbolic Execution Engine | Chistyakova, Nigmatulin, Shemetova, Parfenov, Akhmedov, Grigorev | STATIC 2025 (IEEE/ACM 1st Int'l Workshop on Advancing Static Analysis) | https://doi.org/10.1109/static66697.2025.00007 | ORCID+Crossref | |
| 52 | 2017 | Алгоритм синтаксического анализа КС-аппроксимации динамически формируемого кода | Grigorev, Kovalev | Вестник университета. Северно-Кавказский регион. Технические науки 2017(3), pp. 43–48 | https://doi.org/10.17213/0321-2653-2017-3-43-48 | Crossref+страница журнала | Метаданные Crossref неполны (только Grigorev); по странице журнала авторы — С.В. Григорьев, Д.А. Ковалев. |
| 54 | 2025 | PereFlex: инструмент для автоматической оценки восстановления после ошибок в парсерах | Grigorev, Bachishche, Vorobiev, Raykin, Vasina, Shushakov | Труды ИСП РАН 37, № 6, часть 3, pp. 121–132 | https://ispranproceedings.elpub.ru/jour/article/view/2087 | author.bib+сайт журнала | DOI битый: 10.15514/ISPRAS-2025-37(6)-40 не зарегистрирован в Crossref (том 2025 не зарегистрирован); где взять рабочий — пока непонятно (2026-12-16). Прямая ссылка — страница статьи на сайте журнала; PDF: https://www.ispras.ru/proceedings/docs/2025/37/6-3/isp_37_2025_6_121.pdf (2026-12-16). |
| 56 | 2013 | Абстрактный лексический анализ | Verbitskaya, Grigorev | СПИСОК-2013 (Материалы Всероссийской научной конференции по проблемам информатики, Санкт-Петербург, 23–26 апреля 2013), pp. 101–103 | https://www.elibrary.ru/item.asp?id=26296920 | eLibrary | РИНЦ ✓, ядро ✗ (eLibrary, 2026-12-16); найдена в выгрузке eLibrary пользователя (issue 14, comment 7774551154) |
| 57 | 2013 | Автоматизированная трансляция динамических SQL-запросов в задачах реинжиниринга | Grigorev, Kirilenko | Системное программирование, 2013, 8(1), pp. 27–42 | https://www.elibrary.ru/item.asp?id=26094724 | eLibrary | РИНЦ ✓, ядро ✗ (eLibrary, 2026-12-16); найдена в выгрузке eLibrary пользователя (issue 14, comment 7774551154) |
| 58 | 2014 | Средство разработки инструментов статического анализа встроенных языков | Ragozina, Grigorev | «Наука и инновации в технических университетах» (материалы Восьмого Всероссийского форума студентов, аспирантов и молодых учёных, СПбГПУ, 27–29 октября 2014), pp. 62–64 | https://www.elibrary.ru/item.asp?id=22817484 | eLibrary | РИНЦ ✓, ядро ✗ (eLibrary, 2026-12-16); найдена в выгрузке eLibrary пользователя (issue 14, comment 7774551154) |
| 60 | 2020 | Модификация алгоритма Валианта для задачи поиска подстрок | Susanina, Yaveyn, Grigorev | Труды ИСП РАН 32(2), pp. 135–148 | https://doi.org/10.15514/ISPRAS-2020-32(2)-11 | eLibrary+Crossref | Русскоязычная версия \#46 (CMBB 2020, LNCS); отдельная запись по решению пользователя (2026-12-16); РИНЦ ✓, ядро ✓ (eLibrary, 2026-12-16) |

## 4. Препринты (не считаются) — 5

arXiv-препринты; в зачёт докторской **не входят**. Для тех, у кого есть
печатная версия, указана связь с ней.

| # | Год | Полное название | Авторы | Ссылка | Примечание |
|---|---|---|---|---|---|
| 10 | 2017 | Context-Free Path Querying by Matrix Multiplication | Azimov, Grigorev | https://arxiv.org/abs/1707.01007 | Печатная версия = \#12 (GDMM 2018). |
| 25 | 2021 | One algorithm to evaluate them all: unified linear algebra based approach | Shemetova, Azimov, Orachev, Epelbaum, Grigorev | https://arxiv.org/abs/2103.14688 | Печатная версия в инвентаризации (ORCID/Scholar) не выявлена. |
| 28 | 2024 | Single-Source Regular Path Querying in Terms of Linear Algebra | Belyanin, Grigoriev, Suvorov | https://arxiv.org/abs/2412.10287 | Печатная версия в инвентаризации (ORCID/Scholar) не выявлена. |
| 31 | 2020 | Rational index of bounded-oscillation languages | Shemetova, Okhotin, Grigorev | https://arxiv.org/abs/2012.03567 | Печатные версии = \#32 (DLT 2022) / \#33 (TCS 2024). |
| 34 | 2023 | Fine-grained reductions around CFL-reachability | Istomina, Grigorev, Shemetova | https://arxiv.org/abs/2306.15967 | Печатная версия в инвентаризации (ORCID/Scholar) не выявлена. |

## 5. Отклонённые

### 5.1. Ложные атрибуции (Grigorev НЕ автор) — FP (15)

| Название | Год | Реальные авторы | Основание |
|---|---|---|---|
| Compact Neutron Sources for Condensed-Matter Physics in Russia and Abroad | 2022 | Pavlov, Konik, Kovalenko, … | Григорьев не в списке авторов. |
| Ослабленный синтаксический анализ динамически формируемых программ на основе алгоритма GLL | 2016 | Ragozina, Shkredov | Григорьев не в списке авторов. |
| Support of extended context-free grammars in Generalised LL parsing algorithm | — | G. Artem | Григорьев не в списке авторов. |
| Parsing data represented as context-free grammar | — | K. Dmitrii | Григорьев не в списке авторов. |
| Синтаксический анализ регулярных множеств | — | Verbitskaya | Григорьев не в списке авторов. |
| Поддержка встроенных языков в интегрированных средах разработки | — | Ivanov | Григорьев не в списке авторов. |
| Сравнение алгоритмов обобщенного восходящего и нисходящего синтаксического анализа | — | Ragozina | Григорьев не в списке авторов. |
| Синтаксический анализ данных, представленных в виде контекстно-свободной грамматики | — | Kovalev | Григорьев не в списке авторов. |
| Экспериментальное исследование запросов с КС-ограничениями в RedisGraph | — | Zinnatulin | Григорьев не в списке авторов. |
| Применение парсер-комбинаторов для разбора булевых грамматик | — | Kurbatova | Григорьев не в списке авторов. |
| Реализация библиотеки парсер-комбинаторов на основе GLL для .NET | — | Melentiev | Григорьев не в списке авторов. |
| Разработка тестов для автоматизации проверки задач по курсу «Теория формальных языков» | — | Kubyshkin | Григорьев не в списке авторов. |
| Поддержка расширенных КС-грамматик в алгоритме Generalised LL | — | Gorokhov | Григорьев не в списке авторов. |
| Построение ослабленного GLR транслятора на основе анализа грамматики на избыточность | — | Kalmykov | Григорьев не в списке авторов. |
| Восстановление после ошибок в GLR-алгоритме | — | Ivanov | Григорьев не в списке авторов. |

### 5.2. Не публикации — NP (4)

| Название | Год | Тип |
|---|---|---|
| Генератор синтаксических анализаторов для неоднозначных КС-грамматик | 2010 | Дипломная работа, СПбГУ. |
| Генератор абстрактных лексических анализаторов | 2014 | Курсовая работа (Polubelova). |
| Разработка GLR-анализатора для платформы .NET | — | Вероятно дипломная работа (без издания). |
| SEIM 2017 Organization | 2017 | Оргкомитет (пограничный случай). |

### 5.3. Просто доклады (не считаются) — 2

Конференционные доклады без опубликованных (или нигде не индексируемых)
материалов; в зачёт докторской **не входят**. Переведены из зачётного набора
в S8 (issue 14, 2026-12-16) по решению пользователя.

| # | Год | Полное название | Авторы | Площадка | Ссылка | Примечание |
|---|---|---|---|---|---|---|
| 38 | 2021 | Empirical study of partial evaluation of matrix and string algorithms | Balashov, Grigorev, Berezun | SYRCoSE'21 (симпозиум по синергетическим вычислительным системам, ИСП РАН, май 2021) | https://danyaberezun.github.io/publications/assets/syrcose_2021.pdf | Доклад; опубликован только сборник материалов на сайте (syrcose.ispras.ru — сайт не отвечает, 2026-12-16); нигде не индексируется (Crossref/OpenAlex — не найдено, 2026-12-16). |
| 53 | 2017 | Динамически формируемый код: синтаксический анализ КС-аппроксимации | Kovalev, Grigorev | конф. СиПроВер 2017 | https://scholar.google.com/citations?user=kP4dqUAAAAAJ&hl=en | Доклад; материалы не опубликованы (мастер-список: «издание уточнить»); отлична от \#52 (другое название, издание и порядок авторов). |

## 6. eLibrary

- Профиль: **authorid=714797**
  - Публикации: <https://www.elibrary.ru/author_items.asp?authorid=714797>
  - Профиль: <https://www.elibrary.ru/author_profile.asp?authorid=714797>
- **Оговорка:** аккаунт объединён с аккаунтом физика из соседней
  лаборатории — в профиле присутствуют чужие публикации.
- **Протокол построчной проверки:** каждая запись eLibrary сверяется
  индивидуально с ORCID/Scholar/Crossref (название, авторы, издание, год);
  принимается только запись, подтверждённая как работа Григорьева.
- **Статус: кросс-чек выполнен (S6, 2026-12-16).** Выгрузка пользователя
  (issue 14, comment 7774551154, 73 записи) обработана: 32 релевантные
  записи (26 из мастер-списка + русскоязычная версия \#46 (ныне \#60) + 4
  новые публикации \#56–\#59 + кандидатская диссертация), 41 отсечено (38 —
  физик Григорьев С.В., 3 — другие лица, 1 — диссертация Азимов). Поля
  извлечены со страниц записей elibrary.ru/item.asp?id=… (session-wall
  обойдён через редирект start_session.asp); снапшот:
  `tasks/data/venues_elibrary.json`. Столбец eLibrary §8.2 заполнен по всем
  площадкам.

## 7. Итоговая сводка

### Счётчики по группам (зачётный набор)

| Группа | Кол-во | Записи |
|---|---|---|
| Ядро CFPQ/FLPQ | 24 | \#5, \#7, \#8, \#9, \#11, \#12, \#13, \#14, \#15, \#16, \#17, \#18, \#19, \#20, \#21, \#22, \#23, \#24, \#26, \#27, \#29, \#30, \#55, \#59 |
| Теория грамматик | 3 | \#32, \#33, \#35 |
| Оптимизация / суперкомпиляция / частичная вычислительная специализация | 2 | \#36, \#37 |
| Высокопроизводительная линейная алгебра / GPGPU | 5 | \#39, \#40, \#41, \#42, \#43 |
| Прикладное / смежное | 12 | \#44, \#45, \#46, \#47, \#48, \#49, \#52, \#54, \#56, \#57, \#58, \#60 |
| **Итого** | **46** | |

Проверка: 24 + 3 + 2 + 5 + 12 = 46 = общее число COUNTABLE.

### Итоги по статусам

| Статус | Кол-во |
|---|---|
| COUNTABLE | **46** |
| EXCLUDED | 7 |
| PREPRINT | 5 |
| FP | 15 |
| NP | 4 |
| TALK (просто доклад) | 2 |
| **Всего строк инвентаризации** | **79** |

Сверка с S1: цифра S1 «Всего строк инвентаризации 55 (54 + 1 новая FP)»
считала 54 пронумерованные строки мастер-списка и вновь найденную FP (CEUR
Vol-2971); прочие 15 FP и 4 NP в эту цифру не входили. CEUR Vol-2971
переклассифицирована из FP в COUNTABLE как \#55 (issue 14, 2026-12-16,
ORCID-подтверждение). Строки \#56–\#60 добавлены в S7 (issue 14, 2026-12-16):
4 публикации, найденные в выгрузке eLibrary пользователя (comment
7774551154), + русскоязычная версия \#46 в Труды ИСП РАН (отдельная запись по
решению пользователя). Строки \#38 и \#53 переведены из COUNTABLE в TALK
(просто доклады, §5.3) в S8 (issue 14, 2026-12-16). Полный инвентарь — 79
строк = 60 пронумерованных + 15 FP + 4 NP; каждая строка учтена ровно один
раз: 46 + 7 + 5 + 15 + 4 + 2 = 79.

### Открытые пункты

- **Издание уточнить**: \#43 (не индексирована в Crossref/OpenAlex; ссылка —
  профиль Scholar). \#38 и \#53 закрыты в S8 (issue 14, 2026-12-16): просто
  доклады (§5.3).
- **\#54** (PereFlex): DOI битый (10.15514/ISPRAS-2025-37(6)-40 не
  зарегистрирован в Crossref; где взять рабочий — пока непонятно, 2026-12-16);
  прямая ссылка на публикацию на сайте журнала — §3.5.
- **eLibrary** — кросс-чек выполнен (раздел 6, S6, 2026-12-16): 32
  релевантные записи выгрузки пользователя, столбец eLibrary §8.2 заполнен
  по всем площадкам.
- **dblp** — заблокирован (Anubis anti-bot); ручная сверка англоязычных
  конференций отложена.
- **Базы, типы и категории** — полный список открытых пунктов по
  индексации (WoS/Scopus/RSCI/eLibrary), типам площадок и категориям
  (ВАК/БС/Q1–Q4) — в §8.4 (issue 12).

### Соотношение групп с полями `../../biblio/author.bib` (обновлено в issue 7, 45 записей)

`../template/Bibliography.md` описывает механизм автоподсчёта публикаций через поля
в `../../biblio/author.bib`: `authorvak` (индексировано ВАК), `authorvakcat`
(категория Перечня ВАК), `authorwl` (уровень белого списка), `authorrsci`
(RSCI), `authorscopus` (Scopus), `authorwos` (Web of Science), `authorconf`
(доклады конференций), `authorother` (другие публикации).

`author.bib` обновлён в issue 7 (S2, 2026-12-16): 45 зачётных публикаций
(19 журнальных + 26 конференционных) с полями классификации; записи — экспорт
из источников (не транскрипция). Статусы индексирования верифицированы
(§8.2/§8.3). Распределение полей по каждой записи:

| # | Год | Площадка | Тип | vak | vakcat | wl | rsci | scopus | wos | conf | other |
|---|---|---|---|---|---|---|---|---|---|---|---|
| \#5 | 2015 | CEE-SECR | conf |  |  |  |  | ✓ |  | ✓ |  |
| \#7 | 2016 | Труды ИСП РАН | journal | ✓ | K1 |  | ✓ |  |  |  |  |
| \#8 | 2016 | Системы и средства информатики | journal | ✓ | K1 |  | ✓ |  |  |  |  |
| \#9 | 2017 | CEE-SECR | conf |  |  |  |  | ✓ | ✓ | ✓ |  |
| \#11 | 2017 | CCIS «Средства и методы анализа программ» | conf |  |  |  |  | ✓ | ✓ | ✓ |  |
| \#12 | 2018 | GDMM (GRADES/NDA) | conf |  |  |  |  | ✓ | ✓ | ✓ |  |
| \#13 | 2018 | ACM SIGPLAN Symposium on Scala | conf |  |  |  |  | ✓ | ✓ | ✓ |  |
| \#14 | 2018 | Труды ИСП РАН | journal | ✓ | K1 |  | ✓ |  |  |  |  |
| \#15 | 2019 | Programming and Computer Software | journal |  |  |  |  | ✓ | ✓ |  |  |
| \#16 | 2019 | GDMM (GRADES/NDA) | conf |  |  |  |  | ✓ | ✓ | ✓ |  |
| \#17 | 2019 | Труды ИСП РАН | journal | ✓ | K1 |  | ✓ |  |  |  |  |
| \#18 | 2020 | GDMM (GRADES/NDA) | conf |  |  |  |  | ✓ | ✓ | ✓ |  |
| \#19 | 2020 | ADBIS | conf |  |  |  |  | ✓ | ✓ | ✓ |  |
| \#20 | 2020 | ADBIS/TPDL/EDA 2020 Common Workshops (CCIS 1260) | conf |  |  |  |  | ✓ | ✓ | ✓ |  |
| \#21 | 2021 | Programming and Computer Software | journal |  |  |  |  | ✓ | ✓ |  |  |
| \#22 | 2021 | GDMM (GRADES/NDA) | conf |  |  |  |  | ✓ | ✓ | ✓ |  |
| \#23 | 2021 | НТВИМО | journal | ✓ | K2 |  | ✓ | ✓ |  |  |  |
| \#24 | 2021 | EDBT | conf |  |  |  |  | ✓ |  | ✓ |  |
| \#26 | 2023 | НТВИМО | journal | ✓ | K2 | 3 | ✓ | ✓ |  |  |  |
| \#27 | 2026 | Lobachevskii Journal of Mathematics | journal |  |  | 2 | ✓ | ✓ | ✓ |  |  |
| \#29 | 2025 | SOAP | conf |  |  |  |  |  | ✓ | ✓ |  |
| \#30 | 2026 | STTT | journal |  |  | 2 |  | ✓ | ✓ |  |  |
| \#32 | 2022 | DLT | conf |  |  |  |  | ✓ | ✓ | ✓ |  |
| \#33 | 2024 | Theory of Computing Systems | journal |  |  |  |  | ✓ | ✓ |  |  |
| \#35 | 2019 | LLIWC | conf |  |  |  |  | ✓ | ✓ | ✓ |  |
| \#36 | 2020 | PPoPP | conf |  |  |  |  | ✓ | ✓ | ✓ |  |
| \#37 | 2021 | SEIM (CEUR Vol-2953) | conf |  |  |  |  | ✓ |  | ✓ |  |
| \#39 | 2021 | IPDPSW | conf |  |  |  |  | ✓ | ✓ | ✓ |  |
| \#40 | 2022 | JOSS | journal |  |  |  |  |  |  |  | ✓ |
| \#41 | 2025 | PCT (LNCS) | conf |  |  |  |  |  |  | ✓ | ✓ |
| \#42 | 2026 | Компьютерные инструменты в образовании | journal | ✓ | K2 | 3 |  |  |  |  |  |
| \#44 | 2019 | BIOSYSTEMS | conf |  |  |  |  | ✓ | ✓ | ✓ |  |
| \#45 | 2020 | CMBB (LNCS) | conf |  |  |  |  | ✓ |  | ✓ |  |
| \#46 | 2020 | CMBB (LNCS) | conf |  |  |  |  | ✓ |  | ✓ |  |
| \#47 | 2019 | BMC Bioinformatics (Suppl 17, abstract P2) | journal |  |  |  |  | ✓ | ✓ |  |  |
| \#48 | 2020 | BMC Bioinformatics (Suppl 20, abstract P1) | journal |  |  |  |  | ✓ | ✓ |  |  |
| \#49 | 2025 | STATIC | conf |  |  |  |  |  | ✓ | ✓ |  |
| \#52 | 2017 | Известия вузов. Северо-Кавказский регион. Технические науки | journal | ✓ | K2 |  |  |  |  |  |  |
| \#54 | 2025 | Труды ИСП РАН | journal | ✓ | K1 | 2 | ✓ |  |  |  |  |
| \#55 | 2021 | PhD@VLDB (CEUR Vol-2971) | conf |  |  |  |  | ✓ |  | ✓ |  |
| \#56 | 2013 | СПИСОК-2013 | conf |  |  |  |  |  |  | ✓ | ✓ |
| \#57 | 2013 | Системное программирование | journal |  |  |  |  |  |  |  | ✓ |
| \#58 | 2014 | Наука и инновации в технических университетах | conf |  |  |  |  |  |  | ✓ | ✓ |
| \#59 | 2017 | Языки программирования и компиляторы-2017 | conf |  |  |  |  |  |  | ✓ | ✓ |
| \#60 | 2020 | Труды ИСП РАН | journal | ✓ | K1 |  | ✓ |  |  |  |  |

Итого: 19 журнальных + 26 конференционных = 45. `authorvak` — 10
(K1: 6, K2: 4); `authorwl` — 5; `authorrsci` — 9; `authorscopus` — 29
(9 ж + 20 к); `authorwos` — 23 (7 ж + 16 к); `authorconf` — 26;
`authorother` — 6 (\#40, \#57 — журнальные; \#41, \#56, \#58, \#59 —
конференционные; без `authorother` они не попали бы ни в одну группу
сгруппированного списка). Сводные счётчики (стиль совета СПбГУ):
`citeauthor` = 45; `citespbugoodjournal` = 17 (ВАК К1/К2 ∪ RSCI ∪ Scopus ∪
WoS, журнальные); `citespbuconf` = 26.

Примечания:
- \#43 — вне `author.bib` до закрытия «издание уточнить» (issue 14);
  \#38, \#53 — просто доклады (§5.3), в зачётный набор не входят;
- \#51 (EXCLUDED, кандидатская) — в `../../biblio/external.bib` **без полей
  `author*`** (иначе попала бы в авторский список через sourcemap);
- \#23 — одна запись, английская версия (ключ `azimov2021context`);
  дублирующая русская запись удалена.

Для дедупликации `author.bib` использовать
`../../biblio/check-bib-dupes-and-usage.py` (находит повторяющиеся записи с разными
тегами и неиспользованные ссылки).

## 8. Базы, типы и категории публикаций (issue 12)

Для всех 53 публикаций (46 COUNTABLE + 7 EXCLUDED) фиксируются: (1) базы
индексации (WoS CC, Scopus, RSCI, eLibrary core); (2) тип площадки
(журнал/конференция); (3) отечественные категории (перечень ВАК, белый список
K1–K4, Q1–Q4); (4) для отечественных журналов — коды специальностей ВАК.
`biblio/author.bib` и `.tex`-источники в этой задаче не изменяются.

### 8.1. Методология и источники

**Ключевое правило:** статус журнала берётся **на момент публикации**, а не на
текущий момент — для каждого года публикации используется актуальный на тот
момент выпуск перечня ВАК и/или окно членства в белом списке (best-effort, с
указанием использованного выпуска/окна; недостижимые годы — явный `TBD` с
причиной).

#### Источники и их роли

| Источник | Как пользоваться | Что даёт |
|---|---|---|
| journalrank.rcsi.science | `curl -sL "https://journalrank.rcsi.science/ru/record-sources/download/?dataType=Json&prev=true&disc=true"` (≈46 МБ, 31 575 записей; сырой файл в репозиторий **не** коммитится — снапшот записей журналов: `tasks/data/venues_journalrank.json`, скачан 2026-12-16) | уровни белого списка (БС) `level_2023`/`level_2025` (= K1–K4), `wos_cc.value`, `scopus.value`, `rsci.value`, `date_accepted`/`date_discontinued` (окно членства в БС) |
| WoS (авторский профиль) | ручная проверка списка публикаций автора в Web of Science Core Collection (24 записи, комментарий issue 14 7771513373, 2026-12-16; снапшот: tasks/data/venues_wos.json) | первичный источник статуса WoS CC по каждой публикации; перевешивает консенсус агрегаторов и общее утверждение «LNCS → CPCI» (индексация per-volume) |
| ORCID (авторский профиль) | выгрузка авторского профиля ORCID (38 работ, комментарий issue 14 7772175229, 2026-12-16; снапшот: tasks/data/venues_orcid.json) | первичный источник статуса Scopus: «via Scopus» ⇒ Scopus✓ (однонаправленно); «Crossref» — без изменений |
| OpenAlex | `https://api.openalex.org/works/doi:<DOI>` | `source.type`/`raw_type` (журнал vs конференция), ISSNs, `listed_in` (только текущий статус — для исторических утверждений не использовать) |
| Crossref | `https://api.crossref.org/works/<DOI>` | `type` ("journal-article"), ISSNs, `container-title` |
| vak.gisnauka.ru | JS-SPA; выпуски перечня — `/documents/editions`; API/PDF, fallback — ручной поиск по журналу | членство в перечне ВАК + коды специальностей (напр. 2.3.5) — единственный источник этих данных |
| eLibrary | авторский профиль (authorid=714797), **только ручной кросс-чек** (раздел 6) | статус «core»; автоматизированный доступ заблокирован (session-wall) |

#### Соответствие полей

- уровни белого списка 1–4 = отечественные категории K1–K4;
- `wos_cc` = Web of Science Core Collection;
- `scopus` = Scopus;
- `rsci` = RSCI (Российский индекс научного цитирования).

#### Ограничения (scope-решения, 2026-12-16)

- **eLibrary (core)** — best-effort с явными маркерами `TBD/ручной`:
  session-wall, автоматизированный доступ невозможен. Это граница scope, а не
  дефект.
- **Q1–Q4** — best-effort из открытых источников; недоступно — `TBD` + причина
  (квартили Scopus из открытых источников недоступны). Это граница scope, а не
  дефект.

### 8.2. Справочная таблица площадок

38 площадок за 53 публикациями: 14 журналов + 23 конференции + 1 неизвестная
(«издание уточнить», унаследовано от issue #5). Номера `#` — строки
мастер-списка (разделы 2–3). ISSNs — из ground truth плана (issue 12), кроме
TCS и JOSS — исправлены по Crossref (S5, 2026-12-16); «—» — ISSN отсутствует
(у конференций и неизвестных площадок). Все столбцы заполнены в S2–S10;
источники каждого утверждения — в столбце «Источник». Столбец «RSCI» для
конференционных площадок заполнен по наличию/отсутствию записи статьи в
eLibrary (РИНЦ) (инструкция пользователя, 2026-12-16): запись есть → ✓,
нет → ✗; поле RSCI на конференционных страницах eLibrary не экспонируется
(это журнальное поле).
Столбцы «WoS CC» и «Scopus» обновлены 2026-12-16: WoS CC — по авторскому
профилю WoS CC (issue 14, 24 записи; снапшот `tasks/data/venues_wos.json`),
Scopus — по авторскому профилю ORCID (issue 14, 38 работ; снапшот
`tasks/data/venues_orcid.json`) — первичные источники, перевешивают
агрегаторы и общее «LNCS → CPCI» (per-volume).
Столбец «eLibrary» заполнен 2026-12-16 по выгрузке пользователя (issue 14,
comment 7774551154, 73 записи; пересечение с публикациями другого автора —
физика Григорьева С.В. — отсеяно по мастер-списку) и страницам записей
elibrary.ru/item.asp?id=… (снапшот `tasks/data/venues_elibrary.json`);
«нет записи в выгрузке» — публикации площадки отсутствуют в выгрузке.

| Площадка | Тип | Публикации | WoS CC | Scopus | RSCI | eLibrary | ВАК | БС (K1–K4) | Q1–Q4 | Специальности (ВАК) | Статус на момент публикации | Источник |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Труды ИСП РАН (ISSN 2220-6426, 2079-8156) | журнал | \#7, \#14, \#17, \#54, \#60 | ✗ (\#7, \#14, \#17, \#54, \#60 не найдены в авторском профиле WoS CC, 2026-12-16) | ✗ | ✓ | РИНЦ ✓, ядро ✓, БС ✓ (уровень 4), ЕГПНИ ✓ (уровень 2) (записи: \#7, \#14, \#54, \#60; 2026-12-16) | да, К1 (ID 5680, категорировано 01.01.2024; перечень ВАК по сост. на 02.11.2026) | 4→2 (2023→2025) | | 1.2.2, 2.3.5, 2.3.6 (с 01.02.2022); ранее 01.01.09, 05.13.15, 05.13.17 (до 16.10.2022) | 2016: в перечне (снапшот 03.06.2016, включён 01.12.2015); 2018: в перечне (снапшот 22.05.2018); 2019: в перечне (снапшот 18.07.2019, повторно включён 28.12.2018); 2020: в перечне (снапшота 2020 нет; непрерывное членство 28.12.2018–25.11.2025); 2025: в перечне (снапшот 25.11.2025). БС: 2016–2020 — не существовал на момент публикации (до 20.10.2022, протокол МРГ ДА/3855-пр); 2025: K2 | journalrank (скачано 2026-12-16); WoS CC — авторский профиль (2026-12-16) |
| Системы и средства информатики (ISSN 0869-6527, 2311-0325) | журнал | \#6, \#8 | ✗ (\#6, \#8 не найдены в авторском профиле WoS CC, 2026-12-16) | ✗ | ✓ | РИНЦ ✓, ядро ✓, БС ✓ (уровень 3), ЕГПНИ ✓ (уровень 2) (записи: \#6, \#8; 2026-12-16) | да, К1 (ID 5772, категорировано 01.01.2024; перечень ВАК по сост. на 02.11.2026) | 3→2 (2023→2025) | | 1.2.1, 1.2.2, 1.2.3, 2.2.11, 2.2.15, 2.3.1, 2.3.2, 2.3.5, 2.3.6, 2.3.8 (с 01.02.2022 и 15.02.2023); ранее 05.13.15, 05.13.17 (до 16.10.2022) | 2015: не в перечне (включён 01.12.2015, снапшот 30.12.2016; снапшотов 2013–2015 нет); 2016: в перечне (снапшот 03.06.2016, включён 01.12.2015). БС: не существовал на момент публикации (до 20.10.2022, протокол МРГ ДА/3855-пр) | journalrank (скачано 2026-12-16); WoS CC — авторский профиль (2026-12-16) |
| Programming and Computer Software (ISSN 0361-7688, 1608-3261) | журнал | \#15, \#21 | ✓ (\#15 — WOS:000510647600001, \#21 — WOS:000620610400012; авторский профиль, 2026-12-16) | ✓ (ORCID, 2026-12-16) | ✗ | РИНЦ ✓, ядро ✓, БС ✓ (уровень 2) (записи: \#15, \#21; 2026-12-16) | нет (проверено: перечень ВАК по сост. на 02.11.2026 — ISSN 0361-7688 не найден; категорийный список 2023/2024 — записи «Программирование» нет) | 2 (2023) | | — (не входит в перечень) | 2019: не в перечне (снапшоты 30.05.2019, 18.07.2019, 15.10.2019 — не найден); 2021: не в перечне (снапшоты 27.01.2021, 22.10.2021 — не найден). БС: не существовал на момент публикации (до 20.10.2022, протокол МРГ ДА/3855-пр) | journalrank (скачано 2026-12-16); WoS CC — авторский профиль (2026-12-16); Scopus ✓ — ORCID (2026-12-16) |
| НТВИМО (ISSN 2226-1494, 2500-0373) | журнал | \#23, \#26 | ✗ (\#23, \#26 не найдены в авторском профиле WoS CC, 2026-12-16) | ✓ (ORCID, 2026-12-16) | ✓ | РИНЦ ✓, ядро ✓, БС ✓ (уровень 3), ЕГПНИ ✓ (уровень 2) (записи: \#23, \#26; 2026-12-16) | да, К2 (ID 4134, категорировано 01.01.2024; перечень ВАК по сост. на 02.11.2026) | 3→2 (2023→2025) | | 1.2.2, 1.3.2, 1.3.5, 1.3.6, 1.3.8, 1.3.9, 1.3.12, 1.3.17, 1.3.19, 2.2.2, 2.3.1, 2.3.5, 2.3.6 (с 01.02.2022); ранее 01.04.15, 05.13.12, 05.13.15, 05.13.17, 05.27.03 (до 16.10.2022) | 2021: в перечне (снапшот 22.10.2021, с 26.03.2019); 2023: в перечне (снапшот 22.05.2023, с 26.03.2019). БС: 2021 — не существовал на момент публикации (до 20.10.2022); 2023: K3 | journalrank (скачано 2026-12-16); WoS CC — авторский профиль (2026-12-16); Scopus ✓ — ORCID (2026-12-16) |
| Lobachevskii Journal of Mathematics (ISSN 1995-0802, 1818-9962) | журнал | \#27 | ✓ (\#27 — WOS:001893032500033; авторский профиль, 2026-12-16) | ✓ (ORCID, 2026-12-16) | ✓ | нет записи в выгрузке (2026-12-16) | нет под собственным названием (проверено: перечень по сост. на 02.11.2026 — ISSN 1995-0802 не найден; «Вестник ННУ им. Н.И. Лобачевского» ID 4209, К1 — самостоятельное издание, не серия) | 2 (2023) | | — (не входит в перечень) | 2026: не в перечне (снапшот 25.11.2025; актуальный перечень 02.11.2026 — не найден). БС: K2 (2023; данных за 2025/2026 нет) | journalrank (скачано 2026-12-16); WoS CC — авторский профиль (2026-12-16); Scopus ✓ — ORCID (2026-12-16) |
| Компьютерные инструменты в образовании (ISSN 2071-2340, 2071-2359) | журнал | \#42 | ✗ (\#42 не найдено в авторском профиле WoS CC, 2026-12-16) | ✗ | ✗ | РИНЦ ✓, ядро ✗, БС ✗, ЕГПНИ ✓ (уровень 3) (запись: \#42; 2026-12-16) | да, К2 (ID 4740, категорировано 01.01.2024; перечень ВАК по сост. на 02.11.2026) | 3 (2025) | | 1.1.5, 1.1.6, 1.2.2, 1.2.3, 2.3.5, 2.3.8 (с 01.02.2022 и 20.03.2023); ранее 05.13.17 (до 16.10.2022) | 2026: в перечне (снапшот 25.11.2025, с 28.12.2018; актуальный перечень 02.11.2026). БС: в БС с 09.09.2025, K3 (2025) | journalrank (скачано 2026-12-16); WoS CC — авторский профиль (2026-12-16) |
| Вестник университета. Сев.-Кавк. регион (ISSN 0321-2653) | журнал | \#52 | ✗ (\#52 не найдено в авторском профиле WoS CC, 2026-12-16) | не проверено | не проверено | нет записи в выгрузке (2026-12-16) | да, К2 (ID 6181, категорировано 01.01.2024; в перечне под названием «Известия вузов. Северо-Кавказский регион. Технические науки», ISSN 0321-2653; перечень по сост. на 02.11.2026) | нет в БС (на 2026-12-16) | | 1.2.2, 2.2.11, 2.3.1, 2.3.3, 2.3.8, 2.5.2, 2.5.3, 2.5.4, 2.6.5, 2.6.7, 2.6.9, 2.6.10, 2.6.14 (с 01.02.2022 и 20.03.2023); ранее 05.02.02, 05.13.05, 05.13.17 (до 16.10.2022) | 2017: в перечне (снапшот 20.09.2017, №619, включён 01.12.2015; в перечне как «Известия высших учебных заведений. Северо-Кавказский регион. Технические науки»). БС: не существовал на момент публикации (до 20.10.2022, протокол МРГ ДА/3855-пр); не в БС (на 2026-12-16) | journalrank (скачано 2026-12-16) — нет в датасете; WoS CC — авторский профиль (2026-12-16) |
| MAIS (ISSN 2313-5417, 1818-1015) | журнал | \#51 | ✗ (\#51 не найдено в авторском профиле WoS CC, 2026-12-16) | ✗ | ✓ | РИНЦ ✓, ядро ✓, БС ✓ (уровень 4), ЕГПНИ ✓ (уровень 2) (запись: \#51; 2026-12-16) | да, К1 (ID 4705, категорировано 01.01.2024; перечень ВАК по сост. на 02.11.2026) | 4→2 (2023→2025) | | 1.1.6, 1.2.2, 2.3.5 (с 01.02.2022); ранее 01.01.09, 05.13.15, 05.13.17 (до 16.10.2022) | 2014: не в перечне (включён 29.12.2015, снапшот 30.12.2016; снапшотов 2013–2015 нет). БС: не существовал на момент публикации (до 20.10.2022, протокол МРГ ДА/3855-пр) | journalrank (скачано 2026-12-16); WoS CC — авторский профиль (2026-12-16) |
| НТВ СПбГПУ (Информатика, телекоммуникации, управление) (ISSN 2687-0517) | журнал | \#50 | ✗ (\#50 не найдено в авторском профиле WoS CC, 2026-12-16) | ✗ | ✗ | РИНЦ ✓, ядро ✗, БС ✗ (запись: \#50; 2026-12-16) | да, К2 (ID 4770, категорировано 01.01.2024; в перечне как «Информатика, телекоммунации, управление», ISSN 2687-0517; до 25.12.2020 — «НТВ СПбГПУ. Информатика. Телекоммунации. Управление», ISSN 2304-9766; перечень по сост. на 02.11.2026) | 4 (2025) | | 1.2.2, 2.2.2, 2.2.13, 2.2.15, 2.2.16, 2.3.1, 2.3.2, 2.3.3, 2.3.5 (с 01.02.2022 и 15.02.2023); ранее 05.13.05, 05.13.15, 05.27.06 (до 16.10.2022) | 2013: не в перечне (включён 01.12.2015, снапшот 30.12.2016; снапшотов 2013–2015 нет). БС: не существовал на момент публикации (до 20.10.2022, протокол МРГ ДА/3855-пр) | journalrank (скачано 2026-12-16); WoS CC — авторский профиль (2026-12-16) |
| STTT (ISSN 1433-2779, 1433-2787) | журнал | \#30 | ✓ (\#30 — WOS:001771849000001; авторский профиль, 2026-12-16) | ✓ | ✗ | нет записи в выгрузке (2026-12-16) | н/п | 2 (2023; данных за 2025/2026 нет) | Q2 (Scimago 2025: Q2 в обеих категориях — Information Systems \#185/434, Software \#190/392; SJR 0.481) | н/п | | journalrank (скачано 2026-12-16); Q2 — scienceaijournal.com (данные на 2026-12-13), подтверждено journalsearches.com, ooir.org, researchjournalrank.com, journalmetrics.org (2026-12-16); WoS CC — авторский профиль (2026-12-16) |
| Theory of Computing Systems (ISSN 1433-0490, 1432-4350) | журнал | \#33 | ✓ (SCIE; \#33 — WOS:001129620700001; авторский профиль, 2026-12-16) | ✓ (ORCID, 2026-12-16) | не проверено | РИНЦ ✓, ядро ✓, БС ✓ (уровень 3) (запись: \#33; 2026-12-16) | н/п | н/п | Q3 (Scopus: Q3, CiteScore 1.3; JCR: Q3, IF 0.58) | н/п | | WoS/Scopus — консенсус агрегаторов (scienceaijournal.com, journalhunt.org, yuvijen.com, journalcompass.com, journalindexes.com, 2026-12-16; первичный источник — страница Springer — закрыт бот-защитой); ISSN — Crossref journal lookup (2026-12-16); WoS CC — авторский профиль (2026-12-16); Scopus ✓ — ORCID (2026-12-16) |
| JOSS (ISSN 2475-9066) | журнал | \#40 | ✗ (\#40 не найдено в авторском профиле WoS CC, 2026-12-16; согласуется со заявлением редактора) | ✗ | не проверено | РИНЦ ✓, ядро ✓ (запись: \#40; 2026-12-16); eLibrary подписывает площадку как «Journal of Statistical Physics» (фактически JOSS 7(76) art. 3743) — журнальные поля (БС уровень 2, WoS Q3, Scopus Q2) вероятно относятся к JSTATPHYS | н/п | н/п | н/п (не индексируется в Scopus/WoS) | н/п | | WoS/Scopus ✗ — D. Katz (редактор), ECEASST 2026 (danielskatz.org/papers/ECEASST2026.pdf): «JOSS is not yet indexed in Scopus or the Web of Science, although we have repeatedly applied»; также openjournals/joss#1283; индексируется в DOAJ + PubMed Central (2026-12-16); ISSN — Crossref + OpenAlex (2026-12-16); WoS CC — авторский профиль (2026-12-16) |
| BMC Bioinformatics (ISSN 1471-2105) | журнал | \#47, \#48 | ✓ (\#47 — WOS:000496433600018, \#48 — WOS:000599499400016; авторский профиль, 2026-12-16) | ✓ | ✗ | нет записи в выгрузке (2026-12-16) | н/п | 1 (2023; данных за 2025/2026 нет) | Q1 (Scopus CiteScore 2025: Q1 во всех 5 категориях, CiteScore 8.3; JCR: Q1 в 2 из 3 категорий по JIF) | н/п | | journalrank (скачано 2026-12-16); Q1 — library.wur.nl (Scopus Journal Metrics 2025, просмотрено 2026-12-16), LetPub (квартили JCR, 2026-12-16); WoS CC — авторский профиль (2026-12-16) |
| Системное программирование (ISSN 1818-9105) | журнал | \#57 | ✗ (\#57 не найдено в авторском профиле WoS CC, 2026-12-16) | ✗ (журнальное поле eLibrary, 2026-12-16; нет в выгрузке ORCID) | ✗ (журнальное поле eLibrary, 2026-12-16) | РИНЦ ✓, ядро ✗, БС ✗, ЕГПНИ ✗ (запись: \#57; 2026-12-16) | нет (eLibrary, 2026-12-16; пробел ВАК 2013–2015 — §8.4 пункт 4) | не существовал на момент публикации (до 20.10.2022, протокол МРГ ДА/3855-пр); не в БС (eLibrary, 2026-12-16) | н/п (не индексируется в Scopus/WoS) | — (не входит в перечень) | 2013: не в перечне (текущий статус eLibrary «нет»; снапшотов 2013–2015 нет — §8.4 пункт 4). БС: не существовал на момент публикации (до 20.10.2022, протокол МРГ ДА/3855-пр) | eLibrary страница записи (2026-12-16); WoS CC — авторский профиль (2026-12-16) |
| CEE-SECR (ISSN —) | конференция, ACM (proceedings-article) | \#1, \#2, \#5, \#9 | ✓ \#9 — WOS:000456052300010; ✗ \#1, \#2, \#5 — не найдены (авторский профиль, 2026-12-16) | ✓ (ORCID, 2026-12-16) | ✓ (записи в РИНЦ: \#1, \#9; eLibrary, 2026-12-16) | РИНЦ ✓, ядро ✓ (записи: \#1, \#9; 2026-12-16) | н/п | н/п | н/п | н/п | н/п | тип — Crossref per-DOI (2026-12-16); Scopus ✓ — ORCID (2026-12-16); WoS ✓ \#9 — авторский профиль, ✗ \#1, \#2, \#5 — не найдены (2026-12-16) |
| CCIS «Средства и методы анализа программ» (ISSN —) | конференция (российская), Springer CCIS (book-chapter, том «Tools and Methods of Program Analysis») | \#11 | ✓ (\#11 — WOS:000452830200003; авторский профиль, 2026-12-16) | ✓ (ORCID, 2026-12-16) | ✗ (нет записи в eLibrary, 2026-12-16) | нет записи в выгрузке (2026-12-16) | н/п (российская конф.; ВАК к конф. не применяется) | н/п | н/п | н/п | н/п | тип — Crossref per-DOI (2026-12-16); Scopus ✓ — ORCID (2026-12-16); WoS ✓ — авторский профиль (2026-12-16) |
| GDMM (GRADES/NDA) (ISSN —) | воркшоп, ACM (proceedings-article, co-located с SIGMOD/PODS) | \#12, \#16, \#18, \#22 | ✓ все 4: \#12 — WOS:000693623900004, \#16 — WOS:000850512700012, \#18 — WOS:001555816600005, \#22 — WOS:001555813100003 (авторский профиль, 2026-12-16) | ✓ (ORCID, 2026-12-16) | ✓ (записи в РИНЦ: \#12, \#18, \#22; eLibrary, 2026-12-16) | РИНЦ ✓, ядро ✓ (записи: \#12, \#18, \#22; 2026-12-16) | н/п | н/п | н/п | н/п | н/п | тип — Crossref per-DOI (2026-12-16); Scopus ✓ — ORCID (2026-12-16); WoS ✓ — авторский профиль (2026-12-16) |
| ACM SIGPLAN Symposium on Scala (ISSN —) | конференция, ACM (proceedings-article, co-located с ICFP '18) | \#13 | ✓ (\#13 — WOS:000511315000003; авторский профиль, 2026-12-16) | ✓ (ORCID, 2026-12-16) | ✓ (запись в РИНЦ: \#13; eLibrary, 2026-12-16) | РИНЦ ✓, ядро ✓ (запись: \#13; 2026-12-16) | н/п | н/п | н/п | н/п | н/п | тип — Crossref per-DOI (2026-12-16); Scopus ✓ — ORCID (2026-12-16); WoS ✓ — авторский профиль (2026-12-16) |
| ADBIS (ISSN —) | конференция, Springer LNCS (book-chapter, том «Advances in Databases and Information Systems») | \#19 | ✓ ADBIS 2020: \#19 — WOS:001352192700006; ✗ ADBIS 2024 (ouci.dntb.gov.ua) (авторский профиль, 2026-12-16) | ✓ (ORCID, ADBIS 2020, 2026-12-16; ouci, ADBIS 2024) | ✓ (запись в РИНЦ: \#19; eLibrary, 2026-12-16) | РИНЦ ✓, ядро ✓ (запись: \#19, LNCS; 2026-12-16) | н/п | н/п | н/п | н/п | н/п | тип — Crossref per-DOI (2026-12-16); Scopus ✓ — ORCID (ADBIS 2020, 2026-12-16), ouci.dntb.gov.ua (ADBIS 2024); WoS ✓ — авторский профиль (ADBIS 2020, 2026-12-16), ✗ ADBIS 2024 (ouci.dntb.gov.ua) |
| ADBIS/TPDL/EDA 2020 Common Workshops (CCIS 1260) (ISSN —) | воркшоп, Springer CCIS (book-chapter, CCIS 1260) | \#20 | ✓ (\#20 — WOS:001351052100006; авторский профиль, 2026-12-16) | ✓ (ORCID, 2026-12-16) | ✗ (нет записи в eLibrary, 2026-12-16) | нет записи в выгрузке (2026-12-16) | н/п | н/п | н/п | н/п | н/п | тип — Crossref per-DOI (2026-12-16); Scopus ✓ — ORCID (2026-12-16); WoS ✓ — авторский профиль (2026-12-16) |
| EDBT (ISSN —) | конференция (EDBT 2021; DOI → openproceedings.org/2021/conf/edbt/p48.pdf; Crossref 404 — архив ICDE/EDAS) | \#24 | ✗ (\#24 не найдено в авторском профиле WoS CC, 2026-12-16; данные tlooto.com перевешаны) | ✓ (ORCID, 2026-12-16; Q3, CiteScore 2.4, ISSN 2367-2005) | ✓ (запись в РИНЦ: \#24; eLibrary, 2026-12-16) | РИНЦ ✓, ядро ✓ (запись: \#24; 2026-12-16) | н/п | н/п | н/п | н/п | н/п | тип — DOI → openproceedings.org/2021/conf/edbt/p48.pdf (Crossref 404, 2026-12-16); Scopus ✓ — ORCID (2026-12-16), Q3/CiteScore 2.4 — journalsfinder.com, researchjournalrank.com; WoS ✗ — авторский профиль (2026-12-16), данные tlooto.com перевешаны |
| SOAP (ISSN —) | воркшоп, ACM (proceedings-article) | \#29 | ✓ (\#29 — WOS:001525120300005; авторский профиль, 2026-12-16) | не найдено (2026-12-16) | ✗ (нет записи в eLibrary, 2026-12-16) | нет записи в выгрузке (2026-12-16) | н/п | н/п | н/п | н/п | н/п | тип — Crossref per-DOI (2026-12-16); Scopus — не найдено (2026-12-16); WoS ✓ — авторский профиль (2026-12-16) |
| DLT (ISSN —) | конференция, Springer LNCS (book-chapter, том «Developments in Language Theory») | \#32 | ✓ (\#32 — WOS:000873662200021; авторский профиль, 2026-12-16; серия — CPCI/Clarivate, link.springer.com/series/558) | ✓ (ORCID, 2026-12-16) | ✓ (запись в РИНЦ: \#32; eLibrary, 2026-12-16) | РИНЦ ✓, ядро ✓ (запись: \#32, LNCS; 2026-12-16) | н/п | н/п | н/п | н/п | н/п | тип — Crossref per-DOI (2026-12-16); WoS CC ✓ — авторский профиль (2026-12-16), серия — CPCI/Clarivate (link.springer.com/series/558); Scopus ✓ — ORCID (2026-12-16) |
| LLIWC (ISSN —) | конференция, Springer LNCS (book-chapter, том «Logic, Language, Information, and Computation») | \#35 | ✓ (\#35 — WOS:000885080600017; авторский профиль, 2026-12-16; серия — CPCI/Clarivate, link.springer.com/series/558) | ✓ (ORCID, 2026-12-16) | ✓ (запись в РИНЦ: \#35; eLibrary, 2026-12-16) | РИНЦ ✓, ядро ✓ (запись: \#35, LNCS; 2026-12-16) | н/п | н/п | н/п | н/п | н/п | тип — Crossref per-DOI (2026-12-16); WoS CC ✓ — авторский профиль (2026-12-16), серия — CPCI/Clarivate (link.springer.com/series/558); Scopus ✓ — ORCID (2026-12-16) |
| PPoPP (ISSN —) | конференция, ACM (proceedings-article) | \#36 | ✓ (\#36 — WOS:000564476500043; авторский профиль, 2026-12-16) | ✓ (ORCID, 2026-12-16; Q1, CiteScore 7.9) | ✗ (нет записи в eLibrary, 2026-12-16) | нет записи в выгрузке (2026-12-16) | н/п | н/п | н/п | н/п | н/п | тип — Crossref per-DOI (2026-12-16); Scopus ✓ — ORCID (2026-12-16), Q1/CiteScore 7.9 — journalsfinder.com; WoS ✓ — авторский профиль (2026-12-16) |
| SEIM (CEUR Vol-2953) (ISSN —) | конференция (российская), CEUR Vol-2953 (ceur-ws.org), без DOI | \#37 | ✗ (\#37 не найдено в авторском профиле WoS CC, 2026-12-16) | ✓ (ORCID, 2026-12-16) | ✗ (нет записи в eLibrary, 2026-12-16) | нет записи в выгрузке (2026-12-16) | н/п (российская конф.; ВАК к конф. не применяется) | н/п | н/п | н/п | н/п | тип — CEUR Vol-2953 (ceur-ws.org), без DOI (мастер-список, 2026-12-16); Scopus ✓ — ORCID (2026-12-16); WoS ✗ — авторский профиль (2026-12-16) |
| IPDPSW (ISSN —) | воркшоп, IEEE (proceedings-article) | \#39 | ✓ (\#39 — WOS:000689576200035; авторский профиль, 2026-12-16; WoS называет площадку «IPDPS») | ✓ (ORCID, 2026-12-16) | ✗ (нет записи в eLibrary, 2026-12-16) | нет записи в выгрузке (2026-12-16) | н/п | н/п | н/п | н/п | н/п | тип — Crossref per-DOI (2026-12-16); Scopus ✓ — ORCID (2026-12-16); WoS ✓ — авторский профиль (2026-12-16) |
| PCT (LNCS) (ISSN —) | конференция (российская), Springer LNCS (book-chapter, том «Parallel Computing Technologies») | \#41 | ✗ (\#41 не найдено в авторском профиле WoS CC, 2026-12-16; общее «LNCS → CPCI» для тома не подтверждено) | ручная проверка (нужен доступ к Scopus) | ✗ (нет записи в eLibrary, 2026-12-16) | нет записи в выгрузке (2026-12-16) | н/п (российская конф.; ВАК к конф. не применяется) | н/п | н/п | н/п | н/п | тип — Crossref per-DOI (2026-12-16); WoS CC ✗ — авторский профиль (2026-12-16), общее «LNCS → CPCI» для тома не подтверждено; Scopus — ручная проверка (нужен доступ к Scopus) |
| BIOSYSTEMS (ISSN —) | конференция, SCITEPRESS (proceedings-article, joint conf., co-located с BiOM) | \#44 | ✓ (\#44 — WOS:000701532800023; авторский профиль, 2026-12-16) | ✓ (ORCID, 2026-12-16) | ✓ (запись в РИНЦ: \#44; eLibrary, 2026-12-16) | РИНЦ ✓, ядро ✓ (запись: \#44; 2026-12-16) | н/п | н/п | н/п | н/п | н/п | тип — Crossref per-DOI (2026-12-16); Scopus ✓ — ORCID (2026-12-16); WoS ✓ — авторский профиль (2026-12-16) |
| CMBB (LNCS) (ISSN —) | конференция, Springer LNCS (book-chapter, том «Computational Intelligence Methods for Bioinformatics and Biostatistics») | \#45, \#46 | ✗ (\#45, \#46 не найдены в авторском профиле WoS CC, 2026-12-16; общее «LNCS → CPCI» для тома не подтверждено) | ✓ (ORCID, 2026-12-16) | ✓ (запись в РИНЦ: \#45; eLibrary, 2026-12-16) | РИНЦ ✓, ядро ✓ (запись: \#45, LNCS; 2026-12-16) | н/п | н/п | н/п | н/п | н/п | тип — Crossref per-DOI (2026-12-16); WoS CC ✗ — авторский профиль (2026-12-16), общее «LNCS → CPCI» для тома не подтверждено; Scopus ✓ — ORCID (2026-12-16) |
| STATIC (ISSN —) | воркшоп, IEEE/ACM (proceedings-article) | \#49 | ✓ (\#49 — WOS:001701735000003; авторский профиль, 2026-12-16) | не найдено (2026-12-16) | ✗ (нет записи в eLibrary, 2026-12-16) | нет записи в выгрузке (2026-12-16) | н/п | н/п | н/п | н/п | н/п | тип — Crossref per-DOI (2026-12-16); Scopus — не найдено (2026-12-16); WoS ✓ — авторский профиль (2026-12-16) |
| PhD@VLDB 2021 (CEUR Vol-2971) (ISSN —) | воркшоп, CEUR Vol-2971 (ceur-ws.org), без DOI | \#55 | ✗ (не найдено в авторском профиле WoS CC, 2026-12-16) | ✓ (ORCID, EID 2-s2.0-85117032976, 2026-12-16) | ✗ (нет записи в eLibrary, 2026-12-16) | нет записи в выгрузке (2026-12-16) | н/п | н/п | н/п | н/п | н/п | тип — CEUR Vol-2971 (ceur-ws.org), без DOI (мастер-список, 2026-12-16); Scopus ✓ — ORCID (EID 2-s2.0-85117032976, 2026-12-16); WoS — не найдено в авторском профиле (2026-12-16) |
| Spring/Summer Young Researchers' Colloquium on SE (ISSN —) | конференция (российская), без DOI (по данным мастер-списка) | \#3 | ✗ (\#3 не найдено в авторском профиле WoS CC, 2026-12-16) | не найдено (2026-12-16) | ✗ (нет записи в eLibrary, 2026-12-16) | нет записи в выгрузке (2026-12-16) | н/п (российская конф.; ВАК к конф. не применяется) | н/п | н/п | н/п | н/п | тип — без DOI, российская конференция (мастер-список, 2026-12-16); Scopus/WoS — не найдено (веб-поиск, 2026-12-16); WoS CC — авторский профиль (2026-12-16) |
| PSI 2015 (Ershov Memorial Conference) (ISSN —) | конференция (российская), без DOI (по данным мастер-списка) | \#4 | ✓ (LNCS-версия 2016: \#4 — WOS:000387764200022; авторский профиль, 2026-12-16) | ✓ (ORCID, 2026-12-16) | ✗ (нет записи в eLibrary, 2026-12-16) | нет записи в выгрузке (2026-12-16) | н/п (российская конф.; ВАК к конф. не применяется) | н/п | н/п | н/п | н/п | тип — без DOI, российская конференция (мастер-список, 2026-12-16); Scopus ✓ — ORCID (2026-12-16); WoS ✓ — авторский профиль (LNCS-версия 2016, 2026-12-16) |
| СПИСОК-2013 (Всероссийская научная конференция по проблемам информатики) (ISSN —) | конференция (российская), без DOI | \#56 | ✗ (\#56 не найдено в авторском профиле WoS CC, 2026-12-16) | не найдено (2026-12-16) | ✓ (запись в РИНЦ: \#56; eLibrary, 2026-12-16) | РИНЦ ✓, ядро ✗ (запись: \#56; 2026-12-16) | н/п (российская конф.; ВАК к конф. не применяется) | н/п | н/п | н/п | н/п | тип — без DOI, российская конференция (eLibrary страница записи, 2026-12-16); Scopus — не найдено (2026-12-16); WoS CC — авторский профиль (2026-12-16) |
| Наука и инновации в технических университетах (VIII Всероссийский форум студентов, аспирантов и молодых учёных, СПбГПУ 2014) (ISSN —) | конференция (российская), без DOI | \#58 | ✗ (\#58 не найдено в авторском профиле WoS CC, 2026-12-16) | не найдено (2026-12-16) | ✓ (запись в РИНЦ: \#58; eLibrary, 2026-12-16) | РИНЦ ✓, ядро ✗ (запись: \#58; 2026-12-16) | н/п (российская конф.; ВАК к конф. не применяется) | н/п | н/п | н/п | н/п | тип — без DOI, российская конференция (eLibrary страница записи, 2026-12-16); Scopus — не найдено (2026-12-16); WoS CC — авторский профиль (2026-12-16) |
| Языки программирования и компиляторы-2017 (ISSN —) | конференция (российская), без DOI | \#59 | ✗ (\#59 не найдено в авторском профиле WoS CC, 2026-12-16) | не найдено (2026-12-16) | ✓ (запись в РИНЦ: \#59; eLibrary, 2026-12-16) | РИНЦ ✓, ядро ✗ (запись: \#59; 2026-12-16) | н/п (российская конф.; ВАК к конф. не применяется) | н/п | н/п | н/п | н/п | тип — без DOI, российская конференция (eLibrary страница записи, 2026-12-16); Scopus — не найдено (2026-12-16); WoS CC — авторский профиль (2026-12-16) |
| \#43 — издание уточнить (ISSN —) | неизвестно (издание уточнить) | \#43 | не найдено в авторском профиле WoS CC (2026-12-16); издание уточнить | не проверено (издание уточнить) | ✗ (нет записи в eLibrary, 2026-12-16; издание уточнить) | нет записи в выгрузке (2026-12-16) | н/п | н/п | н/п | н/п | н/п | издание уточнить (issue #5); WoS CC — авторский профиль (2026-12-16) |

Примечание (S5): \#47, \#48 (BMC Bioinformatics) — не полные статьи, а абстракты
в супплементе (конференционные абстракты BiATA 2019/2020, «Suppl 17/20,
abstract P2/P1»); отражено в §8.3.

Проверка: 14 + 23 + 1 = 38 площадок; 22 (журналы) + 30 (конференции) + 1 (неизвестная) = 53 публикации.

### 8.3. Попубликационное сопоставление

Все 53 публикации (46 COUNTABLE + 7 EXCLUDED), по возрастанию номера
мастер-списка. Площадка и тип — из §8.2 (инверсия маппинга «Публикации»);
«Категории (компактно)» — краткая сводка ключевых фактов из строки §8.2
(полные данные с источниками — в §8.2). Номера публикаций экранированы
(`\#n`), чтобы GFM не превращал их в ссылки на GitHub-issue.

| # | Год | Площадка | Тип | Категории (компактно) |
|---|---|---|---|---|
| \#1* | 2013 | CEE-SECR | конференция | конф.; Scopus✓ (ORCID, 2026-12-16); WoS✗ (не найдено в авторском профиле, 2026-12-16) |
| \#2* | 2014 | CEE-SECR | конференция | конф.; Scopus✓ (ORCID, 2026-12-16); WoS✗ (не найдено в авторском профиле, 2026-12-16) |
| \#3* | 2014 | Spring/Summer Young Researchers' Colloquium on SE | конференция | конф. (российская); не найдено в Scopus/WoS (2026-12-16) |
| \#4* | 2015 | PSI 2015 (Ershov Memorial Conference) | конференция | конф. (российская); Scopus✓ (ORCID, 2026-12-16); WoS✓ (авторский профиль, 2026-12-16) |
| \#5 | 2015 | CEE-SECR | конференция | конф.; Scopus✓ (ORCID, 2026-12-16); WoS✗ (не найдено в авторском профиле, 2026-12-16) |
| \#6* | 2015 | Системы и средства информатики | журнал | WoS✗ Scopus✗ RSCI✓; ВАК К1 (1.2.1, 1.2.2, 1.2.3…); БС 3→2 (2023→2025); 2015: не в перечне (включён 01.12.2015); БС не существовал |
| \#7 | 2016 | Труды ИСП РАН | журнал | WoS✗ Scopus✗ RSCI✓; ВАК К1 (1.2.2, 2.3.5, 2.3.6); БС 4→2 (2023→2025); 2016: в перечне (включён 01.12.2015); БС не существовал |
| \#8 | 2016 | Системы и средства информатики | журнал | WoS✗ Scopus✗ RSCI✓; ВАК К1 (1.2.1, 1.2.2, 1.2.3…); БС 3→2 (2023→2025); 2016: в перечне (включён 01.12.2015); БС не существовал |
| \#9 | 2017 | CEE-SECR | конференция | конф.; Scopus✓ (ORCID, 2026-12-16); WoS✓ (авторский профиль, 2026-12-16) |
| \#11 | 2017 | CCIS «Средства и методы анализа программ» | конференция | конф. (российская); Scopus✓ (ORCID, 2026-12-16); WoS✓ (авторский профиль, 2026-12-16) |
| \#12 | 2018 | GDMM (GRADES/NDA) | воркшоп | воркшоп; Scopus✓ (ORCID, 2026-12-16); WoS✓ (авторский профиль, 2026-12-16) |
| \#13 | 2018 | ACM SIGPLAN Symposium on Scala | конференция | конф.; Scopus✓ (ORCID, 2026-12-16); WoS✓ (авторский профиль, 2026-12-16) |
| \#14 | 2018 | Труды ИСП РАН | журнал | WoS✗ Scopus✗ RSCI✓; ВАК К1 (1.2.2, 2.3.5, 2.3.6); БС 4→2 (2023→2025); 2018: в перечне; БС не существовал |
| \#15 | 2019 | Programming and Computer Software | журнал | WoS✓ Scopus✓ RSCI✗; ВАК: нет; БС 2 (2023); 2019: не в перечне; БС не существовал |
| \#16 | 2019 | GDMM (GRADES/NDA) | воркшоп | воркшоп; Scopus✓ (ORCID, 2026-12-16); WoS✓ (авторский профиль, 2026-12-16) |
| \#17 | 2019 | Труды ИСП РАН | журнал | WoS✗ Scopus✗ RSCI✓; ВАК К1 (1.2.2, 2.3.5, 2.3.6); БС 4→2 (2023→2025); 2019: в перечне (повторно включён 28.12.2018); БС не существовал |
| \#18 | 2020 | GDMM (GRADES/NDA) | воркшоп | воркшоп; Scopus✓ (ORCID, 2026-12-16); WoS✓ (авторский профиль, 2026-12-16) |
| \#19 | 2020 | ADBIS | конференция | конф.; Scopus✓ (ORCID, ADBIS 2020, 2026-12-16); WoS✓ (ADBIS 2020 — авторский профиль, 2026-12-16) |
| \#20 | 2020 | ADBIS/TPDL/EDA 2020 Common Workshops (CCIS 1260) | воркшоп | воркшоп; Scopus✓ (ORCID, 2026-12-16); WoS✓ (авторский профиль, 2026-12-16) |
| \#21 | 2021 | Programming and Computer Software | журнал | WoS✓ Scopus✓ RSCI✗; ВАК: нет; БС 2 (2023); 2021: не в перечне; БС не существовал |
| \#22 | 2021 | GDMM (GRADES/NDA) | воркшоп | воркшоп; Scopus✓ (ORCID, 2026-12-16); WoS✓ (авторский профиль, 2026-12-16) |
| \#23 | 2021 | НТВИМО | журнал | WoS✗ Scopus✓ RSCI✓; ВАК К2 (1.2.2, 1.3.2, 1.3.5…); БС 3→2 (2023→2025); 2021: в перечне (с 26.03.2019); БС не существовал |
| \#24 | 2021 | EDBT | конференция | конф.; Scopus✓ (ORCID, 2026-12-16; Q3, CiteScore 2.4); WoS✗ (не найдено в авторском профиле, 2026-12-16) |
| \#26 | 2023 | НТВИМО | журнал | WoS✗ Scopus✓ RSCI✓; ВАК К2 (1.2.2, 1.3.2, 1.3.5…); БС 3→2 (2023→2025); 2023: в перечне (с 26.03.2019); БС К3 |
| \#27 | 2026 | Lobachevskii Journal of Mathematics | журнал | WoS✓ Scopus✓ RSCI✓; ВАК: нет (под своим названием); БС 2 (2023); 2026: не в перечне; БС К2 (данных за 2025/2026 нет) |
| \#29 | 2025 | SOAP | воркшоп | воркшоп; Scopus: не найдено (2026-12-16); WoS✓ (авторский профиль, 2026-12-16) |
| \#30 | 2026 | STTT | журнал | WoS✓ Scopus✓ Q2; БС K2 (2023, best-effort) |
| \#32 | 2022 | DLT | конференция | конф.; Scopus✓ (ORCID, 2026-12-16); WoS✓ (авторский профиль, 2026-12-16) |
| \#33 | 2024 | Theory of Computing Systems | журнал | WoS✓(SCIE) Scopus✓ Q3 |
| \#35 | 2019 | LLIWC | конференция | конф.; Scopus✓ (ORCID, 2026-12-16); WoS✓ (авторский профиль, 2026-12-16) |
| \#36 | 2020 | PPoPP | конференция | конф.; Scopus✓ (Q1, CiteScore 7.9) WoS✓ |
| \#37 | 2021 | SEIM (CEUR Vol-2953) | конференция | конф. (российская); Scopus✓ (ORCID, 2026-12-16); WoS✗ (не найдено в авторском профиле, 2026-12-16) |
| \#39 | 2021 | IPDPSW | воркшоп | воркшоп; Scopus✓ (ORCID, 2026-12-16); WoS✓ (авторский профиль, 2026-12-16) |
| \#40 | 2022 | JOSS | журнал | не в Scopus/WoS; DOAJ+PMC |
| \#41 | 2025 | PCT (LNCS) | конференция | конф. (российская); Scopus: ручная проверка; WoS✗ (не найдено в авторском профиле, 2026-12-16) |
| \#42 | 2026 | Компьютерные инструменты в образовании | журнал | WoS✗ Scopus✗ RSCI✗; ВАК К2 (1.1.5, 1.1.6, 1.2.2…); БС 3 (2025); 2026: в перечне (с 28.12.2018); БС с 09.09.2025 (К3) |
| \#43 | 2026 | издание уточнить | неизвестно | издание уточнить (issue #5); не индексирована в Crossref/OpenAlex (ссылка — профиль Scholar) |
| \#44 | 2019 | BIOSYSTEMS | конференция | конф.; Scopus✓ (ORCID, 2026-12-16); WoS✓ (авторский профиль, 2026-12-16) |
| \#45 | 2020 | CMBB (LNCS) | конференция | конф.; Scopus✓ (ORCID, 2026-12-16); WoS✗ (не найдено в авторском профиле, 2026-12-16) |
| \#46 | 2020 | CMBB (LNCS) | конференция | конф.; Scopus✓ (ORCID, 2026-12-16); WoS✗ (не найдено в авторском профиле, 2026-12-16) |
| \#47 | 2019 | BMC Bioinformatics | журнал (абстракт в супплементе) | WoS✓ Scopus✓ Q1; BiATA 2019, Suppl 17, abstract P2 |
| \#48 | 2020 | BMC Bioinformatics | журнал (абстракт в супплементе) | WoS✓ Scopus✓ Q1; BiATA 2020, Suppl 20, abstract P1 |
| \#49 | 2025 | STATIC | воркшоп | воркшоп; Scopus: не найдено (2026-12-16); WoS✓ (авторский профиль, 2026-12-16) |
| \#50* | 2013 | НТВ СПбГПУ (Информатика, телекоммуникации, управление) | журнал | WoS✗ Scopus✗ RSCI✗; ВАК К2 (1.2.2, 2.2.2, 2.2.13…); БС 4 (2025); 2013: не в перечне (включён 01.12.2015); БС не существовал |
| \#51* | 2014 | MAIS | журнал | WoS✗ Scopus✗ RSCI✓; ВАК К1 (1.1.6, 1.2.2, 2.3.5); БС 4→2 (2023→2025); 2014: не в перечне (включён 29.12.2015); БС не существовал |
| \#52 | 2017 | Известия вузов. Северо-Кавказский регион. Технические науки (в §8.2 — «Вестник университета. Сев.-Кавк. регион») | журнал | WoS/Scopus/RSCI: не проверено; ВАК К2 (1.2.2, 2.2.11, 2.3.1…); не в БС (на 2026-12-16); 2017: в перечне (с 01.12.2015); БС не существовал |
| \#54 | 2025 | Труды ИСП РАН | журнал | WoS✗ Scopus✗ RSCI✓; ВАК К1 (1.2.2, 2.3.5, 2.3.6); БС 4→2 (2023→2025); 2025: в перечне; БС К2; DOI битый (не зарегистрирован в Crossref, 2026-12-16; прямая ссылка — §3.5) |
| \#55 | 2021 | PhD@VLDB (CEUR Vol-2971) | воркшоп | воркшоп; Scopus✓ (ORCID, 2026-12-16); WoS✗ (не найдено в авторском профиле, 2026-12-16) |
| \#56 | 2013 | СПИСОК-2013 | конференция | конф. (российская); РИНЦ ✓, ядро ✗ (eLibrary, 2026-12-16); WoS✗ (не найдено в авторском профиле, 2026-12-16) |
| \#57 | 2013 | Системное программирование | журнал | WoS✗ Scopus✗ RSCI✗ (eLibrary, 2026-12-16); ВАК: нет (eLibrary, 2026-12-16); БС: не существовал на момент публикации; не в БС (eLibrary, 2026-12-16) |
| \#58 | 2014 | Наука и инновации в технических университетах (VIII Всероссийский форум, СПбГПУ) | конференция | конф. (российская); РИНЦ ✓, ядро ✗ (eLibrary, 2026-12-16); WoS✗ (не найдено в авторском профиле, 2026-12-16) |
| \#59 | 2017 | Языки программирования и компиляторы-2017 | конференция | конф. (российская); РИНЦ ✓, ядро ✗ (eLibrary, 2026-12-16); WoS✗ (не найдено в авторском профиле, 2026-12-16) |
| \#60 | 2020 | Труды ИСП РАН | журнал | WoS✗ Scopus✗ RSCI✓; ВАК К1 (1.2.2, 2.3.5, 2.3.6); БС 4→2 (2023→2025); 2020: в перечне (непрерывное членство 28.12.2018–25.11.2025); БС не существовал |

* — EXCLUDED (см. §2).

### 8.4. Открытые пункты

Пункты, которые не удалось закрыть в рамках issue 12 (best-effort, sourced).
По каждому пункту: что, почему не закрыто, кто/как может закрыть.
Инвентарь проверен родителем 2026-12-16.

1. **«Издание уточнить» — \#43 (issue #5).** \#43 не индексирована в
   Crossref/OpenAlex (ссылка — профиль Scholar); тип площадки неизвестен.
   Закрытие: уточнить издание (ручной поиск / запрос автору) — решение
   пользователя (issue #5). \#38 и \#53 закрыты в S8 (issue 14, 2026-12-16):
   просто доклады (§5.3).
2. **Расхождения имён в мастер-списке** (кандидаты на исправление —
   решение пользователя; §2/§3 в этой задаче не редактируются):
   - \#33 — в §3 «Theoretical Computer Science» (Elsevier, ISSN 0304-3975),
     но DOI 10.1007/s00224-023-10159-3 ведёт на **Theory of Computing
     Systems** (Springer, ISSN 1433-0490/1432-4350) — Crossref
     (container-title, 2026-12-16). §8.2 использует правильное название.
   - \#52 — в мастер-списке «Вестник университета. Сев.-Кавк. регион»,
     официальное название «Известия вузов. Северо-Кавказский регион.
     Технические науки» (ISSN 0321-2653, ВАК ID 6181) — мистрансляция
     Crossref. §8.2 использует название из мастер-списка; официальное
     название зафиксировано в ячейке ВАК строки.
   Закрытие: решение пользователя — исправить мастер-список (issue #5).
3. **LNCS per-volume Scopus — \#41.** Серия LNCS подаётся в CPCI
   (Clarivate) — link.springer.com/series/558 (первичный источник).
   \#32, \#35, \#45, \#46 закрыты: выгрузка ORCID (issue 14, comment
   7772175229, 2026-12-16) — записи «via Scopus». \#41 открыт:
   ORCID-запись Crossref-only (не отрицание). Закрытие: ручная проверка
   в Scopus (нужен доступ).
4. **Исторический пробел ВАК 2013–2015.** Снапшотов перечня ВАК за
   2013–2015 нет (spmi.ru — 404, Wayback Machine — без архивов).
   Best-effort: колонка «Дата включения» снапшота 30.12.2016
   (задокументировано в ячейках §8.2 для \#50, \#51, \#6). Закрытие:
   найти снапшоты 2013–2015 (архивы/библиотеки) — вручную.
5. **MJL API (опциональный лед).** Первичная проверка WoS через
   mjl.clarivate.com вернула 400 без полного DTO (структура DTO — в
   JS-бандле main.e5427e840c07bffc.js); консенсус агрегаторов (см. ячейки
   §8.2) сочтён достаточным. Закрытие: собрать полный DTO из JS-бандла —
   опционально, не требуется.
6. **\#54 (PereFlex): DOI битый.** DOI 10.15514/ISPRAS-2025-37(6)-40 не
   зарегистрирован в Crossref (том 2025 не зарегистрирован); где взять
   рабочий — пока непонятно (2026-12-16). Прямая ссылка на публикацию на
   сайте журнала приложена (§3.5: страница статьи
   ispranproceedings.elpub.ru/jour/article/view/2087 + PDF
   www.ispras.ru/proceedings/docs/2025/37/6-3/isp_37_2025_6_121.pdf; выпуск —
   37, № 6, часть 3). Закрытие: повторная проверка в Crossref после
   регистрации тома либо получение DOI у журнала. См. также §7 «Открытые
   пункты».

#### Закрыто в issue 14 (2026-12-16)

- **RSCI для конференций (бывший пункт 5).** Заполнено по наличию/отсутствию записи статьи в eLibrary (РИНЦ) (инструкция пользователя, 2026-12-16): ✓ — 12 площадок (CEE-SECR, GDMM, Scala, ADBIS, EDBT, DLT, LLIWC, BIOSYSTEMS, CMBB, СПИСОК-2013, Наука и инновации в технических университетах, Языки программирования и компиляторы-2017); ✗ — 11 площадок (CCIS, ADBIS/TPDL/EDA CW, SOAP, PPoPP, SEIM, IPDPSW, PCT, STATIC, PhD@VLDB, Colloquium, PSI 2015) + 1 неизвестная площадка (\#43). Методология зафиксирована во вводе §8.2.
- **«Издание уточнить» — \#38, \#53 (бывший пункт 1, частично).** \#38 — доклад SYRCoSE'21 (опубликован только сборник материалов на сайте syrcose.ispras.ru — сайт не отвечает, 2026-12-16; нигде не индексируется; ссылка — PDF доклада); \#53 — доклад СиПроВер 2017 (материалы не опубликованы). Переведены из COUNTABLE в TALK, §5.3 «Просто доклады» (S8, 2026-12-16, решение пользователя).
- **eLibrary (core) — все площадки (бывший пункт 1).** Заполнено по выгрузке пользователя (comment 7774551154, 73 записи; пересечение с публикациями физика Григорьева С.В. отсеяно по мастер-списку) и страницам записей elibrary.ru/item.asp?id=… (снапшот `tasks/data/venues_elibrary.json`): 36 площадок в S6 + 4 новые площадки в S7 (2026-12-16); столбец eLibrary §8.2 заполнен по всем площадкам.

- **EDBT WoS — \#24 (бывший пункт 5).** Не найдено в авторском профиле WoS CC (24 записи, comment 7771513373) → EDBT 2021 не индексируется в WoS CC; данные tlooto.com перевешаны.
- **IPDPSW — \#39 (бывший пункт 6).** WoS CC ✓ (WOS:000689576200035, авторский профиль; WoS называет площадку «IPDPS»); Scopus ✓ (выгрузка ORCID, comment 7772175229).
