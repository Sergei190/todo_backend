from typing import TypedDict, NewType, Union
from datetime import datetime
from decimal import Decimal

TaskId = NewType('TaskId', str)
CategoryId = NewType('CategoryId', str)
UserId = NewType('UserId', int)

class TaskCreateDTO(TypedDict):
    """
    DTO для создания новой задачи.
    """
    title: str
    description: str
    due_date: Union[datetime, str, None]
    user_id: UserId
    category_ids: list[CategoryId]

class TaskUpdateDTO(TypedDict, total=False):
    """
    DTO для обновления задачи.
    """
    title: str
    description: str
    due_date: Union[datetime, str, None]
    completed: bool
    category_ids: list[CategoryId]

class TaskResponseDTO(TypedDict):
    """
    DTO для передачи данных задачи клиенту (например, в API ответе).
    """
    id: TaskId
    title: str
    description: str
    created_at: datetime
    due_date: Union[datetime, None]
    completed: bool
    categories: list[dict]
    user_id: UserId

class CategoryCreateDTO(TypedDict):
    """
    DTO для создания новой категории.
    """
    name: str
    description: str

class CategoryResponseDTO(TypedDict):
    """
    DTO для передачи данных категории клиенту.
    """
    id: CategoryId
    name: str
    description: str

JsonDict = dict[str, Union[str, int, float, bool, list, dict]]
ApiResponse = Union[dict, list]