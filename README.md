# Lab Shop — модуль інтернет-магазину

> **Рівень 1 піраміди документації** — «що це і як запустити?» (читається за 5 хвилин).

Lab Shop — навчальний модуль замовлень інтернет-магазину на Python 3.12+ (розрахунок ціни, оплата,
скасування з поверненням коштів, рахунки). Починався в ЛР6–8 як об'єкт ООП-аудиту, у ЛР11 отримав
HTTP REST API та базу знань за принципом **Documentation as Code**.

- Сайт документації: <https://maks-koka.github.io/lab-shop-docs/>
- Контракт API: [`docs/api/openapi.yaml`](docs/api/openapi.yaml) (OpenAPI 3.0, єдине джерело істини)

## Швидкий старт

```bash
git clone https://github.com/Maks-Koka/lab-shop-docs.git && cd lab-shop-docs
python tools/smoke_test.py        # 6 бізнес-сценаріїв -> all PASS
SHOP_DATA_FILE=data/orders.json python -m app.http_api   # API на http://127.0.0.1:8000 (дані у файлі, RFC-001)
curl http://127.0.0.1:8000/health
```

Документація локально:

```bash
pip install -r requirements-docs.txt
mkdocs serve                      # http://127.0.0.1:8000 (або -a 127.0.0.1:8001)
```

## Куди йти далі

| Питання | Рівень | Розділ |
|---|---|---|
| Як приєднатися до розробки? | 2 — Developer Docs | [docs/developer/](docs/developer/contributing.md) |
| Як інтегруватися? | 3 — API Docs | [docs/api/](docs/api/index.md) |
| Чому система влаштована саме так? | 4 — Architecture Docs | [docs/architecture/](docs/architecture/sdd.md) |
| Як експлуатувати? | Супровід | [docs/runbooks/](docs/ops/freshness.md) |

## Definition of Done для документації

| Що перевіряється | Інструмент | Де запускається | Поріг |
|---|---|---|---|
| Контракти API | Spectral (`.spectral.yaml`) | CI `docs.yml`, job `lint` | 0 errors |
| Розмітка Markdown | markdownlint-cli2 | CI `docs.yml`, job `lint` | 0 помилок |
| Посилання та навігація | `mkdocs build --strict` | CI `docs.yml`, job `build` | Exit Code 0 |
| Актуальність | `tools/check_review_dates.py` (`review_date` з front matter) | CI `docs.yml`, job `freshness` | звіт про прострочені |
| Відповідність контракту коду | Schemathesis проти живого API | CI `docs.yml`, job `contract` | 0 failures |

Правило **docs-or-don't-merge** — у [CONTRIBUTING](docs/developer/contributing.md#docs-or-dont-merge).

Автор: Кока Максим Сергійович · Ліцензія MIT
