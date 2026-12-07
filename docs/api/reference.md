---
title: Довідник модулів (docstring)
owner: "@Maks-Koka"
status: published
review_date: 2027-02-01
tags: [api, developer]
---

# Довідник модулів з docstring

Варіативний пункт для API-проєкту: статичний довідник генерується з docstring-коментарів інструментом
**pdoc** (екосистема Python) у CI перед збіркою сайту:

```bash
pdoc app -o docs/api/reference --docformat restructuredtext
```

Результат публікується разом із сайтом: [відкрити довідник](reference/app.html){ target=_blank }.

| Модуль | Що описує |
|---|---|
| `app.http_api` | HTTP-маршрути, `ApiError`, валідація замовлення |
| `app.checkout.*` | доменні сервіси (див. [SDD](../architecture/sdd.md)) |
| `app.contracts` | протоколи-порти між шарами |
