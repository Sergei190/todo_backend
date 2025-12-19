from abc import ABC, abstractmethod
from typing import Protocol, Any, Optional
from django.contrib.auth import get_user_model

User = get_user_model()

class TaskServiceInterface(Protocol):
    """
    Интерфейс для сервиса управления задачами.
    Определяет методы CRUD и другие бизнес-операции.
    """

    def create_task(
        self,
        title: str,
        description: Optional[str],
        due_date: Optional[Any],
        user: User,
        category_ids: Optional[list] = None
    ) -> Any:
        ...

    def get_task_by_id(self, task_id: str) -> Optional[Any]:
        ...

    def update_task(
        self,
        task_id: str,
        title: Optional[str] = None,
        description: Optional[str] = None,
        due_date: Optional[Any] = None,
        completed: Optional[bool] = None,
        category_ids: Optional[list] = None
    ) -> Optional[Any]:  # Updated Task instance or None
        ...

    def delete_task(self, task_id: str) -> bool:  # True if deleted
        ...

    def list_tasks_for_user(self, user: User) -> list[Any]:  # List of Task instances
        ...

    def mark_task_completed(self, task_id: str) -> Optional[Any]:  # Updated Task instance or None
        ...

class CategoryServiceInterface(Protocol):
    """
    Интерфейс для сервиса управления категориями.
    """

    def get_or_create_category(self, name: str, description: Optional[str] = None) -> Any:
        ...

    def get_all_categories(self) -> list[Any]:
        ...

    def get_category_by_id(self, category_id: str) -> Optional[Any]:
        ...

class NotificationServiceInterface(ABC):
    """
    Абстрактный класс (интерфейс) для отправки уведомлений.
    Может быть реализован через Telegram, Email и т.д.
    """

    @abstractmethod
    def send_task_reminder(self, user_id: int, task_title: str, due_date: Any):
        """
        Отправляет уведомление пользователю о том, что срок задачи истёк.
        """
        pass

    @abstractmethod
    def send_notification(self, recipient: str, message: str):
        """
        Общий метод для отправки уведомления.
        """
        pass