from aiogram import F
from aiogram.types import CallbackQuery, Message
from aiogram_dialog import Dialog, Window, DialogManager
from aiogram_dialog.widgets.input import MessageInput
from aiogram_dialog.widgets.kbd import Button, Cancel, Row
from aiogram_dialog.widgets.text import Const, Format
from aiogram_dialog.widgets.media import StaticMedia
from ..services.api_client import ApiClient
from aiogram_dialog import StartMode
from aiogram.fsm.state import State, StatesGroup


class CreateTaskStates(StatesGroup):
    START = State()
    ENTER_TITLE = State()
    ENTER_DESCRIPTION = State()
    ENTER_DUE_DATE = State()
    CONFIRM = State()


async def on_title_input(message: Message, dialog: Dialog, manager: DialogManager, text: str):
    """Обработчик ввода названия задачи."""
    manager.dialog_data["title"] = text.strip()
    await message.answer(f"Название задачи: <b>{text}</b>. Теперь введите описание (или нажмите /skip).")
    await manager.next()


async def on_description_input(message: Message, dialog: Dialog, manager: DialogManager, text: str):
    """Обработчик ввода описания задачи."""
    manager.dialog_data["description"] = text.strip()
    await message.answer("Введите дату выполнения задачи в формате ГГГГ-ММ-ДД (или /skip для пропуска).")
    await manager.next()


async def on_due_date_input(message: Message, dialog: Dialog, manager: DialogManager, text: str):
    """Обработчик ввода срока выполнения задачи."""
    import re
    date_pattern = r'^\d{4}-\d{2}-\d{2}$'
    if text.lower() != '/skip' and not re.match(date_pattern, text):
        await message.answer("❌ Неверный формат даты. Пожалуйста, введите дату в формате ГГГГ-ММ-ДД.")
        return

    manager.dialog_data["due_date"] = text if text.lower() != '/skip' else None
    await message.answer("Теперь подтвердите создание задачи.")
    await manager.next()


async def confirm_and_create(callback: CallbackQuery, button: Button, manager: DialogManager):
    """Обработчик подтверждения создания задачи."""
    data = manager.dialog_data
    user_id = callback.from_user.id

    title = data.get("title")
    description = data.get("description", "")
    due_date = data.get("due_date")

    api_client = ApiClient()

    try:
        success = await api_client.create_task(
            title=title,
            description=description,
            due_date=due_date,
            user_id=user_id
        )

        if success:
            await callback.message.edit_text("✅ Задача успешно создана!")
        else:
            await callback.message.edit_text("❌ Ошибка при создании задачи. Попробуйте позже.")

    except Exception as e:
        print(f"Ошибка при создании задачи: {e}")
        await callback.message.edit_text("❌ Произошла ошибка при отправке задачи.")

    await manager.done()

confirm_keyboard = Row(
    Button(Const("✅ Подтвердить"), id="confirm_create", on_click=confirm_and_create),
    Cancel(Const("❌ Отмена")),
)

CREATE_TASK_DIALOG = Dialog(
    Window(
        Const("Введите название задачи:"),
        MessageInput(on_title_input),
        state=CreateTaskStates.ENTER_TITLE,  # <-- ИСПРАВЛЕНО
    ),
    Window(
        Const("Введите описание задачи (или /skip):"),
        MessageInput(on_description_input),
        state=CreateTaskStates.ENTER_DESCRIPTION,  # <-- ИСПРАВЛЕНО
    ),
    Window(
        Const("Введите дату выполнения (ГГГГ-ММ-ДД) или /skip:"),
        MessageInput(on_due_date_input),
        state=CreateTaskStates.ENTER_DUE_DATE,
    ),
    Window(
        Format(
            "Подтвердите создание задачи:\n\n"
            "📝 <b>{title}</b>\n"
            "💬 {description}\n"
            "⏰ {due_date}"
        ),
        confirm_keyboard,
        state=CreateTaskStates.CONFIRM,
        getter=lambda data, **kwargs: {
            "title": data.get("title", "Без названия"),
            "description": data.get("description", "Без описания"),
            "due_date": data.get("due_date", "Без срока"),
        }
    )
)