# Changelog

Формат — [Keep a Changelog](https://keepachangelog.com/uk/1.1.0/), версії — SemVer.

## [1.3.0] — 2026-12-08

### Added

- RFC-001: постійне сховище замовлень `SHOP_DATA_FILE` (атомарний JSON-знімок, `schema_version: 1`). Migration: не потрібна, перший старт створює файл; відкат — без змінної або restore копії.
- `tools/backup.py` (backup / restore / restore drill), `tools/deploy.py` (RB-001, автоматичний відкат по health-check).

## [1.2.0] — 2026-12-07

### Added

- HTTP REST API (`app/http_api.py`): `/health`, `/api/v1/quote`, `/api/v1/orders`, `/api/v1/orders/{id}/invoice`, `DELETE /api/v1/orders/{id}`.
- Контракт `docs/api/openapi.yaml` (OpenAPI 3.0.3), Swagger UI у базі знань.
- База знань MkDocs Material, ADR-0001…0004, CI-конвеєр `docs.yml`.

## [1.1.0] — 2026-11-20

### Changed

- ЛР8: ієрархію документів замінено композицією (ADR-0003).

## [1.0.0] — 2026-11-05

### Changed

- ЛР7: God Object `ShopManager` розкладено на сервіси з контрактами (ADR-0002).
