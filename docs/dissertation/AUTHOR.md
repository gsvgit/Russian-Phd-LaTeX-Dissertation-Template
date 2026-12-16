# Автор диссертации — ресурсы и достижения

> **Точка входа** для всего, что нужно знать об авторе: публикации, проекты,
> профили в агрегаторах. Это навигационный индекс — полные библиографические
> записи не дублируются, а указываются ссылкой на источник истины.

## Как пользоваться (для агента)

- **Канонический список публикаций** — [`../../biblio/author.bib`](../../biblio/author.bib)
  (источник истины для метаданных: том, страницы, DOI, ISSN).
- **ФИО, название работы, аффилиация** — [`../../common/data.tex`](../../common/data.tex)
  (источник истины для метаданных автора).
- **Этот файл** — только навигация: название + ссылка + однострочное описание.
  Полные библиографические записи сюда не добавлять.

## Профиль (кратко)

- **ФИО:** Григорьев Семён Вячеславович / Semyon V. Grigorev
- **Аффилиация:** Санкт-Петербургский государственный университет (СПбГУ);
  исследователь в JetBrains
- **GitHub:** [`gsvgit`](https://github.com/gsvgit)
- **E-mail:** s.v.grigoriev@spbu.ru, semen.grigorev@jetbrains.com
- **Тема диссертации:** Анализ графов с использованием формальных языков в
  качестве ограничений на пути (специальность 2.3.5)
- **Нормативные документы для защиты:** [REGULATORY_DOCS.md](REGULATORY_DOCS.md) —
  требования СПбГУ к защите докторской диссертации (специальность 2.3.5).
- **Бенчмарки и мета-анализ:** [META_ANALYSIS.md](META_ANALYSIS.md) — анализ
  близких отечественных докторских диссертаций: ранжирование, паттерны
  сильных работ, концептуальная рамка (данные — в `/mnt/storage/flpq_benchmarks/`).

## Агрегаторы (профили)

| Агрегатор | Ссылка | Примечание |
|---|---|---|
| dblp | <https://dblp.org/pid/181/9903.html> | основной англоязычный индекс |
| Google Scholar | <https://scholar.google.com/citations?user=kP4dqUAAAAAJ&hl=ru> | цитирования, интересы |
| ResearchGate | <https://www.researchgate.net/profile/Semyon-Grigorev> | ⚠️ не путать с «Semyon GRIGORIEV» (НЕФУ, Якутск) |
| ACM Digital Library | <https://dl.acm.org/profile/87258741557> | |
| ORCID | <https://orcid.org/0000-0002-7966-0698> | |
| conf.researchr.org | <https://conf.researchr.org/profile/semyongrigorev> | ICFP'18, ICSE'25, PLDI'25, PPoPP'20, SPLASH'17, ICGT'26 |
| LinkedIn | <https://ru.linkedin.com/in/semengrigorev> | |
| eLibrary | _TODO: заполнить вручную_ | основной российский агрегатор |
| Semantic Scholar | _TODO: уточнить URL профиля_ | статьи индексируются |

## Публикации

> Полные записи — в [`../../biblio/author.bib`](../../biblio/author.bib). `(bib: key)` — ключ записи.

### Запросы по путям с ограничениями формальных языков (ядро темы)

- **Path Querying with Conjunctive Grammars by Matrix Multiplication** (2019) —
  [10.1134/S0361768819070041](https://doi.org/10.1134/S0361768819070041) —
  запросы по путям с конъюнктивными грамматиками через умножение матриц. `(bib: Azimov2019)`
- **Path Querying on Acyclic Graphs Using Boolean Grammars** (2021) —
  [10.1134/S036176882008006X](https://doi.org/10.1134/S036176882008006X) —
  запросы по путям на ациклических графах с булевыми грамматиками. `(bib: Shemetova2021)`
- **Context-free path querying with all-path semantics using matrices with sets of intermediate vertices** (2021) —
  [10.17586/2226-1494-2021-21-4-499-505](https://doi.org/10.17586/2226-1494-2021-21-4-499-505) —
  КС-запросы по всем путям на матрицах с множествами промежуточных вершин (RU/EN). `(bib: azimov2021context, азимов2021алгоритм)`
- **Multiple context-free path querying by matrix multiplication** (2023) —
  [10.17586/2226-1494-2023-23-2-271-278](https://doi.org/10.17586/2226-1494-2023-23-2-271-278) —
  множественные КС-запросы по путям через умножение матриц. `(bib: epelbaum2023multiple)`

### Теория грамматик

- **Rational Index of Languages Defined by Grammars with Bounded Dimension of Parse Trees** (2023) —
  [10.1007/s00224-023-10159-3](https://doi.org/10.1007/s00224-023-10159-3) —
  рациональный индекс языков, задаваемых грамматиками с ограниченной размерностью деревьев вывода. `(bib: Shemetova2023)`

### Инструменты и ПО

- **SPbLA: The Library of GPGPU-powered Sparse Boolean Linear Algebra Operations** (2022) —
  [10.21105/joss.03743](https://doi.org/10.21105/joss.03743) —
  библиотека разреженной булевой линейной алгебры на GPGPU (JOSS). `(bib: Orachev2022)`
- **PereFlex: инструмент для автоматической оценки восстановления после ошибок в синтаксических анализаторах** (2025) —
  [10.15514/ISPRAS-2025-37(6)-40](https://doi.org/10.15514/ISPRAS-2025-37(6)-40) —
  автооценка error recovery в парсерах (Труды ИП РАН). `(bib: бачище2025pereflex)`
- **Инструментальная поддержка встроенных языков в интегрированных средах разработки** (2014) —
  [mathnet.ru/mais418](https://www.mathnet.ru/mais418) —
  поддержка embedded-языков в IDE (Моделирование и анализ информационных систем). `(bib: семен2014инструментальная)`

## Проекты

> **Релевантность к диссертации — по автореферату:** [`../../Synopsis/content.tex`](../../Synopsis/content.tex),
> [`../../common/characteristic.tex`](../../common/characteristic.tex), [`../../common/concl.tex`](../../common/concl.tex).
> **Легенда:** 🅰 проект назван в автореферате · 🅱 тема описана в автореферате, но название
> проекта не указано (кандидат на упоминание) · без метки — смежная/вспомогательная реализация.
> Формат: название + ссылка + однострочное описание; описания не дублируются.

### Ключевые проекты (результаты диссертации)

#### Библиотеки разреженной линейной алгебры и GPGPU
- **spla** 🅰 — [SparseLinearAlgebra/spla](https://github.com/SparseLinearAlgebra/spla) —
  обобщённая разреженная линейная алгебра, GPU разных вендоров (OpenCL). *(гл.3, гл.6, новизна, заключение)*
- **cuBool** 🅰 — [SparseLinearAlgebra/cuBool](https://github.com/SparseLinearAlgebra/cuBool) —
  разреженная булева алгебра, Nvidia CUDA. *(гл.3, гл.6, новизна, заключение)*
- **spbla** 🅰 — [SparseLinearAlgebra/spbla](https://github.com/SparseLinearAlgebra/spbla) —
  разреженная булева линейная алгебра: CUDA / OpenCL / CPU. *(гл.6)*
- **Brahma.FSharp** 🅰 — [YaccConstructor/Brahma.FSharp](https://github.com/YaccConstructor/Brahma.FSharp) —
  F#/OpenCL-библиотека GPGPU-вычислений (транслятор F#-цитат в OpenCL + рантайм); основа для GraphBLAS-sharp. *(гл.6)*
- **GraphBLAS-sharp** 🅰 — [SparseLinearAlgebra/GraphBLAS-sharp](https://github.com/SparseLinearAlgebra/GraphBLAS-sharp) —
  GraphBLAS-подобный API на F#/OpenCL (на Brahma.FSharp). *(гл.6)*
- **cuBoolGraph** 🅱 — [SparseLinearAlgebra/cuBoolGraph](https://github.com/SparseLinearAlgebra/cuBoolGraph) —
  алгоритмы анализа графов на cuBool. *(тема — гл.6; название не указано)*

#### Универсальные решатели FLPQ
- **UCFS** 🅰 — [FormalLanguageConstrainedPathQuerying/UCFS](https://github.com/FormalLanguageConstrainedPathQuerying/UCFS) (форк) —
  универсальный GLL-решатель КС-грамматик. *(гл.6, заключение)*
- **CFPQ_GLL** 🅰 — [gsvgit/CFPQ_GLL](https://github.com/gsvgit/CFPQ_GLL) —
  GLL-решатель CFPQ. *(гл.6)*
- **CFPQ_PyAlgo** 🅰 — [FormalLanguageConstrainedPathQuerying/CFPQ_PyAlgo](https://github.com/FormalLanguageConstrainedPathQuerying/CFPQ_PyAlgo) —
  коллекция алгоритмов CFPQ (подход на линейной алгебре). *(гл.6)*

#### Данные и эксперименты
- **FLPQ_Data** 🅰 — [FormalLanguageConstrainedPathQuerying/FLPQ_Data](https://github.com/FormalLanguageConstrainedPathQuerying/FLPQ_Data) —
  датасет (графы + грамматики + эталонные ответы) для экспериментов. *(гл.5, заключение)*
- **cfg-bench** 🅰 — [gsvgit/CFG_bench](https://github.com/gsvgit/CFG_bench) (форк `homka122/CFG_bench`) —
  бенчмарк для алгоритмов CFL-достижимости. *(заключение)*

#### Обучение и методические материалы
- **formal-lang-course** 🅱 — [FormalLanguageConstrainedPathQuerying/formal-lang-course](https://github.com/FormalLanguageConstrainedPathQuerying/formal-lang-course) —
  курс по формальным языкам для инженеров: шаблон домашних работ + материалы. *(тема — гл.7; название не указано)*
- **FormalLanguageConstrainedReachability-LectureNotes** 🅱 — [FormalLanguageConstrainedPathQuerying/FormalLanguageConstrainedReachability-LectureNotes](https://github.com/FormalLanguageConstrainedPathQuerying/FormalLanguageConstrainedReachability-LectureNotes) —
  методические материалы по достижимости с ограничениями формальными языками. *(тема — гл.7 / положение 7; название не указано)*
- **high-performance-graph-analysis-course** (смежный) — [gsvgit/high-performance-graph-analysis-course](https://github.com/gsvgit/high-performance-graph-analysis-course) —
  курс по высокопроизводительному анализу графов (шаблон ДЗ + материалы).

### Смежные реализации (тема описана, связь с авторефератом менее прямая)
- [spla-bench](https://github.com/SparseLinearAlgebra/spla-bench) — бенчмарк разреженных графовых фреймворков. *(гл.5)*
- [la-rpq](https://github.com/SparseLinearAlgebra/la-rpq) — RPQ через линейную алгебру. *(гл.4)*
- [la-n-egg-rpq](https://github.com/SparseLinearAlgebra/la-n-egg-rpq) — RPQ: линейная алгебра + e-графы. *(гл.4)*
- [CFPQ-on-GPGPU](https://github.com/FormalLanguageConstrainedPathQuerying/CFPQ-on-GPGPU) — CFPQ на GPGPU. *(гл.6)*
- [CFPQ_JavaGraphMiner](https://github.com/FormalLanguageConstrainedPathQuerying/CFPQ_JavaGraphMiner) — JacoDB-майнер графов Java + датасет для CFL-анализов. *(гл.6, Qilin)*
- [FLPQ_sharp_edu](https://github.com/FormalLanguageConstrainedPathQuerying/FLPQ_sharp_edu) — алгоритмы FLPQ для книги/обучения. *(гл.7)*

### Интеграции (внешние инструменты, гл.6)
- **SVF** (статический анализ LLVM IR) — [SVF-tools/SVF](https://github.com/SVF-tools/SVF)
  - *Результат:* форк [FormalLanguageConstrainedPathQuerying/SVF](https://github.com/FormalLanguageConstrainedPathQuerying/SVF) (ветка `LinearAlgebraBasedSolvers`), [PR #1974](https://github.com/SVF-tools/SVF/pull/1974).
  - Линейно-алгебраический (булево-матричный) решатель CFL-достижимости вместо worklist: до ~17× ускорения на программу, ~12× против POCR. Алгоритмы [Muravev & Grigorev, STTT 2026](https://link.springer.com/article/10.1007/s10009-026-00864-y) + [Azimov & Grigorev, 2018](https://doi.org/10.1145/3210259.3210264).
- **Qilin** (статический анализ Java) — [QilinPTA/Qilin](https://github.com/QilinPTA/Qilin)
  - *Результат:* [CFPQ_JavaGraphMiner](https://github.com/FormalLanguageConstrainedPathQuerying/CFPQ_JavaGraphMiner) (см. «Смежные реализации») + оценка в [CFPQ_PyAlgo](https://github.com/FormalLanguageConstrainedPathQuerying/CFPQ_PyAlgo).
  - Извлечение field-sensitive points-to графов из Java-байткода для CFPQ-анализа.
- **RedisGraph** (графовая БД) — [RedisGraph/RedisGraph](https://github.com/RedisGraph/RedisGraph)
  - *Результат:* Terekhov, Pogozhelskaya, Abzalov, Zinnatulin, Grigorev, **EDBT 2021** — [PDF](https://openproceedings.org/2021/conf/edbt/p48.pdf).
  - Первая полная (full-stack) поддержка CFPQ в графовой БД: от Cypher до низкоуровневого выполнения.
- **Neo4j** (графовая БД) — [neo4j/neo4j](https://github.com/neo4j/neo4j)
  - *Результат:* [vivalerievich/cfpq-gll-neo4j-procedure](https://github.com/vivalerievich/cfpq-gll-neo4j-procedure) (GLL-CFPQ как Neo4j stored procedure) + Abzalov, Kutuev, Grigorev, [arXiv:2312.11925](https://arxiv.org/abs/2312.11925).
  - GLL-алгоритм CFPQ, интегрированный в Neo4j; наивысшая производительность среди аналогов для CFL-запросов.
- **LAGraph** (коллекция алгоритмов анализа графов) — [GraphBLAS/LAGraph](https://github.com/GraphBLAS/LAGraph)
  - *Результат:* форк [SparseLinearAlgebra/LAGraph](https://github.com/SparseLinearAlgebra/LAGraph) — матричные алгоритмы CFL-достижимости (backend для SVF-решателя).

### Сообщества (GitHub)
> Все сообщества включают автора (`gsvgit`). «Содержит» — какие проекты живут в сообществе
> (ссылки — в разделах выше; для Lamagraph/PySymGym приведены флагманы).

- **SparseLinearAlgebra** — [org](https://github.com/SparseLinearAlgebra) —
  разреженная линейная алгебра с GPU. Содержит: spla, cuBool, spbla, GraphBLAS-sharp,
  cuBoolGraph; также spla-bench, la-rpq, la-n-egg-rpq, pathrex, PageRank_demo.
- **FormalLanguageConstrainedPathQuerying** — [org](https://github.com/FormalLanguageConstrainedPathQuerying) —
  материалы по CFPQ/FLPQ. Содержит: UCFS, CFPQ_PyAlgo, FLPQ_Data, formal-lang-course,
  LectureNotes; также CFPQ-on-GPGPU, CFPQ_JavaGraphMiner, FLPQ_sharp_edu, wiki, GLL4Graph (archived).
- **Lamagraph** — [org](https://github.com/Lamagraph) — FP-подход к программно-аппаратным
  решениям (interaction nets, FPGA, quad-tree LA). Флагманы:
  [interaction-nets-in-fpga](https://github.com/Lamagraph/interaction-nets-in-fpga),
  [bancai](https://github.com/Lamagraph/bancai),
  [QTreeFSharp](https://github.com/Lamagraph/QTreeFSharp),
  [graph-benchmarks](https://github.com/Lamagraph/graph-benchmarks).
- **PySymGym** — [org](https://github.com/PySymGym) — обучение селекторов путей для
  символьного выполнения. Флагманы:
  [PySymGym](https://github.com/PySymGym/PySymGym),
  [PySymBench](https://github.com/PySymGym/PySymBench).
