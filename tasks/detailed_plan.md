# Detailed Plan — Issue 16: Quality gates: выбранная конфигурация + `make check`, CI green on push; знания по TeX в `docs/tex/`

## Context

- **Task:** issue 16. Зависимостей нет (task 7 смержен, main = `3f8b3a1`).
- **Deliverable:** двухфазный гейт (локально: выбранная конфигурация + чистый
  лог + `make check`; CI: зелёный после push), конвенция кавычек `<<`/`>>`,
  инвариант символов + разовая очистка, таргет `make check`, база знаний
  `docs/tex/`, тонкий скилл `tex`, согласование docs/skills/CI.
- **Scope (решения пользователя, зафиксированы в issue-комментариях
  [USER GUIDANCE] и в Design Notes ниже):**
  1. Диссертация — не шаблон: гейт = выбранная конфигурация (xelatex + biber,
     `FONTFAMILY=2`), а не полная матрица. `make examples` из гейта исключена.
  2. Максимальный контроль стандартными средствами: `make check` (детектор
     символов, целостность библиографии, `\todo`, идемпотентность indent).
  3. Никаких юникодных спецсимволов в `.tex`: только ASCII + кириллица
     (U+0400–U+04FF); остальное — TeX-командами. Кириллица остаётся UTF-8
     (не перекодировать).
  4. Кавычки: `<<` … `>>` в источнике → «…» в PDF (активные символы,
     «самолечящееся» определение).
  5. Знания по TeX: директория `docs/tex/` (README-индекс + файлы по темам);
     скилл — только тонкая ссылка (Main Principles: single source of truth).
  6. После push CI обязан быть зелёным; красный CI = BLOCKED, обязан быть
     исправлен.

## Reuse analysis (скилл `reusing`)

- Паттерн check-скрипта: переиспользуем структуру
  `biblio/check-bib-dupes-and-usage.py` (Python 3 stdlib, exit codes,
  `file:line`-отчёты) для `scripts/check-tex-chars.py`.
- Makefile: существующего `check`-таргета нет — добавляем (агрегатор).
- Внешние пакеты для `<<`→«: стандартного пакета с синтаксисом `<<`/`>>` нет
  (guillermots/textcomp дают команды `\guillemotleft`/`\guillemotright` —
  используем внутри определения; textcomp в ядре LaTeX с 2020,
  `\usepackage` не нужен). Механизм активных символов — catcode-идиома на
  ~10 строк; ничего подходящего не найдено, решение зафиксировано здесь.
- Meta-docs: обновляем существующие секции (`AGENTS.md`: принципы /
  References / таблица Skills / Documentation layout; `CONTRIBUTING.md`:
  «Сложные правки»; PR-шаблон: чекбокс) — без новых страниц.
- Скиллы: переписываем существующий `quality-gates`; новый тонкий `tex`;
  правки-указатели в `subtask-loop`, `workflow-management`, `git-workflow`.

## Subtasks

### S1: Bootstrap: архив плана task 7, коммит детального плана [done] (147e79a)

**Code:** none (task management).
**Tests:** none — no .tex/Makefile changes.
**Docs:** `tasks/detailed_plan.md` (этот план), `tasks/task7_detailed_plan.archived.md` (архив).

**Spec:**
1. Восстановить план task 7 из HEAD:
   `git show HEAD:tasks/detailed_plan.md > tasks/task7_detailed_plan.archived.md`
   (рабочее дерево `tasks/detailed_plan.md` уже содержит план этой задачи —
   записан родителем до S1).
2. Коммит ТОЛЬКО этих двух файлов (явный `git add tasks/detailed_plan.md
   tasks/task7_detailed_plan.archived.md`; untracked
   `tasks/task4_detailed_plan.archived.md` — чужая работа, не трогать):
   `docs(16-S1): archive task 7 plan, add detailed plan for issue 16`.
3. Mark-done S1 в плане + `python3 scripts/sync_plan_comment.py 16` +
   mark-done коммит.

### S2: База знаний `docs/tex/` (README + typography.md) [done] (301823f)

**Code:** `docs/tex/README.md` (новый), `docs/tex/typography.md` (новый).
**Tests:** none — pure docs, no .tex changes.
**Docs:** это и есть docs-артефакт.

**Spec:**
- `docs/tex/README.md` — тонкий индекс (паттерн: корневой `README.md`,
  `docs/dissertation/AUTHOR.md`): что за директория (знания о работе с TeX в
  этом проекте: как правильно писать `.tex`-контент), список тем
  (`typography.md`), как добавлять новые темы (один файл на тему + ссылка из
  индекса), указатели: enforcement = `make check`, семантика гейта = скилл
  `quality-gates`, файловый стиль = `CONTRIBUTING.md`.
- `docs/tex/typography.md` — single source of truth «как писать русский текст
  в `.tex`»:
  1. **Кавычки.** Двойные: `<<` … `>>` в источнике → «…» в PDF. Механизм —
     активные `<`/`>` в `common/newnames.tex` (самолечение: одиночный `<`/`>`
     → `\textless`/`\textgreater`; сам механизм — код, его source of truth —
     `common/newnames.tex`, здесь правило + rationale). Запрещены: юникодные
     «» (U+00AB/U+00BB — нарушают инвариант символов), лапки “”‘’, прямые `"`.
     Вложенные кавычки („…") в корпусе не используются — правило добавим,
     когда понадобится (кандидат: `` `' `` … `''`).
  2. **Тире.** `---` (русское тире, с пробелами: `слово --- слово`), `--`
     (диапазоны: `стр.~10--15`), `-` (только дефис). Сырые `—`/`–` запрещены.
  3. **Пробелы.** Нет пробела перед `, . ; : ! ?`; `~` перед ссылками на
     страницы и после сокращений с точкой (`стр.~10`, `см.~[1]`).
  4. **Инвариант символов.** В `.tex` — только ASCII + кириллица
     (U+0400–U+04FF); любой другой символ — TeX-командой. Rationale:
     устойчивость к перекодированию, независимость от движка, чистые диффы.
     `.bib` вне правила (библиографические данные, biber).
  5. **Таблица соответствий** (символ → TeX): `—`→`---`, `–`→`--`,
     `«`→`<<`, `»`→`>>`, `“`→`<<`, `”`→`>>`, `‘`→`<<` (или по контексту),
     `’`→`>>` / апостроф `'` (по контексту), `№`→`\textnumero`,
     `™`→`\texttrademark`, `→`→`\ensuremath{\rightarrow}`,
     `ä ö ü ß Ä Ö Ü`→`\{a} \{o} \{u} \ss \{A} \{O} \{U}`,
     `­` (soft hyphen)→удалить.
  6. **Активные `<`/`>`: что безопасно, что требует осторожности.** Матемод,
     verbatim/listings, сравнения `\ifnum` — безопасны (catcode-независимо);
     tabular-колонки `>{...}` и pgf/TikZ-ключи с `<`/`>` — требуют
     catcode-безопасных определений (см. S3).
- Стиль: 4-space indent, LF, UTF-8, финальный newline (`CONTRIBUTING.md`).
- Коммит: `docs(16-S2): add docs/tex/ knowledge base (typography rules)`.
- Mark-done S2 + sync.

### S3: Конвенция кавычек `<<`/`>>` — нативная конвертация движка [done] (cc3d185)

**Решение (пользователь):** полагаться на нативную конвертацию движка
xelatex `<<`→« (U+00AB) / `>>`→» (U+00BB) в обычном тексте. Механизм
активных символов и catcode-правки не нужны.

**История:** первая реализация S3 (коммит `a4cbcbb`) добавила механизм
«самолечящихся активных `<`/`>`» в `common/newnames.tex` + 4 catcode-правки
(`common/styles.tex`, `Synopsis/content.tex`, `Synopsis/title.tex`,
`Dissertation/appendix.tex`). По решению пользователя механизм откатан:
движок уже делает конвертацию, явный код лишь добавлял catcode-риски.

**Code (откат):**
- `common/newnames.tex`, `common/styles.tex`, `Synopsis/content.tex`,
  `Synopsis/title.tex`, `Dissertation/appendix.tex` — восстановить состояние
  до S3: `git checkout 8b1df80 -- <файлы>`.
- `docs/tex/typography.md` — восстановить до S3, затем переписать описание
  механизма (разделы «Кавычки» и «Активные `<`/`>`») под нативное поведение
  движка.

**Tests:** `make` (все три документа) собирается чисто; `pdftotext`: строки с
`<<...>>` рендерятся как «...» (через движок); TikZ-фигура автореферата
собирается.

**Spec:**
1. Откатить 5 кодовых файлов: `git checkout 8b1df80 -- common/newnames.tex
   common/styles.tex Synopsis/content.tex Synopsis/title.tex
   Dissertation/appendix.tex`.
2. `docs/tex/typography.md`: восстановить до S3 (`git checkout 8b1df80 --
   docs/tex/typography.md`), затем:
   - Раздел «Кавычки»: механизм = нативная конвертация движка xelatex
     (`<<`→« U+00AB, `>>`→» U+00BB в обычном тексте; одиночные `<`/`>` не
     меняются; verbatim/listings читают источник как есть). Запрещены:
     юникодные «» (нарушают инвариант символов), кавычки “”‘’, прямые `"`.
     Примечание: поведение зависит от движка; выбранная конфигурация — xelatex.
   - Раздел «Активные `<`/`>`» (бывш. §6): переписать как «Нативная
     обработка `<`/`>` движком»: пары `<<`/`>>` → «» в обычном тексте;
     одиночные `<`/`>` не трогаются; verbatim/listings/матемод — как есть.
     Catcode-проблем нет (активных символов нет).
3. Собрать все три документа; проверить кавычки (pdftotext) и TikZ-фигуру.
- Коммит: `revert(16-S3): drop active-char quote mechanism; rely on engine-native <<>>→«»`.
- Mark-done S3 (обновить хэш на коммит отката) + sync.

### S4: Разовая очистка 51 спецсимвола [done] (c57d54e)

**Code:** `.tex`-файлы с не-ASCII не-кириллическими символами (51 символ,
полный список ниже) — замена по таблице `docs/tex/typography.md`.
**Tests:** `make` (все три документа) собирается чисто; `pdftotext`-diff
до/после — вывод идентичен (кавычки рендерятся «» и до, и после).
**Docs:** none.

**Spec:**
1. Базовая линия: собрать все три документа, сохранить `pdftotext`-вывод
   (напр., `/tmp/opencode/before-<doc>.txt`).
2. Найти все вхождения:
   `rg -nP '[^\x00-\x7F\x{0400}-\x{04FF}]' --glob '*.tex' .`
   (51 символ: `—`×10, `«`×10, `»`×10, `’`×7, `→`×1, `™`×1, `№`×1, `”`×1,
   `“`×1, `‘`×1, `ü ö ä ß Ü Ö Ä`×7, `­`×1).
3. Заменить по таблице: `—`→`---`, `«`→`<<`, `»`→`>>`, `“`→`<<`, `”`→`>>`,
   `‘`→по контексту (`<<` или `'`), `’`→по контексту (`>>` или апостроф `'` в
   иностранных словах), `№`→`\textnumero`, `→`→`\ensuremath{\rightarrow}`,
   `™`→`\texttrademark`, умляуты→`\{a}`-стиль/`\ss`, `­`→удалить. Каждое
   вхождение `‘`/`’` инспектировать по контексту.
4. Проверить: тот же `rg` → 0 совпадений; `make` чисто; `pdftotext`-diff
   пуст.
- Коммит: `refactor(16-S4): replace 51 raw special characters with TeX equivalents`.
- Mark-done S4 + sync.

### S5: `make check` + `scripts/check-tex-chars.py` [done] (fb85d4a)

**Code:** `scripts/check-tex-chars.py` (новый), `Makefile` (новый таргет
`check`).
**Tests:** `make check` зелёный (после S4); негативный тест: временно
добавить `—` в любой `.tex` → `make check` красный с `file:line:char` →
откатить → зелёный.
**Docs:** none (правило — в `docs/tex/typography.md`; гейт — в скилле
`quality-gates`, S6).

**Spec:**
1. `scripts/check-tex-chars.py` (Python 3 stdlib, паттерн
   `biblio/check-bib-dupes-and-usage.py`): сканирует все `*.tex` в репозитории
   (кроме build-артефактов); каждое не-ASCII не-кириллическое
   (U+0400–U+04FF) вхождение отчитывает как `file:line:col: U+XXXX <char>`;
   exit 1 при находках, 0 иначе. Таблицы соответствий в скрипте НЕТ (она — в
   `docs/tex/typography.md`, single source of truth); в отчёте — подсказка
   «see docs/tex/typography.md».
2. `Makefile`: таргет `check` (агрегатор, стиль как у существующих таргетов):
   - `python3 scripts/check-tex-chars.py`
   - `python3 biblio/check-bib-dupes-and-usage.py`
   - grep незакрытых `\todo`: вызовы `\todo{...}`/`\todo[...]` в `.tex`
     (определения в `common/styles.tex` не считать: паттерн
     `\\todo(\[|\{)` их не захватывает)
   - идемпотентность indent: `make indent` форматирует только
     `INDENT_FILES` (`Dissertation/part*.tex`, `Synopsis/content.tex`,
     `Presentation/content.tex`); проверить, что после `make indent` эти
     файлы не изменились (сравнение хэшей до/после, без git — чтобы
     незакоммиченная работа не мешала).
- Коммит: `feat(16-S5): make check target + scripts/check-tex-chars.py`.
- Mark-done S5 + sync.

**Итог (факт для последующих подзадач):** `Synopsis/content.tex` до S5 НЕ
была идемпотентна под `make indent` (3 места: продолжение `\item` и тела
двух `corollary`) — нормализована проектным форматтером в том же
коммите (только пробельные изменения). Библио-чек запускается из `biblio/`
(скрипт открывает `external.bib` относительным путём): в `make check` —
`cd biblio && python3 check-bib-dupes-and-usage.py`; печатает предупреждения
и выходит с 0 (hard gate — не делать, решение за пользователем).

### S6: Переписать скилл `quality-gates` [done] (6bbb3a7)

**Code:** `.opencode/skills/quality-gates/SKILL.md` (переписать).
**Tests:** none — skill docs.
**Docs:** это и есть docs-артефакт.

**Spec:**
- Двухфазный гейт, семантика PASS/BLOCKED сохраняется:
  - **Фаза 1 — локально (pre-merge):** выбранная конфигурация
    (`usercfg.mk`/дефолты Makefile: xelatex + biber): per subtask —
    `make <document>`; per task — `make` (все три) + чистый лог (нет
    `Error`, нет undefined references/citations) + `make check`.
    `make examples` локально не запускать никогда.
  - **Фаза 2 — CI (post-push to main):** CI-ран обязан быть зелёным
    (`make` + `make check` в чистом TeX Live 2025 — workflow является
    source of truth того, что CI запускает). Красный CI = BLOCKED: обязан
    быть исправлен — если вызван только что запушенной задачей, исправить в
    рамках этой задачи до её завершения; иначе — новый issue + обычный
    task-flow (прямых коммитов в main нет).
  - Матрица (`make examples`) — не часть гейта (диссертация — не шаблон).
- Секция «On BLOCKED»: сохранить дисциплину (STOP, не мерджить, не
  self-assess, не подавлять) + красный CI.
- Дисциплина указателей: точные команды — Makefile + CI workflow; файловый
  стиль — `CONTRIBUTING.md`; правила типографики — `docs/tex/` (через скилл
  `tex`). Без повторения правил.
- Коммит: `docs(16-S6): quality-gates skill — two-phase gate (selected config + make check; CI green on push)`.
- Mark-done S6 + sync.

### S7: CI workflow — `make` + `make check` [done] (458432d)

**Code:** `.github/workflows/build.yaml`.
**Tests:** валидность YAML
  (`python3 -c "import yaml,sys; yaml.safe_load(open('.github/workflows/build.yaml'))"`);
  локального CI-рана нет (CI — верификатор).
**Docs:** none.

**Spec:**
- Шаг `make` заменить на `make` + `make check` (два шага или один шаг с
  обеими командами).
- Сохранить: настройку TeX Live, apt-кэш, font cache, дамп логов при падении
  (расширить покрытие на падение `make check` — скрипты печатают в stdout,
  он попадает в CI-лог), загрузку PDF-артефактов.
- Триггеры без изменений (push to main, tags, workflow_dispatch).
- Матрицы нет.
- Коммит: `test(16-S7): CI runs make + make check`.
- Mark-done S7 + sync.

### S8: Согласование: тонкий скилл `tex` + AGENTS/CONTRIBUTING/PR-шаблон + workflow-скиллы [done] (ef53366)

**Code:**
- `.opencode/skills/tex/SKILL.md` (новый, тонкий указатель).
- `AGENTS.md` (4 места).
- `CONTRIBUTING.md` («Сложные правки»).
- `.github/PULL_REQUEST_TEMPLATE.md` (чекбокс).
- `.opencode/skills/subtask-loop/SKILL.md` (проводка + task-level гейт).
- `.opencode/skills/workflow-management/SKILL.md` (шаг 8: CI green).
- `.opencode/skills/git-workflow/SKILL.md` (секция push).

**Tests:** none — docs/skills.
**Docs:** это и есть docs-артефакт.

**Spec:**
1. `.opencode/skills/tex/SKILL.md` — тонкий указатель (правил внутри НЕТ):
   ```markdown
   ---
   name: tex
   description: Use whenever writing or editing .tex content or answering TeX
   questions for this project. Thin pointer to the project's TeX knowledge
   base (docs/tex/) — read it before authoring content.
   ---

   # TeX Knowledge Base

   The project's TeX knowledge lives in `docs/tex/` (single source of
   truth). Start at `docs/tex/README.md`; for content authoring read
   `docs/tex/typography.md` first.

   Enforcement: `make check` (`scripts/check-tex-chars.py`).
   Gate semantics: the `quality-gates` skill. File style: `CONTRIBUTING.md`.
   ```
2. `AGENTS.md`:
   - Буллет «Match the scope of verification to the change» → заменить
     требование матрицы: локально — всегда выбранная конфигурация +
     `make check`; полная матрица — не часть гейта (диссертация — не
     шаблон); семантика гейта — скилл `quality-gates` (одна строка, без
     повторения).
   - Строка `make examples` в списке build-таргетов → «build the full
     matrix of engines × bibliography backends (not part of the gate; see
     the `quality-gates` skill)».
   - Standing design decision «Documentation layout» → добавить:
     `docs/tex/` — знания о работе с TeX в проекте (типографика,
     конвенции источников; вход: `docs/tex/README.md`); скилл `tex` —
     тонкая ссылка на неё.
   - Секция References → строка на `docs/tex/README.md`.
   - Таблица Skills → строка `tex` (доменный скилл, тонкая ссылка на
     `docs/tex/`); строка «Domain skills … will be added» обновить (первый
     доменный скилл на месте).
3. `CONTRIBUTING.md` «Сложные правки»: убрать требование матрицы (3
   компилятора × 2 бэкенда, `make examples`) → локальная проверка =
   выбранная конфигурация + `make check`; полная проверка — в CI.
4. `PULL_REQUEST_TEMPLATE.md`: чекбокс `make examples` → «Изменения были
   протестированы (сборка в выбранной конфигурации + `make check`; полная
   проверка — в CI)».
5. `subtask-loop`: композиция промпта — добавить «при работе с
   `.tex`-контентом следовать скиллу `tex` (→ `docs/tex/typography.md`)»;
   строка task-level гейта → `make` + `make check` (матрица — не локальный
   шаг).
6. `workflow-management` шаг 8 (или граница 7/8): после merge и (если
   запрошен) push — проверить, что CI-ран зелёный (CI-фаза гейта — скилл
   `quality-gates`); красный CI блокирует завершение задачи.
7. `git-workflow`: секция Rules/push — после push проверить CI-ран
   (`gh run list --branch MAIN --limit 1` / `gh run watch`); если красный →
   по скиллу `quality-gates` (однострочная ссылка).
- Коммит: `docs(16-S8): consistency — thin tex skill, AGENTS/CONTRIBUTING/PR template, workflow skills`.
- Mark-done S8 + sync.

### S9: Финальная верификация + bibtex8 issue + `Closes #16` [done] (c894f92)

**Code:** none (верификация).
**Tests:** полный прогон (см. Spec).
**Docs:** mark-done в плане.

**Spec:**
1. `make distclean` → `make` (все три документа, выбранная конфигурация):
   ноль ошибок, ноль undefined references/citations; `*.log` без `Error` и
   «undefined».
2. `make check` — зелёный.
3. Консистентность (grep-аудит):
   - `rg -n 'make examples' --glob '*.md' .` — остаются только
     описательные упоминания (Makefile/`examples.mk`, `docs/template/`,
     архивные планы); требований локальной матрицы нигде нет.
   - Нет дублирования правил: правила кавычек/тире/инварианта сформулированы
     только в `docs/tex/typography.md`; в скиллах и docs — указатели.
4. Создать issue об известном ограничении bibtex8 (без task-лейбла —
   дефект/ограничение): dangling crossref `TyulyandinEtAl:SEIM2021`
   (экспорт CEUR Vol-2953) + нестандартные `month=June/Sept` — 18 красных
   bibtex-сборок в матрице `make examples` (зафиксировано в плане task 7,
   `tasks/task7_detailed_plan.archived.md`); вне скоупа гейта (выбранная
   конфигурация — biber).
5. Summary-комментарий на issue 16 (результаты: гейт, конвенция кавычек,
   очистка 51/51, `make check`, `docs/tex/`, согласование; bibtex8 →
   issue N).
6. Mark-done S9 в плане + `python3 scripts/sync_plan_comment.py 16`.
7. Коммит: `docs(16-S9): final verification, summary comment` + standalone-
   строка `Closes #16`.

## Конвенции

- Номера публикаций в `.md` — `\#n` (GFM); в issue-комментариях — `` `#n` ``
  (inline code).
- Стиль: 4-space indent, без trailing whitespace, LF, UTF-8, один финальный
  newline.
- Коммиты: один на подзадачу, один идентификатор `16-S<n>`; mark-done —
  отдельным коммитом.

## Design Notes (решения пользователя, авторитетный референс)

### Gate design: выбранная конфигурация + `make check` + CI green on push

[USER GUIDANCE]: "Improve quality gates instructions. Full matrix only on
CI. Locally only current configuration." / "Find a right place to add
requirements to check CI green on push. If not green — it must be fixed." /
"Диссертация — не шаблон. Она должна чисто собираться в выбранной
конфигурации, а не во всех. Но при этом должен быть максимальный контроль."

Решение: двухфазный гейт (локально: выбранная конфигурация + чистый лог +
`make check`; CI: зелёный после push, красный = BLOCKED, обязан быть
исправлен). Матрица из гейта исключена.

### Конвенция кавычек `<<`/`>>`

[USER GUIDANCE]: "Кавычки в русской типографике — это << >>." / "Аккуратно.
Кавычки — это именно символы << (два для открывающих ёлочек) и >> (два для
закрывающих ёлочек), а не юникодные символы."

[USER GUIDANCE]: "<< и >> — стандартная идиома для кавычек. Её и надо
использовать, а не юникодные «ёлочки»." / Решение по реализации: «Убрать
код, только движок».

Решение: `<<` … `>>` в источнике → «…» в PDF. Реализация — нативная
конвертация движка xelatex (пары `<<`/`>>` → «» в обычном тексте; одиночные
`<`/`>` не меняются; verbatim/listings — как есть). Явный код (механизм
активных `<`/`>` из первой реализации S3, `a4cbcbb`) откатан: движок уже
делает конвертацию, явный код лишь добавлял catcode-риски.

### Структура знаний по TeX

[USER GUIDANCE]: "Нужно место, где будут структурированы знания по TeX. Это
не один файл, так как знания будут разными." / "Предусмотри директорию в
документах для информации о работе с TeX. А skill — только тонкая ссылка
(перечитай main principles)."

Решение: директория `docs/tex/` (README-индекс + файлы по темам); скилл
`tex` — тонкая ссылка; правила не дублируются в скиллах/docs (Main
Principles: single source of truth, no duplicates).

### Спецсимволы, а не кириллица

[USER GUIDANCE]: "Для кириллицы не надо всё перекодировать. Я, скорее, про
специальные символы типа различных видов тире. Они должны быть TeX-овскими.
---, а не длинное юникодное тире, например."

Решение: инвариант символов = только ASCII + кириллица (U+0400–U+04FF);
кириллица остаётся UTF-8.
