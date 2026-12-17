# Detailed Plan — Issue 7: Сгруппировать публикации по категориям

## Context

- **Task:** issue 7 «Сгруппировать публикации по категориям». Зависимости:
  #5 (актуализированный список публикаций, закрыта) и #6 (инструменты
  TeX-шаблона под совет СПбГУ, закрыта).
- **Deliverable:** `biblio/author.bib` — все 45 зачётных (COUNTABLE)
  публикаций с полями классификации (записи — экспорт из источников, не
  транскрипция); сгруппированный список в автореферате в стиле совета СПбГУ
  (`BIBGROUPED=2`); документация.
- **Scope (решения пользователя, 2026-12-16, зафиксированы на issue):**
  1. Структура категорий — как в #6: ВАК К1–К3, БС K1–K4, RSCI, Scopus, WoS,
     прочие; вложенные «Журнальные:/Конференционные:»; пустые группы
     подавляются счётчиками.
  2. `#38`, `#43`, `#53` — вне `author.bib` до закрытия «издание уточнить»
     (issue 14) → **45 записей**.
  3. `#23` RU/EN — одна запись, **английская** версия (ключ
     `azimov2021context`); дублирующая русская запись
     `азимов2021алгоритм` удаляется.
  4. `#51` (EXCLUDED, кандидатская) — перенос в `external.bib` **без полей
     `author*`** (иначе попадёт в авторский список через sourcemap).
  5. БС единообразно по снапшоту journalrank: `#26`→3, `#54`→2, `#42`→3,
     `#30`→2, `#27`→2 (best-effort, данные 2023; за 2025/2026 данных нет).
  6. `#47`/`#48` (абстракты в супплементе BMC) — `@article` (журнальные).
  7. Сгруппированный список — **только автореферат** (`BIBGROUPED=2` в
     `usercfg.mk`); диссертация — единый «Список литературы»
     (`\insertbibliofull`).
  8. **[USER GUIDANCE]** Записи — только экспорт из источников: приоритет —
     страницы издателей (ACM, IEEE, Elsevier/Springer и т.д., «Cite →
     BibTeX»), затем doi2bib.org, затем Crossref API.
- **Feature branch:** `feature/7-group-publications` (от MAIN
  `gsv/formal_languages_constrained_path_querying`).
- **Commits:** `<type>(7-S<n>): <summary>`; в коммите последней подзадачи
  (S5) standalone-строка `Closes #7`.
- **Файлы задачи:** `biblio/author.bib`, `biblio/external.bib`,
  `Synopsis/content.tex`, `common/characteristic.tex` (одна строка),
  `usercfg.mk`, `docs/dissertation/publications.md`, `tasks/data/bibtex*`.

## Существующая инфраструктура (переиспользуется, не дублировать)

- `biblio/biblatex.tex`:
  - sourcemap: булево поле `authorX` → ключевое слово `biblioauthorX`
    (без привязки к datasource!); `authorvakcat=K<n>` + тип записи →
    `biblioauthorvakK<n>journal|conf`; `authorwl=n` + тип →
    `biblioauthorwlK<n>journal|conf`; `authorrsci`/`authorscopus`/`authorwos`/
    `authorother` + тип → `…journal|conf`; все `inproceedings` из
    `author.bib` → `biblioauthorinproc`; все записи всех баз → `bibliofull`;
    `author.bib` → `biblioauthor`, `external.bib` → `biblioexternal`.
  - фильтры: `vakK<n>journal|conf`, `wlK<n>journal|conf`,
    `rscijournal|conf`, `scopusjournal|conf`, `wosjournal|conf`,
    `otherjournal|conf`, `spbugoodjournal` (ВАК К1/К2 ∪ RSCI ∪ Scopus ∪ WoS,
    журнальные), `spbiconf` (все inproceedings автора).
  - счётчики `citeauthor*` + окружения `count*`;
    `\insertbiblioauthorgroupedspbu` — вложенная структура, пустые группы
    подавляются по счётчикам (заполняются невидимой библиографией в
    `common/characteristic.tex`).
  - `sorting=none` — порядок вывода = порядок цитирования.
- `common/characteristic.tex` — невидимый подсчёт (refsection 1,
  `\nocite{*}`, datasources `bl-author, bl-registered` — external.bib в
  подсчёт НЕ входит) + фраза «Основные результаты…» (вариант СПбГУ при
  `bibgrouped>1`); блок «Личный вклад» (черновик, issue 8) с `\autocite` на
  9 ключей (строки ~288–296).
- `Synopsis/content.tex` — явный `\nocite`-список (9 демо-ключей, строки
  ~344–352) + `\insertbiblioauthorselected` (0/1/2 по счётчику `bibgrouped`).
- `Makefile`/`usercfg.mk` — `BIBGROUPED` (0/1/2), передаётся в преамбулу
  через `latexmkrc` (`\setcounter{bibgrouped}{N}`).
- `biblio/check-bib-dupes-and-usage.py` — дедупликация и неиспользуемые
  ключи.
- `scripts/sync_plan_comment.py` — зеркало плана на issue.
- Снапшоты данных: `tasks/data/venues_elibrary.json` (eLibrary-ID),
  `tasks/data/venues_journalrank.json` (БС-уровни), `publications.md`
  §8.2/§8.3 (статусы с источниками).

## Модель данных

### Поля (определены в #6)

| Поле | Значения | Смысл |
|---|---|---|
| `authorvak` | `true` | в Перечне ВАК на момент публикации |
| `authorvakcat` | `K1`\|`K2`\|`K3` | категория Перечня ВАК на момент публикации |
| `authorwl` | `1`–`4` | уровень белого списка на момент публикации (БС существует с 20.10.2022; раньше — не ставится) |
| `authorrsci` | `true` | индексируется RSCI |
| `authorscopus` | `true` | индексируется Scopus |
| `authorwos` | `true` | индексируется Web of Science CC |
| `authorconf` | `true` | конференционная работа |
| `authorother` | `true` | издание вне всех категорий (журнал или конференция) |

Тип записи определяет вложенное деление: `@article` → «Журнальные:»,
`@inproceedings` → «Конференционные:».

### Распределение полей (45 записей; статусы — `publications.md` §8.2/§8.3)

| # | Год | Площадка | Тип | vak | vakcat | wl | rsci | scopus | wos | conf | other |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 5 | 2015 | CEE-SECR | conf |  |  |  |  | ✓ |  | ✓ |  |
| 7 | 2016 | Труды ИСП РАН | journal | ✓ | K1 |  | ✓ |  |  |  |  |
| 8 | 2016 | Системы и средства информатики | journal | ✓ | K1 |  | ✓ |  |  |  |  |
| 9 | 2017 | CEE-SECR | conf |  |  |  |  | ✓ | ✓ | ✓ |  |
| 11 | 2017 | CCIS «Средства и методы анализа программ» | conf |  |  |  |  | ✓ | ✓ | ✓ |  |
| 12 | 2018 | GDMM (GRADES/NDA) | conf |  |  |  |  | ✓ | ✓ | ✓ |  |
| 13 | 2018 | ACM SIGPLAN Symposium on Scala | conf |  |  |  |  | ✓ | ✓ | ✓ |  |
| 14 | 2018 | Труды ИСП РАН | journal | ✓ | K1 |  | ✓ |  |  |  |  |
| 15 | 2019 | Programming and Computer Software | journal |  |  |  |  | ✓ | ✓ |  |  |
| 16 | 2019 | GDMM (GRADES/NDA) | conf |  |  |  |  | ✓ | ✓ | ✓ |  |
| 17 | 2019 | Труды ИСП РАН | journal | ✓ | K1 |  | ✓ |  |  |  |  |
| 18 | 2020 | GDMM (GRADES/NDA) | conf |  |  |  |  | ✓ | ✓ | ✓ |  |
| 19 | 2020 | ADBIS | conf |  |  |  |  | ✓ | ✓ | ✓ |  |
| 20 | 2020 | ADBIS/TPDL/EDA 2020 Common Workshops (CCIS 1260) | conf |  |  |  |  | ✓ | ✓ | ✓ |  |
| 21 | 2021 | Programming and Computer Software | journal |  |  |  |  | ✓ | ✓ |  |  |
| 22 | 2021 | GDMM (GRADES/NDA) | conf |  |  |  |  | ✓ | ✓ | ✓ |  |
| 23 | 2021 | НТВИМО | journal | ✓ | K2 |  | ✓ | ✓ |  |  |  |
| 24 | 2021 | EDBT | conf |  |  |  |  | ✓ |  | ✓ |  |
| 26 | 2023 | НТВИМО | journal | ✓ | K2 | 3 | ✓ | ✓ |  |  |  |
| 27 | 2026 | Lobachevskii Journal of Mathematics | journal |  |  | 2 | ✓ | ✓ | ✓ |  |  |
| 29 | 2025 | SOAP | conf |  |  |  |  |  | ✓ | ✓ |  |
| 30 | 2026 | STTT | journal |  |  | 2 |  | ✓ | ✓ |  |  |
| 32 | 2022 | DLT | conf |  |  |  |  | ✓ | ✓ | ✓ |  |
| 33 | 2024 | Theory of Computing Systems | journal |  |  |  |  | ✓ | ✓ |  |  |
| 35 | 2019 | LLIWC | conf |  |  |  |  | ✓ | ✓ | ✓ |  |
| 36 | 2020 | PPoPP | conf |  |  |  |  | ✓ | ✓ | ✓ |  |
| 37 | 2021 | SEIM (CEUR Vol-2953) | conf |  |  |  |  | ✓ |  | ✓ |  |
| 39 | 2021 | IPDPSW | conf |  |  |  |  | ✓ | ✓ | ✓ |  |
| 40 | 2022 | JOSS | journal |  |  |  |  |  |  |  | ✓ |
| 41 | 2025 | PCT (LNCS) | conf |  |  |  |  |  |  | ✓ | ✓ |
| 42 | 2026 | Компьютерные инструменты в образовании | journal | ✓ | K2 | 3 |  |  |  |  |  |
| 44 | 2019 | BIOSYSTEMS | conf |  |  |  |  | ✓ | ✓ | ✓ |  |
| 45 | 2020 | CMBB (LNCS) | conf |  |  |  |  | ✓ |  | ✓ |  |
| 46 | 2020 | CMBB (LNCS) | conf |  |  |  |  | ✓ |  | ✓ |  |
| 47 | 2019 | BMC Bioinformatics (Suppl 17, abstract P2) | journal |  |  |  |  | ✓ | ✓ |  |  |
| 48 | 2020 | BMC Bioinformatics (Suppl 20, abstract P1) | journal |  |  |  |  | ✓ | ✓ |  |  |
| 49 | 2025 | STATIC | conf |  |  |  |  |  | ✓ | ✓ |  |
| 52 | 2017 | Известия вузов. Северо-Кавказский регион. Технические науки | journal | ✓ | K2 |  |  |  |  |  |  |
| 54 | 2025 | Труды ИСП РАН | journal | ✓ | K1 | 2 | ✓ |  |  |  |  |
| 55 | 2021 | PhD@VLDB (CEUR Vol-2971) | conf |  |  |  |  | ✓ |  | ✓ |  |
| 56 | 2013 | СПИСОК-2013 | conf |  |  |  |  |  |  | ✓ | ✓ |
| 57 | 2013 | Системное программирование | journal |  |  |  |  |  |  |  | ✓ |
| 58 | 2014 | Наука и инновации в технических университетах | conf |  |  |  |  |  |  | ✓ | ✓ |
| 59 | 2017 | Языки программирования и компиляторы-2017 | conf |  |  |  |  |  |  | ✓ | ✓ |
| 60 | 2020 | Труды ИСП РАН | journal | ✓ | K1 |  | ✓ |  |  |  |  |

Итого: 19 журнальных + 26 конференционных = 45. `authorvak` — 10
(K1: 6, K2: 4); `authorwl` — 5; `authorrsci` — 9; `authorscopus` — 29
(9 ж + 20 к); `authorwos` — 23 (7 ж + 16 к); `authorconf` — 26;
`authorother` — 6 (`#40`, `#57` — журнальные; `#41`, `#56`, `#58`, `#59` —
конференционные; без `authorother` они не попали бы ни в одну группу
сгруппированного списка).

### Ожидаемые счётчики (верификация S3/S5)

- `citeauthor` = **45**; `citespbugoodjournal` = **17** (`#7 #8 #14 #15 #17
  #21 #23 #26 #27 #30 #33 #42 #47 #48 #52 #54 #60`); `citespbuconf` = **26**.
- Фраза в автореферате и введении: «…изложены в 45 печатных изданиях, из
  которых 17 — журнальные публикации в изданиях категорий К1/К2 Перечня
  рецензируемых научных изданий или в изданиях, индексируемых RSCI, Scopus
  или Web of Science, 26 — в тезисах докладов.»
- Непустые группы СПБГУ-списка: ВАК К1 ж=6; ВАК К2 ж=4; БС K2 ж=3
  (`#27 #30 #54`); БС K3 ж=2 (`#26 #42`); RSCI ж=9; Scopus ж=9 к=20; WoS ж=7
  к=16; Прочие ж=2 к=4.

## Источники экспорта (S1)

Цепочка на каждую запись (USER GUIDANCE): **страница издателя** («Cite →
BibTeX»; среди издателей приоритет — ACM DL, USER GUIDANCE 2026-12-16) →
**doi2bib.org** → **Crossref API**
(`curl -sL -H "Accept: application/x-bibtex" https://api.crossref.org/works/<DOI>`).
Фактический исход S1: ACM DL закрыта бот-защитой (403 Cloudflare) — ACM-DOI
получены через doi2bib (27 записей); распределение источников — в
`tasks/data/bibtex_manifest.json`.
eLibrary (session-wall): обход как в task 14 S6 (редирект start_session.asp,
cookie-jar, Firefox UA).

| # | DOI | Первичный источник | Fallback |
|---|---|---|---|
| 5 | 10.1145/2855667.2855672 | ACM DL | doi2bib → Crossref |
| 7 | 10.15514/ispras-2016-28(2)-8 | ISPRAS (doi.org) | doi2bib → Crossref → eLibrary 26480309 |
| 8 | 10.14357/08696527160203 | страница журнала (doi.org) | doi2bib → Crossref → eLibrary 26009647 |
| 9 | 10.1145/3166094.3166104 | ACM DL | doi2bib → Crossref |
| 11 | 10.1007/978-3-319-71734-0_3 | SpringerLink | doi2bib → Crossref |
| 12 | 10.1145/3210259.3210264 | ACM DL | doi2bib → Crossref |
| 13 | 10.1145/3241653.3241655 | ACM DL | doi2bib → Crossref |
| 14 | 10.15514/ispras-2018-30(2)-8 | ISPRAS (doi.org) | doi2bib → Crossref → eLibrary 34996256 |
| 15 | 10.1134/S0361768819070041 | SpringerLink (Pleiades) | doi2bib → Crossref |
| 16 | 10.1145/3327964.3328503 | ACM DL | doi2bib → Crossref |
| 17 | 10.15514/ispras-2019-31(4)-14 | ISPRAS (doi.org) | doi2bib → Crossref |
| 18 | 10.1145/3398682.3399163 | ACM DL | doi2bib → Crossref |
| 19 | 10.1007/978-3-030-54832-2_6 | SpringerLink | doi2bib → Crossref |
| 20 | 10.1007/978-3-030-55814-7_6 | SpringerLink | doi2bib → Crossref |
| 21 | 10.1134/S036176882008006X | SpringerLink (Pleiades) | doi2bib → Crossref |
| 22 | 10.1145/3461837.3464513 | ACM DL | doi2bib → Crossref |
| 23 | 10.17586/2226-1494-2021-21-4-499-505 | страница журнала НТВИМО (doi.org) | doi2bib → Crossref |
| 24 | 10.5441/002/edbt.2021.56 | openproceedings.org/2021/conf/edbt/ | Crossref 404 (известно) |
| 26 | 10.17586/2226-1494-2023-23-2-271-278 | страница журнала НТВИМО (doi.org) | doi2bib → Crossref |
| 27 | 10.1134/s1995080226616723 | SpringerLink (Pleiades) | doi2bib → Crossref |
| 29 | 10.1145/3735544.3735585 | ACM DL | doi2bib → Crossref |
| 30 | 10.1007/s10009-026-00864-y | SpringerLink | doi2bib → Crossref |
| 32 | 10.1007/978-3-031-05578-2_21 | SpringerLink | doi2bib → Crossref |
| 33 | 10.1007/s00224-023-10159-3 | SpringerLink | doi2bib → Crossref |
| 35 | 10.1007/978-3-662-59533-6_17 | SpringerLink | doi2bib → Crossref |
| 36 | 10.1145/3332466.3374507 | ACM DL | doi2bib → Crossref |
| 37 | — | CEUR Vol-2953 (ceur-ws.org/Vol-2953) | — |
| 39 | 10.1109/IPDPSW52791.2021.00049 | IEEE Xplore | doi2bib → Crossref |
| 40 | 10.21105/joss.03743 | JOSS (openjournals.net) | doi2bib → Crossref |
| 41 | 10.1007/978-3-032-06751-7_4 | SpringerLink | doi2bib → Crossref |
| 42 | 10.32603/2071-2340-2026-1-105-114 | страница журнала КИвО (doi.org) | doi2bib → Crossref |
| 44 | 10.5220/0007472302340241 | SCITEPRESS | doi2bib → Crossref |
| 45 | 10.1007/978-3-030-63061-4_18 | SpringerLink | doi2bib → Crossref |
| 46 | 10.1007/978-3-030-63061-4_17 | SpringerLink | doi2bib → Crossref |
| 47 | 10.1186/s12859-019-3122-9 | BMC (SpringerLink) | doi2bib → Crossref |
| 48 | 10.1186/s12859-020-03838-2 | BMC (SpringerLink) | doi2bib → Crossref |
| 49 | 10.1109/static66697.2025.00007 | IEEE Xplore | doi2bib → Crossref |
| 52 | 10.17213/0321-2653-2017-3-43-48 | страница журнала (doi.org) | doi2bib → Crossref |
| 54 | 10.15514/ISPRAS-2025-37(6)-40 | ISPRAS (doi.org) | doi2bib → eLibrary 87554245 (DOI не подтверждена в Crossref) |
| 55 | — | CEUR Vol-2971 (ceur-ws.org/Vol-2971) | — |
| 56 | — | eLibrary 26296920 | — |
| 57 | — | eLibrary 26094724 | — |
| 58 | — | eLibrary 22817484 | — |
| 59 | — | eLibrary 29440268 | — |
| 60 | 10.15514/ISPRAS-2020-32(2)-11 | ISPRAS (doi.org) | doi2bib → Crossref → eLibrary 43048343 |

Ключи: 7 существующих сохраняются (`epelbaum2023multiple`=#26,
`azimov2021context`=#23, `Shemetova2021`=#21, `Orachev2022`=#40,
`Azimov2019`=#15, `Shemetova2023`=#33, `бачище2025pereflex`=#54); 38 новых —
как в экспорте (проверка коллизий с ключами `external.bib`/`registered.bib`).

### S1: Экспорт BibTeX из источников + план [done] (6b07fdd)

**Code:** `tasks/data/bibtex/pub<NN>.bib` (45 файлов, NN — номер
мастер-списка), `tasks/data/bibtex_manifest.json`, архив старого плана
(`git mv tasks/detailed_plan.md tasks/task6_detailed_plan.archived.md`
выполнен родителем до запуска S1 — коммитится в S1).
**Tests:** программная валидация манифеста: 45 записей; у каждой —
`pub`, `key`, `source`, `url`, `fetched`, `validated`; ключи уникальны и не
коллидируют с существующими; каждый `.bib` парсится (bibtex-парсер) и
содержит ровно одну запись.
**Docs:** план-файл (этот) — коммитится в S1.

**Spec:**
1. Для каждой из 45 записей пройти цепочку источников (таблица выше);
   сохранить сырой экспорт в `tasks/data/bibtex/pub<NN>.bib`.
2. `tasks/data/bibtex_manifest.json` — массив объектов
   `{pub, key, doi, source, url, fetched, validated, notes}`; `source` ∈
   {издатель (название), doi2bib, crossref, ceur, elibrary,
   openproceedings}; `notes` — отклонения (бот-защита, замена источника,
   особенности экспорта).
3. Валидация каждой записи против мастер-списка (`publications.md` §3):
   год, наличие Grigorev в авторах, соответствие названия (нормализованное);
   расхождения — в `notes` (экспорт — источник истины для библиографической
   записи, мастер-список — для идентичности).
4. Тип записи в экспорте сверить с таблицей «Распределение полей»
   (`@article`/`@inproceedings`); при несовпадении — поправить тип в файле
   экспорта и зафиксировать в `notes`.
5. Коммит: `docs(7-S1): fetch BibTeX exports from publisher pages (45 records) + plan`.

### S2: Пересборка `author.bib` + `external.bib` + `\nocite` [done] (960a034)

**Code:** `biblio/author.bib` (45 записей), `biblio/external.bib`
(`#51`), `Synopsis/content.tex` (`\nocite`-список),
`common/characteristic.tex` (удаление дублирующей строки `\autocite`).
**Tests:** `make synopsis` и `make dissertation` — без ошибок и undefined
citations.
**Docs:** none (чистый контент; документация — S4).

**Spec:**
1. `biblio/author.bib` — полная замена: 45 записей из экспортов S1
   (`tasks/data/bibtex/`), ключи по манифесту; к каждой — поля
   классификации по таблице «Распределение полей»; порядок записей в файле —
   хронологический (порядок `\nocite`-списка). Исключения по находкам S1:
   - `#42` — ключ экспорта `Гарбар_Ерин_Черников_Панфилёнок_Григорьев_2026`
     непригоден (6 авторов, подчёркивания) → переименовать в
     `garbar2026graphblas` и обновить запись в манифесте;
   - `#37` — в экспорте CEUR нет `year`/`booktitle` → добавить
     `year={2021}` (мастер-список) и `booktitle` — точное название
     workshops с страницы тома ceur-ws.org/Vol-2953.
2. 7 существующих записей: тело заменить экспортом, ключ сохранить; поля
   поправить: `azimov2021context` (#23) — добавить `authorscopus={true}`;
   `Shemetova2021` (#21) — убрать `authorvak`; `Orachev2022` (#40) — убрать
   `authorscopus`, `authorwos`, добавить `authorother`; `Azimov2019` (#15) —
   убрать `authorvak`;
   `epelbaum2023multiple` (#26), `Shemetova2023` (#33),
   `бачище2025pereflex` (#54) — поля уже верны (проверить).
3. `азимов2021алгоритм` (#23 RU) — удалить (дубль физической публикации).
4. `семен2014инструментальная` (#51) — перенести в `biblio/external.bib`
   **без полей `author*`** (sourcemap не привязан к datasource — с полями
   запись попала бы в авторский список).
5. `common/characteristic.tex` — удалить строку
   `В работе \autocite{азимов2021алгоритм} автору принадлежит !!!`
   (дубль строки с `azimov2021context`; черновик «Личный вклад» — issue 8,
   остальное не трогать).
6. `Synopsis/content.tex` — заменить `\nocite`-список на 45 ключей в
   хронологическом порядке (порядок определяет печать, `sorting=none`):
   2013: #57, #56; 2014: #58; 2015: #5; 2016: #7, #8;
   2017: #9, #11, #52, #59;
   2018: #12, #13, #14; 2019: #15, #16, #17, #35, #44, #47;
   2020: #18, #19, #20, #36, #45, #46, #48, #60;
   2021: #21, #22, #23, #24, #37, #39, #55; 2022: #32, #40; 2023: #26;
   2024: #33; 2025: #29, #41, #49, #54; 2026: #27, #30, #42.
7. Коммит: `feat(7-S2): rebuild author.bib with 45 classified records`.

### S3: Автореферат — `BIBGROUPED=2` + проверка групп [done] (b8f5045)

**Code:** `usercfg.mk` (`BIBGROUPED = 2`).
**Tests:** `make synopsis` — без ошибок; `pdftotext` автореферата: фраза
«…в 45 печатных изданиях, из которых 17 — журнальные публикации… 26 — в
тезисах докладов.»; заголовки групп: «В изданиях Перечня ВАК, категория К1»,
«…К2», «В изданиях белого списка, уровень 2 (К2)», «…уровень 3 (К3)»,
«В изданиях, индексируемых RSCI», «…Scopus», «…Web of Science»,
«В прочих изданиях»; подразделы «Журнальные:»/«Конференционные:»; пустые
группы (ВАК К3, БС K1/K4, патенты, программы) отсутствуют.
**Docs:** none.

**Spec:**
1. `usercfg.mk` — раскомментировать/задать `BIBGROUPED = 2` (постоянный
   режим автореферата).
2. Проверить PDF по Tests (счётчики и группы — по «Ожидаемым счётчикам»).
3. Коммит: `feat(7-S3): enable SPbU grouped bibliography in synopsis (BIBGROUPED=2)`.

### S4: Документация [done] (dbf734e)

**Code:** `docs/dissertation/publications.md` (§7, §8.2, §8.3, «Открытые
пункты»), при необходимости `docs/template/Bibliography.md`.
**Tests:** none (чистый контент).
**Docs:** этот шаг и есть документация.

**Spec:**
1. `publications.md` §7 «Соотношение групп с полями author.bib» — заменить
   «предложение» на фактическое состояние: таблица распределения полей (45
   записей) из этого плана + итоговые счётчики + примечание: `#38`, `#43`,
   `#53` вне `author.bib` до закрытия «издание уточнить» (issue 14); `#51` —
   в `external.bib`.
2. `publications.md` §8.2 — строки STTT и BMC Bioinformatics: столбец БС
   «н/п» → «2 (2023; данных за 2025/2026 нет)» / «1 (2023; данных за
   2025/2026 нет)» (по снапшоту journalrank; решение пользователя
   2026-12-16 — единообразно по снапшоту); источник — journalrank.
3. `publications.md` §8.3 — строка `#30`: добавить «БС K2 (2023, best-effort)».
4. `publications.md` §7 «Открытые пункты» — пункт про `author.bib`: статус
   «обновлено в issue 7 (45 записей)».
5. `docs/template/Bibliography.md` — проверить, что поля `authorvakcat`/
   `authorwl`/`authorrsci` и `BIBGROUPED=2` задокументированы (внесено в #6);
   при отсутствии — дополнить.
6. Коммит: `docs(7-S4): update publications.md §7/§8 to actual field state`.

### S5: Финальная верификация + `Closes #7` [done] (94ed07c)

**Code:** none (верификация) + mark-done плана.
**Tests:** полный прогон (см. Spec).
**Docs:** mark-done в плане.

**Spec:**
1. `make distclean` → `make synopsis` → `make dissertation` (дефолтный
   движок xelatex+biber): ноль ошибок, ноль undefined references/citations;
   `*.log` без `Error` и «undefined».
2. `make examples` — полная матрица (т.к. тронут `common/characteristic.tex`):
   все сборки зелёные.
3. `python3 biblio/check-bib-dupes-and-usage.py` — без дублей и
   неиспользуемых ключей (все 45 ключей процитированы `\nocite` в
   автореферате).
4. `pdftotext`-проверка фразы и групп (как в S3) на финальном PDF.
5. Summary-комментарий на issue 7 (результат: 45 записей, счётчики 45/17/26,
   структура групп, что отложено в issue 14).
6. Mark-done S5 в плане + `python3 scripts/sync_plan_comment.py 7`.
7. Коммит: `docs(7-S5): final verification, summary comment` + standalone-
   строка `Closes #7`.

## Конвенции

- Номера публикаций в `.md` — `\#n` (GFM); в issue-комментариях — `` `#n` ``
  (inline code).
- Стиль: 4-space indent, без trailing whitespace, LF, UTF-8, один финальный
  newline.
- Коммиты: один на подзадачу, один идентификатор `7-S<n>`.

## Design Notes (discovered during implementation)

### Подтверждённый дизайн (issue 7)

- Записи `author.bib` — только экспорт из источников (USER GUIDANCE
  2026-12-16): приоритет — страницы издателей, затем doi2bib.org, затем
  Crossref API. Минимальные правки экспорта допускались по плану S2 (тип
  записи, ключ, недостающие поля) — с фиксацией в `notes` манифеста.
- Структура категорий — как в #6; сгруппированный список — только
  автореферат (`BIBGROUPED=2`); диссертация — единый «Список литературы».
- Верификация — полная матрица `make examples` (тронут
  `common/characteristic.tex`): все сборки зелёные.

### S5 заблокирован: bibtex8-сборки автореферата падают на новом `author.bib`

- **Blocked Subtasks**: S5 (финальная верификация). S1–S4 выполнены и
  закоммичены. Дефолтная сборка (xelatex+biber) зелёная; в матрице
  `make examples` (126 сборок) зелёные 108, красные 18 — все красные это
  bibtex-сборки автореферата (2 на комбинацию шрифтов × 9).
- **Root Cause (fatal)**: запись `TyulyandinEtAl:SEIM2021` (`\#37`, экспорт
  CEUR Vol-2953) содержит `crossref = {SEIM2021}` — ссылку на запись
  proceedings-тома, которой нет ни в одной нашей базе. bibtex8 считает
  dangling crossref ошибкой:
  ```
  A bad cross reference---entry "TyulyandinEtAl:SEIM2021"
  refers to entry "SEIM2021", which doesn't exist
  (There was 1 error message)
  Collected error summary (may duplicate other messages):
    bibtex synopsis_pdflatex_cm_bibtex: Bibtex errors: See file
    'synopsis_pdflatex_cm_bibtex.blg'
  make[1]: *** [Makefile:95: synopsis] Error 12
  ```
  Автореферат `\nocite`'ит все 45 ключей (S2), поэтому bibtex8 обрабатывает
  все записи `author.bib`. Диссертация в bibtex8-режиме не падает:
  `\autocite` — no-op (`biblio/predefined.tex`), авторские ключи не
  цитируются, bibtex8 записи не видит. Проверено: на базовой ветке
  (196f820) bibtex-сборка автореферата зелёная — регрессия введена
  контентом S2, а не шаблоном или окружением.
- **Root Cause (warnings, не fatale)**: 7 записей с `month=June` и 1 с
  `month=Sept` — нестандартные для bibtex8 месяцы (стандарт: `jun`, `sep`):
  `Warning--string name "june" is undefined` (×7 на сборку) и `... "sept"
  ...` (×1). Месяц в выводе bibtex8 теряется. По AGENTS.md предупреждения
  допустимы, ошибки — нет.
- **Подводный камень матрицы**: в рецептах `examples.mk` сборка и
  `clean-target` разделены `;`, поэтому упавшая сборка НЕ делает `make
  examples` ненулевой (exit 0 при 18 падениях). Зелёность матрицы
  проверяется по логам, а не по коду возврата.
- **Approaches Tried**:
  - Полный прогон `make examples` (126 сборок): 108 зелёных, 18 красных.
  - Контрольная bibtex-сборка автореферата на базовой ветке (worktree,
    196f820) — зелёная: причина в контенте `author.bib`, а не в
    шаблоне/окружении.
  - Инвентаризация bibtex8-опасностей в `author.bib`: единственный
    `crossref` — строка 207; нестандартные месяцы — только `June` (×7) и
    `Sept` (×1); остальные значения (`Jan`, `Feb`, `Apr`, `May`, `Aug`,
    `Oct`, `Dec`) — стандартные.
  - Исправление `author.bib` (удаление/нормализация) НЕ выполнялось:
    ограничение S5 — только `publications.md` и план; реальные дефекты —
    через Blocked Work Protocol.
- **Remaining Work** (после решения пользователя):
  1. Fatal: устранить dangling crossref в `TyulyandinEtAl:SEIM2021`.
     Варианты: (a) удалить поле `crossref` — `booktitle` уже содержит
     название proceedings (минимальная правка контента, зафиксировать в
     `notes` манифеста); (b) оставить экспорт как есть и сделать
     bibtex8-путь шаблона толерантным к dangling crossref (изменение слоя
     шаблона — отдельная задача).
  2. Warnings (по решению): нормализовать `month=June` → `jun`,
     `month=Sept` → `sep` (корректно и для biber) либо принять
     предупреждения (AGENTS.md их допускает).
  3. Перезапустить `make examples` до полной зелени (проверять по логам,
     см. «Подводный камень матрицы»).
  4. Завершить S5: summary-комментарий на issue 7, mark-done,
     `Closes #7`.
  5. Применить подготовленную (НЕ закоммиченную) правку
     `docs/dissertation/publications.md` §7: заметка «`\#38`, `\#43`,
     `\#53` — вне `author.bib`…» заменена на «`\#43` — вне `author.bib` до
     закрытия «издание уточнить» (issue 14); `\#38`, `\#53` — просто
     доклады (§5.3), в зачётный набор не входят» (найдено верификацией
     родителя; лежит в рабочем дереве).
- **Unresolved Items**: `\todo` в контенте нет. Незакоммичена одна
  подготовленная строка в `publications.md` §7 (Remaining Work 5) — по
  протоколу частичная работа не коммитится.

### S5 заблокирован повторно: unescaped `#` в CEUR-URL той же записи `#37`

- **[USER GUIDANCE, 2026-12-17, зафиксирована на issue 7]**: «A: убрать
  crossref + нормализовать месяцы» — вариант A из Remaining Work: удалить
  dangling `crossref` из `TyulyandinEtAl:SEIM2021` (артефакт экспорта CEUR;
  `booktitle` уже содержит название proceedings) и нормализовать месяцы
  `June`→`jun` (7 записей), `Sept`→`sep` (1 запись).
- **Выполнено и проверено (решение пользователя применено)**:
  - `biblio/author.bib`: строка `crossref = {SEIM2021},` удалена; 7×
    `month=June`→`jun`, 1× `month=Sept`→`sep` (записи `#12 #13 #16 #18 #22
    #27 #29 #39`); ничего другое в записях не тронуто.
  - `tasks/data/bibtex_manifest.json`: `notes` у `#37` — dangling crossref
    удалён; у 8 записей с месяцами — заметка о нормализации.
  - `docs/dissertation/publications.md` §7: подготовленная строка (Remaining
    Work 5) сверена с планом — совпадает.
  - Чистая пересборка (xelatex+biber): synopsis и dissertation — 0 ошибок,
    0 undefined references/citations; 14 ожидаемых «Empty bibliography».
  - PDF (biber): фраза 45/17/26 найдена; все 8 групп точные (К1 ж=6; К2 ж=4;
    БС K2 ж=3; БС K3 ж=2; RSCI ж=9; Scopus ж=9 к=20; WoS ж=7 к=16; Прочие
    ж=2 к=4); запись с июнем (`#27`) печатает «Июнь.».
  - Дедупликация/использование: только предсуществующие демо-пары; все 45
    авторских ключей процитированы.
  - **bibtex-стадия теперь проходит**: fatal `A bad cross reference`
    устранён; `.blg` полностью чистый (предупреждений `june`/`sept` больше
    нет).
- **Новый failure (раскрыт матрицей после фикса)**: все 18 bibtex-сборок
  автореферата падают теперь на этапе типографирования (второй прогон
  движка, читающий сгенерированный `.bbl`), во всех трёх движках
  (pdflatex/xelatex/lualatex × 3 шрифта × DRAFTON 0/1). Точная ошибка
  (свежий одиночный прогон `synopsis_pdflatex_cm_bibtex` и
  `synopsis_xelatex_cmu_bibtex`, одинаково):
  ```
  ./synopsis_pdflatex_cm_bibtex.bbl:340: Illegal parameter number in
  definition of \Hy@tempa.
  <to be read again>
                     S
  l.340 ...ceur-ws.org/Vol-2953/#SEIM_2021_paper_24}
                                                 .
  You meant to type ## instead of #, right?
  ...
  ==> Fatal error occurred, no output PDF file produced!
  ```
- **Root Cause**: поле `url = {http://ceur-ws.org/Vol-2953/#SEIM_2021_paper_24}`
  той же записи `TyulyandinEtAl:SEIM2021` (`#37`, строка 206
  `author.bib` — единственный `#` во всём файле). bibtex8 копирует значение
  поля в `.bbl` дословно (`\BibUrl{http://ceur-ws.org/Vol-2953/#SEIM_2021_paper_24}`);
  `#` в теле макроса hyperref (`\BibUrl` → `\Hy@tempa`) — символ параметра
  определения → fatal. Ошибка не зависит от движка (hyperref), поэтому
  красные все 18 bibtex-сборок автореферата, а не только pdflatex. Ранее
  этот дефект был замаскирован: bibtex-стадия падала раньше (dangling
  crossref), и `.bbl` никогда не читался.
- **Опровергнутая гипотеза (Unicode)**: предполагалось, что причиной
  является юникод-пунктуация экспорта (30× U+2013, 19× U+2019, 9× U+00A0 в
  `author.bib`; в `.bbl` — 27× U+2013, 10× U+2019, 5× U+00A0), которую
  bibtex8 копирует в `.bbl`, а pdflatex не может отображать. Не подтвердилась:
  прогон доходит до строки 340 `.bbl`, т.е. все записи с этими символами
  (страницы 32–33 PDF) отпечатаны без ошибок (utf8.def их отображает);
  fatal — только на `#`.
- **Счёт матрицы (уточнение)**: матрица `make examples` выполняет **144**
  сборки (36 dissertation + 90 synopsis + 18 presentation; у synopsis 10
  на комбинацию — цикл FOOT×GRP вложен в цикл DRF в `examples.mk`), а не
  126, как считалось ранее. Итог прогона после фикса: **126 зелёных,
  18 красных** (все 18 — bibtex-авторефераты, см. выше). Подводный камень
  exit-code сохраняется (exit 0 при 18 падениях); зелёность проверена по
  логам (`make[1]: *** ... Error` ×18, `Collected error summary` ×18).
- **Approaches Tried**:
  - Полный прогон `make examples` после фикса: 126/144 зелёные; 18 красных
    — все bibtex-авторефераты, ошибка на этапе чтения `.bbl`.
  - Свежие одиночные прогоны `synopsis_pdflatex_cm_bibtex` (pdflatex) и
    `synopsis_xelatex_cmu_bibtex` (xelatex): идентичный fatal на строке 340
    `.bbl` (`#` в CEUR-URL) → ошибка не зависит от движка.
  - Инвентаризация: единственный `#` в `author.bib` — строка 206 (запись
    `#37`); юникод-гипотеза проверена и опровергнута (см. выше).
  - Исправление `#` НЕ выполнялось: новый failure — через Blocked Work
    Protocol (решение пользователя 2026-12-17 покрывало только crossref и
    месяцы).
- **Remaining Work** (после решения пользователя):
  1. Устранить `#` в URL записи `#37`. Варианты: (a) URL-эскейп `#` →
     `%23` в `url`-поле `author.bib` (семантика ссылки сохранена;
     зафиксировать в `notes` манифеста); (b) убрать фрагмент
     `#SEIM_2021_paper_24` из URL (остаётся страница тома
     `http://ceur-ws.org/Vol-2953/` — минимальная правка); (c)
     шаблонный уровень: экранирование `#` в `.bst`/`\BibUrl` (изменение
     слоя шаблона — отдельная задача).
  2. Перезапустить `make examples` до полной зелени 144/144 (проверять по
     логам, см. «Подводный камень матрицы»).
  3. Повторить PDF-проверку bibtex-сборки: месяц июня должен печататься
     (например, GDMM/CCIS-запись) — в biber-PDF уже проверено («Июнь.»).
  4. Завершить S5: summary-комментарий на issue 7, mark-done, `Closes #7`.
- **Unresolved Items**: `\todo` в контенте нет. Незакоммичены (рабочее
  дерево): применённое решение пользователя (`biblio/author.bib` — crossref
  удалён, 8 месяцев нормализованы; `tasks/data/bibtex_manifest.json` —
  notes) и строка `publications.md` §7 (Remaining Work 5 первого блока) —
  по протоколу частичная работа не коммитится; будет закоммичена вместе с
  устранением `#` в завершающем прогоне S5.

### Разрешение второго блока: CEUR-URL → прямой PDF-линк (S5 завершён)

- **Запрос пользователя**: изучить TeX-конвенции экранирования и выбрать
  корректное представление URL.
- **Исследование (почему ни один эскейп не работает в шаблоне с двумя
  бэкендами)**:
  - сырой `#` — fatal в bibtex8-пути (hyperref, `\Hy@tempa`) — известный
    дефект;
  - `\#` — проверено прогоном: bibtex-путь зелёный, но biber-путь ломает
    ссылку (biber процент-кодирует обратный слэш → URI
    `.../%5C#SEIM...`, в выводе `\#` виден буквально);
  - `%23` — ломает bibtex-путь (`.bbl` — TeX-файл, `%` начинает
    комментарий, строка обрезается).
  - **Вывод: единого представления в `.bib`, корректного для обоих
    бэкендов, не существует.** Надёжное решение — убрать специальный
    символ из данных.
- **Решение (применено)**: `url` записи `TyulyandinEtAl:SEIM2021` (`#37`)
  заменён со страницы тома с фрагментом
  (`http://ceur-ws.org/Vol-2953/#SEIM_2021_paper_24`) на канонический
  прямой PDF-линк CEUR `https://ceur-ws.org/Vol-2953/SEIM_2021_paper_24.pdf`
  (`bibo:uri` со страницы тома — ровно цель фрагмента; без специальных
  символов, ссылка глубже страницы тома). Проверен вживую: http→https 301,
  200 OK, `application/pdf`. Манифест: `notes` у `#37` расширены
  обоснованием.
- **Обход специальных символов**: `grep -E '[#%$&]' biblio/author.bib` —
  только `\&` (6 booktitle, уже экранировано, безопасно для обоих
  бэкендов). Примечание: предыдущий прогон матрицы умирал на строке 340
  `.bbl`, поэтому записи ПОСЛЕ CEUR-записи в bibtex-пути впервые
  отпечатаны этим прогоном.
- **Итоговая верификация S5**:
  - `make examples` — **144/144 зелёные** (проверено по логам: 0 строк
    `make[1]: *** ... Error`, 0 блоков `Collected error summary`; 90
    synopsis + 36 dissertation + 18 presentation; bibtex-стадия без
    ошибок и предупреждений).
  - Чистая пересборка (xelatex+biber): synopsis и dissertation — 0 ошибок,
    0 undefined references/citations; 14 ожидаемых «Empty bibliography» в
    каждом.
  - PDF (biber `synopsis.pdf`): фраза 45/17/26; все 8 групп точные (К1
    ж=6; К2 ж=4; БС K2 ж=3; БС K3 ж=2; RSCI ж=9; Scopus ж=9 к=20; WoS ж=7
    к=16; Прочие ж=2 к=4); пустых групп нет.
  - Спот-чеки (то, что предыдущие прогоны не могли проверить): CEUR-линк в
    PDF-аннотациях biber-сборки и bibtex-сборки
    (`synopsis_pdflatex_cm_bibtex`, свежий одиночный прогон) — ровно
    `https://ceur-ws.org/Vol-2953/SEIM_2021_paper_24.pdf`; месяц июня в
    bibtex-PDF печатается («Июнь.» ×7).
  - Дедупликация/использование: только предсуществующие демо-пары; все 45
    авторских ключей процитированы.
- **Статус**: S5 завершён; незакоммиченных изменений плана нет.
