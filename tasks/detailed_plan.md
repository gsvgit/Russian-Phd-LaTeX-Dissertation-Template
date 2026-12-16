# Detailed Plan — Issue 6: Подтюнинговать инструменты TeX-шаблона под требования совета СПбГУ

## Context

- **Task:** расширить инструменты шаблона для сгруппированного списка
  публикаций автора под структуру, ожидаемую диссертационным советом СПбГУ
  (результаты issue #4, `docs/dissertation/REGULATORY_DOCS.md`, раздел
  «Требования к публикациям»): ≥10 публикаций в рецензируемых изданиях, из них
  ≥5 — в изданиях Перечня ВАК категорий К-1/К-2, либо RSCI, либо Scopus/WoS;
  трактовка совета — все 10 «хорошие» **журнальные**, конференционные — только
  дополнительные.
- **Deliverable:** новые фильтры/счётчики/макросы/переключатель в том же стиле,
  что существующие (рядом с ними), + вложенная структура «категория →
  журнальные/конференционные» + вариант фразы характеристики в формулировке
  совета. Поведение по умолчанию НЕ меняется (добавляющие изменения — цель:
  контрибьют в upstream).
- **Scope (решения пользователя, 2026-12-16, зафиксированы комментарием на
  issue):** только инструменты + демо-записи (9 существующих записей
  `author.bib`); разметка всех 42 публикаций — отдельная задача после 12.
  Категории: ВАК К1–К3, белый список K1–K4, RSCI, Scopus, WoS, прочие.
  Структура: вложенная. Фраза характеристики: новый вариант.
- **Feature branch:** `feature/6-spbu-council-tools` (от MAIN
  `gsv/formal_languages_constrained_path_querying`), worktree
  `~/.local/share/opencode/worktree/44a1f7/6-spbu-council-tools`.
- **Commits:** `feat(6-S<n>): <summary>` (S5 — `docs(6-S<n>)`); в коммите
  последней подзадачи (S6) standalone-строка `Closes #6`.
- **Задача 12 параллельно** работает в основном репо (ветка
  `feature/12-publication-databases-categories`) — её файлы
  (`docs/dissertation/publications.md`, `tasks/data/`) в этом worktree НЕ
  существуют в актуальном виде; данные для демо-разметки взяты из
  закомментированного в issue 12 плана (§8.2) — см. S1.

## Существующая инфраструктура (переиспользуется, не дублировать)

- `biblio/biblatex.tex`:
  - sourcemap: каждое булево поле `authorX` → отдельный `\map[overwrite]`,
    добавляющий ключевое слово `biblioauthorX` (строки ~191–218; foreach-вариант
    закомментирован — реализация foreach различается в biblatex v3.12/v3.13);
  - фильтры `\defbibfilter{vakscopuswos}`, `{scopuswos}`, `{papersregistered}`
    (строки ~334–344);
  - счётчики `\newtotcounter{citeauthor*}` + окружения `\defbibenvironment{count*}`
    в блоке `\makeatletter...\makeatother` (строки ~482–560);
  - заголовки `\defbibheading{nobibheading}{}` (пустой), `{pubgroup}{\section*{#1}}`,
    `{pubsubgroup}{\noindent\textbf{#1}}` (строки ~562–564);
  - макросы `\insertbiblioauthor`, `\insertbiblioauthorgrouped` (строки ~608–630);
    в `\insertbiblioauthorgrouped` первая группа (ВАК) при `\ifsynopsis` —
    `resetnumbers=true`, иначе `resetnumbers=false`, остальные — `false`.
- `common/newnames.tex` — заголовки групп `\bibtitleauthor*` (строки ~34–43);
  переиспользуются: `\bibtitleauthor`, `\bibtitleauthorscopus`,
  `\bibtitleauthorwos`, `\bibtitleauthorother`, `\bibtitleauthorpatent`,
  `\bibtitleauthorprogram`.
- `common/characteristic.tex` — невидимый подсчёт (блок
  `\phantom{\printbibliography[heading=nobibheading, section=1, env=count*, ...]}`
  внутри `\begin{refsection}[bl-author, bl-registered]` + `\nocite{*}`, строки
  ~184–194) и фраза «Основные результаты…» (строки ~198–225).
- `common/setup.tex` — общие счётчики-переключатели с `\@ifundefined`-гардом
  (паттерн: `draft`, `bibliosel`, …).
- `Synopsis/setup.tex` — счётчик `bibgrouped` (0/1) с гардом;
  `Synopsis/content.tex` — три блока `\ifnum \value{bibgrouped}>0` (строки
  ~362, 371, 378) в ветке biblatex; ветка bibtex (строки ~330–334) не трогается
  (bibtex не умеет несколько библиографий).
- `Dissertation/references.tex` — ручной выбор макроса комментариями
  (строки ~6–11); `\insertbibliofull` активен.
- `Makefile` / `usercfg.mk` — переменная `BIBGROUPED` (комментарий `0=no;1=yes`);
  `latexmkrc` передаёт любое значение в преамбулу
  (`\newcounter{bibgrouped}\setcounter{bibgrouped}{N}`) — менять не нужно.
- `docs/template/Bibliography.md` — документация полей/`bibgrouped`/макросов
  (строки ~38, ~87–130, ~148–149).

## Модель данных (решение)

Новые поля записей `biblio/author.bib` (опциональные; запись без них просто не
попадает в новые группы):

| Поле | Значения | Смысл |
|---|---|---|
| `authorvakcat` | `K1` \| `K2` \| `K3` | категория издания в Перечне ВАК (текущая, по сост. на 2026) |
| `authorwl` | `1` \| `2` \| `3` \| `4` | уровень белого списка (БС) на момент публикации (БС существует с 20.10.2022; раньше — поле не ставится) |
| `authorrsci` | `true` | индексируется RSCI |

Журнал/конференция — из типа записи (`entrytype=article` /
`entrytype=inproceedings`), отдельное поле НЕ вводится.

Ключевые слова: `authorrsci` мапится в `biblioauthorrsci` (паттерн sourcemap);
`authorvakcat`/`authorwl` — напрямую в фильтрах по значению поля (маппинг не
нужен).

## Subtasks

### S1: Модель данных — поля, sourcemap, фильтры, счётчики + демо-разметка [done] (135e5fe)

**Code:** `biblio/biblatex.tex` — (1) в sourcemap после мапа `authorprogram`
(~строка 218) добавить мап `authorrsci` → `,biblioauthorrsci`; (2) после
существующих `\defbibfilter` (~строка 344) добавить 24 фильтра; (3) в блоке
счётчиков (~строки 482–560) добавить 24 пары `\newtotcounter` +
`\defbibenvironment`. `biblio/author.bib` — демо-разметка 9 существующих
записей новыми полями (таблица ниже).
**Tests:** `make synopsis` (biber) и `make dissertation` собираются чисто;
новые поля не ломают bibtex-сборку (`make synopsis USEBIBER=0` — `biblio/biblatex.tex`
в этом режиме не загружается, но проверить, что `author.bib` с новыми полями
не ломает bibtex8: неизвестные поля bibtex игнорирует).
**Docs:** none — документация в S5 (единым блоком, чтобы не дробить).

**Spec:**
- Фильтры (24), имена и условия:
  - по ВАК: `vakK1journal`/`vakK1conf` — `authorvakcat=K1 and entrytype=article` /
    `authorvakcat=K1 and entrytype=inproceedings`; аналогично `vakK2*`, `vakK3*`;
  - по белому списку: `wlK1journal`/`wlK1conf` — `authorwl=1 and entrytype=article` /
    `...inproceedings`; аналогично `wlK2*`, `wlK3*`, `wlK4*`;
  - `rscijournal`/`rsciconf` — `keyword=biblioauthorrsci and entrytype=article` /
    `...inproceedings`;
  - `scopusjournal`/`scopusconf` — `keyword=biblioauthorscopus and entrytype=article` /
    `...inproceedings`;
  - `wosjournal`/`wosconf` — `keyword=biblioauthorwos and entrytype=article` /
    `...inproceedings`;
  - `otherjournal`/`otherconf` — `keyword=biblioauthorother and entrytype=article` /
    `...inproceedings`;
  - объединение «хорошие журнальные» (правило 10/5 совета): `spbugoodjournal` —
    `(authorvakcat=K1 or authorvakcat=K2 or keyword=biblioauthorrsci or
    keyword=biblioauthorscopus or keyword=biblioauthorwos) and entrytype=article`;
  - все конференционные работы автора (для фразы «в тезисах докладов»):
    `spbiconf` — `keyword=biblioauthor and entrytype=inproceedings`
    (`biblioauthor` мапится на все записи `author.bib` sourcemap'ом,
    ~строки 223–226).
- Счётчики (24) — имена = `citeauthor` + имя фильтра, т.е.
  `citeauthorvakK1journal`, `citeauthorvakK1conf`, …, `citeauthorotherconf`,
  плюс `citespbugoodjournal` и `citespbuconf`; окружения `countauthorvakK1journal`
  и т.д. (паттерн: `count` + имя счётчика без `cite`), в том же
  `\makeatletter`-блоке.
- Демо-разметка 9 записей (данные — §8.2 плана issue 12, верифицировано
  2026-12-16; `authorvakcat` — текущая категория Перечня ВАК; `authorwl` —
  уровень БС на момент публикации; существующие поля `authorvak`/`authorscopus`/
  `authorwos` НЕ трогать — их аудит за рамками задачи):

  | Запись | Издание, год | authorvakcat | authorwl | authorrsci |
  |---|---|---|---|---|
  | `epelbaum2023multiple` | НТВИМО, 2023 | `K2` | `3` | `true` |
  | `azimov2021context` | НТВИМО, 2021 | `K2` | — (БС не существовал) | `true` |
  | `Shemetova2021` | PCS, 2021 | — (не в Перечне) | — | — (RSCI ✗) |
  | `Orachev2022` | JOSS, 2022 | — (межд.) | — | — |
  | `Azimov2019` | PCS, 2019 | — | — | — |
  | `азимов2021алгоритм` | НТВИМО, 2021 | `K2` | — | `true` |
  | `семен2014инструментальная` | MAIS, 2014 | `K1` | — | `true` |
  | `Shemetova2023` | TCS, 2023 | — (межд.) | — | — |
  | `бачище2025pereflex` | Труды ИСП РАН, 2025 | `K1` | `2` | `true` |

  Поля добавлять после существующих `author*`-полей записи, в том же стиле
  (`authorvakcat = {K2}` — с пробелами вокруг `=`, как соседние).
- Известные расхождения legacy-тегов с верифицированными данными §8.2
  (фиксация, правка НЕ входит в задачу — аудит старых полей отдельная задача):
  `Shemetova2021`/`Azimov2019` имеют `authorvak=true`, но PCS не входит в
  Перечень ВАК (проверено по снапшотам 2019/2021 и актуальному перечню);
  `Orachev2022` имеет `authorscopus=true`/`authorwos=true`, но JOSS не
  индексируется в Scopus/WoS (подтверждено редактором JOSS). Новые группы
  строятся только по новым полям, поэтому на них расхождения не влияют;
  группы Scopus/WoS (по старым ключевым словам) включают эти записи —
  ожидаемые числа ниже даны «по существующим тегам».
- Ожидаемое покрытие демо (для проверки в S2/S4): ВАК К1 — 2 (журн.), ВАК К2 —
  3 (журн.), ВАК К3 — 0, БС K2 — 1, БС K3 — 1, БС K1/K4 — 0, RSCI — 5 (журн.),
  Scopus — 6 (журн., по существующим тегам), WoS — 5 (журн., по существующим
  тегам), прочие — 0, `spbiconf` — 0, `spbugoodjournal` — 9 (все 9 записей:
  5 через ВАК К1/К2 ∪ RSCI, 4 через Scopus; все — `@article`).
  Конференционная ветка проверяется структурно — фильтры/подавление пустых
  групп; реальными конференционными записями наполнится в задаче разметки 42.

### S2: Макрос `\insertbiblioauthorgroupedspbu` + заголовки [done] (c7ba2d5)

**Code:** `biblio/biblatex.tex` — новый
`\newcommand*{\insertbiblioauthorgroupedspbu}` рядом с
`\insertbiblioauthorgrouped` (~строка 630). `common/newnames.tex` — новые
заголовки рядом с существующими (~строки 37–43): `\bibtitleauthorvakK1` =
«В изданиях Перечня ВАК, категория К1» (аналогично K2, K3),
`\bibtitleauthorwlK1` = «В изданиях белого списка, уровень 1 (К1)»
(аналогично K2–K4), `\bibtitleauthorrsci` = «В изданиях, индексируемых RSCI»,
`\bibtitlejournal` = «Журнальные:», `\bibtitleconf` = «Конференционные:».
`common/characteristic.tex` — расширение блока `\phantom{...}`
(~строки 184–194) строками невидимого подсчёта для 24 новых счётчиков
(см. Spec).
**Tests:** `make synopsis BIBGROUPED=1` (с временной проводкой, см. Spec)
собирает чисто; в PDF автореферата список автора — вложенные группы с верным
составом (по покрытию демо из S1); пустые группы (ВАК К3, БС K1/K4, прочие,
все «Конференционные») НЕ печатаются; нумерация сквозная (в автореферате — со
сброса в первой непустой группе). `make dissertation` собирается (макрос
определён, но не вызывается).
**Docs:** none — документация в S5.

**Spec:**
- Порядок групп: ВАК К1 → К2 → К3 → БС K1 → K2 → K3 → K4 → RSCI → Scopus →
  WoS → патенты → программы → прочие.
- Структура: макрос начинается с `\section*{\bibtitleauthor}` (как
  существующий); далее категория — ручной заголовок
  `\noindent\textbf{<заголовок>}\par` (НЕ через `title=` — она печаталась бы
  и у пустых групп); внутри — подразделы «Журнальные:» / «Конференционные:»
  через `\noindent\textit{...}\par`; сами списки —
  `\printbibliography[heading=nobibheading, section=0, filter=<имя>, resetnumbers=...]`.
  Патенты/программы — без разбивки по типу (один список под заголовком,
  подавление — по существующим счётчикам `citeauthorpatent`/`citeauthorprogram`).
- Подавление пустых групп — через счётчики S1: подраздел —
  `\ifnum \value{citeauthor<фильтр>}>0 ... \fi`; категория — сумма двух
  счётчиков подразделов, `\ifnum \value{citeauthor<кат>journal}+\value{citeauthor<кат>conf}>0 ... \fi`.
  Строки невидимого подсчёта для 24 новых счётчиков **коммитятся в S2** (в
  блок `\phantom{...}` в `common/characteristic.tex`, паттерн существующих
  строк: `env=count<имя>, filter=<имя>` / `keyword=...`) — они нужны самому
  макросу; S4 добавит только фразу.
- Нумерация: первый `\printbibliography` макроса —
  `\ifsynopsis` → `resetnumbers=true`, иначе `false` (паттерн
  `\insertbiblioauthorgrouped`); все последующие — `resetnumbers=false`.
  Краевой случай (первая группа пуста → вторая продолжает нумерацию
  предыдущего списка) — допустим, поведение как у существующего макроса.
- Временная проводка для проверки (НЕ коммитить): в `Synopsis/content.tex`
  заменить ВСЕ ТРИ вхождения `\insertbiblioauthorgrouped` (~строки 363, 372,
  379) на `\insertbiblioauthorgroupedspbu`, собрать `make synopsis
  BIBGROUPED=1`, проверить PDF, затем откатить (`git checkout --
  Synopsis/content.tex`). Постоянная проводка — S3.
- Проверить поведение `\printbibliography` на пустой фильтр (печатает ли
  заголовок): подавление строится на счётчиках независимо от этого, но
  зафиксировать наблюдение в отчёте (нужно для Design Notes upstream).

### S3: Переключатель `bibgrouped` (0/1/2) + проводка [done] (0b513dc)

**Code:** `common/setup.tex` — определение `bibgrouped` с `\@ifundefined`-гардом
(перенос из `Synopsis/setup.tex`, секция «Библиография», рядом с `bibliosel`);
`Synopsis/setup.tex` — удалить своё определение (теперь в `common/`);
`Synopsis/content.tex` — хелпер `\insertbiblioauthorselected` (3-_way выбор) +
замена трёх блоков `\ifnum \value{bibgrouped}>0` на `\insertbiblioauthorselected`;
`Dissertation/references.tex` — закомментированная строка
`%\insertbiblioauthorgroupedspbu` рядом с существующими вариантами;
`Makefile` + `usercfg.mk` — комментарий `BIBGROUPED`: `0=no;1=grouped (ВАК);2=grouped (СПбГУ)`.
**Tests:** `make synopsis` (BIBGROUPED не задан → 0, единый список),
`make synopsis BIBGROUPED=1` (ВАК-группы), `make synopsis BIBGROUPED=2`
(СПбГУ-группы) — все три собираются чисто и дают соответствующий список;
`make dissertation` собирается (счётчик определён, фраза — ВАК-вариант).
**Docs:** none — документация в S5.

**Spec:**
- Хелпер (определить в `Synopsis/content.tex` в ветке biblatex, перед
  `\ifnumgreater{\value{usefootcite}}`):
  ```latex
  % Выбор стиля списка работ автора по счётчику bibgrouped:
  % 0 --- единый список; 1 --- сгруппированный (ВАК-стиль);
  % 2 --- сгруппированный (стиль совета СПбГУ).
  \newcommand*{\insertbiblioauthorselected}{%
      \ifnum \value{bibgrouped}>1
          \insertbiblioauthorgroupedspbu
      \else
          \ifnum \value{bibgrouped}>0
              \insertbiblioauthorgrouped
          \else
              \insertbiblioauthor
          \fi
      \fi
  }
  ```
- Три блока в `Synopsis/content.tex` (строки ~362, 371, 378) заменяются на
  `\insertbiblioauthorselected` (общий код — один источник истины).
- `common/setup.tex`: определение с гардом, комментарий значений 0/1/2;
  `Synopsis/setup.tex` — блок `bibgrouped` удалить (гард в `common/` сработает
  первым; дублирование запрещено).
- `Dissertation/references.tex`: добавить строку
  `%\insertbiblioauthorgroupedspbu            % Подключаем Bib-базы: работы автора сгруппированные по категориям (стиль совета СПбГУ)`
  после строки с `\insertbiblioauthorgrouped`.
- `latexmkrc` менять НЕ нужно (передаёт любое значение).

### S4: Вариант фразы характеристики (стиль совета) [done] (4dd39d7)

**Code:** `common/characteristic.tex` — (1) в ветке biblatex фраза
«Основные результаты…» (~строки 198–225) оборачивается в
`\ifnum \value{bibgrouped}>1` — новый вариант (стиль совета) / `\else` —
существующий (без изменений); (2) in-code-документация полей/счётчиков
(закомментированный блок ~строки 261–287) дополняется новыми полями
(`authorvakcat`, `authorwl`, `authorrsci`) и новыми счётчиками.
**Tests:** `make synopsis BIBGROUPED=2` — фраза в PDF: «…в 9 печатных
изданиях, из которых 9 — журнальные публикации в изданиях категорий К1/К2
Перечня рецензируемых научных изданий или в изданиях, индексируемых RSCI,
Scopus или Web of Science.» (проверить число вручную: объединение ВАК К1/К2 ∪
RSCI ∪ Scopus ∪ WoS по 9 демо-записям, только `@article` — попадает все 9:
5 через ВАК К1/К2 ∪ RSCI, 4 через Scopus; тезисная часть не печатается,
`citespbuconf`=0); `make synopsis` (0) и `BIBGROUPED=1` — старая фраза
без изменений; `make dissertation` — старая фраза (bibgrouped=0 по умолчанию).
**Docs:** none — in-code-комментарии обновлены; `docs/template/` — в S5.

**Spec:**
- Новый вариант фразы (точная формулировка — на ревью; черновик):
  ```latex
  {\publications} Основные результаты по теме диссертации изложены в~\arabic{citeauthor}~печатных изданиях,
  из которых \arabic{citespbugoodjournal} --- журнальные публикации в изданиях категорий К1/К2 Перечня рецензируемых научных изданий или в изданиях, индексируемых RSCI, Scopus или Web of~Science%
  \ifnum \value{citespbuconf}>0
      , \arabic{citespbuconf} --- в~тезисах докладов.
  \else
      .
  \fi
  ```
  (фраза про патенты/программы — общая, остаётся после обоих вариантов, как
  сейчас; `citespbuconf` — все конференционные работы автора по типу записи,
  S1).
- Выбор варианта — `\ifnum \value{bibgrouped}>1` (счётчик гарантирован
  определён после S3 — `common/setup.tex`).
- Старый вариант — побайтово без изменений (только перенесён в `\else`).

### S5: Документация [done] (2650f69)

**Code:** `docs/template/Bibliography.md` — (1) секция полей (~строка 38):
добавить `authorvakcat`, `authorwl`, `authorrsci` с описанием значений;
(2) секция `bibgrouped` (~строки 87–93): значения 0/1/2 + пример
`\setcounter{bibgrouped}{2}`; (3) секция сгруппированного списка
(~строки 107–130): описать `\insertbiblioauthorgroupedspbu` (вложенная
структура, подавление пустых групп, порядок категорий); (4) секция заголовков
(~строки 148–149): новые `\bibtitle*`.
**Tests:** none — чистый markdown; проверить рендеринг и ссылки.
**Docs:** сам подзадача документация; проверить, что факты не дублируются с
in-code-комментариями (один источник истины: значения полей — в
`Bibliography.md`, in-code-комментарии в `characteristic.tex` — краткие).

**Spec:**
- Стиль — как у существующих секций (таблицы/списки, те же формулировки).
- Указать: новые поля опциональны; журнал/конференция — из типа записи;
  `authorvakcat` — текущая категория Перечня ВАК; `authorwl` — уровень БС на
  момент публикации (БС с 20.10.2022).
- Указать ограничение: bibtex-режим (`bibliosel=0`) новые инструменты не
  поддерживает (как и существующий `\insertbiblioauthorgrouped`).

### S6: Полная матрица + финальный QA [done] (24c9030)

**Code:** по результатам `make examples` — правки при обнаруженных проблемах
(если нет — без кодовых изменений).
**Tests:** `make examples` (3 движка × 2 бэкенда × draft on/off + презентация)
— все сборки зелёные, без ошибок и undefined references.
**Docs:** none — план помечается done.

**Spec:**
- Запустить `make examples` (это качество-гейт для изменений слоя шаблона).
- Известный pre-existing дефект (проверено на чистом MAIN `10696be`,
  введён коммитом `3437949`): запись `азимов2021алгоритм` в
  `biblio/author.bib` имеет ДВА поля `author`; bibtex8 завершается с кодом 1
  (warning «I'm ignoring азимов2021алгоритм's extra "author" field»), latexmk
  трактует ненулевой код как ошибку → все bibtex-сборки (`make synopsis
  USEBIBER=0`, bibtex-половина `make examples`) красные на базлайне. Правка в
  рамках S6: удалить второе (латиницей) поле `author` — нейтрально по выводу
  (и bibtex8, и biber сохраняют первое поле), устраняет warning.
- Финальный QA: (1) `git log MAIN..HEAD` — ровно по коммиту на подзадачу,
  формат `feat(6-S<n>)`/`docs(6-S<n>)`; (2) `git log MAIN..HEAD --format=%B |
  grep -cE '^(Fixes|Closes) #[0-9]+$'` = 0 до последнего коммита; (3) в
  коммите этой подзадачи standalone-строка `Closes #6` (если подзадача без
  кодовых изменений — в коммите «mark S6 done in plan»); (4) `python3
  scripts/sync_plan_comment.py 6 --check` = 0.
- Коммит этой подзадачи несёт `Closes #6`.

## Design Notes (discovered during implementation)

### Ограничение `\defbibfilter` (S1)

Условия `\defbibfilter` разбираются ограниченным парсером (biblatex.sty,
`\defbibfilter`/`\blx@defbibfilter@ii`): распознаются ТОЛЬКО тесты
`segment`, `type`, `subtype`, `keyword`, `category` — любой другой токен
даёт `\blx@err@filter`. Произвольные поля (`authorvakcat=K1`) и даже
`entrytype=article` (правильный токен — `type=article`) в условиях фильтров
НЕ поддерживаются. Поэтому реализация S1 следует установленному паттерну
кодовой базы: sourcemap выводит производные ключевые слова
(`biblioauthorvakK1journal` и т.д., 23 мапа), фильтры тестируют ключевые
слова. Имена фильтров/счётчиков — как в плане (совместимо с S2/S4).
Семантика `final=true` в шагах sourcemap (проверено по исходникам biber,
`Biber/Input/file/bibtex.pm`): прерывает мап при НЕСОВПАДЕНИИ шага; при
совпадении обработка продолжается. `match` — case-sensitive (есть отдельный
`matchi`), значения полей — заглавные (`K1`/`K2`/`K3`).

### Pre-existing bibtex-сбой (найден при верификации S1)

- Симптом: `make synopsis USEBIBER=0` падает: bibtex8 exit 1 (Perl 256) из-за
  warning «I'm ignoring азимов2021алгоритм's extra "author" field»; latexmk
  трактует ненулевой код как ошибку.
- Корень: коммит `3437949` (MAIN, 2026-12-15) добавил второе поле `author`
  (латиницей) в запись `азимов2021алгоритм`; bibtex8 сохраняет первое поле и
  предупреждает о дубликате.
- Влияние: bibtex-половина матрицы `make examples` красная на базлайне —
  блокирует гейт S6.
- Решение: удалить дублирующее поле в S6 (нейтрально по выводу).

### Pre-existing bibtex-сбой №2: неопределённые макросы месяцев (найден при верификации S6)

- Симптом: после устранения сбоя №1 (дублирующее поле `author`) `make
  synopsis USEBIBER=0` всё ещё падал: xelatex `Undefined control sequence`
  на `\bbljan` в `synopsis.bbl` (строка `\newblock 2021. --- \bbljan{}. ---`).
- Корень: bst `utf8gost71u.bst` (и все родственные в `BibTeX-Styles/`) для
  поля `month` выводит в .bbl макросы `\bbljan{}`…`\bbldec{}`
  (`MACRO {jan} {"\bbljan{}"}` и т.д.), которые должны быть определены в
  преамбуле; в истории репозитория они не определялись ни в одном .tex/.sty
  (проверено `git log -S 'bbljan'`). Сбой был скрыт сбоем №1: bibtex8
  завершался с кодом 1 на дубликате `author` до того, как xelatex доходил до
  .bbl. Записи с полем `month` в `author.bib` появились в `e334b12`
  (2026-03-03, MAIN).
- Влияние: любая bibtex-сборка документа, база которого содержит запись с
  `month`, красная (synopsis/dissertation/presentation).
- Решение (S6, `24c9030`): 12 макросов `\bbl*` определены в
  `biblio/predefined.tex` (bibtex-преамбула, общая для всех трёх
  документов, рядом с настройками bst). Значения — standalone-формы месяцев
  русского локаля biblatex (russian.lbx, строки `january`–`december`: янв.,
  февр., март, апр., май, июнь, июль, авг., сент., окт., нояб., дек.) с
  заглавной буквой — как в выводе biblatex, где месяц без дня следует за
  `\newblock` и капитализируется («Янв.», «Дек.», «Авг.» — сверено с PDF
  biber-сборки). У локаля ДВЕ формы: `january`–`december` (standalone,
  именительный: март, май, июнь, июль) и `datejanuary`–`datedecember`
  (датная, родительный: марта, мая, июня, июля — для «15 мая»); при выводе
  месяца без дня biblatex использует standalone-формы. Точки в значениях
  НЕТ: bibtex `add.period$` добавляет точку после литерального текста
  `\bbljan{}` (текст оканчивается на `}`, собственная точка макроса была бы
  лишней — «Янв..»).
- Ревью-правка (после матрицы): `\bbljun`/`\bbljul` изначально были «Июн»/
  «Июл» — сокращения, отсутствующие в локале (локаль не сокращает июнь/
  июль); заменены на «Июнь»/«Июль» для полного совпадения бibtex- и
  biber-рендеринга (демо-данные jun/jul не содержат, расхождение было
  латентным).

### `\ifnum` не поддерживает арифметику в этой версии TeX (S2)

- Симптом: условие вида `\ifnum \value{A}+\value{B}>0` (из Spec S2) падает:
  `LaTeX Error: Missing = inserted for \ifnum` на токене `+`.
- Корень: это СТАНДАРТНОЕ поведение TeX (не особенность TeX Live 2025/Debian):
  операнды `\ifnum` — одиночные числа или регистры, арифметические выражения
  в условии НЕ поддерживаются ни в одном движке (проверено: `\ifnum 2+3>0`,
  `\ifnum \count0+\count1>0`, `\ifnum \value{A}+\value{B}>0` — все падают с
  `Missing = inserted for \ifnum`; `\ifnum 5>0` — работает). Арифметика в TeX
  выполняется через `\advance`/присваивание регистру.
- Обход (реализовано в S2): сумма двух счётчиков категории считается в
  счётчик-временку `\spbuCatSumCnt` через `\advance` (стандартный, переносимый
  механизм, работает и в «битом», и в нормальном TeX):
  `\spbuCatSumCnt=\value{A}\relax \advance\spbuCatSumCnt by \value{B}\relax
  \ifnum \spbuCatSumCnt>0 ... \fi`.
- Влияние на S4/S6: любая арифметика в `\ifnum` в новых фразах/проверках
  должна идти через `\advance` в регистр, а не прямо в условии.

### Имена макросов заголовков: цифры в имени невозможны (S2)

- Симптом: `\newcommand{\bibtitleauthorvakK1}{...}` падает:
  `LaTeX Error: Missing \begin{document}` — имя управляющей последовательности
  состоит только из букв, цифра `1` обрывает имя (`\bibtitleauthorvakK` +
  лишний токен `1`, печатаемый в преамбуле).
- Решение: категория К1/К2/К3/К4 кодируется римскими цифрами в имени макроса:
  `\bibtitleauthorvakKI`/`KII`/`KIII`, `\bibtitleauthorwlKI`/`KII`/`KIII`/`KIV`
  (текст заголовка по-прежнему с арабскими цифрами: «категория К1»). Имена
  фильтров/счётчиков (`vakK1journal`, `citeauthorvakK1journal`) цифры НЕ
  содержат в имени управляющей последовательности (это строковые аргументы) —
  они остались как в плане.

### Нумерация — фиксированная на запись, а не сквозная по списку (S2)

- Наблюдение (проверено по PDF, `defernumbers=true`): каждая запись получает
  номер при ПЕРВОМ выводе (в порядке команд `\printbibliography` макроса) и
  СОХРАНЯЕТ его во всех последующих группах, где она повторяется. Это поведение
  СУЩЕСТВУЮЩЕГО `\insertbiblioauthorgrouped` (его группа Scopus печатает записи
  с номерами 1, 3, 8, 4, 5, 9 — их фиксированные номера, а не свежая 1–6).
- Следствие: «ожидаемый состав» S2 со сквозной нумерацией 1–23 неверен —
  нумерация не сквозная по позициям списка, а фиксированная на запись.
  Структура (группы, состав, подавление пустых) — верна и совпадает с
  существующим макросом («как у существующего» — цель достигнута).
- Демо-нумерация: семен2014=1, бачище2025=2, epelbaum=3, azimov2021context=4,
  азимов2021алгоритм=5, Shemetova2021=6, Orachev2022=7, Azimov2019=8,
  Shemetova2023=9.

### `\printbibliography` на пустой фильтр ничего не печатает (S2)

- Наблюдение (проверено по PDF с зондом `\typeout`):
  `\printbibliography[heading=pubsubgroup, section=0, filter=<пустой>, title=X]`
  при 0 совпадающих записях печатает НИЧЕГО — ни заголовок/`title`, ни список.
- Значение: подавление пустых групп в макросе строится на счётчиках, потому что
  РУЧНЫЕ заголовки категории (`\noindent\textbf{...}\par`) и подраздела
  (`\noindent\textit{...}\par`) независимы от `\printbibliography` и печатались
  бы и у пустых групп; сам `\printbibliography` пустую группу не печатает.

### `%` в конце строк новой фразы (S4)

- Черновик фразы в Spec S4 показывал внутренний
  `\ifnum \value{citespbuconf}>0` без `%` в конце строк. Без `%` после `>0`
  и `\else` перенос строки в горизонтальном режиме становится пробелом, и
  печатается лишний пробел перед запятой/точкой («Science , 9 --- ...» /
  «Science .»).
- Реализация: применено стандартное для кодовой базы подавление переноса
  (`%` после условия, `\else` и `\fi`, за которым идёт продолжающийся текст);
  видимая формулировка совпадает с черновиком побуквенно. Старый вариант
  перенесён в `\else` побайтово (только переотступлен на уровень вложенности).
