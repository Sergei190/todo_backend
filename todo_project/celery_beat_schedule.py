"""
Модуль для определения расписания задач Celery Beat.
Используется в celery_app.py или settings.py.
"""
from celery.schedules import crontab

CELERY_BEAT_SCHEDULE = {
    'check-overdue-tasks': {
        'task': 'todo_project.celery_app.check_overdue_tasks',
        'schedule': crontab(minute=0, hour='*/6'),
    },
    'daily-maintenance': {
        'task': 'some_other_app.tasks.daily_cleanup',
        'schedule': crontab(minute=0, hour=2),
    },
}

def get_celery_beat_schedule():
    """
    Возвращает словарь расписания задач.
    Полезно, если расписание зависит от настроек в БД или переменных окружения.
    """
    schedule = {}

    schedule['check-overdue-tasks'] = {
        'task': 'todo_project.celery_app.check_overdue_tasks',
        'schedule': crontab(minute=0, hour='*/6'),
    }

    return schedule