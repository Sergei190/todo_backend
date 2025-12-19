import os
from decouple import config

TELEGRAM_BOT_TOKEN = config('TELEGRAM_BOT_TOKEN', default='your-default-token-here-if-not-in-env')

API_BASE_URL = config('API_BASE_URL', default='http://localhost:8000/api/')