"""
Фикстуры для API-тестов.
"""

import requests
import pytest


@pytest.fixture(scope="module")
def project(api_client: requests.Session, base_url: str) -> str:
    """Создаёт тестовый проект и возвращает его id."""
    resp = api_client.post(
        f"{base_url}/api-v2/projects",
        json={"title": "Автотесты YouGile (диплом)"},
    )
    assert resp.status_code in (200, 201), resp.text
    return resp.json()["id"]


@pytest.fixture(scope="module")
def board(api_client: requests.Session, base_url: str, project: str) -> str:
    """Создаёт тестовую доску внутри project и возвращает её id."""
    resp = api_client.post(
        f"{base_url}/api-v2/boards",
        json={"title": "Доска автотестов", "projectId": project},
    )
    assert resp.status_code in (200, 201), resp.text
    return resp.json()["id"]


@pytest.fixture(scope="module")
def column(api_client: requests.Session, base_url: str, board: str) -> str:
    """Создаёт тестовую колонку на доске board и возвращает её id."""
    resp = api_client.post(
        f"{base_url}/api-v2/columns",
        json={"title": "К выполнению", "color": 7, "boardId": board},
    )
    assert resp.status_code in (200, 201), resp.text
    return resp.json()["id"]
