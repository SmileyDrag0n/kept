---
title: Восстановление и его проверка
description: Верните резервную копию в новую пустую базу данных, убедитесь, что всё совпадает, поставьте её на место прежней — и повторяйте это каждый месяц для проверки.
sidebar:
  order: 2
---

Kept восстанавливает **только в новую пустую базу данных**, проверяет её, а замену оставляет вам. Базу, в
которой уже что-то есть, он не примет, поэтому восстановить копию поверх рабочей базы по ошибке нельзя.

## Восстановление

1. **Посмотрите список снапшотов:**

   ```sh
   docker compose run --rm --no-deps --entrypoint kept kept admin backup --list
   ```

   Команда запускается в одноразовом контейнере `kept`, у которого есть том с данными, ключи, учётная
   запись владельца (`compose.yaml` даёт её начиная с 1.14.9) и настройки резервного копирования (из `.env`
   или сохранённые в разделе «Администрирование → Резервные копии»; см.
   [резервные копии](/ru/admin/backups/#как-включить)).

2. **Создайте пустую базу данных** рядом с рабочей, от имени суперпользователя:

   ```sh
   docker compose exec db psql -U postgres -c "CREATE DATABASE kept_restored OWNER kept_owner"
   docker compose exec db psql -U postgres -d kept_restored -c \
     "CREATE EXTENSION pg_trgm; CREATE EXTENSION unaccent; CREATE EXTENSION vector; ALTER SCHEMA public OWNER TO kept_owner;"
   ```

   На управляемом Postgres вместо этого выполните для новой базы строки о расширениях и владельце из
   [SQL для провайдера](/ru/install/managed-postgres/#sql).

3. **Восстановите в неё копию**, сначала загрузив `.env` в оболочку (`set -a; . ./.env; set +a`):

   ```sh
   docker compose run --rm --no-deps --entrypoint kept \
     -e KEPT_OWNER_DATABASE_URL="postgres://kept_owner:${KEPT_DB_OWNER_PASSWORD}@db:5432/kept_restored" \
     kept admin restore <snapshot>
   ```

   Kept достаёт из снапшота базу данных и файлы, сверяет дамп с манифестом, проверяет, что `pg_restore`
   подходит к основной версии сервера и что расширения есть, восстанавливает всё одной транзакцией, а затем
   сравнивает с манифестом **число строк и дайджест данных каждой таблицы**: если данные хотя бы одной
   таблицы отличаются, даже при том же числе строк, восстановление считается неудачным. Файлы возвращаются
   в хранилище, указанное в `KEPT_STORAGE`, и у каждого проверяется SHA-256. В конце выводятся команды для
   замены базы.

4. **Замените базу**, остановив Kept, от имени суперпользователя:

   ```sh
   docker compose stop kept
   docker compose exec db psql -U postgres -c "ALTER DATABASE kept RENAME TO kept_before_restore"
   docker compose exec db psql -U postgres -c "ALTER DATABASE kept_restored RENAME TO kept"
   docker compose up -d
   ```

   Сохраните `kept_before_restore`, пока не убедитесь, что всё в порядке, а затем удалите её.

Чтобы переименовать базу данных, нужен суперпользователь, а у Kept такой учётной записи нет: поэтому он
выводит эти команды, а не выполняет их сам.

## Если сервер потерян

На новом компьютере установите Kept, как описано в руководстве
[Установка через Docker Compose](/ru/install/compose/), и до первого запуска внесите в `.env` **ключи из
набора для восстановления** (`KEPT_SECRET_KEY`, `KEPT_AUTH_SECRET`, а также `KEPT_SECRET_KEY_VERSION` и
`KEPT_SECRET_KEYS_RETIRED`, если они есть в наборе), а место резервных копий и пароль от них — в
`compose.override.yaml`. Затем:

```sh
docker compose up -d db
docker compose run --rm --no-deps --entrypoint kept kept admin backup --list
docker compose run --rm --no-deps --entrypoint kept kept admin restore <snapshot>
docker compose up -d
```

База данных `kept` в новой установке ещё пустая (сервис `migrate` пока не запускался), поэтому
восстанавливать можно прямо в неё, и заменять ничего не нужно. Без ключей вернётся всё, кроме секретных
значений и ключей ИИ: прочитать их не получится.

## Ежемесячная проверка

Резервная копия, которую никто не пробовал восстановить, — это надежда, а не резервная копия. Раз в месяц
восстанавливайте последний снапшот во временную базу данных, и пусть Kept её сверит (`.env` загружен, как
описано выше):

```sh
docker compose exec db psql -U postgres -c "CREATE DATABASE kept_drill OWNER kept_owner"
docker compose exec db psql -U postgres -d kept_drill -c \
  "CREATE EXTENSION pg_trgm; CREATE EXTENSION unaccent; CREATE EXTENSION vector; ALTER SCHEMA public OWNER TO kept_owner;"
docker compose run --rm --no-deps --entrypoint kept kept admin backup drill \
  --into "postgres://kept_owner:${KEPT_DB_OWNER_PASSWORD}@db:5432/kept_drill"
docker compose exec db psql -U postgres -c "DROP DATABASE kept_drill"
```

При проверке восстанавливается последний успешный снапшот, сравниваются число строк и дайджесты,
проверяется SHA-256 у 50 файлов (`--all-files` проверяет все), а результат записывается в **рабочую** базу
данных, и оповещение «Пора проверить восстановление» в разделе «Администрирование → Статус» закрывается.
Рабочие данные при этом не меняются.

## Проверка репозитория

Фоновый процесс проверяет репозиторий каждую неделю (`restic check`). Чтобы проверить его сейчас или ещё и
прочитать часть данных:

```sh
docker compose run --rm --no-deps --entrypoint kept kept admin backup verify --read-data 5%
```

Если файлы хранятся в S3, эта команда также сверяет с бакетом каждый файл из манифеста. Если после сбоя в
репозитории осталась старая блокировка, её снимет `kept admin backup unlock`; пока идёт копирование, эта
команда не сработает.
