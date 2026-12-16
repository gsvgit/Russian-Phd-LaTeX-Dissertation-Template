# Detailed Plan — Issue 3: Интеграция мета-анализа в структуру документов

## Context

- **Task:** перенести итоговый документ мета-анализа отечественных
  докторских диссертаций (бенчмарки для FLPQ) из рабочего хранилища
  `/mnt/storage/flpq_benchmarks/notes/meta_analysis_final.md` в структуру
  репозитория и связать кросс-ссылками с остальными рабочими документами.
- **Deliverable:** `docs/dissertation/META_ANALYSIS.md` + ссылки из
  `README.md`, `AGENTS.md`, `docs/dissertation/AUTHOR.md`,
  `docs/dissertation/REGULATORY_DOCS.md`; исходник удалён из storage,
  README storage обновлён.
- **Feature branch:** `feature/3-meta-analysis-integration` (от MAIN
  `gsv/formal_languages_constrained_path_querying` @ 10696be).
- **Commits:** `docs(3-S<n>): <summary>`; issue #3 долгоживущий —
  закрывающий ключ НЕ ставится (частичное покрытие, bare `#3`).
- **Scope-решения пользователя (2026-12-16):** имя файла — `META_ANALYSIS.md`;
  исходник в storage удалить (один источник истины); файлы не складывать в
  корень — размещение в `docs/dissertation/` (layout после задачи #13);
  добавить ссылку на локальную директорию с инструментами и данными
  (`/mnt/storage/flpq_benchmarks/`).
- **Вне scope:** изменения `.tex`-источников; добавление findings в issue #3
  (отдельное решение пользователя); мерж в main (координация с другими
  агентами — main-веткой пользуется worktree `13-docs-restructure`).

## Subtasks

### S1: Перенос и адаптация META_ANALYSIS.md, очистка storage [done] (c2975de)

**Code:** `docs/dissertation/META_ANALYSIS.md` — создать из
`/mnt/storage/flpq_benchmarks/notes/meta_analysis_final.md` с адаптацией:
шапка «Связанные документы» (AUTHOR.md, REGULATORY_DOCS.md, publications.md,
`common/characteristic.tex`, `Synopsis/content.tex`, issue #3); выносная
заметка о `/mnt/storage/flpq_benchmarks/` (вне git); §8 «Файлы» — абсолютные
пути. `tasks/task13_detailed_plan.archived.md` — архив плана завершённой
задачи #13. Вне репозитория: исходник удалён,
`/mnt/storage/flpq_benchmarks/README.md` — обновлённая раскладка + указатель
на документ в репозитории.
**Tests:** none — чистый markdown; проверить резолв относительных ссылок
внутри файла.
**Docs:** none — чистый контент.

### S2: Кросс-ссылки, зеркалирование плана, QA [done] (b18d2c1)

**Code:** `README.md` (буллет в «Рабочие документы по диссертации»);
`AGENTS.md` (References + Documentation layout); `docs/dissertation/AUTHOR.md`
(профиль); `docs/dissertation/REGULATORY_DOCS.md` (интро — формальные
требования ↔ содержательные бенчмарки).
**Tests:** none — чистый markdown; проверить резолв всех новых ссылок;
`make` sanity-сборка (markdown не влияет на сборку, но гейт обязателен).
**Docs:** зеркалирование плана в issue #3 через
`scripts/sync_plan_comment.py 3`.

### S3: Переанализ сильных/слабых сторон (три линзы) [done] (858a531)

**Code:** `docs/dissertation/META_ANALYSIS.md` §5 — заменить §5.1/§5.2 на
переанализ по трём линзам: §5.1 рамка (корпус = пол, СПбГУ = формальный гейт,
международный = цель по содержанию); §5.2 сильные стороны (S1–S9,
консолидировано с `publications.md`); §5.3 формальные требования СПбГУ и
разрывы (F1–F8, из `REGULATORY_DOCS.md`); §5.4 международный барьер и разрывы
(C1–C8); §5.5 изменения относительно предыдущей версии; §5.6 приоритетный
список действий.
**Tests:** none — чистый markdown; проверить резолв новых ссылок
(REGULATORY_DOCS.md, publications.md) и стиль (LF, без trailing ws).
**Docs:** зеркалирование плана в issue #3 через
`scripts/sync_plan_comment.py 3`.

### S4: Интеграция зарубежных бенчмарк-диссертаций из issue #3 [done] (f7338e8)

**Code:** `docs/dissertation/META_ANALYSIS.md` §4.3 — заменить сломанный stub
«Glier 2005 (Edinburgh)» (фактическая ошибка: неверный университет и титул) на
«Зарубежные бенчмарк-диссертации (кластер 2014–2026)» по §0 issue #3:
Tier 1 (Glier 2005 TU Darmstadt — исправленный, с DOI/«что делает/не
делает»/2 переносимых результата/прецедент BJM 1998; Hollingum 2017),
Tier 2 (Lei 2022, Leiden 2012, Winnipeg 2018), Tier 3 (York 2016, UFRN 2022,
TU Munich 2015, Edinburgh 2014, UCSB 2014, Texas A&M 2026, Chile 2024) +
«Ключевые статьи, задающие поле» (GRADES-NDA 2018 — своя; Santos 2018 —
критикованная; PLDI 2004; POPL 2022; SuiteSparse:GraphBLAS; GraphBLast;
RedisGraph IPDPSW 2019). Полный поглавный разбор Glier остаётся в §0 issue #3
(указатель, без дублирования).
**Tests:** none — чистый markdown; проверить длину строк (<90), стиль
(LF, без trailing ws), что §4.4 (недоступные отечественные аналоги) не задет.
**Docs:** зеркалирование плана в issue #3 через
`scripts/sync_plan_comment.py 3`.

### S5: Тело issue #3 → трекер задач + перенос чтения Glier в §4.3 [done] (aa5f693)

**Code:** (1) `docs/dissertation/META_ANALYSIS.md` §4.3 — убрать висячую
ссылку «в §0 issue #3», сократить буллет Glier до сводки, добавить подраздел
«Детальное чтение Glier 2005» (поглавная таблица, «не делает», «пересекается»,
вывод, следствия) — документ самодостаточен. (2) Тело issue #3 — переписать из
knowledge-base в трекер задач: контекст + документы-источники (ссылки на
META_ANALYSIS.md / publications.md / REGULATORY_DOCS.md) + список задач по
серьёзности (F1–F8, C1–C8, PUB, REV + инфраструктурные) с ссылками на
выделенные issues (#11, #8, #14, #10, #7, #9, #6) + раздел «Готово». Без
дублирования анализа (деталь — в документах / суб-issues).
**Tests:** none — markdown + `gh issue edit`; проверить резолв ссылок,
количество чекбоксов (20 открытых + 5 выполненных), что висячих ссылок на
«§0 issue #3» в docs нет.
**Docs:** зеркалирование плана в issue #3 через
`scripts/sync_plan_comment.py 3`.
