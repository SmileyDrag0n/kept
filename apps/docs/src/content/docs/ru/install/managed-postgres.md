---
title: Управляемый Postgres
description: Запустите Kept на PostgreSQL 18 у провайдера — какие провайдеры подходят и каким SQL создать роли и расширения Kept.
sidebar:
  order: 5
---

Вместо встроенного PostgreSQL Kept может использовать управляемый. Нужны **PostgreSQL 18** и три
расширения в схеме `public`: `pg_trgm`, `unaccent` и `vector` (pgvector).

## Какие провайдеры подходят

По документации самих провайдеров на 6 октября 2026 года; ни с одним из них Kept ещё не запускали.

| Провайдер | PostgreSQL 18 | Примечания |
|---|---|---|
| AWS RDS for PostgreSQL | да | Расширения создаёт главный пользователь. Если администратор сузил `rds.allowed_extensions`, укажите там все три. |
| Google Cloud SQL | да | Их создаёт стандартный пользователь `postgres` (участник `cloudsqlsuperuser`). |
| Azure Database for PostgreSQL, гибкий сервер | да | **Сначала разрешите расширения:** добавьте `pg_trgm,unaccent,vector` в параметр сервера `azure.extensions`, затем выполните SQL от имени администратора сервера. |
| DigitalOcean Managed PostgreSQL | да | **Только Standard Edition**, от имени `doadmin`. В Advanced Edition нельзя создавать расширения, поэтому Kept на нём работать не может. |
| Neon | да | Их создаёт собственная роль проекта (участник `neon_superuser`). |
| Supabase | **нет** | PostgreSQL 18 там нет, а расширения попадают в схему `extensions`, а не `public`. |

## SQL

`pg_trgm` и `unaccent` — доверенные расширения, а `vector` из pgvector — нет, поэтому обычный
пользователь без прав суперпользователя создать его не может. Выполните этот код **от имени
администратора у провайдера**, подключившись к базе данных, которую будет использовать Kept. Вместо `…`
подставьте свои пароли, а вместо `<database>` — имя базы данных:

```sql
-- Azure: allow-list pg_trgm,unaccent,vector in azure.extensions first.
CREATE ROLE kept_owner  LOGIN PASSWORD '…' NOSUPERUSER NOCREATEROLE NOCREATEDB NOBYPASSRLS;
CREATE ROLE kept_app    LOGIN PASSWORD '…' NOSUPERUSER NOCREATEROLE NOCREATEDB NOBYPASSRLS;
CREATE ROLE kept_auth   LOGIN PASSWORD '…' NOSUPERUSER NOCREATEROLE NOCREATEDB NOBYPASSRLS;
CREATE ROLE kept_system LOGIN PASSWORD '…' NOSUPERUSER NOCREATEROLE NOCREATEDB NOBYPASSRLS;
-- A request can't run away or sit idle inside a transaction.
ALTER ROLE kept_app SET statement_timeout = '15s';
ALTER ROLE kept_app SET idle_in_transaction_session_timeout = '30s';
CREATE EXTENSION IF NOT EXISTS pg_trgm  WITH SCHEMA public;
CREATE EXTENSION IF NOT EXISTS unaccent WITH SCHEMA public;
CREATE EXTENSION IF NOT EXISTS vector   WITH SCHEMA public;
-- A non-superuser admin may hand ownership to a role only while it is a member of that role.
GRANT kept_owner TO CURRENT_USER;
ALTER DATABASE <database> OWNER TO kept_owner;
ALTER SCHEMA public OWNER TO kept_owner;
REVOKE kept_owner FROM CURRENT_USER;
```

Все команды проверены локально на PostgreSQL 18.6 от имени пользователя без прав суперпользователя, с
теми атрибутами, которые Azure указывает для своего администратора; больше прав потребовала только
`CREATE EXTENSION vector`, и их даёт роль администратора у провайдера.

Два тайм-аута у `kept_app` важны: собственная установка Kept через Compose задаёт такие же, а миграции
задать их не могут (роль владельца не вправе менять другие роли).

## Четыре учётные записи

| Переменная | Учётная запись | Для чего |
|---|---|---|
| `KEPT_DATABASE_URL` | `kept_app` | все запросы, с защитой на уровне строк |
| `KEPT_AUTH_DATABASE_URL` | `kept_auth` | вход |
| `KEPT_SYSTEM_DATABASE_URL` | `kept_system` | фоновые задачи и первоначальная настройка |
| `KEPT_OWNER_DATABASE_URL` | `kept_owner` | `kept migrate`, `kept admin` и дамп для резервной копии |

**Никогда не указывайте ни в одной из них администратора у провайдера.** Некоторые провайдеры дают ему
`BYPASSRLS` (`doadmin` в DigitalOcean, `neon_superuser` в Neon), а это отключило бы защиту на уровне
строк, которая отделяет данные одного дома от данных другого. У всех четырёх ролей Kept задано
`NOBYPASSRLS`.

Большинство провайдеров требует TLS: добавьте в каждый URL параметр `sslmode` со значением из их
документации.
