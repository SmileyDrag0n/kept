---
title: Prometheus и Grafana
description: "Собирайте /metrics из Kept через Prometheus, стройте графики в Grafana и получайте оповещения о резервных копиях, диске и перезапусках."
---

Пошаговое руководство, как следить за Kept через Prometheus и Grafana. Сами метрики, проверки состояния, журналы
и трассировка описаны на странице [Мониторинг](/ru/admin/observability/).

## 1. Включите `/metrics`

Создайте токен в терминале:

```sh
openssl rand -hex 32
```

и вставьте значение в `.env` рядом с `compose.yaml`:

```sh
KEPT_METRICS_TOKEN=<the value>
```

`.env` читается как есть, поэтому `$(openssl …)` там осталось бы просто текстом. Затем примените изменение:

```sh
docker compose up -d
```

Compose передаст переменную в Kept. Без неё пути `/metrics` нет. Проверьте, что он отвечает:

```sh
curl -H "Authorization: Bearer <the value>" http://localhost:8080/metrics
```

В Kubernetes поместите `KEPT_METRICS_TOKEN` в Secret и укажите его имя в параметре чарта `metrics.tokenSecret`
([Kubernetes](/ru/install/kubernetes/)).

## 2. Настройте сбор метрик

Сохраните токен в файл, который может прочитать Prometheus, например `/etc/prometheus/kept-token`, и добавьте
задание:

```yaml
scrape_configs:
  - job_name: kept
    metrics_path: /metrics
    authorization:
      type: Bearer
      credentials_file: /etc/prometheus/kept-token
    static_configs:
      - targets: ['kept:8080']
```

`kept:8080` — это сервис Kept в сети Compose; если Prometheus работает в другом месте, укажите адрес и порт, по
которым он обращается к Kept. Перезагрузите конфигурацию Prometheus: на его странице targets `kept` должен быть в
состоянии up.

## 3. За чем следить

| Метрика | На что смотреть |
|---|---|
| `kept_process_uptime_seconds` | Падает до малого числа, когда процесс перезапускается |
| `kept_process_resident_memory_bytes` | Растёт к лимиту памяти контейнера |
| `kept_db_pool_connections{state="waiting"}` | Больше 0 дольше минуты: запросы ждут базу данных |
| `kept_backup_last_success_timestamp_seconds` | Старше 36 часов (0 — успешной копии ещё не было) |
| `kept_backup_last_run_status{status="failed"}` | 1: последняя копия не удалась |
| `kept_disk_used_ratio{volume="data"}` | Больше 0,85 |
| `kept_update_available` | 1: есть новый выпуск. Остаётся 0, если проверка обновлений выключена ([обновление](/ru/admin/upgrades/)) |

Данные о резервных копиях и дисках обновляются раз в час, поэтому могут отставать на час.

## 4. Grafana

Панель мониторинга, по одному графику на строку:

- **Stat**: `kept_build_info`, по метке `version`.
- **Time series**: `kept_process_uptime_seconds` и `kept_process_resident_memory_bytes`.
- **Time series**: `kept_db_pool_connections`, по `pool` и `state`.
- **Stat**: `time() - kept_backup_last_success_timestamp_seconds`, возраст последней копии в секундах.
- **Stat**: `kept_backup_last_run_status`, по `status`.
- **Gauge**: `kept_disk_used_ratio{volume="data"}`, от 0 до 1.

## 5. Оповещения

```yaml
groups:
  - name: kept
    rules:
      - alert: KeptDown
        expr: up{job="kept"} == 0
        for: 2m
        labels:
          severity: critical
        annotations:
          summary: Kept is down

      - alert: KeptBackupStale
        expr: >-
          kept_backup_last_success_timestamp_seconds > 0
          and time() - kept_backup_last_success_timestamp_seconds > 36 * 3600
        for: 5m
        labels:
          severity: warning
        annotations:
          summary: Kept's last good backup is more than 36 hours old

      - alert: KeptBackupFailed
        expr: kept_backup_last_run_status{status="failed"} == 1
        labels:
          severity: critical
        annotations:
          summary: Kept's last backup failed

      - alert: KeptDiskFilling
        expr: kept_disk_used_ratio{volume="data"} > 0.85
        for: 5m
        labels:
          severity: warning
        annotations:
          summary: Kept's data disk is over 85% full

      - alert: KeptUpdateAvailable
        expr: kept_update_available == 1
        for: 1h
        labels:
          severity: info
        annotations:
          summary: A new Kept release is available
```

36 часов и 85 % совпадают с собственными оповещениями Kept для администраторов
([как следить за копиями](/ru/admin/backups/#как-следить-за-копиями)). Условие `> 0` не даёт правилу об устаревшей
копии сработать, пока Kept не сделал первую: до этого метрика равна 0.

## См. также

- [Мониторинг](/ru/admin/observability/): проверки состояния, метрики, журналы, трассировка и отчёты об ошибках.
- [Резервные копии](/ru/admin/backups/): как их включить.
- [Устранение неполадок](/ru/admin/troubleshooting/), если сработало оповещение.
