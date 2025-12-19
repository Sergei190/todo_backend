from django.contrib.auth.models import User
from django.db import models
from todo_project.apps.core.models import BaseModel

class UserProfile(BaseModel):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    telegram_chat_id = models.CharField(max_length=100, unique=True, null=True, blank=True, verbose_name="Telegram Chat ID")

    def __str__(self):
        return f"Profile of {self.user.username}"