# Support Bot

Pet-проект для знакомства с aiogram 3. Telegram бот техподдержки на базе Aiogram 3 + aiogram-dialog, PostgreSQL, Redis, Alembic.

## Требования

- Python 3.13
- Docker + Docker Compose

## Быстрый старт (Docker Compose)

1. Создайте `.env` на основе `.env.example` и заполните значения.
2. Примените миграции:

```bash
alembic upgrade head
```

3. Соберите и запустите:

```bash
docker compose up -d --build
```

Бот стартует автоматически и начнёт polling.

## Локальный запуск (без Docker)

1. Установите зависимости через uv:

```bash
uv sync
```

2. Создайте `.env` из `.env.example`.
3. Запустите миграции:

```bash
alembic upgrade head
```

4. Старт бота:

```bash
python -m app.main
```

## Основные команды

- `/start` — для пользователей, чтобы задать вопрос в техподдержку
- `/moderate` — модерация, просмотр активных тикетов
- `/admin` — для администраторов: отслеживание операторов, добавление и изменение

## Переменные окружения

См. `.env.example`:
- `BOT_TOKEN` — токен бота
- `BOT_ADMIN_IDS` — список admin Telegram ID через запятую
- `POSTGRES_*` — доступ к Postgres
- `REDIS_*` — доступ к Redis
- `LOGS_*` — уровень и формат логов

## Структура проекта

- `app/` — исходники бота
  - `bot/` — интерфейс Telegram (routers, dialogs, handlers, states, helpers)
  - `infrastructure/` — БД, миграции, репозитории, кэш
  - `settings/` — конфигурации и загрузка env
- `alembic.ini` — конфиг Alembic
- `docker-compose.yml` — сервисы Postgres, Redis и bot
- `Dockerfile` — контейнер бота
