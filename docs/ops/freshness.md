---
title: Аудит актуальності
owner: "@Maks-Koka"
status: published
review_date: 2027-03-01
tags: [ops]
---

# Безперервний аудит актуальності

Стадія CI `freshness` запускає `tools/check_review_dates.py`: скрипт читає `review_date` з front matter
кожної сторінки й порівнює з поточною датою. Прострочені сторінки не видаляються — їх або переглядають
(нова `review_date`), або переводять у `status: deprecated` з посиланням на актуальний документ
(приклад: [стара інструкція](../developer/setup-legacy.md)).

Таблиця нижче оновлюється скриптом (`--write`) при кожній збірці:

<!-- freshness:start -->
_Згенеровано 2026-12-07._

| Сторінка | Власник | Статус | review_date | Днів | Стан |
|---|---|---|---|---|---|
| `api/index.md` | @Maks-Koka | published | 2027-02-01 | 56 | OK |
| `api/reference.md` | @Maks-Koka | published | 2027-02-01 | 56 | OK |
| `api/swagger.md` | @Maks-Koka | published | 2027-02-01 | 56 | OK |
| `architecture/adr/ADR-0001-document-inheritance.md` | @Maks-Koka | published | 2027-06-01 | 176 | OK |
| `architecture/adr/ADR-0002-composition-root.md` | @Maks-Koka | published | 2027-06-01 | 176 | OK |
| `architecture/adr/ADR-0003-composition-over-inheritance.md` | @Maks-Koka | published | 2027-06-01 | 176 | OK |
| `architecture/adr/ADR-0004-stdlib-http-api-first.md` | @Maks-Koka | published | 2027-06-01 | 176 | OK |
| `architecture/adr/index.md` | @Maks-Koka | published | 2027-01-15 | 39 | OK |
| `architecture/isd.md` | @Maks-Koka | published | 2027-03-07 | 90 | OK |
| `architecture/sdd.md` | @Maks-Koka | published | 2027-01-15 | 39 | OK |
| `changes/CCB-001.md` | @Maks-Koka | published | 2027-03-07 | 90 | OK |
| `changes/release-checklist.md` | @Maks-Koka | published | 2027-03-07 | 90 | OK |
| `changes/RFC-001.md` | @Maks-Koka | published | 2027-03-07 | 90 | OK |
| `developer/coding-standards.md` | @Maks-Koka | published | 2027-02-01 | 56 | OK |
| `developer/contributing.md` | @Maks-Koka | published | 2027-02-01 | 56 | OK |
| `developer/local-setup.md` | @Maks-Koka | published | 2027-02-01 | 56 | OK |
| `developer/setup-legacy.md` | @Maks-Koka | deprecated | 2026-12-07 | 0 | DEPRECATED |
| `incidents/CAPA.md` | @Maks-Koka | published | 2027-01-07 | 31 | OK |
| `incidents/INC-001.md` | @Maks-Koka | published | 2027-01-07 | 31 | OK |
| `incidents/postmortem-INC-001.md` | @Maks-Koka | published | 2027-01-07 | 31 | OK |
| `index.md` | @Maks-Koka | published | 2027-03-01 | 84 | OK |
| `legacy/payment-client.md` | @Maks-Koka | published | 2027-01-07 | 31 | OK |
| `maintenance-plan.md` | @Maks-Koka | published | 2027-03-07 | 90 | OK |
| `ops/changelog.md` | @Maks-Koka | published | 2027-03-01 | 84 | OK |
| `ops/freshness.md` | @Maks-Koka | published | 2027-03-01 | 84 | OK |
| `ops/slo.md` | @Maks-Koka | published | 2027-03-07 | 90 | OK |
| `runbooks/alerts.md` | @Maks-Koka | published | 2027-03-07 | 90 | OK |
| `runbooks/RB-001.md` | @Maks-Koka | published | 2027-03-07 | 90 | OK |
<!-- freshness:end -->

Теги знімків документації: `docs-v1.0` (ЛР11), `docs-v2.0` (ЛР12). Відновити знімок: `git checkout docs-v1.0 && mkdocs serve`.
