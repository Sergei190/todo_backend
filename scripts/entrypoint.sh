#!/bin/bash
set -e


wait_for_service() {
    local host="$1"
    local port="$2"
    local service_name="$3"

    echo "Ожидание готовности $service_name ($host:$port)..."

    while ! nc -z "$host" "$port"; do
      sleep 1
    done

    echo "$service_name ($host:$port) готов."
}

SERVICE_TYPE=${1:-"django"}

if [[ "$SERVICE_TYPE" == "django" || "$SERVICE_TYPE" == "celery-worker" || "$SERVICE_TYPE" == "celery-beat" ]]; then
    wait_for_service "$DB_HOST" "$DB_PORT" "PostgreSQL"
fi

if [[ "$SERVICE_TYPE" == "django" || "$SERVICE_TYPE" == "bot" || "$SERVICE_TYPE" == "celery-worker" || "$SERVICE_TYPE" == "celery-beat" ]]; then
    wait_for_service "$REDIS_HOST" "$REDIS_PORT" "Redis"
fi

case "$SERVICE_TYPE" in
    "django")
        echo "Запуск Django-приложения..."
        python manage.py migrate --noinput
        exec uvicorn todo_project.asgi:application --host 0.0.0.0 --port 8000 --reload
        ;;

    "bot")
        echo "Запуск Telegram-бота..."
        exec python -m bot.main
        ;;

    "celery-worker")
        echo "Запуск Celery-воркера..."
        exec celery -A todo_project.celery_app worker --loglevel=info
        ;;

    "celery-beat")
        echo "Запуск Celery Beat (планировщик)..."
        exec celery -A todo_project.celery_app beat --loglevel=info
        ;;

    *)
        echo "Неизвестный тип сервиса: $SERVICE_TYPE"
        echo "Использование: $0 [django|bot|celery-worker|celery-beat]"
        exit 1
        ;;
esac