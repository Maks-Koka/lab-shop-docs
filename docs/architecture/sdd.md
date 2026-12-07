---
title: SDD — Software Design Description
owner: "@Maks-Koka"
status: published
review_date: 2027-01-15
tags: [architecture]
---

# SDD — опис проєктування

## 1. Призначення

Модуль замовлень: розрахунок ціни (знижка, податок за регіоном, доставка, конвертація валют), оплата
через зовнішній платіжний шлюз, скасування з поверненням, рахунки, нагадування. Інтеграційний інтерфейс —
HTTP REST API ([контракт](../api/index.md)).

## 2. C4 — рівень контейнерів

```mermaid
flowchart LR
    client(["Клієнт / фронтенд"]) -- "HTTPS JSON" --> api["HTTP API<br/>app/http_api.py"]
    api --> core["Доменні сервіси<br/>app/checkout/*"]
    core --> infra["Інфраструктура<br/>app/services/*"]
    core --> pay["PaymentClient<br/>app/payment_client.py"]
    pay -- "charge / refund" --> gw[("Зовнішній платіжний шлюз")]
```

## 3. C4 — рівень компонентів

```mermaid
flowchart TB
    Boot["bootstrap.build_shop()<br/>composition root"]
    Checkout["CheckoutService"] --> Pricing["OrderPricingService"]
    Checkout --> Payments["PaymentService"] --> Client["PaymentClient"]
    Checkout --> Fulfil["FulfillmentService"] --> Repo["OrderRepository"]
    Checkout --> Notif["NotificationService"]
    Invoices["InvoiceService"] --> Repo
    Invoices --> Pricing
    Boot -. створює .-> Checkout
```

| Компонент | Відповідальність | Контракт |
|---|---|---|
| `CheckoutService` | координація сценарію замовлення | `PricingPort`, `PaymentPort`, `FulfillmentPort` |
| `OrderPricingService` | ціна: знижка → податок → доставка → валюта | `TaxPolicy`, `DiscountPolicy` |
| `PaymentService` | оплата/повернення + аудит | `PaymentGateway`, `AuditLog` |
| `FulfillmentService` | склад, збереження, бонуси | `StockPort`, `OrderStore` |
| `InvoiceService` | текстовий рахунок | `InvoiceRenderer` |

Рішення щодо структури: [ADR-0002](adr/ADR-0002-composition-root.md), [ADR-0003](adr/ADR-0003-composition-over-inheritance.md),
[ADR-0004](adr/ADR-0004-stdlib-http-api-first.md). Розгортання — в [ISD](isd.md).
