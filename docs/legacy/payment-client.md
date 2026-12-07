---
title: "Legacy — PaymentClient (реверс-інжиніринг)"
owner: "@Maks-Koka"
status: published
review_date: 2027-01-07
tags: [architecture, ops]
---

# Legacy-компонент: `app/payment_client.py` — клієнт платіжного шлюзу

**Чому саме він.** За аудитом актуальності (ЛР10, повторено в ЛР11) це найгірше задокументований компонент:
0 рядків документації, однорядковий docstring, жодного згадування в SDD до ЛР11, відсутні тести на відмову,
при цьому він — єдина точка контакту з грошима. Документ відновлено аналізом коду та запусками.

Позначки довіри: **[verified]** — перевірено інструментально (читання коду, `grep`, запуск тесту чи API);
**[assumed]** — гіпотеза, потребує перевірки.

## 1. Граф залежностей

```mermaid
flowchart LR
    API["http_api.Handler<br/>POST /orders, DELETE /orders/id"] --> CO["CheckoutService<br/>place_order / cancel_order"]
    CO --> PS["PaymentService<br/>pay / refund"]
    PS --> PC["PaymentClient<br/>charge / refund"]
    PS --> AU["AuditTrail.record"]
    PC --> DTO["dto.PaymentRequest<br/>dto.PaymentResult"]
    PC -.->|"HTTP (симуляція)"| GW[("Зовнішній<br/>платіжний шлюз")]
    BOOT["bootstrap.build_shop()"] -. створює .-> PC
```

| Твердження | Довіра | Доказ |
|---|---|---|
| Єдиний творець — `bootstrap.build_shop()`, єдиний споживач — `PaymentService` | verified | `grep -rn "PaymentClient" app/` → 2 входження |
| `PaymentService` викликає шлюз **до** запису в аудит; при винятку аудит не пишеться | verified | `app/checkout/payments.py:13-15` |
| `cancel_order` спершу змінює стан замовлення (`FulfillmentService.cancel`), а **потім** викликає `refund` | verified | `app/checkout/checkout.py:26-28`; відтворено INC-001 |
| Виклик шлюзу не має таймауту і повторів | verified | код не містить `timeout`/`retry`; виклик висить 5 с (лог INC-001) |
| Винятки шлюзу ніде не перехоплюються — доходять до `Handler` і стають `500 INTERNAL_ERROR` | verified | `tools/test_incident.py`, лог INC-001 |
| Реальний шлюз ідемпотентний за `transaction_id` (`tx-<order_id>`) | **assumed** | документація провайдера не збережена; перевірити в sandbox |
| Комісія шлюзу 2.75% + 5 грн актуальна | **assumed** | константи в коді з 2025 р., договір не знайдено |

## 2. Схема даних

| Об'єкт | Поле | Тип | Опис | Довіра |
|---|---|---|---|---|
| `PaymentRequest` | `order_id` | int | ідентифікатор замовлення | verified |
| | `amount_cents` | int | сума в копійках; **від'ємна для refund** | verified |
| | `currency` | str | завжди `UAH` (конвертація не застосовується до оплати) | verified |
| `PaymentResult` | `ok` | bool | `amount_cents > 0` для charge, `< 0` для refund — **не відповідь шлюзу** | verified |
| | `transaction_id` | str | `tx-<id>` / `rf-<id>` — генерується локально | verified |
| | `fee` | float | для refund — від'ємна (повернення частини комісії) | verified |

Конфігурація: параметри `fee_percent=2.75`, `fee_fixed=5.0` у конструкторі (не з env) [verified]; змінна
`PAYMENT_GATEWAY_FAULT_FILE` — хук хаос-тесту ЛР12 [verified].

## 3. Призначення методів

| Метод | Призначення | Побічні ефекти |
|---|---|---|
| `charge(order_id, amount)` | списати оплату | мережевий виклик шлюзу |
| `refund(order_id, amount)` | повернути оплату | мережевий виклик шлюзу |
| `_gateway()` | точка мережевого виклику (зараз — симуляція з інжекцією відмови) | може висіти та кидати `ConnectionError` |

## 4. Реєстр технічного боргу та ризиків

| ID | Тип (Лекція 10) | Борг / ризик | Наслідки | Оцінка |
|---|---|---|---|---|
| TD-1 | architecture | Неатомарне скасування: стан змінюється до повернення грошей, немає компенсації (saga/outbox) | клієнт без повернення коштів, фінансові претензії | **High** |
| TD-2 | code | Немає таймауту, повторів, circuit breaker; винятки не типізовані | висить потік 5+ с, каскад 500 | **High** |
| TD-3 | test | Жодного тесту на відмову шлюзу; smoke перевіряє лише «щасливий шлях» | регресія непомітна до продакшену | Medium |
| TD-4 | documentation | Немає опису контракту з провайдером, ідемпотентності, комісій | неправильні рішення під час інциденту | Medium |
| TD-5 | architecture | `/health` не перевіряє залежність від шлюзу | моніторинг «зелений» під час аварії (INC-001) | **High** |
| TD-6 | code | `ok` обчислюється за знаком суми, а не за відповіддю шлюзу | хибний успіх при частковій відмові | Medium |

Пріоритети усунення — у [плані супроводу](../maintenance-plan.md#tech-improvement).
