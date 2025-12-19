import sys
sys.path.append('/app')

import aiohttp
from typing import Optional, Dict, Any, List
from ..config import API_BASE_URL

class ApiClient:
    """
    Асинхронный клиент для взаимодействия с Django API.
    """
    def __init__(self, base_url: str = API_BASE_URL):
        self.base_url = base_url

    async def _make_request(
        self,
        method: str,
        endpoint: str,
        json_data: Optional[Dict[str, Any]] = None,
        params: Optional[Dict[str, Any]] = None
    ) -> Optional[Dict[str, Any]]:
        """
        Внутренний метод для выполнения HTTP-запроса.
        """
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        headers = {"Content-Type": "application/json"}

        async with aiohttp.ClientSession() as session:
            try:
                async with session.request(
                    method=method,
                    url=url,
                    json=json_data,
                    params=params,
                    headers=headers
                ) as response:
                    if response.status in (200, 201, 204):
                        if response.status == 204:
                            return {}
                        return await response.json()
                    else:
                        print(f"Ошибка API: {response.status}, {await response.text()}")
                        return None
            except aiohttp.ClientError as e:
                print(f"Ошибка соединения с API: {e}")
                return None

    async def get_user_tasks(self, user_id: int) -> Optional[List[Dict[str, Any]]]:
        """
        Получает список задач для конкретного пользователя.
        Предполагается, что API возвращает список задач, фильтруемых по user_id на бэкенде.
        """
        endpoint = 'queries/tasks/'
        return await self._make_request('GET', endpoint)

    async def create_task(
        self,
        title: str,
        description: str,
        due_date: Optional[str],
    ) -> bool:
        """
        Создаёт новую задачу через API.
        """
        endpoint = 'commands/tasks/'
        payload = {
            "title": title,
            "description": description,
            "due_date": due_date,
        }
        result = await self._make_request('POST', endpoint, json_data=payload)
        return result is not None

    async def get_all_categories(self) -> Optional[List[Dict[str, Any]]]:
        """
        Получает список всех категорий.
        """
        endpoint = 'queries/categories/'
        return await self._make_request('GET', endpoint)

    async def create_category(self, name: str, description: str = "") -> bool:
        """
        Создаёт новую категорию.
        """
        endpoint = 'commands/categories/'
        payload = {
            "name": name,
            "description": description
        }
        result = await self._make_request('POST', endpoint, json_data=payload)
        return result is not None