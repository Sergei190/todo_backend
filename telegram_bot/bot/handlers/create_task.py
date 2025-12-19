from aiogram import Router, types
from aiogram.filters import Command
from aiogram.types import Message
from aiogram_dialog import DialogManager, StartMode

from ..dialogs.create_task_dialog import CREATE_TASK_DIALOG

router = Router(name=__name__)


@router.message(Command("new_task"))
async def cmd_start_create_task(message: Message, dialog_manager: DialogManager):
    """
    Обработчик команды /new_task.
    Запускает диалог создания задачи.
    """
    await dialog_manager.start(state=CREATE_TASK_DIALOG.START, mode=StartMode.RESET_STACK)