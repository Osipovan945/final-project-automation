"""
Функции для работы со страницей авторизации YouGile.

"""

import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver

from helpers import click, is_visible, type_text
from config import YOUGILE_BASE_URL

ENTRY_LOGIN_BUTTON = (By.XPATH, "//a[@role='button' and text()='Войти']")
EMAIL_INPUT = (By.CSS_SELECTOR, "input[placeholder='example@mail.ru']")
PASSWORD_INPUT = (By.CSS_SELECTOR, "input[autocomplete='current-password']")
LOGIN_BUTTON = (By.XPATH, "//div[text()='Войти']")
ERROR_MESSAGE = (By.CSS_SELECTOR, ".login-error")


@allure.step("Открыть страницу авторизации YouGile и форму входа")
def open_login_form(driver: WebDriver) -> None:
    driver.get(YOUGILE_BASE_URL)
    click(driver, ENTRY_LOGIN_BUTTON)


@allure.step("Авторизоваться с логином {user_login}")
def login(driver: WebDriver, user_login: str, password: str) -> None:
    open_login_form(driver)
    type_text(driver, EMAIL_INPUT, user_login)
    type_text(driver, PASSWORD_INPUT, password)
    click(driver, LOGIN_BUTTON)


@allure.step("Проверить, что отображается сообщение об ошибке входа")
def is_error_shown(driver: WebDriver) -> bool:
    return is_visible(driver, ERROR_MESSAGE)
