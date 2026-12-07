---
title: Стандарти коду
owner: "@Maks-Koka"
status: published
review_date: 2027-02-01
tags: [developer]
---

# Стандарти коду (з ЛР1)

- PEP 8, максимальна довжина рядка 120, `snake_case` для функцій, `PascalCase` для класів.
- Кожен публічний модуль і клас має docstring — з них генерується [довідник API](../api/reference.md).
- Залежності вводяться лише через конструктор; конкретні класи створює тільки `app/bootstrap.py` ([ADR-0002](../architecture/adr/ADR-0002-composition-root.md)).
- Повторне використання — композицією, а не успадкуванням ([ADR-0003](../architecture/adr/ADR-0003-composition-over-inheritance.md)).
- Сервіс залежить від протоколів з `app/contracts.py`, а не від реалізацій (DIP).
- Метрики якості (ЛР7–8): CBO ≤ 5, LCOM4 = 1, DIT ≤ 2 для нових класів.
