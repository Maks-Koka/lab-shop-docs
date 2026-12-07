---
title: Головна бази знань
owner: "@Maks-Koka"
status: published
review_date: 2027-03-01
tags: [architecture, api, ops]
---

# Lab Shop — база знань

База знань побудована за **чотирирівневою пірамідою документації** (Лекція 9). Кожен рівень відповідає
на питання своєї аудиторії, а факти не дублюються між рівнями — інші рівні лише посилаються на джерело.

```mermaid
flowchart TB
    L1["Рівень 1 · README.md<br/>що це і як запустити?"]
    L2["Рівень 2 · developer/<br/>як приєднатися до розробки?"]
    L3["Рівень 3 · api/<br/>як інтегруватися?"]
    L4["Рівень 4 · architecture/<br/>чому система влаштована саме так?"]
    L1 --> L2 --> L3 --> L4
```

| Рівень | Каталог | Ключові документи |
|---|---|---|
| 1 | `README.md` | призначення, швидкий старт, DoD-таблиця |
| 2 | `docs/developer/` | [CONTRIBUTING](developer/contributing.md), [локальне середовище](developer/local-setup.md), [стандарти коду](developer/coding-standards.md) |
| 3 | `docs/api/` | [огляд API](api/index.md), [Swagger UI](api/swagger.md), [довідник docstring](api/reference.md) |
| 4 | `docs/architecture/` | [SDD](architecture/sdd.md), [ISD](architecture/isd.md), [реєстр ADR](architecture/adr/index.md) |

Кожен документ має паспорт front matter (`owner`, `status`, `review_date`); дата останнього редагування
внизу сторінки ставиться автоматично з історії Git (плагін `git-revision-date-localized`).
Поточний стан актуальності — на сторінці [аудиту](ops/freshness.md).
