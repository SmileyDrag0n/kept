---
title: Kept по HTTPS
description: Зачем Kept нужен HTTPS и как его получить — Caddy из compose.full.yaml, Tailscale, NetBird, Twingate, Cloudflare Tunnel или собственный прокси.
sidebar:
  order: 2
---

Kept работает и по обычному HTTP, но телефон считает такой адрес небезопасным, и кое-что перестаёт
работать:

- **камера** (вместо неё Kept предлагает выбрать файл),
- **установка Kept** на экран «Домой» и работа офлайн с него,
- **push-уведомления**,
- **геопозиция**.

`localhost` считается безопасным, а адрес в локальной сети по HTTP — нет. Если в `KEPT_PUBLIC_URL`
указан `https:`, Kept также помечает свои cookie как `Secure` и отправляет HSTS; `KEPT_HSTS=off`
сбрасывает его, если на том же имени хоста есть сервисы на обычном http
([HSTS](/ru/install/reverse-proxy/#hsts)).

В некоторых действиях Kept отказывает совсем, пока в `KEPT_PUBLIC_URL` указан `http:`, даже на
`localhost`, потому что они выдают или меняют секрет: показать секретное значение, сделать экспорт с
секретными значениями, открыть секреты экспорта при импорте, создать токен доступа в браузере,
подключить приложение по OAuth, скачать набор для восстановления, изменить или проверить настройки
резервного копирования. Экспорт без секретных значений работает, импорт без них — тоже. Кроме того, по
HTTP сеансы короче. Пока Kept открыт по HTTP, в списке «С чего начать» на главной первым стоит
«Перевести Kept на HTTPS», пока администратор не выберет «Остаюсь в домашней сети». Всё, что работает
по обычному HTTP, — в одной таблице: [Kept в домашней сети](/ru/install/home-network/).

Какой бы способ вы ни выбрали, укажите в `KEPT_PUBLIC_URL` адрес `https://`, по которому будут
открывать Kept, и перезапустите Kept.

## Профиль Caddy в Compose

Для доменного имени, которое указывает на этот компьютер, если порты 80 и 443 доступны из интернета
(через них Caddy подтверждает домен для Let's Encrypt или ZeroSSL). Caddy входит в
`compose.full.yaml`, а не в `compose.yaml` ([Caddy и Ollama](/ru/install/compose/#caddy-и-ollama)):

```sh
# in .env
COMPOSE_FILE=compose.full.yaml
KEPT_DOMAIN=kept.example.org
KEPT_PUBLIC_URL=https://kept.example.org
```

Caddy читает `docker/caddy/Caddyfile` рядом с Compose-файлом. В копии репозитория есть оба файла; если
Kept установлен без неё, скачайте их один раз:

```sh
curl -fsSLO https://raw.githubusercontent.com/keptinventory/kept/v1.14.17/compose.full.yaml
mkdir -p docker/caddy
curl -fsSLo docker/caddy/Caddyfile https://raw.githubusercontent.com/keptinventory/kept/v1.14.17/docker/caddy/Caddyfile
docker compose --profile https up -d
```

Без этого файла `docker compose --profile https up -d` остановится с ошибкой «bind source path does not
exist». Вместо Caddy подойдёт любой другой прокси: он перенаправляет запросы на порт Kept, как описано
в разделах ниже.

Caddy получает и продлевает сертификат и передаёт все запросы Kept. Compose даёт Caddy постоянный адрес
в своей сети и передаёт этот адрес Kept в `KEPT_TRUSTED_PROXIES`, поэтому Kept верит `X-Forwarded-For`
только от Caddy. После этого обычный HTTP можно оставить только на loopback-адресе:
`KEPT_HTTP_PORT=127.0.0.1:8080`.

Если `172.29.72.0/24` пересекается с вашей локальной сетью, измените в `compose.full.yaml` всё вместе:
подсеть, её `ip_range`, `ipv4_address` у Caddy и `KEPT_TRUSTED_PROXIES`.

## Tailscale

Для Kept, который доступен только вашим устройствам, без открытых в интернет портов. На компьютере с
Kept, если для вашей сети Tailscale включены HTTPS-сертификаты, команда

```sh
tailscale serve --bg 8080
```

откроет Kept по адресу `https://<machine>.<tailnet>.ts.net` с настоящим сертификатом для любого
устройства в этой сети. Укажите этот адрес в `KEPT_PUBLIC_URL`.

Прокси Tailscale работает на том же компьютере и подключается к Kept с `127.0.0.1`: пока вы не внесёте
его в доверенные, Kept видит все запросы как пришедшие оттуда. Если сервером пользуется один дом, это
важно только для [блокировки при настройке](/ru/install/reverse-proxy/#блокировка-при-настройке).

## NetBird

Обратный прокси NetBird даёт порту устройства публичный адрес `https://` с сертификатом:

```sh
netbird expose 8080
```

Команда выведет адрес. Укажите его в `KEPT_PUBLIC_URL` (или свой домен — с
`--with-custom-domain kept.example.org`, сначала настроив его в NetBird). Адрес публичный, если не
выбрать для этого сервиса в панели NetBird **NetBird-Only Access**: тогда он доступен только вашим
устройствам. Сначала администратор аккаунта должен включить **Peer Expose** в разделе Settings →
Clients.

## Twingate

Twingate делает Kept доступным для ваших устройств без открытых портов, но сертификат нужен свой: дайте
Kept имя хоста на своём домене (`kept.example.org`), получите для него сертификат через проверку DNS
(это умеют Caddy, Traefik и cert-manager) и добавьте это имя хоста как ресурс Twingate. Укажите в
`KEPT_PUBLIC_URL` адрес `https://kept.example.org`.

## Cloudflare Tunnel

Для публичного адреса без открытых портов. Cloudflare открывает имя хоста по HTTPS и передаёт запросы
Kept через `cloudflared`:

```sh
cloudflared tunnel login
cloudflared tunnel create kept
cloudflared tunnel route dns kept kept.example.org
cloudflared tunnel run kept
```

с таким `~/.cloudflared/config.yml`:

```yaml
tunnel: kept
credentials-file: <home>/.cloudflared/<tunnel id>.json
ingress:
  - hostname: kept.example.org
    service: http://localhost:8080
  - service: http_status:404
```

Укажите в `KEPT_PUBLIC_URL` адрес `https://kept.example.org`. Перед ним можно поставить вход через
Cloudflare Access. Публичный адрес нужен и веб-приложениям вроде claude.ai, чтобы
[подключиться к MCP-серверу Kept](/ru/users/mcp-clients/#connect-as-a-connector-oauth).

`cloudflared`, как и другие туннели на этой странице, обращается к Kept с того же компьютера; внесите
его в доверенные, как описано в разделе
[об обратном прокси](/ru/install/reverse-proxy/#доверяйте-прокси-и-только-ему).

## Собственный обратный прокси

Подойдёт любой прокси, который принимает TLS и передаёт запросы на порт 8080. О трёх важных настройках
читайте в руководстве [За обратным прокси](/ru/install/reverse-proxy/).

## Сертификат, которому доверяют только ваши устройства

В локальной сети без домена можно создать через mkcert сертификат для адреса компьютера и подключить
его в любом прокси с TLS. Но тогда каждый телефон должен доверять корневому сертификату mkcert: на
iPhone для этого нужно установить его как профиль и включить полное доверие в разделе «Настройки →
Основные → Об этом устройстве → Настройки доверия сертификатов». С Tailscale обычно проще.
