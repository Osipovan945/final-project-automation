"""
Вспомогательные функции для UI-тестов (Selenium).

"""

import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from config import EXPLICIT_WAIT


@allure.step("Найти элемент {locator}")
def find(driver: WebDriver, locator: tuple[str, str]) -> WebElement:
    wait = WebDriverWait(driver, EXPLICIT_WAIT)
    return wait.until(EC.visibility_of_element_located(locator))


@allure.step("Кликнуть по элементу {locator}")
def click(driver: WebDriver, locator: tuple[str, str]) -> None:
    wait = WebDriverWait(driver, EXPLICIT_WAIT)
    element = wait.until(EC.element_to_be_clickable(locator))
    element.click()


@allure.step("Ввести текст '{text}' в поле {locator}")
def type_text(driver: WebDriver, locator: tuple[str, str], text: str) -> None:
    element = find(driver, locator)
    element.clear()
    element.send_keys(text)


@allure.step("Проверить, что элемент {locator} отображается на странице")
def is_visible(driver: WebDriver, locator: tuple[str, str]) -> bool:
    try:
        find(driver, locator)
        return True
    except Exception:
        return False


@allure.step("Дождаться исчезновения элемента {locator}")
def wait_for_invisibility(driver: WebDriver, locator: tuple[str, str]) -> None:
    """Ждёт, пока элемент реально пропадёт со страницы.

    Отличие от простой однократной проверки: после удаления чего-либо
    (задачи, доски) страница обновляется не мгновенно — есть сетевой
    запрос и перерисовка. Если проверить видимость элемента сразу после
    клика "Удалить", можно поймать долю секунды, когда элемент ещё не
    успел исчезнуть, и получить ложное "он всё ещё виден". Эта функция
    ждёт до EXPLICIT_WAIT секунд, пока элемент не станет невидимым/
    отсутствующим, вместо одной мгновенной проверки.
    """
    wait = WebDriverWait(driver, EXPLICIT_WAIT)
    wait.until(EC.invisibility_of_element_located(locator))


@allure.step("Подложить cookie авторизации, чтобы не логиниться заново")
def add_cookie(driver: WebDriver, name: str, value: str) -> None:
    driver.add_cookie({"name": name, "value": value})
    driver.refresh()


@allure.step("Снять фокус с текущего поля (кликнуть в пустое место страницы)")
def blur(driver: WebDriver) -> None:
    """Кликает по <body>, чтобы снять фокус с активного поля ввода.

    Нужно после ввода текста в поля без отдельной кнопки подтверждения:
    некоторые сайты сохраняют введённое значение только когда поле
    теряет фокус, а не сразу по Enter. Заодно это закрывает поле
    ввода — иначе оно может остаться открытым и мешать поиску похожих
    элементов на следующих шагах теста.
    """
    driver.find_element(By.TAG_NAME, "body").click()
