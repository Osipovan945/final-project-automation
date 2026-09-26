"""
Тесты для /api-v2/boards.

Соответствуют API-03 (создание), API-04 (пустой title), API-05 (несуществующий id).
"""

import requests
import pytest

pytestmark = pytest.mark.api

NON_EXISTENT_ID = "00000000-0000-0000-0000-000000000000"


def test_get_boards_list(api_client: requests.Session, base_url: str) -> None:
    resp = api_client.get(f"{base_url}/api-v2/boards")
    assert resp.status_code == 200


def test_board_was_created(api_client: requests.Session, base_url: str, board: str) -> None:
    """API-03: board — фикстура уже создала доску, проверяем что она доступна."""
    resp = api_client.get(f"{base_url}/api-v2/boards/{board}")
    assert resp.status_code == 200
    assert resp.json()["id"] == board


def test_update_board_title(api_client: requests.Session, base_url: str, board: str) -> None:
    resp = api_client.put(
        f"{base_url}/api-v2/boards/{board}",
        json={"title": "Доска автотестов (обновлена)"},
    )
    assert resp.status_code == 200


def test_create_board_with_empty_title_returns_400(
    api_client: requests.Session, base_url: str, project: str
) -> None:
    """API-04: title обязателен, пустая строка должна давать 400, а не 200."""
    resp = api_client.post(
        f"{base_url}/api-v2/boards",
        json={"title": "", "projectId": project},
    )
    assert resp.status_code == 400


def test_get_nonexistent_board_returns_404(api_client: requests.Session, base_url: str) -> None:
    """API-05: запрос доски с заведомо несуществующим id -> 404."""
    resp = api_client.get(f"{base_url}/api-v2/boards/{NON_EXISTENT_ID}")
    assert resp.status_code == 404
