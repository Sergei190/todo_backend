import os
from celery import Celery
from django.conf import settings

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'todo_project.settings')

app = Celery()

app.config_from_object('django.conf:settings', namespace='CELERY')

app.autodiscover_tasks()

@app.task
def check_overdue_tasks():
    """
    Задача, которая будет вызываться по расписанию.
    Вызывает команду Django для проверки просроченных задач.
    """
    from django.core.management import call_command
    call_command('check_tasks', verbosity=0)
    print("Проверка просроченных задач завершена.")