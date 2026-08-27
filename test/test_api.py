"""
API-тесты для Todoist (https://api.todoist.com/rest/v2).

"""

import os
import sys

import allure
import pytest

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from api_client import (  # noqa: E402
    create_project,
    create_session,
    create_task,
    get_project,
    get_projects,
    get_task,
)
from config import TODOIST_BASE_URL  # noqa: E402
from test_data import (  # noqa: E402
    EMPTY_NAME,
    INVALID_TOKEN,
    NON_EXISTENT_ID,
    generate_project_name,
    generate_task_name,
)

pytestmark = [pytest.mark.api, allure.feature("API Тестирование")]


# ==================== позитивные тесты ====================


@allure.story("Позитивные API тесты")
@allure.title("GET /projects — получение списка проектов")
@allure.severity(allure.severity_level.NORMAL)
def test_get_projects(api_client):
    with allure.step("Отправить GET запрос на /projects"):
        response = get_projects(api_client)

    with allure.step("Проверить статус код 200"):
        assert response.status_code == 200, f"Ожидался 200, получен {response.status_code}"

    with allure.step("Проверить, что ответ содержит массив проектов"):
        data = response.json()
        projects = data["results"] if isinstance(data, dict) and "results" in data else data
        assert isinstance(projects, list), "Ответ должен быть массивом проектов"


@allure.story("Позитивные API тесты")
@allure.title("POST /projects — создание нового проекта")
@allure.severity(allure.severity_level.CRITICAL)
def test_create_project(api_client, cleanup_projects):
    project_name = generate_project_name("API Test Project")

    with allure.step(f"Создать проект с именем '{project_name}'"):
        response = create_project(api_client, project_name)

    with allure.step("Проверить статус код 200"):
        assert response.status_code == 200, f"Ожидался 200, получен {response.status_code}"

    with allure.step("Проверить, что проект создан с правильными данными"):
        project = response.json()
        assert project["name"] == project_name, "Имя проекта не совпадает"
        assert "id" in project, "Ответ не содержит id проекта"
        cleanup_projects(project["id"])


@allure.story("Позитивные API тесты")
@allure.title("GET /projects/{id} — получение проекта по ID")
@allure.severity(allure.severity_level.NORMAL)
def test_get_project_by_id(api_client, cleanup_projects):
    project_name = generate_project_name("Get Project Test")
    create_response = create_project(api_client, project_name)
    assert create_response.status_code == 200
    project_id = create_response.json()["id"]
    cleanup_projects(project_id)

    with allure.step(f"Получить проект с ID {project_id}"):
        response = get_project(api_client, project_id)

    with allure.step("Проверить статус код 200"):
        assert response.status_code == 200, f"Ожидался 200, получен {response.status_code}"

    with allure.step("Проверить, что получен правильный проект"):
        project = response.json()
        assert project["id"] == project_id, "ID проекта не совпадает"
        assert project["name"] == project_name, "Имя проекта не совпадает"


@allure.story("Позитивные API тесты")
@allure.title("POST /tasks — создание задачи в проекте")
@allure.severity(allure.severity_level.CRITICAL)
def test_create_task(api_client, cleanup_projects):
    project_name = generate_project_name("Task Project")
    project_response = create_project(api_client, project_name)
    assert project_response.status_code == 200
    project_id = project_response.json()["id"]
    cleanup_projects(project_id)

    task_content = generate_task_name("API Task")

    with allure.step(f"Создать задачу '{task_content}' в проекте {project_id}"):
        response = create_task(api_client, task_content, project_id)

    with allure.step("Проверить статус код 200"):
        assert response.status_code == 200, f"Ожидался 200, получен {response.status_code}"

    with allure.step("Проверить, что задача создана с правильными данными"):
        task = response.json()
        assert task["content"] == task_content, "Содержание задачи не совпадает"
        assert task["project_id"] == project_id, "ID проекта не совпадает"
        assert "id" in task, "Ответ не содержит id задачи"


@allure.story("Позитивные API тесты")
@allure.title("GET /tasks/{id} — получение задачи по ID")
@allure.severity(allure.severity_level.NORMAL)
def test_get_task_by_id(api_client, cleanup_projects):
    project_name = generate_project_name("Task Get Test")
    project_response = create_project(api_client, project_name)
    assert project_response.status_code == 200
    project_id = project_response.json()["id"]
    cleanup_projects(project_id)

    task_content = generate_task_name("Get Task Test")
    task_response = create_task(api_client, task_content, project_id)
    assert task_response.status_code == 200
    task_id = task_response.json()["id"]

    with allure.step(f"Получить задачу с ID {task_id}"):
        response = get_task(api_client, task_id)

    with allure.step("Проверить статус код 200"):
        assert response.status_code == 200, f"Ожидался 200, получен {response.status_code}"

    with allure.step("Проверить, что получена правильная задача"):
        task = response.json()
        assert task["id"] == task_id, "ID задачи не совпадает"
        assert task["content"] == task_content, "Содержание задачи не совпадает"
        assert task["project_id"] == project_id, "ID проекта не совпадает"


# ==================== негативные тесты ====================


@allure.story("Негативные API тесты")
@allure.title("GET /projects без токена авторизации")
@allure.severity(allure.severity_level.CRITICAL)
def test_get_projects_no_token():
    with allure.step("Создать сессию без токена"):
        session = create_session(base_url=TODOIST_BASE_URL, token="")

    with allure.step("Отправить GET запрос на /projects без токена"):
        response = get_projects(session)

    with allure.step("Проверить статус код 401 или 403"):
        assert response.status_code in [
            401,
            403,
        ], f"Ожидался 401 или 403, получен {response.status_code}"


@allure.story("Негативные API тесты")
@allure.title("GET /projects с неверным токеном")
@allure.severity(allure.severity_level.CRITICAL)
def test_get_projects_invalid_token():
    with allure.step("Создать сессию с неверным токеном"):
        session = create_session(base_url=TODOIST_BASE_URL, token=INVALID_TOKEN)

    with allure.step("Отправить GET запрос на /projects с неверным токеном"):
        response = get_projects(session)

    with allure.step("Проверить статус код 401 или 403"):
        assert response.status_code in [
            401,
            403,
        ], f"Ожидался 401 или 403, получен {response.status_code}"


@allure.story("Негативные API тесты")
@allure.title("GET /projects/{id} — несуществующий проект")
@allure.severity(allure.severity_level.NORMAL)
def test_get_nonexistent_project(api_client):
    with allure.step(f"Получить несуществующий проект с ID {NON_EXISTENT_ID}"):
        response = get_project(api_client, NON_EXISTENT_ID)

    with allure.step("Проверить статус код 404 или 400"):
        assert response.status_code in [
            400,
            404,
        ], f"Ожидался 400 или 404, получен {response.status_code}"


@allure.story("Негативные API тесты")
@allure.title("POST /projects с пустым именем")
@allure.severity(allure.severity_level.NORMAL)
def test_create_project_empty_name(api_client):
    with allure.step("Создать проект с пустым именем"):
        response = create_project(api_client, EMPTY_NAME)

    with allure.step("Проверить статус код 400 или 503"):
        assert response.status_code in [
            400,
            503,
        ], f"Ожидался 400 или 503, получен {response.status_code}"


@allure.story("Негативные API тесты")
@allure.title("POST /tasks без обязательного поля content")
@allure.severity(allure.severity_level.NORMAL)
def test_create_task_no_content(api_client, cleanup_projects):
    project_name = generate_project_name("Negative Test")
    project_response = create_project(api_client, project_name)
    assert project_response.status_code == 200
    project_id = project_response.json()["id"]
    cleanup_projects(project_id)

    with allure.step(f"Создать задачу без поля content в проекте {project_id}"):
        url = f"{TODOIST_BASE_URL}/tasks"
        response = api_client.post(url, json={"project_id": project_id})

    with allure.step("Проверить статус код 400"):
        assert response.status_code == 400, f"Ожидался 400, получен {response.status_code}"
