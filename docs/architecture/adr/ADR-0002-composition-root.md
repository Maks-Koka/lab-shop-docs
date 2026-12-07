---
title: ADR-0002 Composition root і DI
owner: "@Maks-Koka"
status: published
review_date: 2027-06-01
tags: [architecture]
---

# ADR-0002: Composition root і впровадження залежностей через конструктор

- **Статус:** Accepted
- **Дата:** 2026-11-05

## Контекст

God Object `ShopManager` (ЛР7) мав CBO > 15 і LCOM4 > 1: будь-яка зміна зачіпала весь модуль.

## Рішення

Розкласти на сервіси з єдиною відповідальністю, що залежать від протоколів `app/contracts.py`.
Конкретні класи створюються лише у `app/bootstrap.py::build_shop()`.

## Наслідки

- (+) Сервіси тестуються з підставними об'єктами, CBO ≤ 5.
- (−) Більше файлів; потрібна карта компонентів — див. [SDD](../sdd.md).

## Альтернативи

Service Locator — відхилено, бо приховує залежності.
