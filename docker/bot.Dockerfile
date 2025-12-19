FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

RUN apt-get update \
    && apt-get install -y --no-install-recommends \
        netcat-openbsd \
        build-essential \
        gcc \
    && rm -rf /var/lib/apt/lists/*

COPY telegram_bot/requirements.txt /app/requirements.txt
WORKDIR /app
RUN pip install --no-cache-dir -r requirements.txt

COPY telegram_bot/ /app/bot/
COPY shared/ /app/shared/
COPY scripts/ /app/scripts/

RUN chmod +x /app/scripts/entrypoint.sh
RUN chmod +x /app/scripts/wait-for-it.sh

WORKDIR /app/bot

CMD ["/app/scripts/entrypoint.sh", "bot"]