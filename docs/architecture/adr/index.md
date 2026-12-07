---
title: Реєстр ADR
owner: "@Maks-Koka"
status: published
review_date: 2027-01-15
tags: [architecture]
---

# Реєстр архітектурних рішень (ADR)

Канон (Лекція 9): наскрізна нумерація `ADR-NNNN`, життєвий цикл **Proposed → Accepted → Superseded**,
записи **незмінні** — нове рішення = новий запис, старий лише отримує статус `Superseded by`.

| ID | Рішення | Статус | Дата |
|---|---|---|---|
| [ADR-0001](ADR-0001-document-inheritance.md) | Ієрархія документів через успадкування | Superseded by ADR-0003 | 2026-10-20 |
| [ADR-0002](ADR-0002-composition-root.md) | Composition root і DI через конструктор | Accepted | 2026-11-05 |
| [ADR-0003](ADR-0003-composition-over-inheritance.md) | Композиція замість успадкування | Accepted | 2026-11-20 |
| [ADR-0004](ADR-0004-stdlib-http-api-first.md) | HTTP-шар на stdlib, підхід API-first | Accepted | 2026-12-07 |

```mermaid
flowchart LR
    A1["ADR-0001<br/>Superseded"] -- "замінено" --> A3["ADR-0003<br/>Accepted"]
    A2["ADR-0002<br/>Accepted"] --> A3
    A2 --> A4["ADR-0004<br/>Accepted"]
```

Шаблон нового запису: Контекст → Рішення → Наслідки → Альтернативи. Пов'язані документи: [SDD](../sdd.md), [ISD](../isd.md).
