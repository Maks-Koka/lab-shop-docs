---
title: ADR-0003 Композиція замість успадкування
owner: "@Maks-Koka"
status: published
review_date: 2027-06-01
tags: [architecture]
---

# ADR-0003: Композиція замість успадкування для документів

- **Статус:** Accepted (замінює [ADR-0001](ADR-0001-document-inheritance.md))
- **Дата:** 2026-11-20

## Контекст

Ієрархія з ADR-0001 дала DIT = 3 і каскадні поломки нащадків.

## Рішення

`InvoiceDocument` і `VatInvoiceDocument` отримують `DocumentFormatter` через конструктор (has-a замість is-a).

## Наслідки

DIT = 1, зміни форматування локалізовані в одному класі. Базується на DI з [ADR-0002](ADR-0002-composition-root.md).
