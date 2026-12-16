# Issue 5 — Верифицированный мастер-список публикаций (S1)

Автор: Григорьев Семён Вячеславович / Semyon V. Grigorev
Дата сверки: 2026-12-16
Подзадача: **S1** — «Актуализировать список публикаций» (issue #5)

## Назначение

Единый верифицированный список **всех** реальных публикаций автора (2013–2026)
с полным названием, авторами, изданием, ссылкой, статусом, источником и
примечаниями. Статусы выведены заново (не перенесены из черновиков). Это
рабочий документ-основа для последующих подзадач (логическая группировка — S2,
обновление `biblio/author.bib` — S3).

## Методика и источники

- **ORCID** (0000-0002-7966-0698) — авторитетный источник по DOI и названиям
  (46 сырых записей → 38 уникальных работ после дедупликации зеркал
  Scopus/Crossref).
- **Google Scholar** (профиль `kP4dqUAAAAAJ`, 4 страницы, 79 записей) —
  заполнение позиций, отсутствующих в ORCID, и подтверждение изданий.
- **Crossref API** — проверка/получение DOI, точных названий, авторов,
  изданий, страниц.
- **OpenAlex API** — дополнительная проверка.
- **`biblio/author.bib`** (канонический список в репо) — 9 записей.
- **Кандидатская диссертация** (`Synopsis` bibitem 1–7) — источник списка
  «основных публикаций», которые **исключаются**.
- eLibrary (authorid=714797) — **заблокирована** (session-wall) и объединена с
  аккаунтом физика; ручная сверка отложена (см. «Открытые пункты»).
- dblp — **заблокирован** (Anubis anti-bot).

Недоступны/ненадёжны: websearch (403), DuckDuckGo (captcha), Semantic Scholar
(403), Bing (мусор), Yandex (verification wall).

## Легенда статусов

| Статус | Значение |
|---|---|
| `EXCLUDED` | Одна из 7 «основных публикаций» кандидатской (Synopsis bibitem 1–7) — не входит в зачёт докторской. |
| `COUNTABLE` | Зачётная публикация докторской. У каждой строки **обязательна** ссылка (предпочтительно `https://doi.org/<doi>`). |
| `PREPRINT` | arXiv-препринт; не считается зачётной (если есть печатная версия — она и учитывается). |
| `FP` | Ложная атрибуция: Григорьев **не** является реальным автором. |
| `NP` | Не публикация: дипломная/курсовая работа, оргкомитет и т. п. |

Правило: RU/EN версии одной статьи = **одна** физическая публикация.

## Верифицированный мастер-список

Номера `#` соответствуют инвентаризации (ORCID + Scholar). Список плоский;
логическая группировка выполняется в S2.

| # | Год | Полное название | Авторы | Издание | Ссылка | Статус | Источник | Примечание |
|---|---|---|---|---|---|---|---|---|
| 1 | 2013 | GLR-based abstract parsing | Grigorev, Kirilenko | CEE-SECR 2013 (9th Central & Eastern European Software Engineering Conference in Russia), pp. 1–9 | https://doi.org/10.1145/2556610.2556616 | EXCLUDED | ORCID+Crossref | Кандидатская, основная публикация (bibitem 4). |
| 2 | 2014 | String-embedded language support in integrated development environment | Grigorev, Verbitskaia, Ivanov, Polubelova, Mavchun | CEE-SECR 2014 (10th), pp. 1–11 | https://doi.org/10.1145/2687233.2687247 | EXCLUDED | ORCID+Crossref | Кандидатская (bibitem 5). |
| 3 | 2014 | From Abstract Parsing to Abstract Translation | Grigorev, Kirilenko | Young Researchers' Colloquium (СПбГУ) | — | EXCLUDED | Scholar | Кандидатская (bibitem 6); DOI отсутствует. |
| 4 | 2015 | Relaxed Parsing of Regular Approximations of String-Embedded Languages | Verbitskaia, Grigorev, Avdyukhin | PSI 2015 (Perspectives of System Informatics, LNCS), pp. 291–302 | https://doi.org/10.1007/978-3-319-41579-6_22 | EXCLUDED | ORCID+Crossref | Кандидатская (bibitem 7); том LNCS опубликован в 2016. |
| 5 | 2015 | On development of static analysis tools for string-embedded languages | Khabibullin, Ivanov, Grigorev | CEE-SECR 2015 (11th), pp. 1–10 | https://doi.org/10.1145/2855667.2855672 | COUNTABLE | ORCID+Crossref | |
| 6 | 2015 | Обобщённый табличный LL-анализ (Generalized table-based LL-parsing) | Grigor'ev, Ragozina | Системы и средства информатики 25(1) | — | EXCLUDED | Scholar | Кандидатская (bibitem 3); DOI отсутствует. |
| 7 | 2016 | Certified grammar transformation to Chomsky normal form in F# | Polubelova, Bozhko, Grigorev | Труды ИСП РАН 28(2) | https://doi.org/10.15514/ispras-2016-28(2)-8 | COUNTABLE | ORCID+Crossref | |
| 8 | 2016 | Lexical analysis of dynamically generated string expressions | Polubelova, Grigor'ev | Systems and Means of Informatics 26(2) | https://doi.org/10.14357/08696527160203 | COUNTABLE | ORCID+Crossref | |
| 9 | 2017 | Context-free path querying with structural representation of result | Grigorev, Ragozina | CEE-SECR 2017 (13th), pp. 1–7 | https://doi.org/10.1145/3166094.3166104 | COUNTABLE | ORCID+Crossref | |
| 10 | 2017 | Context-Free Path Querying by Matrix Multiplication | Azimov, Grigorev | arXiv | https://arxiv.org/abs/1707.01007 | PREPRINT | ORCID | Печатная версия = #12. |
| 11 | 2017 | Extended context-free grammars parsing with generalized LL | Gorokhov, Grigorev | CCIS (Tools and Methods of Program Analysis), pp. 24–37 | https://doi.org/10.1007/978-3-319-71734-0_3 | COUNTABLE | ORCID+Crossref | |
| 12 | 2018 | Context-free path querying by matrix multiplication | Azimov, Grigorev | GRADES/NDA 2018 (1st ACM SIGMOD Joint Int'l Workshop, GDMM), pp. 1–10 | https://doi.org/10.1145/3210259.3210264 | COUNTABLE | ORCID+Crossref | Печатная версия препринта #10. |
| 13 | 2018 | Parser combinators for context-free path querying | Verbitskaia, Kirillov, Nozkin, Grigorev | Scala 2018 (9th ACM SIGPLAN Int'l Symposium on Scala), pp. 13–23 | https://doi.org/10.1145/3241653.3241655 | COUNTABLE | ORCID+Crossref | |
| 14 | 2018 | Path querying using conjunctive grammars (Синтаксический анализ графов с использованием конъюнктивных грамматик) | Azimov, Grigorev | Труды ИСП РАН 30(2), pp. 149–166 | https://doi.org/10.15514/ispras-2018-30(2)-8 | COUNTABLE | ORCID+Crossref | |
| 15 | 2019 | Path Querying with Conjunctive Grammars by Matrix Multiplication | Grigorev, Azimov | Programming and Computer Software 45(7), pp. 357–364 | https://doi.org/10.1134/S0361768819070041 | COUNTABLE | author.bib+Crossref | |
| 16 | 2019 | Evaluation of the CFPQ algorithm based on matrix multiplication | Mishin, Sokolov, Spirin, Kutuev, Nemchinov, Gorbatyuk, Grigorev | GDMM 2019 | https://doi.org/10.1145/3327964.3328503 | COUNTABLE | ORCID+Crossref | |
| 17 | 2019 | Задача поиска путей в ациклических графах с ограничениями в терминах булевых грамматик | Shemetova, Grigorev | Труды ИСП РАН 31(4) | https://doi.org/10.15514/ispras-2019-31(4)-14 | COUNTABLE | ORCID+Crossref | |
| 18 | 2020 | Context-free path querying with single-path semantics by matrix multiplication | Terekhov, Khoroshev, Azimov, Grigorev | GDMM 2020 | https://doi.org/10.1145/3398682.3399163 | COUNTABLE | ORCID+Crossref | |
| 19 | 2020 | Context-Free Path Querying by Kronecker Product | Orachev, Epelbaum, Azimov, Grigorev | ADBIS 2020 (LNCS) | https://doi.org/10.1007/978-3-030-54832-2_6 | COUNTABLE | ORCID+Crossref | |
| 20 | 2020 | Recursive Expressions for SPARQL Property Paths | Medeiros, Costa, Grigorev, Musicante | ADBIS, TPDL and EDA 2020 Common Workshops and Doctoral Consortium (CCIS 1260), pp. 72–84 | https://doi.org/10.1007/978-3-030-55814-7_6 | COUNTABLE | ORCID+Crossref | Одна статья (две записи Scholar = одна физическая работа). |
| 21 | 2021 | Path Querying on Acyclic Graphs Using Boolean Grammars | Grigorev, Shemetova | Programming and Computer Software 47(1) | https://doi.org/10.1134/S036176882008006X | COUNTABLE | author.bib+Crossref | |
| 22 | 2021 | Context-free path querying with all-path semantics by matrix multiplication | Azimov, Epelbaum, Grigorev | GDMM 2021 | https://doi.org/10.1145/3461837.3464513 | COUNTABLE | ORCID+Crossref | |
| 23 | 2021 | Context-free path querying with all-path semantics using matrices with sets of intermediate vertices | Grigorev, Azimov | НТВИМО 21(4), pp. 499–505 | https://doi.org/10.17586/2226-1494-2021-21-4-499-505 | COUNTABLE | author.bib+Crossref | RU/EN версии = одна физическая публикация. |
| 24 | 2021 | Multiple-source context-free path querying in terms of Linear Algebra | Terekhov, Pogozhelskaya, Abzalov, Zinnatulin, Grigorev | EDBT 2021 | https://doi.org/10.5441/002/edbt.2021.56 | COUNTABLE | ORCID+Crossref | |
| 25 | 2021 | One algorithm to evaluate them all: unified linear algebra based approach | Shemetova, Azimov, Orachev, Epelbaum, Grigorev | arXiv | https://arxiv.org/abs/2103.14688 | PREPRINT | ORCID | |
| 26 | 2023 | Multiple context-free path querying by matrix multiplication | Grigorev, Azimov, Epelbaum | НТВИМО 23(2), pp. 271–278 | https://doi.org/10.17586/2226-1494-2023-23-2-271-278 | COUNTABLE | author.bib+Crossref | |
| 27 | 2026 | GLL-based Context-Free Path Querying for Neo4j | Abzalov, Pogozhelskaya, Kutuev, Bachishche, Grigorev | Lobachevskii Journal of Mathematics 47(6) | https://doi.org/10.1134/s1995080226616723 | COUNTABLE | ORCID+Crossref | Одна работа в двух формах (arXiv:2312.11925, 2023 + журнал, 2026); учтена один раз по журнальной версии. |
| 28 | 2024 | Single-Source Regular Path Querying in Terms of Linear Algebra | Belyanin, Grigoriev, Suvorov | arXiv | https://arxiv.org/abs/2412.10287 | PREPRINT | ORCID | |
| 29 | 2025 | Universal High-Performance CFL-Reachability via Matrix Multiplication | Muravev, Grigorev | SOAP 2025 | https://doi.org/10.1145/3735544.3735585 | COUNTABLE | ORCID+Crossref | |
| 30 | 2026 | FastMatrixCFPQ: an efficient linear-algebra-based approach to CFL-reachability | Muravev, Grigorev | Software Tools for Technology Transfer (STTT) | https://doi.org/10.1007/s10009-026-00864-y | COUNTABLE | ORCID+Crossref | |
| 31 | 2020 | Rational index of bounded-oscillation languages | Shemetova, Okhotin, Grigorev | arXiv | https://arxiv.org/abs/2012.03567 | PREPRINT | ORCID | Печатные версии = #32 / #33. |
| 32 | 2022 | Rational Index of Languages with Bounded Dimension of Parse Trees | Shemetova, Okhotin, Grigorev | DLT 2022 (LNCS) | https://doi.org/10.1007/978-3-031-05578-2_21 | COUNTABLE | ORCID+Crossref | |
| 33 | 2024 | Rational Index of Languages Defined by Grammars with Bounded Dimension of Parse Trees | Shemetova, Okhotin, Grigorev | Theoretical Computer Science | https://doi.org/10.1007/s00224-023-10159-3 | COUNTABLE | author.bib+Crossref | Онлайн-публикация 2023, номер журнала 2024. |
| 34 | 2023 | Fine-grained reductions around CFL-reachability | Istomina, Grigorev, Shemetova | arXiv | https://arxiv.org/abs/2306.15967 | PREPRINT | ORCID | |
| 35 | 2019 | Bar-Hillel Theorem Mechanization in Coq | Bozhko, Khatbullina, Grigorev | LLIWC 2019 (LNCS) | https://doi.org/10.1007/978-3-662-59533-6_17 | COUNTABLE | ORCID+Crossref | |
| 36 | 2020 | Optimizing GPU programs by partial evaluation | Tyurin, Berezun, Grigorev | PPoPP 2020 | https://doi.org/10.1145/3332466.3374507 | COUNTABLE | ORCID+Crossref | |
| 37 | 2021 | Viterbi algorithm specialization using linear algebra | Tyulyandin, Berezun, Grigorev | SEIM 2021 (CEUR Vol-2953) | https://ceur-ws.org/Vol-2953/SEIM_2021_paper_24.pdf | COUNTABLE | Scholar+CEUR | DOI отсутствует. |
| 38 | ? | Empirical study of partial evaluation of matrix and string algorithms | Balashov, Grigorev, Berezun | **издание уточнить** | https://scholar.google.com/citations?user=kP4dqUAAAAAJ&hl=en | COUNTABLE | Scholar | **Издание уточнить**: не индексирована в Crossref/OpenAlex; ссылка — профиль Scholar. |
| 39 | 2021 | SPbLA: The Library of GPGPU-Powered Sparse Boolean Linear Algebra Operations | Orachev, Karpenko, Khoroshev, Grigorev | IPDPSW 2021 | https://doi.org/10.1109/IPDPSW52791.2021.00049 | COUNTABLE | ORCID+Crossref | |
| 40 | 2022 | SPbLA: The Library of GPGPU-powered Sparse Boolean Linear Algebra Operations | Grigorev, Orachev, Karpenko, Alimov | JOSS 7(76) | https://doi.org/10.21105/joss.03743 | COUNTABLE | author.bib+Crossref | |
| 41 | 2025 | Brahma.FSharp: Power of Functional Programming to Create Portable GPGPU-Enabled .NET Applications | Ponomarev, Kutuev, Grigorev | PCT 2025 (LNCS) | https://doi.org/10.1007/978-3-032-06751-7_4 | COUNTABLE | ORCID+Crossref | |
| 42 | 2026 | GraphBLAS-like API Design in Functional Style | Garbar, Erin, Chernikov, Panfilyonok, Grigorev | Computer Tools in Education (Компьютерные инструменты в образовании) 2026(1), pp. 105–114 | https://doi.org/10.32603/2071-2340-2026-1-105-114 | COUNTABLE | ORCID+Crossref | |
| 43 | 2026 | Preliminary Study of Interaction Nets Applicability for Sparse Linear Algebra Based Graph Analysis | Zaripov, Kubyshkin, Ponomarev, Sichkar, Zaikin, Grigorev | **издание уточнить** | https://scholar.google.com/citations?user=kP4dqUAAAAAJ&hl=en | COUNTABLE | Scholar | **Издание уточнить**: не индексирована в Crossref/OpenAlex; ссылка — профиль Scholar. |
| 44 | 2019 | The composition of dense neural networks and formal grammars for secondary structure analysis | Grigorev, Lunina | BIOSYSTEMS 2019 (12th Int'l Joint Conf. on Biomedical Engineering Systems and Technologies), pp. 234–241 | https://doi.org/10.5220/0007472302340241 | COUNTABLE | ORCID+Crossref | |
| 45 | 2020 | On secondary structure analysis by using formal grammars and artificial neural networks | Lunina, Grigorev | CMBB 2020 (LNCS), pp. 193–203 | https://doi.org/10.1007/978-3-030-63061-4_18 | COUNTABLE | ORCID+Crossref | |
| 46 | 2020 | Modification of Valiant's parsing algorithm for the string-searching problem | Susanina, Yaveyn, Grigorev | CMBB 2020 (LNCS), pp. 180–192 | https://doi.org/10.1007/978-3-030-63061-4_17 | COUNTABLE | ORCID+Crossref | |
| 47 | 2019 | Improved Architecture of Artificial Neural Network for Secondary Structure Analysis | Grigorev, Lunina | BMC Bioinformatics 20, Suppl 17 (BiATA 2019), abstract P2 | https://doi.org/10.1186/s12859-019-3122-9 | COUNTABLE | Scholar+BMC | DOI указывает на сборник-супплемент; конкретный абстракт — P2. |
| 48 | 2020 | Secondary structure prediction by combination of formal grammars and neural networks | Grigorev, Kutlenkov, Lunina | BMC Bioinformatics 21, Suppl 20 (BiATA 2020), abstract P1 | https://doi.org/10.1186/s12859-020-03838-2 | COUNTABLE | Scholar+BMC | DOI указывает на сборник-супплемент; конкретный абстракт — P1. |
| 49 | 2025 | PySymGym: An Infrastructure to Train AI-Powered Navigation Assistant for Symbolic Execution Engine | Chistyakova, Nigmatulin, Shemetova, Parfenov, Akhmedov, Grigorev | STATIC 2025 (IEEE/ACM 1st Int'l Workshop on Advancing Static Analysis) | https://doi.org/10.1109/static66697.2025.00007 | COUNTABLE | ORCID+Crossref | |
| 50 | 2013 | Syntax analyzers development in automated reengineering of informational system | Kirilenko, Grigorev, Avdyukhin | Computer Science, Telecommunications and Control (НТВ) 174(3) | — | EXCLUDED | Scholar | Кандидатская (bibitem 1); DOI отсутствует. |
| 51 | 2014 | Инструментальная поддержка встроенных языков в ИСР | Grigorev, Verbitskaia, Polubelova, Ivanov, Mavchun | МАИС 21(6) | https://www.mathnet.ru/mais418 | EXCLUDED | author.bib | Кандидатская (bibitem 2). |
| 52 | 2017 | Алгоритм синтаксического анализа КС-аппроксимации динамически формируемого кода | Grigorev, Kovalev | Вестник университета. Северно-Кавказский регион. Технические науки 2017(3), pp. 43–48 | https://doi.org/10.17213/0321-2653-2017-3-43-48 | COUNTABLE | Crossref+страница журнала | Метаданные Crossref неполны (только Grigorev); по странице журнала авторы — С.В. Григорьев, Д.А. Ковалев. |
| 53 | 2017 | Динамически формируемый код: синтаксический анализ КС-аппроксимации | Kovalev, Grigorev | конф. СиПроВер 2017 | https://scholar.google.com/citations?user=kP4dqUAAAAAJ&hl=en | COUNTABLE | Scholar | **Издание уточнить**; отлична от #52 (другое название, издание и порядок авторов). |
| 54 | 2025 | PereFlex: инструмент для автоматической оценки восстановления после ошибок в парсерах | Grigorev, Bachishche, Vorobiev, Raykin, Vasina, Shushakov | Труды ИСП РАН 37(6), pp. 121–132 | https://doi.org/10.15514/ISPRAS-2025-37(6)-40 | COUNTABLE | author.bib | DOI не подтверждена (том 2025 ещё не зарегистрирован в Crossref; DOI следует паттерну журнала). |

### Ложные атрибуции (Grigorev НЕ автор) — `FP`

| Название | Год | Реальные авторы | Основание |
|---|---|---|---|
| Compact Neutron Sources for Condensed-Matter Physics in Russia and Abroad | 2022 | Pavlov, Konik, Kovalenko, … | Григорьев не в списке авторов. |
| Ослабленный синтаксический анализ динамически формируемых программ на основе алгоритма GLL | 2016 | Ragozina, Shkredov | Григорьев не в списке авторов. |
| Support of extended context-free grammars in Generalised LL parsing algorithm | — | G. Artem | Григорьев не в списке авторов. |
| Parsing data represented as context-free grammar | — | K. Dmitrii | Григорьев не в списке авторов. |
| Синтаксический анализ регулярных множеств | — | Verbitskaya | Григорьев не в списке авторов. |
| Поддержка встроенных языков в интегрированных средах разработки | — | Ivanov | Григорьев не в списке авторов. |
| Сравнение алгоритмов обобщенного восходящего и нисходящего синтаксического анализа | — | Ragozina | Григорьев не в списке авторов. |
| Синтаксический анализ данных, представленных в виде контекстно-свободной грамматики | — | Kovalev | Григорьев не в список авторов. |
| Экспериментальное исследование запросов с КС-ограничениями в RedisGraph | — | Zinnatulin | Григорьев не в списке авторов. |
| Применение парсер-комбинаторов для разбора булевых грамматик | — | Kurbatova | Григорьев не в списке авторов. |
| Реализация библиотеки парсер-комбинаторов на основе GLL для .NET | — | Melentiev | Григорьев не в списке авторов. |
| Разработка тестов для автоматизации проверки задач по курсу «Теория формальных языков» | — | Kubyshkin | Григорьев не в списке авторов. |
| Поддержка расширенных КС-грамматик в алгоритме Generalised LL | — | Gorokhov | Григорьев не в списке авторов. |
| Построение ослабленного GLR транслятора на основе анализа грамматики на избыточность | — | Kalmykov | Григорьев не в списке авторов. |
| Восстановление после ошибок в GLR-алгоритме | — | Ivanov | Григорьев не в списке авторов. |
| Context-Free Path Querying In Terms of Linear Algebra | 2021 | Azimov (одиночно) | **Новая FP**: CEUR Vol-2971 (VLDB 2021 PhD Workshop); Григорьев указан как научный руководитель («supervised by Semyon Grigorev»), а не автор. |

### Не публикации — `NP`

| Название | Год | Тип |
|---|---|---|
| Генератор синтаксических анализаторов для неоднозначных КС-грамматик | 2010 | Дипломная работа, СПбГУ. |
| Генератор абстрактных лексических анализаторов | 2014 | Курсовая работа (Polubelova). |
| Разработка GLR-анализатора для платформы .NET | — | Вероятно дипломная работа (без издания). |
| SEIM 2017 Organization | 2017 | Оргкомитет (пограничный случай). |

## Итоговые подсчёты

| Статус | Кол-во |
|---|---|
| COUNTABLE | **42** |
| EXCLUDED | 7 |
| PREPRINT | 5 |
| FP | 16 |
| NP | 4 |
| **Всего строк инвентаризации** | **55** (54 + 1 новая FP) |

Проверка: 42 + 7 + 5 = 54 строки основного списка; + 1 новая FP = 55.

## Выводы о физической различимости

- **#52 vs #53** — **РАЗНЫЕ** работы: разные названия, разные издания
  (журнал «Вестник университета. Северно-Кавказский регион» vs конф. СиПроВер)
  и противоположный порядок авторов (Григорьев–Ковалёв в журнале vs
  Ковалёв–Григорьев на конференции). Обе COUNTABLE.
- **#39 vs #40 (SPbLA)** — **РАЗНЫЕ**: IPDPSW 2021 (конференция) vs JOSS 2022
  (журнал), разные соавторы.
- **#27 (Neo4j)** — **ОДНА** работа в двух формах: arXiv:2312.11925 (2023) +
  Lobachevskii J. Math. 47(6) (2026). Учитывается один раз по журнальной
  версии (DOI 10.1134/s1995080226616723).
- **#32 vs #33 (Rational Index)** — **РАЗНЫЕ**: DLT 2022 (конференция) vs TCS
  2024 (журнал).
- **#20 (SPARQL Property Paths)** — **ОДНА** статья: две записи Scholar
  относятся к одной работе (CCIS 1260, pp. 72–84,
  DOI 10.1007/978-3-030-55814-7_6).
- **#23 (RU/EN)** — RU и EN версии одной статьи = одна физическая публикация.
- **#10 vs #12** — препринт и его печатная версия; учитывается только #12.
- **#31 vs #32/#33** — препринт и его печатные версии; учитываются #32, #33.

## Позиции с неуточнённым изданием (требуют доверификации)

- **#38** — «Empirical study of partial evaluation of matrix and string
  algorithms» (Balashov, Grigorev, Berezun): издание не найдено в
  Crossref/OpenAlex; год не установлен.
- **#43** — «Preliminary Study of Interaction Nets Applicability for Sparse
  Linear Algebra Based Graph Analysis» (Zaripov, Kubyshkin, Ponomarev, Sichkar,
  Zaikin, Grigorev, 2026): издание не найдено.
- **#53** — «Динамически формируемый код: синтаксический анализ
  КС-аппроксимации» (Kovalev, Grigorev, СиПроВер 2017): DOI/URL выпуска не
  найдены.
- **#54** — PereFlex: DOI 10.15514/ISPRAS-2025-37(6)-40 не подтверждена
  (том 2025 ещё не в Crossref); следует паттерну DOI журнала.

## Открытые пункты

- **eLibrary** (authorid=714797) — заблокирована (session-wall) и объединена с
  аккаунтом физика; **не фабриковать** записи. Требуется ручная сверка для
  подтверждения полноты российского списка.
- **dblp** — заблокирован (Anubis anti-bot); ручная сверка англоязычных
  конференций отложена.
- Позиции «издание уточнить» (#38, #43, #53) и DOI #54 требуют доверификации
  при наличии доступа к eLibrary/dblp или самим выпускам.
