from typing import TypedDict, Optional, List, Union
from datetime import datetime


class TaskCreateRequestDTO(TypedDict):
    """
    DTO для запроса на создание задачи.
    """
    title: str
    description: str
    due_date: Optional[Union[str, datetime]]


class TaskUpdateRequestDTO(TypedDict, total=False):
    """
    DTO для запроса на обновление задачи.
    """
    title: str
    description: str
    due_date: Optional[Union[str, datetime]]
    completed: bool


class TaskResponseDTO(TypedDict):
    """
    DTO для ответа API с информацией о задаче.
    Используется в боте для отображения данных.
    """
    id: str
    title: str
    description: str
    created_at: Union[str, datetime]
    due_date: Optional[Union[str, datetime]]
    completed: bool
    categories: List[dict]
    user_id: int


class CategoryCreateRequestDTO(TypedDict):
    """
    DTO для запроса на создание категории.
    """
    name: str
    description: str


class CategoryResponseDTO(TypedDict):
    """
    DTO для ответа API с информацией о категории.
    """
    id: str
    name: str
    description: str


class ApiResponseDTO(TypedDict, total=False):
    """
    DTO для общего формата ответа API.
    Может содержать данные, ошибки и т.д.
    """
    success: bool
    data: Union[dict, list, None]
    error: Optional[str]