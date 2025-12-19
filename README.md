# ToDo Backend

Этот проект представляет собой систему управления задачами (ToDo List) с веб-интерфейсом на Django и Telegram-ботом, связанными через REST API. Проект развернут с использованием Docker.

## Функционал

- **Django Backend:**
  - Управление задачами и категориями (CRUD).
  - Административный интерфейс для управления данными.
  - REST API для взаимодействия с внешними сервисами (например, Telegram-ботом).
  - Поддержка пользователей (через встроенную модель `auth.User`).
  - Уведомления о просроченных задачах через Celery и Redis.
  - Часовой пояс: `America/Adak`.

- **Telegram-бот (aiogram):**
  - Просмотр списка задач пользователя.
  - Добавление новых задач через диалог.
  - Получение уведомлений о просроченных задачах.

## Технологии

- **Backend:** Django, Django REST Framework
- **Бот:** aiogram, aiogram-dialog
- **База данных:** PostgreSQL
- **Очереди/Уведомления:** Celery, Redis
- **Контейнеризация:** Docker, Docker Compose
- **Язык:** Python 3.11

## Установка и запуск

1.  **Установите Docker и Docker Compose.**

2.  **Склонируйте репозиторий (или распакуйте архив):**

    ```bash
    git clone <url_вашего_репозитория> todo_backend
    cd todo_backend
    ```

3.  **(Опционально) Настройте `.env` файл.**

    Убедитесь, что в корне проекта рядом с `docker-compose.yml` находится файл `.env` с настройками (токены, пароли, адреса). Пример содержимого `.env`:

    ```env
    DJANGO_SECRET_KEY=your-super-secret-key-here-change-it-in-production
    DJANGO_DEBUG=True
    DJANGO_ALLOWED_HOSTS=*

    DB_NAME=postgres
    DB_USER=postgres
    DB_PASSWORD=Ser19052001
    DB_HOST=localhost # или host.docker.internal, если используется внешняя БД
    DB_PORT=5432

    REDIS_HOST=redis
    REDIS_PORT=6379
    CELERY_BROKER_URL=redis://redis:6379/0
    CELERY_RESULT_BACKEND=redis://redis:6379/0

    TELEGRAM_BOT_TOKEN=8480572887:AAEVUyB8kqnFkKxuNNqTNnkqN_QRl9ffxg0
    API_BASE_URL=http://django:8000/api/

    CORS_ALLOWED_ORIGINS=http://localhost:3000,http://127.0.0.1:3000
    ```

    > **Важно:** Замените `TELEGRAM_BOT_TOKEN` на токен вашего бота от `@BotFather`.  
    > Если вы используете **внешнюю** PostgreSQL (не в Docker), измените `DB_HOST` на `host.docker.internal` (macOS/Windows) или `host-gateway` (Linux) и убедитесь, что БД доступна. В таком случае, сервис `postgres` в `docker-compose.yml` можно удалить.

4.  **Запустите проект:**

    ```bash
    docker-compose up --build
    ```

    > Флаг `--build` пересобирает образы Docker, если были изменения в `Dockerfile` или зависимостях.

5.  **Дождитесь запуска всех сервисов.**

    В терминале вы увидите логи запуска. Когда все контейнеры будут работать, вы увидите, например, что бот начал поллинг:

    ```
    bot-1            | INFO:aiogram.dispatcher:Run polling for bot @Py_jhfd_bot id=8480572887 - 'psych_bot'
    ```

6.  **Используйте приложение.**

    - **Django Admin:** `http://localhost:8000/admin/`
    - **Telegram-бот:** Найдите в Telegram `@Py_jhfd_bot` и начните с команды `/start`.