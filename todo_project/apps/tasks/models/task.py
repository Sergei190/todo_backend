from django.contrib.auth import get_user_model
from django.db import models
from todo_project.apps.core.models import BaseModel
from .category import Category

User = get_user_model()

class Task(BaseModel):
    title = models.CharField(max_length=255, verbose_name="Заголовок задачи")
    description = models.TextField(blank=True, null=True, verbose_name="Описание задачи")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")
    due_date = models.DateTimeField(null=True, blank=True, verbose_name="Срок выполнения")
    completed = models.BooleanField(default=False, verbose_name="Выполнена")

    categories = models.ManyToManyField(
        Category,
        blank=True,
        related_name='tasks',
        verbose_name="Категории"
    )

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='tasks',
        verbose_name="Пользователь",
        null=True,
        blank=True
    )

    class Meta:
        verbose_name = "Задача"
        verbose_name_plural = "Задачи"
        ordering = ['-created_at']

    def __str__(self):
        return self.title

    @property
    def is_overdue(self):
        from django.utils import timezone
        if self.due_date and not self.completed:
            return timezone.now() > self.due_date
        return False