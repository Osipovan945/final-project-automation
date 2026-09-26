"""
Функции для работы с доской задач YouGile.

"""

import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.remote.webdriver import WebDriver

from helpers import blur, click, find, is_visible, type_text, wait_for_invisibility

# кнопка "+" рядом с "Моя компания" в сайдбаре
PLUS_BUTTON = (By.CSS_SELECTOR, "[data-testid='add-project-button']")

# пункт меню "Проект с задачами" (= создание новой доски)
CREATE_BOARD_MENU_ITEM = (By.CSS_SELECTOR, "[data-testid='menu-item-add-default-project']")
CREATE_KNOWLEDGE_BASE_MENU_ITEM = (By.CSS_SELECTOR, "[data-testid='menu-item-add-kb-project']")

# поле ввода названия новой доски и кнопка подтверждения
NEW_BOARD_NAME_INPUT = (By.CSS_SELECTOR, "input[placeholder='Введите название проекта…']")
CONFIRM_BUTTON = (By.XPATH, "//div[@role='button'][contains(., 'Добавить проект с задачами')]")

# карточка ПРОЕКТА по названию на странице "Моя компания"
PROJECT_CARD_BY_NAME = (
    By.XPATH,
    "//div[@data-testid='project-card']"
    "[.//div[@data-testid='project-title'][contains(text(), '{name}')]]",
)

# кнопка "..." у карточки доски
BOARD_MENU_BUTTON_BY_NAME = (
    By.XPATH,
    "//div[@data-testid='project-card']"
    "[.//div[@data-testid='project-title'][contains(text(), '{name}')]]"
    "//div[@data-testid='project-card-menu-button']",
)

# пункт "Удалить" в меню доски
DELETE_BOARD_MENU_ITEM = (By.CSS_SELECTOR, "[data-testid='menu-item-remove']")

# пункт "Моя компания" в сайдбаре
MY_COMPANY_LINK = (By.CSS_SELECTOR, "[data-testid='my-company-item']")

# кнопка "Добавить задачу" в колонке
ADD_TASK_BUTTON = (
    By.XPATH,
    "//div[@data-testid='link-button-new' and contains(., 'Добавить задачу')]",
)

# поле ввода заголовка НОВОЙ задачи
NEW_TASK_INPUT = (By.CSS_SELECTOR, "[data-testid='board-task-input-name']")

# поле РЕДАКТИРОВАНИЯ заголовка существующей задачи
TASK_TITLE_FIELD = (By.XPATH, "//div[@data-testid='board-task-title']/textarea")

# карточка задачи по названию
TASK_CARD_BY_TITLE = (
    By.XPATH,
    "//div[@data-testid='board-task-card']"
    "[.//div[@data-testid='board-task-title']//span[contains(text(), '{title}')]]",
)

# кнопка "..." у конкретной карточки задачи
TASK_MENU_BUTTON_BY_TITLE = (
    By.XPATH,
    "//div[@data-testid='board-task-card']"
    "[.//div[@data-testid='board-task-title']//span[contains(text(), '{title}')]]"
    "//div[@data-testid='board-task-menu']",
)

# пункт "Переименовать" в открывшемся меню задачи
RENAME_MENU_ITEM = (By.CSS_SELECTOR, "[data-testid='menu-item-rename-task']")

# пункт "Удалить" в меню задачи
DELETE_MENU_ITEM = (By.CSS_SELECTOR, "[data-testid='menu-item-delete']")

# кнопка "Удалить" в окне подтверждения — общая и для задачи, и для
# доски (диалог не упоминает название удаляемого элемента в тексте)
CONFIRM_DELETE_BUTTON = (
    By.XPATH,
    "//div[@role='button'][contains(@class, 'bg-action-attention')][contains(., 'Удалить')]",
)

# поле поиска в шапке доски
SEARCH_INPUT = (By.CSS_SELECTOR, ".search-top input")


def _locator_with_text(locator: tuple[str, str], text: str) -> tuple[str, str]:
    by, value = locator
    return by, value.format(name=text, title=text)


@allure.step("Открыть меню создания (нажать '+')")
def open_create_menu(driver: WebDriver) -> None:
    click(driver, PLUS_BUTTON)


@allure.step("Создать новую доску с названием {name}")
def create_board(driver: WebDriver, name: str) -> None:
    open_create_menu(driver)
    click(driver, CREATE_BOARD_MENU_ITEM)
    type_text(driver, NEW_BOARD_NAME_INPUT, name)
    click(driver, CONFIRM_BUTTON)


@allure.step("Проверить, что доска {name} видна в списке досок")
def is_board_visible(driver: WebDriver, name: str) -> bool:
    click(driver, MY_COMPANY_LINK)
    locator = _locator_with_text(PROJECT_CARD_BY_NAME, name)
    return is_visible(driver, locator)


@allure.step("Добавить новую задачу с заголовком {title}")
def add_task(driver: WebDriver, title: str) -> None:
    click(driver, ADD_TASK_BUTTON)
    type_text(driver, NEW_TASK_INPUT, title)
    find(driver, NEW_TASK_INPUT).send_keys(Keys.RETURN)
    blur(driver)


@allure.step("Проверить, что задача {title} видна на доске")
def is_task_visible(driver: WebDriver, title: str) -> bool:
    locator = _locator_with_text(TASK_CARD_BY_TITLE, title)
    return is_visible(driver, locator)


@allure.step("Открыть меню задачи {title} (кнопка '...')")
def open_task_menu(driver: WebDriver, title: str) -> None:
    locator = _locator_with_text(TASK_MENU_BUTTON_BY_TITLE, title)
    click(driver, locator)


@allure.step("Изменить заголовок задачи {title} на {new_title}")
def edit_task_title(driver: WebDriver, title: str, new_title: str) -> None:
    open_task_menu(driver, title)
    click(driver, RENAME_MENU_ITEM)

    field = find(driver, TASK_TITLE_FIELD)
    field.send_keys(Keys.CONTROL, "a")
    field.send_keys(new_title)

    blur(driver)


@allure.step("Удалить задачу {title}")
def delete_task(driver: WebDriver, title: str) -> None:
    open_task_menu(driver, title)
    click(driver, DELETE_MENU_ITEM)
    click(driver, CONFIRM_DELETE_BUTTON)

    card_locator = _locator_with_text(TASK_CARD_BY_TITLE, title)
    wait_for_invisibility(driver, card_locator)


@allure.step("Удалить доску {name}")
def delete_board(driver: WebDriver, name: str) -> None:
    click(driver, MY_COMPANY_LINK)
    locator = _locator_with_text(BOARD_MENU_BUTTON_BY_NAME, name)
    click(driver, locator)
    click(driver, DELETE_BOARD_MENU_ITEM)
    click(driver, CONFIRM_DELETE_BUTTON)

    card_locator = _locator_with_text(PROJECT_CARD_BY_NAME, name)
    wait_for_invisibility(driver, card_locator)


@allure.step("Найти задачу через строку поиска: {query}")
def search_task(driver: WebDriver, query: str) -> None:
    type_text(driver, SEARCH_INPUT, query)
