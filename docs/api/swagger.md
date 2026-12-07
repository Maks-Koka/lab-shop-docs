---
title: Swagger UI
owner: "@Maks-Koka"
status: published
review_date: 2027-02-01
tags: [api]
---

# Swagger UI — інтерактивна довідка

Сторінка **рендериться безпосередньо** з `openapi.yaml` плагіном `mkdocs-swagger-ui-tag`: при збірці файл
контракту копіюється на сайт, і Swagger UI читає саме його. Версія API та формати відповідей тут фізично
не можуть розійтися з контрактом. Для «Try it out» запустіть API: `python -m app.http_api`.

<swagger-ui src="openapi.yaml"/>
