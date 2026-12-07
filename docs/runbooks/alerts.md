---
title: Каталог алертів
owner: "@Maks-Koka"
status: published
review_date: 2027-03-07
tags: [ops]
---

# Каталог алертів моніторингу

Правило Лекції 10: **алерт без runbook — це шум**. Кожен алерт посилається на інструкцію, кожен тригер
RB-001 відповідає алерту з каталогу. Джерело метрик — Prometheus (ЛР2), правила — PromQL.

| Назва | Умова спрацювання | Серйозність | Відповідальна роль | Runbook |
|---|---|---|---|---|
| ShopApiDown | `up{job="lab-shop"} == 0` протягом 2 хв або `/health` ≠ 200 | SEV-1 (critical) | L2 on-call розробник | [RB-001 §5 Відкат](RB-001.md#5) |
| ShopHealthDegraded | `/health` повертає `status: degraded` (недоступний платіжний шлюз) 3 хв | SEV-2 (high) | L2 on-call | [Post-Mortem INC-001 / обхід](../incidents/INC-001.md#workaround) |
| ShopHigh5xxRate | `sum(rate(http_requests_total{code=~"5.."}[5m])) / sum(rate(http_requests_total[5m])) > 0.01` 10 хв | SEV-2 | L2 on-call | [RB-001 §5](RB-001.md#5) |
| ShopLatencyP95High | `histogram_quantile(0.95, rate(http_request_duration_seconds_bucket[5m])) > 0.3` 15 хв | SEV-3 (warning) | L1 черговий | [RB-001 §4 Верифікація](RB-001.md#4) |
| ShopErrorBudgetBurn | швидкість спалювання бюджету > 14.4 (1 год) — див. [slo.yaml](../ops/slo.md) | SEV-2 | SRE / CCB | [Error budget policy](../ops/slo.md#error-budget-policy) |
| ShopBackupMissing | остання копія `backups/orders-*.json.gz` старша за 26 год | SEV-3 | L1 черговий | [ISD §6 Backup](../architecture/isd.md#6) |
