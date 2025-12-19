import hashlib
import time
import secrets

def generate_custom_id() -> str:
    """
    Генерирует уникальный строковый ID на основе текущего времени и криптографически безопасной строки.
    Это позволяет избежать использования UUID, стандартных инкрементов и т.д.
    Возвращает строку длиной 16 символов.
    """
    timestamp_part = str(time.time())

    entropy_part = secrets.token_hex(8)

    unique_str = f"{timestamp_part}{entropy_part}"

    return hashlib.sha256(unique_str.encode()).hexdigest()[:16]

def format_datetime_for_display(dt, user_timezone=None):
    """
    Вспомогательная функция для форматирования datetime в нужный формат или таймзону.
    Пока просто возвращает dt, но может быть расширена.
    """
    # Если передана таймзона пользователя, можно конвертировать
    # from django.utils import timezone
    # if user_timezone:
    #     tz = pytz.timezone(user_timezone)
    #     dt = dt.astimezone(tz)
    return dt