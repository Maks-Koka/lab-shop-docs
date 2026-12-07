---
title: Release Checklist (go/no-go)
owner: "@Maks-Koka"
status: published
review_date: 2027-03-07
tags: [ops]
---

# Release Checklist v1.3.0 (go / no-go)

| № | Критерій | Доказ | Стан |
|---|---|---|---|
| 1 | Тести зелені: smoke 6/6, Schemathesis 0 failures | CI `docs.yml` job `contract` | GO |
| 2 | Міграції / формат даних перевірено на staging | `tools/backup.py drill` PASS на копії даних | GO |
| 3 | Документація і CHANGELOG оновлені (DoD ЛР11) | ISD §4–6, RB-001, CHANGELOG 1.3.0, strict build | GO |
| 4 | Моніторинг і алерти налаштовані | `ShopBackupMissing` у [каталозі](../runbooks/alerts.md) | GO |
| 5 | Runbook відкату під руками | [RB-001 §5](../runbooks/RB-001.md#5), `deploy.py --rollback` перевірено | GO |
| 6 | Error Budget не вичерпано (немає change freeze) | [slo.yaml](../ops/slo.md) — залишок 100% | GO |
| 7 | Комунікація підготовлена | повідомлення в `#shop-ops` за 1 год до вікна і після завершення | GO |
| 8a | Health відображає критичні залежності, тест відмови зелений (додано CAPA-2/PA-1) | `tools/test_incident.py` | GO (з v1.3.1) |
| 8 | Рішення CCB | [CCB-001](CCB-001.md): погоджено з умовами | GO |

**Рішення: GO.** Будь-який NO-GO зупиняє реліз до усунення.

## Ланцюг простежуваності релізу

```mermaid
flowchart LR
    R["Вимога<br/>НФВ: замовлення<br/>переживають рестарт"] --> RFC["RFC-001<br/>Issue #1"]
    RFC --> C["Коміт<br/>feat(store): ..."]
    C --> T["Тести<br/>smoke + Schemathesis<br/>+ restore drill"]
    T --> CH["CHANGELOG<br/>[1.3.0]"]
    CH --> TAG["Тег Git<br/>v1.3.0"]
    TAG --> A["Артефакт<br/>GitHub Release v1.3.0<br/>+ сайт Pages"]
```
