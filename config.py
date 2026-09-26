"""Конфигурация для UI-тестов — читает значения из .env (см. .env.example)."""

import os
from dotenv import load_dotenv

load_dotenv()

YOUGILE_BASE_URL = os.getenv("YOUGILE_URL", "https://ru.yougile.com")
YOUGILE_LOGIN = os.getenv("YOUGILE_UI_LOGIN")
YOUGILE_PASSWORD = os.getenv("YOUGILE_UI_PASSWORD")
