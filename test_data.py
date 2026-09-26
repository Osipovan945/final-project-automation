"""Генераторы уникальных названий для тестовых данных.
"""

import uuid


def _unique_suffix() -> str:
    return uuid.uuid4().hex[:6]


def generate_project_name(prefix: str) -> str:
    return f"{prefix} {_unique_suffix()}"


def generate_task_name(prefix: str) -> str:
    return f"{prefix} {_unique_suffix()}"
