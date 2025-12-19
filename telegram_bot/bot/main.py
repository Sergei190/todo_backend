import asyncio
import logging

from .config import TELEGRAM_BOT_TOKEN

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram_dialog import DialogManager, setup_dialogs

from .handlers import start, list_tasks, create_task
from .dialogs.create_task_dialog import CREATE_TASK_DIALOG

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

bot = Bot(
    token=TELEGRAM_BOT_TOKEN,
    default=DefaultBotProperties(
        parse_mode=ParseMode.HTML
    )
)
dp = Dispatcher()


async def main():
    """
    Основная асинхронная функция запуска бота.
    """
    dp.include_router(start.router)
    dp.include_router(list_tasks.router)
    dp.include_router(create_task.router)

    dp.include_router(CREATE_TASK_DIALOG)
    setup_dialogs(dp)

    logger.info("Бот запускается...")
    try:
        await dp.start_polling(bot, skip_updates=True)
    except KeyboardInterrupt:
        logger.info("Бот остановлен пользователем.")
    finally:
        await bot.session.close()


if __name__ == '__main__':
    asyncio.run(main())