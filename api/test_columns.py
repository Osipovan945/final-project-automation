"""Тесты для /api-v2/columns."""

import requests
import pytest

pytestmark = pytest.mark.api


def test_get_columns_list(api_client: requests.Session, base_url: str) -> None:
    resp = api_client.get(f"{base_url}/api-v2/columns")
    assert resp.status_code == 200


def test_column_was_created(api_client: requests.Session, base_url: str, column: str) -> None:
    resp = api_client.get(f"{base_url}/api-v2/columns/{column}")
    assert resp.status_code == 200
    assert resp.json()["id"] == column


def test_update_column_color(api_client: requests.Session, base_url: str, column: str) -> None:
    resp = api_client.put(
        f"{base_url}/api-v2/columns/{column}",
        json={"color": 4},
    )
    assert resp.status_code == 200
