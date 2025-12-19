from typing import Optional, List
from django.contrib.auth import get_user_model
from django.db import transaction

from todo_project.apps.common.interfaces import TaskServiceInterface
from todo_project.apps.tasks.models.task import Task
from todo_project.apps.tasks.models.category import Category
from todo_project.apps.tasks.services.notification_service import send_task_reminder_async

User = get_user_model()

class TaskService(TaskServiceInterface):
    """
    Реализация сервиса управления задачами.
    Содержит бизнес-логику, связанную с задачами.
    """
    def create_task(
        self,
        title: str,
        description: Optional[str],
        due_date: Optional['datetime'],
        user: User,
        category_ids: Optional[List[str]] = None
    ) -> Task:
        """
        Создаёт новую задачу, привязывает к пользователю и, опционально, к категориям.
        """
        with transaction.atomic():
            task = Task.objects.create(
                title=title,
                description=description,
                due_date=due_date,
                user=user
            )
            if category_ids:
                categories = Category.objects.filter(id__in=category_ids)
                task.categories.set(categories)
        return task

    def get_task_by_id(self, task_id: str) -> Optional[Task]:
        """
        Возвращает задачу по её ID или None, если не найдена.
        """
        try:
            return Task.objects.select_related('user').prefetch_related('categories').get(id=task_id)
        except Task.DoesNotExist:
            return None

    def update_task(
        self,
        task_id: str,
        title: Optional[str] = None,
        description: Optional[str] = None,
        due_date: Optional['datetime'] = None,
        completed: Optional[bool] = None,
        category_ids: Optional[List[str]] = None
    ) -> Optional[Task]:
        """
        Обновляет существующую задачу. Возвращает обновлённую задачу или None, если не найдена.
        """
        task = self.get_task_by_id(task_id)
        if not task:
            return None

        with transaction.atomic():
            if title is not None:
                task.title = title
            if description is not None:
                task.description = description
            if due_date is not None:
                task.due_date = due_date
            if completed is not None:
                task.completed = completed

            task.save()

            if category_ids is not None:
                categories = Category.objects.filter(id__in=category_ids)
                task.categories.set(categories)

        return task

    def delete_task(self, task_id: str) -> bool:
        """
        Удаляет задачу по ID. Возвращает True, если удаление прошло успешно.
        """
        task = self.get_task_by_id(task_id)
        if not task:
            return False
        task.delete()
        return True

    def list_tasks_for_user(self, user: User) -> List[Task]:
        """
        Возвращает список задач, принадлежащих пользователю.
        """
        return Task.objects.filter(user=user).select_related('user').prefetch_related('categories')

    def mark_task_completed(self, task_id: str) -> Optional[Task]:
        """
        Помечает задачу как выполненную.
        """
        return self.update_task(task_id, completed=True)

    def get_overdue_tasks_for_user(self, user: User) -> List[Task]:
        """
        Возвращает список просроченных задач для пользователя.
        """
        from django.utils import timezone
        return Task.objects.filter(
            user=user,
            due_date__lt=timezone.now(),
            completed=False
        ).select_related('user').prefetch_related('categories')