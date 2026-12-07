---
title: ISD — Infrastructure / Installation Specification
owner: "@Maks-Koka"
status: published
review_date: 2026-11-30
tags: [architecture, ops]
---

# ISD — специфікація інфраструктури

## 1. Середовища

| Середовище | Де | Призначення |
|---|---|---|
| local | ноутбук розробника | розробка, `python -m app.http_api` |
| CI | GitHub Actions `ubuntu-latest` | lint, strict build, contract-тест |
| docs | GitHub Pages | публічна база знань |

## 2. Конфігурація

| Змінна | Типове значення | Опис |
|---|---|---|
| `PORT` | `8000` | порт HTTP API |

## 3. Залежності

Застосунок — лише стандартна бібліотека Python ([ADR-0004](adr/ADR-0004-stdlib-http-api-first.md)).
Інструменти документації — `requirements-docs.txt`. Компонентна схема — у [SDD](sdd.md).
