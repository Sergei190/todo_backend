from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth import get_user_model
from .models.task import Task
from .services.notification_service import send_task_reminder_async

User = get_user_model()

@receiver(post_save, sender=Task)
def notify_task_created(sender, instance, created, **kwargs):
    if created:
        pass