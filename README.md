# Автотесты YouGile (диплом)

Автоматизация тест-кейсов из тест-плана: API-тесты на `pytest` + `requests`,
UI-тесты на `Selenium` в функциональном стиле с шагами Allure.

## Установка в VS Code
1. Клонировать репозиторий
   ```bash
   git clone <repo-url>
   cd <repo-name>
   ```
2. Создать виртуальное окружение
   ```python -m venv venv
   source venv/bin/activate      # Windows: venv\Scripts\activate
   ```

3. Установи зависимости:

   ```bash
   pip install -r requirements.txt
   ```

   Для UI-тестов нужен установленный в системе браузер Google Chrome —
   Selenium 4 сам находит подходящий chromedriver под твою версию Chrome
   (Selenium Manager), отдельно ничего скачивать не нужно.

4. Скопируй `.env.example` в `.env` и впиши свои логин и пароль от YouGile:

   ```bash
   cp .env.example .env
   ```

## Запуск тестов

Все тесты
```pytest```

Только API-тесты
```pytest api/ -m api```

Только UI-тесты (браузер откроется видимым окном по умолчанию)
```pytest tests/ui/ -m ui```



## Структура проекта

```
yougile-tests/
├── api/                     # API-тесты
│   ├── conftest.py           # фикстуры: project, board, column
│   ├── test_users.py         # API-01, API-02, API-09 (авторизация)
│   ├── test_projects.py
│   ├── test_boards.py        # API-03, API-04, API-05
│   ├── test_columns.py
│   └── test_tasks.py         # API-06, API-07, API-08 + находка про DELETE
├── pages/                   # функции работы со страницами (не классы)
│   ├── login_page.py          # авторизация
│   └── board_page.py          # доски, задачи (создание/переименование/удаление)
├── tests/
│   └── ui/
│       └── test_ui.py         # все 6 UI-тестов (авторизация, доски, задачи)
├── helpers.py               # низкоуровневые обёртки над Selenium
├── config.py                 # YOUGILE_BASE_URL/LOGIN/PASSWORD из .env
├── test_data.py              # генераторы уникальных названий досок/задач
├── conftest.py                # общие фикстуры: base_url, api_key, api_client,
│                                 driver, cleanup_boards
├── requirements.txt
├── pytest.ini
├── .env.example
└── README.md
```

## Отчёт Allure

```bash
pip install allure-pytest
pytest
allure serve allure-results   # откроет HTML-отчёт в браузере
```

## Важная находка о поведении API

В `api/test_tasks.py` есть тест `test_hard_delete_is_not_supported` — он
специально документирует, что у задач в YouGile нет настоящего HTTP
`DELETE` (возвращает 404); правильный способ удаления — `PUT` с телом
`{"deleted": true}` (см. `test_soft_delete_task`). Подробнее — в отчёте
о тестировании.
