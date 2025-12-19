#!/bin/bash

set -e

usage() {
  cat << EOF
Использование:
    $0 host:port [host:port ...] [-t timeout] [-- command args]

Опции:
    -h, --help          Показать это сообщение и выйти
    -t, --timeout=TIMEOUT
                        Таймаут ожидания в секундах (по умолчанию 15)
    --                  Разделитель между хостами/портами и командой
                        (если указана)

Пример:
    $0 postgres:5432 redis:6379 -t 30 -- python manage.py runserver
EOF
}

TIMEOUT=15
QUIET=0
COMMAND_ARGS=()

while [[ $# -gt 0 ]]; do
  case "$1" in
    -h | --help)
      usage
      exit 0
      ;;
    -t | --timeout)
      TIMEOUT="$2"
      shift 2
      ;;
    --timeout=*)
      TIMEOUT="${1#*=}"
      shift 1
      ;;
    --)
      shift
      COMMAND_ARGS=("$@")
      break
      ;;
    *:*)
      HOSTS+=("$1")
      shift 1
      ;;
    *)
      echo "Неизвестный аргумент: $1"
      usage
      exit 1
      ;;
  esac
done

wait_for_port() {
    local host="$1"
    local port="$2"
    local timeout="$3"
    local start_ts=$(date +%s)
    local end_ts=$((start_ts + timeout))

    echo "Ожидание доступности $host:$port..."

    while [[ $(date +%s) -lt $end_ts ]]; do
        if exec 6<>/dev/tcp/$host/$port; then
            exec 6<&-
            exec 6>&-
            echo "Соединение с $host:$port успешно установлено."
            return 0
        fi
        sleep 1
    done

    echo "Таймаут ожидания $host:$port ($timeout сек)."
    return 1
}

for host_port in "${HOSTS[@]}"; do
    IFS=':' read -r host port <<< "$host_port"
    if [[ -z "$host" || -z "$port" ]]; then
        echo "Некорректный формат хост:порт: $host_port"
        exit 1
    fi
    if ! wait_for_port "$host" "$port" "$TIMEOUT"; then
        exit 1
    fi
done

if [ ${#COMMAND_ARGS[@]} -gt 0 ]; then
    echo "Запуск команды: ${COMMAND_ARGS[*]}"
    exec "${COMMAND_ARGS[@]}"
fi