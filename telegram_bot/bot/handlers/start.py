from aiogram import Router, types
from aiogram.filters import Command
from aiogram.types import Message

router = Router(name=__name__)

@router.message(Command("start"))
async def cmd_start(message: Message):
    """
    Обработчик команды /start.
    Приветствует пользователя и предоставляет информацию о боте и доступных командах.
    """
    welcome_text = (
        "👋 Привет! Я бот для управления вашим списком задач (ToDo List).\n\n"
        "<b>Доступные команды:</b>\n"
        "📝 /new_task — Создать новую задачу\n"
        "📋 /tasks — Показать список ваших задач\n"
        "/help — Показать это сообщение снова"
    )
    await message.answer(welcome_text, parse_mode="HTML")