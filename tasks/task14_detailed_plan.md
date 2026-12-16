# Detailed Plan — Issue 14 (часть): WoS CC подтверждение

## Context

- **Task:** issue 14 «Ручное разрешение открытых пунктов §8.4 publications.md».
  Этот план покрывает **только WoS CC часть**: пользователь вручную проверил
  авторский профиль Web of Science Core Collection (2026-12-16) и выложил
  список из 24 подтверждённых записей комментарием на issue 14
  (comment id 7771513373). План встраивает эти данные в
  `docs/dissertation/publications.md` §8.
- **Out of scope (явно, по пользователю 2026-12-16):**
  - Scopus — пользователь будет проверять отдельно (чекбоксы LNCS/IPDPSW в
    issue 14 НЕ отмечаются);
  - eLibrary (core), «издание уточнить», расхождения имён — остальные пункты
    issue 14;
  - количество цитирований — НЕ сохраняется: «Количество цитирований можно не
    сохранять. Это просто информация, которая автоматически выгрузилась.»
- **Источник данных:** комментарий issue 14 (ручная проверка пользователя).
  Полный извлечённый датасет — ниже, в разделе «Датасет»; субзадачи не зависят
  от /tmp и от самого комментария.
- **Параллельная задача:** issue 3 активно работает; `tasks/detailed_plan.md`
  принадлежит плану issue 3 — НЕ трогать. План issue 14 живёт в этом файле
  (`tasks/task14_detailed_plan.md`). Зеркало плана на issue 14 поддерживается
  **вручную** (комментарий с маркером `<!-- detailed-plan -->`), скрипт
  `scripts/sync_plan_comment.py` для него не используется (он читает только
  `tasks/detailed_plan.md`).
- **Feature branch:** `feature/14-wos-cc-confirmation` (создана с tip MAIN).
- **Коммиты:** `docs(14-S<n>): …` (один контентный + один mark-done на
  субзадачу; спеки предверифицированы, расширение не требуется). `Closes #14`
  НЕ ставится — issue остаётся открытой (Scopus, eLibrary и др.).
- **Документ:** `docs/dissertation/publications.md` — единственный файл
  контента. `biblio/author.bib` и `.tex`-источники не изменяются.

## Датасет (24 записи WoS CC, ручная проверка пользователя, 2026-12-16)

По возрастанию номера мастер-списка. `pub` — номер строки мастер-списка
(§2–§3 publications.md); `#4` — EXCLUDED (§2). Маппинг верифицирован
родителем 2026-12-16 по названию/году/площадке — все 24 записи сопоставились
однозначно.

| pub | WOS ID | Название (как в WoS) | Дата (как в WoS) | Площадка (как в WoS) |
|---|---|---|---|---|
| 4 | WOS:000387764200022 | Relaxed Parsing of Regular Approximations of String-Embedded Languages | Jan 1, 2016 | Lecture Notes in Computer Science |
| 9 | WOS:000456052300010 | Context-Free Path Querying with Structural Representation of Result | Oct 20, 2017 | Cee-secr: Proceedings of the Central & Eastern European Software Engineering Conference in Russia |
| 11 | WOS:000452830200003 | Extended Context-Free Grammars Parsing with Generalized LL | Jan 1, 2018 | Communications in Computer and Information Science |
| 12 | WOS:000693623900004 | Context-Free Path Querying by Matrix Multiplication | Jun 10, 2018 | Grades-nda: Proceedings of the Acm Sigmod Joint International Workshop on Graph Data Management Experiences & Systems (grades) and Network Data Analytics (nda) (grades-nda) |
| 13 | WOS:000511315000003 | Parser Combinators for Context-Free Path Querying | Sep 28, 2018 | Proceedings of the Acm Sigplan International Symposium on Scala (scala) |
| 15 | WOS:000510647600001 | Path Querying with Conjunctive Grammars by Matrix Multiplication | Dec 1, 2019 | Programming and Computer Software |
| 16 | WOS:000850512700012 | Evaluation of the Context-Free Path Querying Algorithm Based on Matrix Multiplication | Jan 1, 2019 | Proceedings of the Acm Sigmod Joint International Workshop on Graph Data Management Experiences & Systems (grades) and Network Data Analytics (nda) |
| 18 | WOS:001555816600005 | Context-Free Path Querying with Single-Path Semantics by Matrix Multiplication | Jan 1, 2020 | Proceedings of the Acm Sigmod Joint International Workshop on Graph Data Management Experiences and Network Data Analytics, Grades-nda |
| 19 | WOS:001352192700006 | Context-Free Path Querying by Kronecker Product | Aug 17, 2020 | Lecture Notes in Computer Science |
| 20 | WOS:001351052100006 | Recursive Expressions for SPARQL Property Paths | Jan 1, 2020 | Communications in Computer and Information Science |
| 21 | WOS:000620610400012 | Path Querying on Acyclic Graphs Using Boolean Grammars | Jan 1, 2021 | Programming and Computer Software |
| 22 | WOS:001555813100003 | Context-Free Path Querying with All-Path Semantics by Matrix Multiplication | Jan 1, 2021 | Proceedings of the Acm Sigmod Joint International Workshop on Graph Data Management Experiences & Systems and Network Data Analytics, Grades-nda |
| 27 | WOS:001893032500033 | GLL-based Context-Free Path Querying for Neo4j | Jun 1, 2026 | Lobachevskii Journal of Mathematics |
| 29 | WOS:001525120300005 | Universal High-Performance CFL-Reachability via Matrix Multiplication | Jan 1, 2025 | Proceedings of the Acm Sigplan International Workshop on the State of the Art in Program Analysis, Soap |
| 30 | WOS:001771849000001 | FastMatrixCFPQ: an efficient linear-algebra-based approach to CFL-reachability | May 21, 2026 | International Journal on Software Tools for Technology Transfer |
| 32 | WOS:000873662200021 | Rational Index of Languages with Bounded Dimension of Parse Trees | Jan 1, 2022 | Lecture Notes in Computer Science |
| 33 | WOS:001129620700001 | Rational Index of Languages Defined by Grammars with Bounded Dimension of Parse Trees | Jun 1, 2024 | Theory of Computing Systems |
| 35 | WOS:000885080600017 | Bar-Hillel Theorem Mechanization in Coq | Jun 9, 2019 | Lecture Notes in Computer Science |
| 36 | WOS:000564476500043 | Optimizing GPU Programs By Partial Evaluation | Feb 19, 2020 | ACM SIGPLAN Symposium on Principles and Practice of Parallel Programming (PPoPP) |
| 39 | WOS:000689576200035 | SPbLA: The Library of GPGPU-Powered Sparse Boolean Linear Algebra Operations | Jan 1, 2021 | IEEE International Parallel and Distributed Processing Symposium (IPDPS) |
| 44 | WOS:000701532800023 | The Composition of Dense Neural Networks and Formal Grammars for Secondary Structure Analysis | Feb 22, 2019 | PROCEEDINGS OF THE INTERNATIONAL JOINT CONFERENCE ON BIOMEDICAL ENGINEERING SYSTEMS AND TECHNOLOGIES, VOL 3 (BIOINFORMATICS) |
| 47 | WOS:000496433600018 | Improved Architecture of Artificial Neural Network for Secondary Structure Analysis | Nov 8, 2019 | BMC Bioinformatics |
| 48 | WOS:000599499400016 | Secondary structure prediction by combination of formal grammars and neural networks | Dec 17, 2020 | BMC Bioinformatics |
| 49 | WOS:001701735000003 | PySymGym: An Infrastructure to Train AI-Powered Navigation Assistant for Symbolic Execution Engine | Jan 1, 2025 | Ieee/acm International Workshop on Advancing Static Analysis for Researchers and Industry Practitioners in Software Engineering, Static |

## Находки (основание обновлений)

1. **10 вердиктов «не найдено» исправляются на ✓** (работы в WoS CC):
   `#4` (LNCS 2016), `#9` (CEE-SECR 2017), `#12`, `#16`, `#18`, `#22` (GDMM),
   `#13` (Scala), `#29` (SOAP), `#44` (BIOSYSTEMS), `#49` (STATIC).
2. **3 «не проверено» становятся ✓:** `#11`, `#20` (CCIS), `#39` (IPDPSW).
3. **10 существующих ✓ подтверждаются первичным источником** (WOS ID):
   `#15`, `#21`, `#27`, `#30`, `#32`, `#33`, `#35`, `#36`, `#47`, `#48`.
4. **Противоречие ADBIS разрешено:** `#19` (ADBIS 2020) — в WoS CC; текущий
   «✗» в §8.2 был по записи ADBIS **2024** (ouci.dntb.gov.ua) — другой том.
5. **2 перегенерализации «LNCS → CPCI» опровергнуты** (индексация per-volume):
   `#41` (PCT 2025) и `#45`/`#46` (CMBB 2020) — НЕ в WoS CC, хотя §8.2 сейчас
   говорит «✓ (CPCI/Clarivate)». Подтвердились per-volume: DLT 2022 ✓,
   LLIWC 2019 ✓, ADBIS 2020 ✓, PSI/LNCS 2016 ✓.
6. **Открытый пункт 5 закрывается:** `#24` (EDBT 2021) не найдено в авторском
   профиле WoS CC → не индексируется в WoS CC; противоречивые данные
   tlooto.com перевешаны первичным источником.
7. **Открытый пункт 6 (WoS-часть) закрывается:** `#39` в WoS CC
   (WOS:000689576200035; WoS называет площадку «IPDPS»). Scopus-часть
   остаётся (проверяется пользователем отдельно).
8. **Отрицательные результаты** (не найдено в авторском профиле WoS CC,
   2026-12-16) — sourced-отрицания, укрепляющие текущие ✗: `#3`, `#5`, `#7`,
   `#8`, `#14`, `#17`, `#23`, `#24`, `#26`, `#37`, `#40`, `#41`, `#42`,
   `#45`, `#46`, `#50`, `#51`, `#52`, `#53`, `#54`; `#38`/`#43` — площадка
   неизвестна, но отсутствие в профиле означает, что сама работа не в CC.

## Конвенции

- Номера публикаций в `publications.md` — всегда `\#n` (файловый рендеринг
  GFM уважает backslash-экскейп).
- Подтверждение: `✓ (\#n — WOS:<id>; авторский профиль, 2026-12-16)`.
- Sourced-отрицание: `✗ (\#n не найдено в авторском профиле WoS CC,
  2026-12-16)` (множественное: «не найдены»).
- Компактные строки §8.3: `WoS✓ (авторский профиль, 2026-12-16)` /
  `WoS✗ (не найдено в авторском профиле, 2026-12-16)` — без WOS ID (ID живут
  в §8.2 и в JSON-снапшоте).
- Стиль: 4-space indent, без trailing whitespace, LF, UTF-8, один финальный
  newline.
- Столбец «Источник» §8.2: для каждой изменённой строки WoS-часть источника
  должна содержать «авторский профиль (2026-12-16)» — точные тексты ниже.

### S1: Снапшот WoS CC + план [done] 483001b

**Code:** `tasks/data/venues_wos.json` (новый) + этот план-файл (новый).
**Tests:** none — чистые данные; валидация `python3 -c "import json; …"`.
**Docs:** none — чистый контент.

**Spec:**
- `tasks/data/venues_wos.json` — объект (паттерн `venues_vak.json`):
  - `description`: «Подтверждённые в Web of Science Core Collection
    публикации автора publications.md §8 (issue 14, ручная проверка
    авторского профиля, 2026-12-16). 24 записи: 23 COUNTABLE + 1 EXCLUDED
    (\#4). Количество цитирований намеренно не сохраняется (решение
    пользователя).»
  - `retrieved`: «2026-12-16»
  - `source`: объект `{«method»: «ручная проверка авторского профиля WoS CC
    (My publication records, refined by Web of Science Core Collection)»,
    «recorded_in»: «issue 14, comment 7771513373»,
    «url»: «https://github.com/gsvgit/Russian-Phd-LaTeX-Dissertation-Template/issues/14#issuecomment-7771513373»}`
  - `records`: массив 24 объектов `{«pub»: <int>, «wos_id»: «WOS:…»,
    «title»: …, «date»: …, «venue»: …}` — значения строго из таблицы
    «Датасет» выше, порядок — по возрастанию `pub`.
- Валидация: JSON парсится; 24 записи; `wos_id` уникальны; множество `pub` =
  {4, 9, 11, 12, 13, 15, 16, 18, 19, 20, 21, 22, 27, 29, 30, 32, 33, 35, 36,
  39, 44, 47, 48, 49}.
- Коммит: `docs(14-S1): add WoS CC snapshot (24 records) and task-14 plan`
  (оба файла: снапшот + план).

### S2: §8.1 источник + §8.2 столбец WoS CC

**Code:** `docs/dissertation/publications.md` — §8.1 (таблица источников,
+1 строка), §8.2 (вводный абзац + столбец «WoS CC» 35 строк + столбец
«Источник» 35 строк).
**Tests:** none — чистый прозаический контент.
**Docs:** none — чистый контент.

**Spec:**
- §8.1, таблица «Источники и их роли» — добавить строку (после строки
  journalrank):
  `| WoS (авторский профиль) | ручная проверка списка публикаций автора в Web of Science Core Collection (24 записи, комментарий issue 14 7771513373, 2026-12-16; снапшот: tasks/data/venues_wos.json) | первичный источник статуса WoS CC по каждой публикации; перевешивает консенсус агрегаторов и общее утверждение «LNCS → CPCI» (индексация per-volume) |`
- §8.2, вводный абзац — после предложения «Все столбцы заполнены в S2–S8;
  источники каждого утверждения — в столбце «Источник».» добавить:
  «Столбец «WoS CC» обновлён 2026-12-16 по авторскому профилю WoS CC
  (issue 14, 24 записи; снапшот `tasks/data/venues_wos.json`) — первичный
  источник, перевешивает агрегаторы и общее «LNCS → CPCI» (per-volume).»
- §8.2, столбец «WoS CC» — точные целевые тексты ячеек (35 строк, в порядке
  таблицы; строки без изменений не перечислены — их менять НЕ надо):
  1. Труды ИСП РАН: `✗ (\#7, \#14, \#17, \#54 не найдены в авторском профиле WoS CC, 2026-12-16)`
  2. Системы и средства информатики: `✗ (\#6, \#8 не найдены в авторском профиле WoS CC, 2026-12-16)`
  3. Programming and Computer Software: `✓ (\#15 — WOS:000510647600001, \#21 — WOS:000620610400012; авторский профиль, 2026-12-16)`
  4. НТВИМО: `✗ (\#23, \#26 не найдены в авторском профиле WoS CC, 2026-12-16)`
  5. Lobachevskii Journal of Mathematics: `✓ (\#27 — WOS:001893032500033; авторский профиль, 2026-12-16)`
  6. Компьютерные инструменты в образовании: `✗ (\#42 не найдено в авторском профиле WoS CC, 2026-12-16)`
  7. Вестник университета. Сев.-Кавк. регион: `✗ (\#52 не найдено в авторском профиле WoS CC, 2026-12-16)`
  8. MAIS: `✗ (\#51 не найдено в авторском профиле WoS CC, 2026-12-16)`
  9. НТВ СПбГПУ: `✗ (\#50 не найдено в авторском профиле WoS CC, 2026-12-16)`
  10. STTT: `✓ (\#30 — WOS:001771849000001; авторский профиль, 2026-12-16)`
  11. Theory of Computing Systems: `✓ (SCIE; \#33 — WOS:001129620700001; авторский профиль, 2026-12-16)`
  12. JOSS: `✗ (\#40 не найдено в авторском профиле WoS CC, 2026-12-16; согласуется со заявлением редактора)`
  13. BMC Bioinformatics: `✓ (\#47 — WOS:000496433600018, \#48 — WOS:000599499400016; авторский профиль, 2026-12-16)`
  14. CEE-SECR: `✓ \#9 — WOS:000456052300010; ✗ \#1, \#2, \#5 — не найдены (авторский профиль, 2026-12-16)`
  15. CCIS «Средства и методы анализа программ»: `✓ (\#11 — WOS:000452830200003; авторский профиль, 2026-12-16)`
  16. GDMM (GRADES/NDA): `✓ все 4: \#12 — WOS:000693623900004, \#16 — WOS:000850512700012, \#18 — WOS:001555816600005, \#22 — WOS:001555813100003 (авторский профиль, 2026-12-16)`
  17. ACM SIGPLAN Symposium on Scala: `✓ (\#13 — WOS:000511315000003; авторский профиль, 2026-12-16)`
  18. ADBIS: `✓ ADBIS 2020: \#19 — WOS:001352192700006; ✗ ADBIS 2024 (ouci.dntb.gov.ua) (авторский профиль, 2026-12-16)`
  19. ADBIS/TPDL/EDA 2020 Common Workshops (CCIS 1260): `✓ (\#20 — WOS:001351052100006; авторский профиль, 2026-12-16)`
  20. EDBT: `✗ (\#24 не найдено в авторском профиле WoS CC, 2026-12-16; данные tlooto.com перевешаны)`
  21. SOAP: `✓ (\#29 — WOS:001525120300005; авторский профиль, 2026-12-16)`
  22. DLT: `✓ (\#32 — WOS:000873662200021; авторский профиль, 2026-12-16; серия — CPCI/Clarivate, link.springer.com/series/558)`
  23. LLIWC: `✓ (\#35 — WOS:000885080600017; авторский профиль, 2026-12-16; серия — CPCI/Clarivate, link.springer.com/series/558)`
  24. PPoPP: `✓ (\#36 — WOS:000564476500043; авторский профиль, 2026-12-16)`
  25. SEIM (CEUR Vol-2953): `✗ (\#37 не найдено в авторском профиле WoS CC, 2026-12-16)`
  26. IPDPSW: `✓ (\#39 — WOS:000689576200035; авторский профиль, 2026-12-16; WoS называет площадку «IPDPS»)`
  27. PCT (LNCS): `✗ (\#41 не найдено в авторском профиле WoS CC, 2026-12-16; общее «LNCS → CPCI» для тома не подтверждено)`
  28. BIOSYSTEMS: `✓ (\#44 — WOS:000701532800023; авторский профиль, 2026-12-16)`
  29. CMBB (LNCS): `✗ (\#45, \#46 не найдены в авторском профиле WoS CC, 2026-12-16; общее «LNCS → CPCI» для тома не подтверждено)`
  30. STATIC: `✓ (\#49 — WOS:001701735000003; авторский профиль, 2026-12-16)`
  31. СиПроВер: `✗ (\#53 не найдено в авторском профиле WoS CC, 2026-12-16)`
  32. Spring/Summer Young Researchers' Colloquium on SE: `✗ (\#3 не найдено в авторском профиле WoS CC, 2026-12-16)`
  33. PSI 2015 (Ershov Memorial Conference): `✓ (LNCS-версия 2016: \#4 — WOS:000387764200022; авторский профиль, 2026-12-16)`
  34. `\#38 — издание уточнить`: `не найдено в авторском профиле WoS CC (2026-12-16); издание уточнить`
  35. `\#43 — издание уточнить`: `не найдено в авторском профиле WoS CC (2026-12-16); издание уточнить`
- §8.2, столбец «Источник» — для 28 строк БЕЗ существующего WoS-текста в
  ячейке «Источник» (все, кроме DLT, LLIWC, PCT, CMBB, ADBIS, PPoPP, EDBT)
  **прибавить в конец** ячейки: `; WoS CC — авторский профиль (2026-12-16)`.
  Для 7 строк с существующим WoS-текстом — точные новые ячейки «Источник»:
  - DLT: `тип — Crossref per-DOI (2026-12-16); WoS CC ✓ — авторский профиль (WOS:000873662200021, 2026-12-16); серия — CPCI/Clarivate (link.springer.com/series/558); Scopus — ручная проверка (нужен доступ к Scopus)`
  - LLIWC: `тип — Crossref per-DOI (2026-12-16); WoS CC ✓ — авторский профиль (WOS:000885080600017, 2026-12-16); серия — CPCI/Clarivate (link.springer.com/series/558); Scopus — ручная проверка (нужен доступ к Scopus)`
  - PCT (LNCS): `тип — Crossref per-DOI (2026-12-16); WoS CC ✗ — авторский профиль (\#41 не найдено, 2026-12-16); серия — CPCI/Clarivate (link.springer.com/series/558) — per-volume не подтверждено; Scopus — ручная проверка (нужен доступ к Scopus)`
  - CMBB (LNCS): `тип — Crossref per-DOI (2026-12-16); WoS CC ✗ — авторский профиль (\#45, \#46 не найдены, 2026-12-16); серия — CPCI/Clarivate (link.springer.com/series/558) — per-volume не подтверждено; Scopus — ручная проверка (нужен доступ к Scopus)`
  - ADBIS: `тип — Crossref per-DOI (2026-12-16); Scopus ✓ — ouci.dntb.gov.ua, запись ADBIS 2024 (2026-12-16); WoS CC — авторский профиль (2026-12-16: ADBIS 2020 ✓ WOS:001352192700006; ADBIS 2024 ✗ по ouci)`
  - PPoPP: `тип — Crossref per-DOI (2026-12-16); Scopus ✓ (Q1, CiteScore 7.9) — journalsfinder.com; WoS CC ✓ — авторский профиль (WOS:000564476500043, 2026-12-16)`
  - EDBT: `тип — DOI → openproceedings.org/2021/conf/edbt/p48.pdf (Crossref 404, 2026-12-16); Scopus ✓ — journalsfinder.com, researchjournalrank.com (2026-12-16); WoS CC ✗ — авторский профиль (\#24 не найдено, 2026-12-16; данные tlooto.com перевешаны)`
- Коммит: `docs(14-S2): update §8.1 source and §8.2 WoS CC column per author profile`

### S3: §8.3 компактные строки

**Code:** `docs/dissertation/publications.md` — §8.3, ровно 18 строк.
**Tests:** none — чистый прозаический контент.
**Docs:** none — чистый контент.

**Spec:** — точные новые значения столбца «Категории (компактно)»
(остальные 31 строка §8.3 НЕ меняются):
- `\#4*`: `конф. (российская); WoS✓ (LNCS-версия 2016, авторский профиль, 2026-12-16); Scopus: не найдено (2026-12-16)`
- `\#9`: `конф.; WoS✓ (авторский профиль, 2026-12-16); Scopus: не найдено (2026-12-16)`
- `\#11`: `конф. (российская); Scopus✓ (CCIS); WoS✓ (авторский профиль, 2026-12-16)`
- `\#12`: `воркшоп; WoS✓ (авторский профиль, 2026-12-16); Scopus: не найдено (2026-12-16)`
- `\#13`: `конф.; WoS✓ (авторский профиль, 2026-12-16); Scopus: не найдено (2026-12-16)`
- `\#16`: `воркшоп; WoS✓ (авторский профиль, 2026-12-16); Scopus: не найдено (2026-12-16)`
- `\#18`: `воркшоп; WoS✓ (авторский профиль, 2026-12-16); Scopus: не найдено (2026-12-16)`
- `\#19`: `конф.; Scopus✓; WoS✓ (ADBIS 2020, авторский профиль, 2026-12-16; ADBIS 2024 — ✗ по ouci)`
- `\#20`: `воркшоп; Scopus✓ (CCIS); WoS✓ (авторский профиль, 2026-12-16)`
- `\#22`: `воркшоп; WoS✓ (авторский профиль, 2026-12-16); Scopus: не найдено (2026-12-16)`
- `\#24`: `конф.; Scopus✓ (Q3, CiteScore 2.4); WoS✗ (не найдено в авторском профиле, 2026-12-16)`
- `\#29`: `воркшоп; WoS✓ (авторский профиль, 2026-12-16); Scopus: не найдено (2026-12-16)`
- `\#39`: `воркшоп; WoS✓ (авторский профиль, 2026-12-16; площадка в WoS — «IPDPS»); Scopus: не проверено`
- `\#41`: `конф. (российская); WoS✗ (не найдено в авторском профиле, 2026-12-16); Scopus: ручная проверка`
- `\#44`: `конф.; WoS✓ (авторский профиль, 2026-12-16); Scopus: не найдено (2026-12-16)`
- `\#45`: `конф.; WoS✗ (не найдено в авторском профиле, 2026-12-16); Scopus: ручная проверка`
- `\#46`: `конф.; WoS✗ (не найдено в авторском профиле, 2026-12-16); Scopus: ручная проверка`
- `\#49`: `воркшоп; WoS✓ (авторский профиль, 2026-12-16); Scopus: не найдено (2026-12-16)`

Коммит: `docs(14-S3): update §8.3 compact rows for 18 publications`

### S4: §8.4 открытые пункты

**Code:** `docs/dissertation/publications.md` — §8.4.
**Tests:** none — чистый прозаический контент.
**Docs:** none — чистый контент.

**Spec:**
- После вводного абзаца §8.4 (после «Инвентарь проверен родителем
  2026-12-16.») добавить абзац:
  «Обновление 2026-12-16 (issue 14): ручная проверка WoS CC (авторский
  профиль, 24 записи, комментарий issue 14 7771513373): пункт 5 закрыт,
  пункт 6 — WoS-часть закрыта, пункт 4 — WoS-часть закрыта (остался Scopus);
  10 вердиктов «не найдено» исправлены, 2 перегенерализации «LNCS → CPCI»
  опровергнуты (\#41, \#45/\#46).»
- Пункт 4 — в конец текста пункта добавить:
  «WoS-часть закрыта (2026-12-16, авторский профиль): ✓ \#32 (DLT 2022,
  WOS:000873662200021), \#35 (LLIWC 2019, WOS:000885080600017), \#19 (ADBIS
  2020, WOS:001352192700006); ✗ \#41 (PCT 2025), \#45/\#46 (CMBB 2020) — не
  найдены в авторском профиле. Осталось: Scopus per-volume (нужен доступ).»
- Пункт 5 — заменить целиком на:
  «5. **EDBT WoS — \#24.** ✓ Закрыто (2026-12-16): \#24 не найдено в
  авторском профиле WoS CC → не индексируется в WoS CC. Противоречивые
  данные (tlooto.com) перевешаны первичным источником.»
- Пункт 6 — заменить целиком на:
  «6. **IPDPSW — \#39.** WoS-часть ✓ закрыта (2026-12-16): \#39 в WoS CC
  (WOS:000689576200035; WoS называет площадку «IPDPS»). Осталось: Scopus
  (проверяется отдельно).»
- Коммит: `docs(14-S4): close §8.4 items 5 and 6 (WoS part), narrow item 4`

### S5: Issue 14 чеклист + финальная верификация

**Code:** репозиторий — только план-файл (mark done); issue 14 — чекбокс +
комментарий.
**Tests:** программная верификация (скрипт ниже, ephemeral — в /tmp, в
репозиторий НЕ коммитится).
**Docs:** none — чистый контент.

**Spec:**
- Тело issue 14: отметить чекбокс EDBT:
  `- [ ] **EDBT WoS — \`#24\`**: данные противоречивы (tlooto.com: «No Web of Science category data») — проверить в WoS.`
  → `- [x] **EDBT WoS — \`#24\`**: …` (текст без изменений, только `[x]`).
  Чекбоксы «LNCS per-volume Scopus» и «IPDPSW» НЕ отмечать (Scopus —
  пользователь проверяет отдельно).
- Комментарий на issue 14: краткий итог (что обновлено: §8.1/§8.2/§8.3/§8.4,
  24 WOS ID, закрытые пункты 5 и 6 (WoS-часть), опровергнутые перегенерализации
  #41/#45/#46, 10 исправленных вердиктов; Scopus остаётся открытым).
- Верификация (python, /tmp):
  1. `tasks/data/venues_wos.json`: парсится, 24 записи, wos_id уникальны,
     множество pub = {4, 9, 11, 12, 13, 15, 16, 18, 19, 20, 21, 22, 27, 29,
     30, 32, 33, 35, 36, 39, 44, 47, 48, 49}.
  2. Все 24 WOS ID присутствуют в `docs/dissertation/publications.md`.
  3. §8.2: 35 строк таблицы; каждая строка даёт ровно 15 полей при разбиении
     по `|`; 35 целевых текстов столбца WoS CC (из спеки S2) присутствуют
     ровно по одному разу.
  4. §8.3: 49 строк; 18 целевых компактных строк (из спеки S3) присутствуют
     ровно по одному разу.
  5. §8.4: пункты 5 и 6 содержат «Закрыто»/«закрыта»; пункт 4 содержит
     «WoS-часть закрыта».
  6. Стиль: нет trailing whitespace; один финальный newline; нет bare `#n`
     (regex `(?<![A-Za-z0-9_\\`])#\d+` вне code-spans — только настоящие
     issue-ссылки `issue #5`); нет двойных backticks.
  7. Счётчики: 49 = 42 + 7; 35 = 13 + 20 + 2 (строки §8.2).
- Коммит: `docs(14-S5): tick EDBT checkbox in issue 14, mark all subtasks done`
  (план-файл со всеми [done]-метками).

## Зеркало плана (вручную)

После каждого mark-done-коммита обновить комментарий-зеркало на issue 14
(маркер в первой строке):

```bash
BODY="$(printf '%s\n' '<!-- detailed-plan -->' "$(cat tasks/task14_detailed_plan.md)")"
gh api -X PATCH repos/gsvgit/Russian-Phd-LaTeX-Dissertation-Template/issues/comments/<CID> -f "body=$BODY"
```

(CID первого зеркала — в отчёте S1; при отсутствии комментария — создать:
`gh issue comment 14 --body "$BODY"`.)
