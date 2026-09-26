"""
Тесты для /api-v2/tasks.

Соответствуют API-06 (создание), API-07 (изменение), API-08 (удаление).

ВАЖНО (реальная находка, обнаруженная при отладке Postman-коллекции):
у задач в YouGile НЕТ настоящего HTTP DELETE — запрос DELETE на
/api-v2/tasks/{id} возвращает 404. Удаление "мягкое": нужно сделать
PUT с телом {"deleted": true}. Поэтому здесь тестируется именно этот
сценарий, а не honest DELETE.
"""

import requests
import pytest

pytestmark = pytest.mark.api


@pytest.fixture
def task(api_client: requests.Session, base_url: str, column: str) -> str:
    """Создаёт отдельную задачу на каждый тест (scope по умолчанию = function),
    в отличие от project/board/column, которые переиспользуются на весь файл.
    Задачи дешёвые и их создание/удаление — часть того, что мы тестируем,
    поэтому каждому тесту нужна своя, чистая задача."""
    resp = api_client.post(
        f"{base_url}/api-v2/tasks",
        json={"title": "Тестовая задача", "columnId": column},
    )
    assert resp.status_code in (200, 201), resp.text
    return resp.json()["id"]


def test_task_was_created(api_client: requests.Session, base_url: str, task: str) -> None:
    """API-06."""
    resp = api_client.get(f"{base_url}/api-v2/tasks/{task}")
    assert resp.status_code == 200
    assert resp.json()["id"] == task


def test_update_task_title(api_client: requests.Session, base_url: str, task: str) -> None:
    """API-07."""
    resp = api_client.put(
        f"{base_url}/api-v2/tasks/{task}",
        json={"title": "Тестовая задача (обновлена)"},
    )
    assert resp.status_code == 200


def test_hard_delete_is_not_supported(
    api_client: requests.Session, base_url: str, task: str
) -> None:
    """
    Документируем находку: DELETE на задачу возвращает 404, а не 200.
    Если YouGile когда-нибудь добавит поддержку настоящего DELETE,
    этот тест упадёт и подскажет, что поведение изменилось.
    """
    resp = api_client.delete(f"{base_url}/api-v2/tasks/{task}")
    assert resp.status_code == 404


def test_soft_delete_task(api_client: requests.Session, base_url: str, task: str) -> None:
    """API-08: правильный способ удаления — PUT с deleted: true."""
    put_resp = api_client.put(
        f"{base_url}/api-v2/tasks/{task}",
        json={"deleted": True},
    )
    assert put_resp.status_code == 200

    get_resp = api_client.get(f"{base_url}/api-v2/tasks/{task}")
    assert get_resp.status_code == 200
    assert get_resp.json().get("deleted") is True
