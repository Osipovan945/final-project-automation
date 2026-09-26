"""
Тесты авторизации: /api-v2/users.

Соответствуют тест-кейсам API-01, API-02, API-09 из тест-плана диплома
и запросам из папки "1. Авторизация" в Postman-коллекции.
"""

import requests
import pytest

pytestmark = pytest.mark.api


def test_get_users_without_token_returns_401(base_url: str) -> None:
    """API-01: запрос без токена -> сервер должен вежливо отказать (401)."""
    resp = requests.get(f"{base_url}/api-v2/users")
    assert resp.status_code == 401


def test_get_users_with_valid_token_returns_200(
    api_client: requests.Session, base_url: str
) -> None:
    """API-02: запрос с валидным токеном -> 200 и список пользователей."""
    resp = api_client.get(f"{base_url}/api-v2/users")
    assert resp.status_code == 200

    body = resp.json()
    # YouGile оборачивает списки в пагинацию: { paging: {...}, content: [...] }
    users = body if isinstance(body, list) else body.get("content", [])
    assert isinstance(users, list)


def test_get_users_with_invalid_token_returns_401(base_url: str) -> None:
    """API-09: заведомо неверный токен -> 401, а не 500 или пустой список."""
    resp = requests.get(
        f"{base_url}/api-v2/users",
        headers={"Authorization": "Bearer invalid_token_12345"},
    )
    assert resp.status_code == 401
