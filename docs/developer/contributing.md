---
title: CONTRIBUTING — як долучитися
owner: "@Maks-Koka"
status: published
review_date: 2027-02-01
tags: [developer, ops]
---

# Як долучитися до розробки

## Процес

1. Гілка від `main`: `feat/...`, `fix/...`, `docs/...`.
2. Коміти — Conventional Commits (`feat(api): ...`, `docs(ci): ...`).
3. Локально: `python tools/smoke_test.py`, `markdownlint-cli2 "**/*.md"`, `mkdocs build --strict`.
4. Pull Request → обов'язкове рев'ю власника з [CODEOWNERS](https://github.com/Maks-Koka/lab-shop-docs/blob/main/.github/CODEOWNERS) → зелений конвеєр `docs.yml` → merge.

Середовище описано в [локальному середовищі](local-setup.md), правила коду — у [стандартах](coding-standards.md),
архітектурні рішення — у [реєстрі ADR](../architecture/adr/index.md).

## docs-or-don't-merge

Pull request, що змінює **публічну поведінку** (новий ендпоінт, зміна конфігурації, формат відповіді),
**не зливається**, доки не виконано всі пункти:

- [ ] Оновлено контракт `docs/api/openapi.yaml` (версія `info.version` за SemVer), Spectral — 0 errors.
- [ ] Оновлено відповідні сторінки `docs/` (developer / api / architecture), за потреби — новий ADR.
- [ ] Додано запис у `CHANGELOG.md` (розділ Added / Changed / Fixed / Removed).
- [ ] Contract-тест Schemathesis проти живого API — 0 failures (немає контрактного дрейфу).
- [ ] `markdownlint` і `mkdocs build --strict` — зелені.
- [ ] У front matter змінених сторінок оновлено `review_date`; застарілі сторінки переведено у `status: deprecated` з посиланням на актуальну.
- [ ] Для мажорної зміни документації поставлено тег `docs-vX.0`.
- [ ] **Failure-mode review (CAPA-2):** для кожної зовнішньої залежності, яку зачіпає зміна, є таймаут, задокументована в контракті помилка (4xx/5xx) і автоматичний тест сценарію «залежність недоступна»; `/health` відображає критичні залежності.

## Definition of Done (документація)

| Аспект | Перевірка | Автоматизація |
|---|---|---|
| Контракти | Spectral | job `lint` |
| Розмітка | markdownlint | job `lint` |
| Посилання | `mkdocs build --strict` | job `build` |
| Актуальність | `review_date` у front matter | job `freshness` (`tools/check_review_dates.py`) |
| Дрейф контракту | Schemathesis | job `contract` |
