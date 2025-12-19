import requests
from abc import ABC
from django.contrib.auth import get_user_model
import os

from todo_project.apps.common.interfaces import NotificationServiceInterface
from todo_project.celery_app import app

User = get_user_model()

TELEGRAM_BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')
TELEGRAM_BOT_API_URL = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}"

@app.task(bind=True, autoretry_for=(Exception,), retry_kwargs={'max_retries': 3})
def send_task_reminder_async(self, user_id: int, task_title: str, due_date):
    from todo_project.apps.users.models import UserProfile

    try:
        profile = UserProfile.objects.get(user_id=user_id)
        chat_id = profile.telegram_chat_id
        if not chat_id:
            print(f"Telegram chat ID не найден для пользователя {user_id}")
            return
    except UserProfile.DoesNotExist:
        print(f"Профиль не найден для пользователя {user_id}")
        return

    message = f"⚠️ Ваша задача '{task_title}' просрочена! Срок: {due_date}."
    url = f"{TELEGRAM_BOT_API_URL}/sendMessage"
    payload = {
        "chat_id": chat_id,
        "text": message,
        "parse_mode": "HTML"
    }

    try:
        response = requests.post(url, json=payload)
        if not response.ok:
            raise Exception(f"Telegram API error: {response.text}")
    except Exception as e:
        print(f"Ошибка при отправке уведомления в Telegram: {e}")
        raise

@app.task(bind=True, autoretry_for=(Exception,), retry_kwargs={'max_retries': 3})
def send_notification_async(self, recipient: str, message: str):
    """
    Асинхронная задача Celery для отправки общего уведомления.
    """
    chat_id = recipient
    url = f"{TELEGRAM_BOT_API_URL}/sendMessage"
    payload = {
        "chat_id": chat_id,
        "text": message,
        "parse_mode": "HTML"
    }

    try:
        response = requests.post(url, json=payload)
        if not response.ok:
            raise Exception(f"Telegram API error: {response.text}")
    except Exception as e:
        print(f"Ошибка при отправке уведомления в Telegram: {e}")
        raise


class NotificationService(NotificationServiceInterface):
    """
    Реализация интерфейса уведомлений.
    Отправляет уведомления асинхронно через Celery.
    """

    def send_task_reminder(self, user_id: int, task_title: str, due_date):
        """
        Отправляет уведомление пользователю о том, что срок задачи истёк.
        """
        send_task_reminder_async.delay(user_id, task_title, due_date)

    def send_notification(self, recipient: str, message: str):
        """
        Общий метод для отправки уведомления.
        """
        send_notification_async.delay(recipient, message)