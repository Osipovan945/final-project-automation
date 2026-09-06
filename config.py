"""
Общая конфигурация проекта.

"""

import os

from dotenv import load_dotenv

load_dotenv()

# ==================== Todoist (API-тесты) ====================
TODOIST_BASE_URL: str = os.getenv("TODOIST_BASE_URL", "https://api.todoist.com/rest/v2")
TODOIST_API_TOKEN: str = os.getenv("TODOIST_API_TOKEN", "")

# ==================== YouGile (UI-тесты) ====================
YOUGILE_BASE_URL: str = os.getenv("YOUGILE_BASE_URL", "https://ru.yougile.com/")
YOUGILE_LOGIN: str = os.getenv("YOUGILE_LOGIN", "")
YOUGILE_PASSWORD: str = os.getenv("YOUGILE_PASSWORD", "")

# ==================== общие настройки Selenium ====================
IMPLICIT_WAIT: int = 5  # секунды на неявное ожидание элементов
EXPLICIT_WAIT: int = 15  # секунды на явное ожидание условий


def check_required_env_for(mode: str) -> None:
    """Проверить, что заданы переменные окружения, нужные для выбранного режима.

    mode: "ui" — для UI-тестов YouGile, "api" — для API-тестов Todoist.
    Вызывается перед соответствующими тестами, а не при импорте модуля —
    так можно запускать только UI или только API тесты, не имея под
    рукой данных для другого набора.
    """
    if mode == "ui":
        required = {"YOUGILE_LOGIN": YOUGILE_LOGIN, "YOUGILE_PASSWORD": YOUGILE_PASSWORD}
    elif mode == "api":
        required = {"TODOIST_API_TOKEN": TODOIST_API_TOKEN}
    else:
        raise ValueError(f"Неизвестный режим: {mode}")

    missing = [name for name, value in required.items() if not value]
    if missing:
        raise EnvironmentError(
            f"Отсутствуют обязательные переменные окружения: {', '.join(missing)}. "
            "Создайте файл .env на основе .env.example"
        )
