"""
Общие pytest-фикстуры для всего проекта: и для UI-тестов (YouGile),
и для API-тестов (Todoist).
"""

from typing import Generator

import pytest
from selenium import webdriver
from selenium.webdriver.remote.webdriver import WebDriver

import pages.board_page as board_page
from api_client import create_session, delete_project
from config import IMPLICIT_WAIT, TODOIST_API_TOKEN, TODOIST_BASE_URL

# ==================== фикстуры для UI-тестов (YouGile) ====================


@pytest.fixture
def driver() -> Generator[WebDriver, None, None]:
    """Создаёт и настраивает браузер перед тестом, закрывает его после
    теста (даже если тест упал)."""

    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")

    chrome_driver = webdriver.Chrome(options=options)
    chrome_driver.implicitly_wait(IMPLICIT_WAIT)

    yield chrome_driver

    chrome_driver.quit()


@pytest.fixture(scope="function")
def cleanup_boards(driver):
    """Удаляет тестовые доски YouGile после теста, даже если тест упал.

    Использование в тесте:
        board_page.create_board(driver, board_name)
        cleanup_boards(board_name)  # запомнить, что удалить после теста
    """
    board_names_to_delete = []

    def _add_board_name(name: str) -> None:
        board_names_to_delete.append(name)

    yield _add_board_name

    for name in board_names_to_delete:
        try:
            board_page.delete_board(driver, name)
        except Exception as error:
            print(f"\nНе удалось удалить доску '{name}': {error}")


# ==================== фикстуры для API-тестов (Todoist) ====================


@pytest.fixture(scope="session")
def api_client():
    """Готовая сессия (requests.Session) для запросов к API Todoist."""
    return create_session(base_url=TODOIST_BASE_URL, token=TODOIST_API_TOKEN)


@pytest.fixture(scope="function")
def cleanup_projects(api_client):
    """Удаляет тестовые проекты после теста, даже если тест упал."""
    projects_to_delete = []

    def _add_project_id(project_id):
        projects_to_delete.append(project_id)

    yield _add_project_id

    for project_id in projects_to_delete:
        try:
            delete_project(api_client, project_id)
        except Exception:
            pass
