---
title: Огляд API
owner: "@Maks-Koka"
status: published
review_date: 2027-02-01
tags: [api]
---

# API — як інтегруватися

Підхід **API-first** ([ADR-0004](../architecture/adr/ADR-0004-stdlib-http-api-first.md)): контракт
`docs/api/openapi.yaml` написано до коду, і він є **єдиним джерелом істини** (Single Source of Truth).

```mermaid
flowchart LR
    spec[("openapi.yaml")] --> ui["Swagger UI у базі знань"]
    spec --> sdk["Клієнтський SDK<br/>OpenAPI Generator"]
    spec --> lint["Spectral lint"]
    spec --> ct["Contract-тест<br/>Schemathesis vs живий API"]
```

| Метод | Маршрут | Призначення |
|---|---|---|
| GET | `/health` | перевірка живості |
| POST | `/api/v1/quote` | розрахунок вартості кошика |
| POST | `/api/v1/orders` | оформлення та оплата замовлення |
| GET | `/api/v1/orders/{orderId}/invoice` | рахунок замовлення |
| DELETE | `/api/v1/orders/{orderId}` | скасування з поверненням |

Усі помилки 4xx/5xx повертають спільний об'єкт `Error {code, message}`.

- Інтерактивна довідка: [Swagger UI](swagger.md) — рендериться з файлу контракту, а не копіює його.
- Довідник внутрішніх модулів з docstring: [reference](reference.md).
- Як запустити API локально: [локальне середовище](../developer/local-setup.md).

Міграційний гайд для v2 — див. [migration guide](migration-v2.md).
