---
title: ADR-0001 Ієрархія документів через успадкування
owner: "@Maks-Koka"
status: published
review_date: 2027-06-01
tags: [architecture]
---

# ADR-0001: Ієрархія документів через успадкування

- **Статус:** Superseded by [ADR-0003](ADR-0003-composition-over-inheritance.md)
- **Дата:** 2026-10-20

## Контекст

Потрібні звичайний рахунок і рахунок з ПДВ, які мають спільне форматування.

## Рішення

Базовий клас `BaseDocument`, від якого успадковуються `InvoiceDocument` → `VatInvoiceDocument`.

## Наслідки

Швидко, але виникла крихкість базового класу (fragile base class): зміна `BaseDocument` ламала нащадків — зафіксовано краш-тестом ЛР8.
