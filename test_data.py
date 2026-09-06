"""
Тестовые данные для API-тестов Todoist.

"""

import random
import string


def _random_suffix(length: int = 6) -> str:
    return "".join(random.choices(string.ascii_letters + string.digits, k=length))


def generate_project_name(prefix: str = "Test Project") -> str:
    return f"{prefix} {_random_suffix()}"


def generate_task_name(prefix: str = "Test Task") -> str:
    return f"{prefix} {_random_suffix()}"


# --- данные для негативных тестов ---
INVALID_TOKEN: str = "invalid_token_12345"
NON_EXISTENT_ID: str = "999999999"
EMPTY_NAME: str = ""
