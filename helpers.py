"""
Низкоуровневые обёртки над Selenium, которыми пользуются все модули в
pages/. Смысл в том, чтобы каждый Page-модуль не переписывал одну и ту же
логику ожидания элементов, а просто звал click(...) / type_text(...).
"""

from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

DEFAULT_TIMEOUT = 10


def find(driver: WebDriver, locator: tuple[str, str], timeout: int = DEFAULT_TIMEOUT) -> WebElement:
    """Ждёт, пока элемент станет видимым, и возвращает его."""
    return WebDriverWait(driver, timeout).until(EC.visibility_of_element_located(locator))


def click(driver: WebDriver, locator: tuple[str, str], timeout: int = DEFAULT_TIMEOUT) -> None:
    """Ждёт, пока элемент станет кликабельным, и кликает по нему."""
    element = WebDriverWait(driver, timeout).until(EC.element_to_be_clickable(locator))
    element.click()


def type_text(driver: WebDriver, locator: tuple[str, str], text: str, timeout: int = DEFAULT_TIMEOUT) -> None:
    """Находит поле, очищает его и вводит текст."""
    field = find(driver, locator, timeout)
    field.clear()
    field.send_keys(text)


def is_visible(driver: WebDriver, locator: tuple[str, str], timeout: int = DEFAULT_TIMEOUT) -> bool:
    """True/False вместо исключения — удобно прямо в assert."""
    try:
        find(driver, locator, timeout)
        return True
    except TimeoutException:
        return False


def wait_for_invisibility(driver: WebDriver, locator: tuple[str, str], timeout: int = DEFAULT_TIMEOUT) -> None:
    """Ждёт, пока элемент ИСЧЕЗНЕТ (используется после удаления)."""
    WebDriverWait(driver, timeout).until(EC.invisibility_of_element_located(locator))


def blur(driver: WebDriver) -> None:
    """
    Снимает фокус с текущего активного поля ввода через JS.
    """
    driver.execute_script("if (document.activeElement) { document.activeElement.blur(); }")
