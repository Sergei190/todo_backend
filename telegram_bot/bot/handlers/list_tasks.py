import sys
import os
sys.path.append('/app')

from aiogram import Router, types
from aiogram.filters import Command
from aiogram.types import Message
from ..services.api_client import ApiClient
import shared.dto

router = Router(name=__name__)


@router.message(Command("tasks"))
async def cmd_list_tasks(message: Message):
    """
    Обработчик команды /tasks.
    Запрашивает у Django API список задач текущего пользователя и отправляет их в чат.
    """
    user_id = message.from_user.id
    api_client = ApiClient()

    try:
        tasks_data = await api_client.get_user_tasks(user_id)

        if not tasks_data:
            await message.answer("У вас пока нет задач.")
            return

        response_text_lines = ["📋 Ваши задачи:"]
        for task in tasks_data:
            title = task.get("title", "Без названия")
            created_at = task.get("created_at", "Неизвестно")
            completed = "✅" if task.get("completed") else "⏳"
            due_date = task.get("due_date", "Без срока")
            categories = ", ".join([cat["name"] for cat in task.get("categories", [])]) or "Без категории"

            line = (
                f"{completed} <b>{title}</b>\n"
                f"📅 Создано: {created_at}\n"
                f"⏰ Срок: {due_date if due_date else 'Не указан'}\n"
                f"🏷️ Категории: {categories}\n"
                "---"
            )
            response_text_lines.append(line)

        full_response = "\n".join(response_text_lines)
        await message.answer(full_response, parse_mode="HTML")

    except Exception as e:
        print(f"Ошибка при получении задач для пользователя {user_id}: {e}")
        await message.answer("Произошла ошибка при получении задач. Попробуйте позже.")