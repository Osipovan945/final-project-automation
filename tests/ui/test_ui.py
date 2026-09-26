"""
UI-тесты для сайта YouGile (https://ru.yougile.com/).

"""

import os
import sys

import allure
import pytest
from selenium.webdriver.remote.webdriver import WebDriver

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pages.board_page as board_page  # noqa: E402
import pages.login_page as login_page  # noqa: E402
from config import YOUGILE_BASE_URL, YOUGILE_LOGIN, YOUGILE_PASSWORD  # noqa: E402
from test_data import generate_project_name, generate_task_name  # noqa: E402

pytestmark = pytest.mark.ui


@allure.story("Авторизация")
@allure.title("Успешная авторизация с корректными логином и паролем")
def test_successful_login(driver: WebDriver) -> None:
    with allure.step("Открыть страницу авторизации YouGile"):
        driver.get(YOUGILE_BASE_URL)

    with allure.step("Ввести корректные логин и пароль и войти"):
        login_page.login(driver, YOUGILE_LOGIN, YOUGILE_PASSWORD)

    with allure.step(
        "Проверить, что кнопка создания доски отображается " "(значит, вход выполнен успешно)"
    ):
        assert board_page.is_visible(
            driver, board_page.PLUS_BUTTON
        ), "После успешного логина ожидалась главная страница с досками"


@allure.story("Авторизация")
@allure.title("Авторизация с неверным паролем показывает ошибку")
def test_login_with_wrong_password(driver: WebDriver) -> None:
    with allure.step("Открыть страницу авторизации YouGile"):
        driver.get(YOUGILE_BASE_URL)

    with allure.step("Ввести верный логин и неверный пароль"):
        login_page.login(driver, YOUGILE_LOGIN, "wrong_password_123")

    with allure.step("Проверить, что показано сообщение об ошибке"):
        assert login_page.is_error_shown(
            driver
        ), "При неверном пароле ожидалось сообщение об ошибке"


@allure.story("Доски")
@allure.title("Создание новой доски (проекта)")
def test_create_new_board(driver: WebDriver, cleanup_boards) -> None:
    board_name = generate_project_name("Test Board Automation")

    with allure.step("Авторизоваться в YouGile"):
        driver.get(YOUGILE_BASE_URL)
        login_page.login(driver, YOUGILE_LOGIN, YOUGILE_PASSWORD)

    with allure.step(f"Создать новую доску '{board_name}'"):
        board_page.create_board(driver, board_name)
        cleanup_boards(board_name)

    with allure.step("Проверить, что новая доска появилась в списке"):
        assert board_page.is_board_visible(
            driver, board_name
        ), "Созданная доска не отображается в списке досок"


@allure.story("Задачи")
@allure.title("Создание новой задачи на доске")
def test_create_new_task(driver: WebDriver, cleanup_boards) -> None:
    board_name = generate_project_name("Test Board Automation")
    task_title = generate_task_name("Автотест: новая задача")

    with allure.step("Авторизоваться и создать доску, на которой будем работать"):
        driver.get(YOUGILE_BASE_URL)
        login_page.login(driver, YOUGILE_LOGIN, YOUGILE_PASSWORD)
        board_page.create_board(driver, board_name)
        cleanup_boards(board_name)

    with allure.step(f"Добавить новую задачу '{task_title}'"):
        board_page.add_task(driver, task_title)

    with allure.step("Проверить, что задача появилась на доске"):
        assert board_page.is_task_visible(
            driver, task_title
        ), "Новая задача не отображается на доске"


@allure.story("Задачи")
@allure.title("Редактирование заголовка задачи")
def test_edit_task_title(driver: WebDriver, cleanup_boards) -> None:
    board_name = generate_project_name("Test Board Automation")
    task_title = generate_task_name("Автотест: новая задача")
    task_title_edited = generate_task_name("Автотест: задача изменена")

    with allure.step("Авторизоваться, создать доску и задачу для редактирования"):
        driver.get(YOUGILE_BASE_URL)
        login_page.login(driver, YOUGILE_LOGIN, YOUGILE_PASSWORD)
        board_page.create_board(driver, board_name)
        cleanup_boards(board_name)
        board_page.add_task(driver, task_title)

    with allure.step(f"Изменить заголовок задачи через меню '...' на '{task_title_edited}'"):
        board_page.edit_task_title(driver, task_title, task_title_edited)

    with allure.step("Проверить, что заголовок задачи обновился"):
        assert board_page.is_task_visible(
            driver, task_title_edited
        ), "Изменённый заголовок задачи не отображается на доске"


@allure.story("Задачи")
@allure.title("Удаление задачи с доски")
def test_delete_task(driver: WebDriver, cleanup_boards) -> None:
    board_name = generate_project_name("Test Board Automation")
    task_title = generate_task_name("Автотест: новая задача")

    with allure.step("Авторизоваться, создать доску и задачу для удаления"):
        driver.get(YOUGILE_BASE_URL)
        login_page.login(driver, YOUGILE_LOGIN, YOUGILE_PASSWORD)
        board_page.create_board(driver, board_name)
        cleanup_boards(board_name)
        board_page.add_task(driver, task_title)

    with allure.step("Удалить задачу через меню '...'"):
        board_page.delete_task(driver, task_title)

    with allure.step("Проверить, что задача больше не отображается на доске"):
        assert not board_page.is_task_visible(
            driver, task_title
        ), "Удалённая задача всё ещё отображается на доске"
