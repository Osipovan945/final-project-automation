"""Тесты для /api-v2/projects."""

import requests
import pytest

pytestmark = pytest.mark.api


def test_get_projects_list(api_client: requests.Session, base_url: str) -> None:
    resp = api_client.get(f"{base_url}/api-v2/projects")
    assert resp.status_code == 200


def test_project_was_created(api_client: requests.Session, base_url: str, project: str) -> None:
    """project — фикстура из api/conftest.py, уже создала проект.
    Тут просто проверяем, что он реально доступен по id."""
    resp = api_client.get(f"{base_url}/api-v2/projects/{project}")
    assert resp.status_code == 200
    assert resp.json()["id"] == project
