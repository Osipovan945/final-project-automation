"""
Функции для работы с REST API Todoist v2.

"""

from typing import Optional

import allure
import requests


def create_session(base_url: str, token: str) -> requests.Session:
    """Создать сессию с заголовками авторизации."""
    session = requests.Session()
    session.headers.update(
        {
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
        }
    )
    session.base_url = base_url  # type: ignore[attr-defined]
    return session


def _get(
    session: requests.Session, endpoint: str, params: Optional[dict] = None
) -> requests.Response:
    url = f"{session.base_url}/{endpoint.lstrip('/')}"
    return session.get(url, params=params)


def _post(
    session: requests.Session, endpoint: str, data: Optional[dict] = None
) -> requests.Response:
    url = f"{session.base_url}/{endpoint.lstrip('/')}"
    return session.post(url, json=data)


def _delete(session: requests.Session, endpoint: str) -> requests.Response:
    url = f"{session.base_url}/{endpoint.lstrip('/')}"
    return session.delete(url)


# === Проекты ===


@allure.step("GET /projects")
def get_projects(session: requests.Session) -> requests.Response:
    return _get(session, "projects")


@allure.step("POST /projects с именем {name}")
def create_project(session: requests.Session, name: str) -> requests.Response:
    return _post(session, "projects", data={"name": name})


@allure.step("GET /projects/{project_id}")
def get_project(session: requests.Session, project_id: str) -> requests.Response:
    return _get(session, f"projects/{project_id}")


@allure.step("DELETE /projects/{project_id}")
def delete_project(session: requests.Session, project_id: str) -> requests.Response:
    return _delete(session, f"projects/{project_id}")


# === Задачи ===


@allure.step("GET /tasks для проекта {project_id}")
def get_tasks(session: requests.Session, project_id: str) -> requests.Response:
    return _get(session, "tasks", params={"project_id": project_id})


@allure.step("POST /tasks '{content}' в проекте {project_id}")
def create_task(session: requests.Session, content: str, project_id: str) -> requests.Response:
    return _post(session, "tasks", data={"content": content, "project_id": project_id})


@allure.step("GET /tasks/{task_id}")
def get_task(session: requests.Session, task_id: str) -> requests.Response:
    return _get(session, f"tasks/{task_id}")


@allure.step("POST /tasks/{task_id}/close")
def close_task(session: requests.Session, task_id: str) -> requests.Response:
    return _post(session, f"tasks/{task_id}/close")


@allure.step("DELETE /tasks/{task_id}")
def delete_task(session: requests.Session, task_id: str) -> requests.Response:
    return _delete(session, f"tasks/{task_id}")
