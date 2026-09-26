"""
Общие фикстуры для всего проекта (и API-, и UI-тестов).
"""

import os
import requests
import pytest
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

load_dotenv()

BASE_URL = os.getenv("YOUGILE_URL", "https://ru.yougile.com")
LOGIN = os.getenv("YOUGILE_LOGIN")
PASSWORD = os.getenv("YOUGILE_PASSWORD")


@pytest.fixture(scope="session")
def base_url() -> str:
    return BASE_URL


@pytest.fixture(scope="session")
def api_key(base_url: str) -> str:
    """
    Получает API-ключ так же, как это делает наша коллекция Postman:
    1) запрашиваем список компаний по логину/паролю,
    2) берём id первой компании,
    3) запрашиваем сам ключ для этой компании.

    В YouGile нет кнопки "сгенерировать ключ" в настройках — ключ можно
    получить только таким API-запросом.
    """
    assert LOGIN and PASSWORD, (
        "Не заданы YOUGILE_LOGIN / YOUGILE_PASSWORD. "
        "Скопируй .env.example в .env и впиши свои данные."
    )

    companies_resp = requests.post(
        f"{base_url}/api-v2/auth/companies",
        json={"login": LOGIN, "password": PASSWORD},
        timeout=10,
    )
    companies_resp.raise_for_status()
    companies = companies_resp.json()
    companies = companies if isinstance(companies, list) else companies.get("content", [])
    assert companies, "У этого аккаунта нет ни одной компании в YouGile"
    company_id = companies[0]["id"]

    key_resp = requests.post(
        f"{base_url}/api-v2/auth/keys",
        json={"login": LOGIN, "password": PASSWORD, "companyId": company_id},
        timeout=10,
    )
    key_resp.raise_for_status()
    key = key_resp.json()["key"]
    return key


@pytest.fixture(scope="session")
def api_client(base_url: str, api_key: str):
    """Готовая requests.Session с уже подставленным заголовком Authorization —
    общая для API- и UI-тестов (UI-тесты используют её, чтобы подготовить
    данные через API перед проверкой интерфейса)."""
    session = requests.Session()
    session.headers.update({
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    })
    return session


@pytest.fixture
def driver():
    """
    Отдельный, чистый браузер НА КАЖДЫЙ ТЕСТ (не на всю сессию).
    """
    options = Options()
    options.add_argument("--window-size=1400,900")

    drv = webdriver.Chrome(options=options)
    yield drv
    drv.quit()


@pytest.fixture
def cleanup_boards(driver):
    """
    Регистрирует названия досок, созданных в тесте, и удаляет их через UI
    ПОСЛЕ теста (даже если сам тест упал) — чтобы тестовая компания в
    YouGile не захламлялась досками от каждого прогона.
    """
    import pages.board_page as board_page

    names_to_delete: list[str] = []

    def _register(name: str) -> None:
        names_to_delete.append(name)

    yield _register

    for name in names_to_delete:
        try:
            board_page.delete_board(driver, name)
        except Exception as exc:  # noqa: BLE001
            print(f"[cleanup_boards] не удалось удалить доску '{name}': {exc}")
