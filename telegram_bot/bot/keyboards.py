from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, KeyboardButton, ReplyKeyboardMarkup

def get_main_keyboard() -> ReplyKeyboardMarkup:
    """
    Возвращает основную клавиатуру с командами бота.
    """
    keyboard = [
        [KeyboardButton(text="📋 Список задач")],
        [KeyboardButton(text="📝 Новая задача")],
    ]
    return ReplyKeyboardMarkup(
        keyboard=keyboard,
        resize_keyboard=True,
        one_time_keyboard=True
    )

def get_categories_keyboard(categories: list) -> InlineKeyboardMarkup:
    """
    Возвращает inline-клавиатуру с кнопками категорий.
    """
    buttons = [
        [InlineKeyboardButton(text=cat['name'], callback_data=f"cat_{cat['id']}")]
        for cat in categories
    ]
    buttons.append([InlineKeyboardButton(text="⏭️ Пропустить", callback_data="skip_category")])
    return InlineKeyboardMarkup(inline_keyboard=buttons)

def get_confirmation_keyboard() -> InlineKeyboardMarkup:
    """
    Возвращает inline-клавиатуру с кнопками подтверждения/отмены.
    """
    keyboard = [
        [
            InlineKeyboardButton(text="✅ Подтвердить", callback_data="confirm"),
            InlineKeyboardButton(text="❌ Отмена", callback_data="cancel"),
        ]
    ]
    return InlineKeyboardMarkup(inline_keyboard=keyboard)