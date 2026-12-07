---
title: Локальне середовище
owner: "@Maks-Koka"
status: published
review_date: 2027-02-01
tags: [developer]
---

# Локальне середовище розробника

| Інструмент | Версія | Навіщо |
|---|---|---|
| Python | 3.12+ | застосунок і MkDocs |
| Node.js | 20+ | Spectral, markdownlint, OpenAPI Generator |
| Java | 11+ | OpenAPI Generator CLI |
| Git | 2.40+ | версіонування коду і документації |

```bash
pip install -r requirements-docs.txt
npm i -g @stoplight/spectral-cli markdownlint-cli2 @openapitools/openapi-generator-cli
python tools/smoke_test.py
python -m app.http_api              # API: http://localhost:8000
mkdocs serve -a 127.0.0.1:8001      # документація
```

Перевірки перед PR — див. [CONTRIBUTING](contributing.md). Структуру модулів пояснює [SDD](../architecture/sdd.md).
