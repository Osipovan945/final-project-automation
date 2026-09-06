# Автоматизация тестирования: Todoist (API) + YouGile (UI)

## Описание

Дипломный проект по автоматизации тестирования. Объединяет:
- **API-тесты** для [Todoist](https://todoist.com) (на основе ручного тестирования в Yonote / коллекции Postman);
- **UI-тесты** для [YouGile](https://ru.yougile.com/) (Todoist блокирует автоматизацию UI сторонними инструментами, поэтому для UI-части выбран YouGile).

Ссылка на финальный проект по ручному тестированию: *https://o2p0va.yonote.ru/share/7801e052-c2e8-4379-8569-0c49a96b9eb2
https://o2p0va.yonote.ru/share/482736fc-331e-4fba-ab9a-01978d67ac85*.

## Структура проекта

```
├── config.py              # все настройки окружения и тестовые данные (Todoist + YouGile)
├── helpers.py               # функции для Selenium (find, click, type_text...) — для UI-тестов
├── api_client.py             # функции для запросов к API Todoist — для API-тестов
├── test_data.py               # генерация тестовых данных для API-тестов
├── pages/
│   ├── login_page.py          # локаторы и функции страницы авторизации YouGile
│   └── board_page.py          # локаторы и функции доски задач YouGile
├── conftest.py                # фикстуры driver (UI) и api_client/cleanup_projects (API)
├── test/
│   ├── test_ui.py              # 6 UI-тестов, помечены @pytest.mark.ui
│   └── test_api.py             # 11 API-тестов, помечены @pytest.mark.api
├── pytest.ini                 # регистрация маркеров ui и api вместе
├── requirements.txt
├── .env.example                # какие переменные окружения нужны
├── .gitignore
└── README.md
```

## Как получить API-токен Todoist

API-тесты работают от вашего личного аккаунта Todoist через персональный
токен.

1. Зайдите в [Todoist](https://todoist.com) под своим аккаунтом (лучше
   завести отдельный тестовый аккаунт, не личный — тесты создают и
   удаляют реальные проекты и задачи).
2. Нажмите на свой аватар в левом верхнем углу → **Settings**.
3. Откройте вкладку **Integrations**, затем вложенную вкладку **Developer**.
4. В самом низу страницы будет поле **API token** — нажмите **Copy API
   token** (или **Copy to clipboard**).
5. Вставьте скопированное значение в `.env` (см. `.env.example`):
   ```
   TODOIST_API_TOKEN=ваш_скопированный_токен
   ```
Токен даёт полный доступ к аккаунту — храните его только в `.env`
(файл уже добавлен в `.gitignore` и не должен попадать в git) и никогда
не вставляйте напрямую в код тестов.

## Установка

```bash
# 1. Клонировать репозиторий
git clone <repo-url>
cd <repo-name>

# 2. Создать виртуальное окружение
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate

# 3. Установить зависимости
pip install -r requirements.txt

# 4. Задать переменные окружения
cp .env.example .env
# заполнить .env реальными данными: TODOIST_API_TOKEN, YOUGILE_LOGIN, YOUGILE_PASSWORD
```

Также нужен установленный Google Chrome для UI-тестов (Selenium 4 сам
подбирает подходящий ChromeDriver через Selenium Manager).

## Запуск тестов

```bash
pytest -m ui       # только UI-тесты (YouGile) — нужны YOUGILE_LOGIN и YOUGILE_PASSWORD
pytest -m api       # только API-тесты (Todoist) — нужен TODOIST_API_TOKEN
pytest              # все тесты сразу
```

Отчёт Allure:

```bash
pytest --alluredir=allure-results
allure serve allure-results
```

## Список тестов

**UI (YouGile)** — 6 тестов:
1. Успешная авторизация
2. Авторизация с неверным паролем (негативный)
3. Создание новой доски
4. Создание новой задачи
5. Редактирование заголовка задачи
6. Удаление задачи

**API (Todoist)** — 11 тестов (6 позитивных + 5 негативных):
позитивные — получение списка проектов, создание проекта, получение
проекта по ID, создание задачи, получение задачи по ID; негативные —
без токена, с неверным токеном, несуществующий проект, пустое имя
проекта, задача без обязательного поля.

