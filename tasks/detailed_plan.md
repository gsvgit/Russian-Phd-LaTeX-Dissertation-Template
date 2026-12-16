# Detailed Plan — Issue 13: Реструктуризация документации

## Context

- **Task:** разделить документацию на два слоя — техническую документацию
  шаблона и рабочие документы по разрабатываемой диссертации; превратить
  корневой README в тонкую точку входа в диссертацию.
- **Deliverables:**
  - `docs/template/` — техническая документация шаблона: `README.md`,
    `Installation.md`, `Bibliography.md`, `github.md`, `Links.md`, `Documents/`;
  - `docs/dissertation/` — `AUTHOR.md`, `publications.md`, `REGULATORY_DOCS.md`;
  - корневой `README.md` — тонкая точка входа в диссертацию (русский);
  - обновлённые инструкции: `AGENTS.md`, скиллы `documentation`/`reusing`/
    `planning`, `.gitattributes`.
- **Решения (согласованы с пользователем, см. issue #13):**
  - структура: `docs/template/` + `docs/dissertation/` (единый корень `docs/`);
  - `Readme/` расплющена в `docs/template/` (папка исчезает);
  - корневой README — на русском;
  - все перемещения — через `git mv` (сохранение истории).
- **Вне scope:** `CONTRIBUTING.md`, CI, Makefile, `.tex`-исходники (ссылок на
  перемещаемые файлы нет); архивные планы задач; иллюстративный git-diff внутри
  `github.md`; устаревший путь `phd/Synopsis_content.tex` в
  `docs/dissertation/publications.md` (это данные в /tmp, не репозиторий).
- **Оговорка про upstream:** в upstream-шаблоне `README.md`, `Readme/`,
  `Documents/` лежат в корне; будущие синхронизации могут конфликтовать на
  этих файлах — раскладка форка приоритетна (зафиксировать в AGENTS.md).

## Reuse (reusing skill)

- Новых макросов, фигур, библиографических записей нет.
- Meta-docs: обновляются существующие секции на месте (`AGENTS.md`, скиллы),
  новых страниц нет; корневой README переписывается на месте — только
  навигация, факты берутся из `common/data.tex` и Makefile (без дублирования).
- Содержимое шаблонного README сохраняется без изменений (правятся только
  ссылки) — переписывать техническую документацию шаблона не нужно.

## Subtasks

### S1: Move the template documentation to docs/template/ [done] (2939dbe)

**Code:**
- `git mv README.md docs/template/README.md`
- `git mv Documents docs/template/Documents`
- `git mv Readme/Installation.md docs/template/Installation.md`,
  `git mv Readme/Bibliography.md docs/template/Bibliography.md`,
  `git mv Readme/github.md docs/template/github.md`,
  `git mv Readme/Links.md docs/template/Links.md` (папка `Readme/` исчезает)
- `docs/template/README.md` — поправить относительные ссылки (см. Spec)
- `.gitattributes` — `Documents/* linguist-documentation` →
  `docs/template/Documents/* linguist-documentation`
- `tasks/detailed_plan.md` — заменить этим планом (план issue #5 уже
  заархивирован как `tasks/task5_detailed_plan.archived.md` через `git mv`)

**Tests:** none — чистая документация, LaTeX не затрагивается.

**Docs:** сама подзадача и есть изменение документации.

**Spec:**
- Создать `docs/template/`; перенести файлы через `git mv` (история
  сохраняется).
- В `docs/template/README.md` поправить относительные ссылки:
  - `Readme/Installation.md` → `Installation.md`
  - `Readme/github.md` → `github.md`
  - `Readme/Bibliography.md` → `Bibliography.md`
  - `Readme/Links.md` → `Links.md`
  - `CONTRIBUTING.md` → `../../CONTRIBUTING.md`
  - ссылки на `Documents/...` — без изменений (папка переехала вместе с README)
- В разделе «Структура» `docs/template/README.md`: удалить строку про
  `REGULATORY_DOCS.md` (не файл шаблона) и добавить строку: «Рабочие документы
  по диссертации — в `[../dissertation/](../dissertation/)`».
- В разделе «Дополнительная полезная информация»: удалить строку про
  `AUTHOR.md` (документ по диссертации, не по шаблону).
- Содержимое шаблонной документации (особенности, структура, благодарности,
  лицензия) не менять — только ссылки.
- В коммите S1 отметить в этом плане S1 как `[done]` с хэшем коммита.

### S2: Move the dissertation documents to docs/dissertation/ [done] (f8f190e)

**Code:**
- `git mv AUTHOR.md docs/dissertation/AUTHOR.md`
- `git mv publications.md docs/dissertation/publications.md`
- `git mv REGULATORY_DOCS.md docs/dissertation/REGULATORY_DOCS.md`
- поправить относительные ссылки в трёх файлах (см. Spec)

**Tests:** none — чистая документация, LaTeX не затрагивается.

**Docs:** сама подзадача и есть изменение документации.

**Spec:**
- `docs/dissertation/AUTHOR.md`:
  - `biblio/author.bib` → `../../biblio/author.bib` (ссылка + inline-код)
  - `common/data.tex` → `../../common/data.tex`
  - `Synopsis/content.tex` → `../../Synopsis/content.tex`
  - `common/characteristic.tex` → `../../common/characteristic.tex`
  - `common/concl.tex` → `../../common/concl.tex`
  - `REGULATORY_DOCS.md` — без изменений (та же папка)
- `docs/dissertation/REGULATORY_DOCS.md`:
  - раздел «Связанные документы»: `README.md` → `../../README.md`,
    `AGENTS.md` → `../../AGENTS.md`, `CONTRIBUTING.md` → `../../CONTRIBUTING.md`,
    `Documents/` → `../template/Documents/`; `AUTHOR.md` — без изменений
  - inline-ссылка `Documents/GOST R 7.0.11-2011.pdf` →
    `../template/Documents/GOST R 7.0.11-2011.pdf`
- `docs/dissertation/publications.md`:
  - `Readme/Bibliography.md` → `../template/Bibliography.md`
  - `biblio/author.bib` → `../../biblio/author.bib` (inline-код)
  - `biblio/check-bib-dupes-and-usage.py` →
    `../../biblio/check-bib-dupes-and-usage.py`
  - `phd/Synopsis_content.tex` — без изменений (вне scope)
- Содержимое документов не менять — только пути.

### S3: New root README.md — thin entry point to the dissertation [done] (dadb4bd)

**Code:** `README.md` — переписать (русский), только навигация.

**Tests:** none — чистая документация, LaTeX не затрагивается.

**Docs:** сама подзадача и есть изменение документации.

**Spec:**
- Факты (источник истины: `common/data.tex`): название — «Анализ графов с
  использованием формальных языков в качестве ограничений на пути», автор —
  Григорьев Семён Вячеславович, степень — доктора физико-математических наук,
  специальность 2.3.5, организация — СПбГУ.
- Структура нового README:
  1. Заголовок + одна строка: рабочий черновик докторской диссертации,
     построен на Russian-Phd-LaTeX-Dissertation-Template (ГОСТ Р 7.0.11-2011).
  2. «Содержание» — `Dissertation/` (введение, части 1–8, заключение),
     `Synopsis/`, `Presentation/`; общие данные — `common/data.tex`.
  3. «Сборка» — `make` (цели: `make`, `make dissertation`, `make synopsis`,
     `make presentation`, `make draft`); детали → `docs/template/Installation.md`.
  4. «Рабочие документы по диссертации» — `docs/dissertation/AUTHOR.md`
     (автор: публикации, проекты, профили в агрегаторах),
     `docs/dissertation/publications.md` (верифицированный список публикаций),
     `docs/dissertation/REGULATORY_DOCS.md` (нормативные документы СПбГУ для
     защиты).
  5. «Документация шаблона» — `docs/template/` (README, установка,
     библиография, ссылки, ГОСТ).
  6. «Вклад и лицензия» — `CONTRIBUTING.md`, `AGENTS.md` (для агентов);
     лицензия шаблона CC BY 4.0 (подробности в `docs/template/README.md`),
     содержательная часть принадлежит автору.
- Без дублирования фактов: только навигация и однострочные описания; детали —
  в связанных файлах.

### S4: Update AGENTS.md [done] (768e707)

**Code:** `AGENTS.md` — обновить секции (см. Spec).

**Tests:** none — чистая документация, LaTeX не затрагивается.

**Docs:** сама подзадача и есть изменение документации.

**Spec:**
- «Start here»:
  - `README.md` — описание: тонкая точка входа в диссертацию (что это за
    репозиторий, где содержимое, ссылки на рабочие документы и документацию
    шаблона);
  - `Readme/Installation.md` → `docs/template/Installation.md`;
  - `Readme/Bibliography.md` → `docs/template/Bibliography.md`.
- «References»:
  - `README.md` — обновить описание (точка входа в диссертацию);
  - добавить `docs/template/README.md` — техническая документация шаблона
    (особенности, структура, файлы сборки, лицензия);
  - `AUTHOR.md` → `docs/dissertation/AUTHOR.md`;
  - `REGULATORY_DOCS.md` → `docs/dissertation/REGULATORY_DOCS.md`;
  - добавить `docs/dissertation/publications.md` — верифицированный список
    публикаций (рабочий документ);
  - `Readme/Installation.md` → `docs/template/Installation.md`;
  - `Readme/Bibliography.md` → `docs/template/Bibliography.md`;
  - `Readme/Links.md` → `docs/template/Links.md`;
  - `Documents/` → `docs/template/Documents/`.
- «Document layout»:
  - абзац про `AUTHOR.md` → `docs/dissertation/AUTHOR.md`;
  - добавить абзац про дерево `docs/`: `docs/template/` — техническая
    документация шаблона; `docs/dissertation/` — рабочие документы по
    разрабатываемой диссертации.
- «Standing design decisions»: добавить решение «Documentation layout»:
  - решение: `docs/template/` — техническая документация шаблона (README,
    Installation, Bibliography, github, Links, Documents/);
    `docs/dissertation/` — рабочие документы по разрабатываемой диссертации
    (AUTHOR.md, publications.md, REGULATORY_DOCS.md); корневой `README.md` —
    тонкая точка входа в диссертацию.
  - why: разделение слоёв «шаблон/диссертация» в документации зеркалит
    разделение слоёв в коде; upstream-шаблон хранит эти файлы в корне, поэтому
    будущие синхронизации с upstream могут конфликтовать на перемещённых
    файлах — раскладка форка приоритетна.

### S5: Update the skills (documentation, reusing, planning) [done] (2ee9779)

**Code:**
- `.opencode/skills/documentation/SKILL.md`
- `.opencode/skills/reusing/SKILL.md`
- `.opencode/skills/planning/SKILL.md`

**Tests:** none — чистая документация, LaTeX не затрагивается.

**Docs:** сама подзадача и есть изменение документации.

**Spec:**
- `documentation/SKILL.md`:
  - определение meta-docs: `Readme/*.md` → `docs/template/*.md`;
  - строка таблицы «Build-system change»: `Readme/Installation.md` →
    `docs/template/Installation.md`.
- `reusing/SKILL.md`: пункт чек-листа «Meta-docs»: `Readme/` →
  `docs/template/`.
- `planning/SKILL.md`: пункт «Docs»: `Readme/` → `docs/template/`.
- Логику скиллов не менять — только пути.

### S6: Final QA [done] (4239b10)

**Code:** нет (правки, если проверки найдут проблемы).

**Tests:**
- Относительные markdown-ссылки: все относительные ссылки во всех `.md`-файлах
  резолвятся в существующие файлы (скрипт-чекер).
- Устаревшие пути: grep — допустимы только в `tasks/task4_detailed_plan.archived.md`,
  `tasks/task5_detailed_plan.archived.md` и в иллюстративном git-diff внутри
  `docs/template/github.md`.
- `make` собирается чисто (все три документа), без ошибок и undefined
  references.

**Docs:** none — верификация.

**Spec:**
- Написать и прогнать link-чекер (python3): разобрать ссылки вида
  `[text](path)` во всех `.md`-файлах (исключая http/https/mailto/якоря),
  резолвить относительно каталога файла, проверить существование.
- Grep устаревших путей: `Readme/`, корневой `Documents/` (вне
  `docs/template/`), `AUTHOR.md`/`REGULATORY_DOCS.md`/`publications.md` без
  префикса `docs/dissertation/`.
- Полная сборка `make`; проверить логи на ошибки и undefined references.
- Найденные проблемы исправить в рамках этой подзадачи.
- В сообщение коммита включить standalone-строку `Closes #13`.
