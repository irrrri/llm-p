# llm-p

Защищенный FastAPI API для работы с LLM через OpenRouter. Проект использует JWT,
SQLite, SQLAlchemy async и разделение слоев `API -> UseCases -> Repositories -> DB / Services`.

## Установка

```bash
pip install uv
uv venv
source .venv/bin/activate
```

Для Windows:

```bat
.venv\Scripts\activate.bat
```

Установите зависимости:

```bash
uv pip install -r <(uv pip compile pyproject.toml)
```

## Настройка

Создайте файл `.env` в корне проекта и скопируйте в него значения из `.env.example`.
В `OPENROUTER_API_KEY` укажите API-ключ OpenRouter без кавычек.

Пример:

```env
APP_NAME=llm-p
ENV=local
JWT_SECRET=change_me_super_secret
JWT_ALG=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60
SQLITE_PATH=./app.db
OPENROUTER_API_KEY=your_key_here
OPENROUTER_BASE_URL=https://openrouter.ai/api/v1
OPENROUTER_MODEL=stepfun/step-3.5-flash:free
OPENROUTER_SITE_URL=https://example.com
OPENROUTER_APP_NAME=llm-fastapi-openrouter
```

## Запуск

```bash
uv run uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Swagger UI доступен по адресу:

```text
http://localhost:8000/docs
```

Проверка стиля:

```bash
uv run ruff check
```

## API

| Метод | Путь | Назначение |
| --- | --- | --- |
| `GET` | `/health` | Техническая проверка приложения |
| `POST` | `/auth/register` | Регистрация пользователя |
| `POST` | `/auth/login` | Получение JWT access token |
| `GET` | `/auth/me` | Профиль текущего пользователя |
| `POST` | `/chat` | Запрос к LLM |
| `GET` | `/chat/history` | История сообщений текущего пользователя |
| `DELETE` | `/chat/history` | Очистка истории текущего пользователя |

## Демонстрация

В примере регистрации используется email `student_surname@email.com`, как требуется в задании.

### Регистрация пользователя

`POST /auth/register`

<img alt="registration request with student_surname@email.com" src="screenshots/Снимок экрана 2026-05-17 в 11.43.04.png" />

<img alt="registration response" src="screenshots/Снимок экрана 2026-05-17 в 11.43.42.png" />

### Логин и получение JWT

`POST /auth/login`

<img alt="login request" src="screenshots/Снимок экрана 2026-05-17 в 11.45.02.png" />

<img alt="jwt response" src="screenshots/Снимок экрана 2026-05-17 в 11.45.29.png" />

### Авторизация через Swagger

<img alt="swagger authorize token form" src="screenshots/Снимок экрана 2026-05-17 в 11.47.25.png" />

<img alt="swagger authorized state" src="screenshots/Снимок экрана 2026-05-17 в 11.47.45.png" />

### Профиль пользователя

`GET /auth/me`

<img alt="current user profile" src="screenshots/Снимок экрана 2026-05-17 в 11.48.25.png" />

### Запрос к LLM

`POST /chat`

<img alt="chat request" src="screenshots/Снимок экрана 2026-05-17 в 11.50.15.png" />

<img alt="chat answer" src="screenshots/Снимок экрана 2026-05-17 в 11.50.45.png" />

### Получение истории

`GET /chat/history`

<img alt="history request" src="screenshots/Снимок экрана 2026-05-17 в 11.54.02.png" />

<img alt="history response" src="screenshots/Снимок экрана 2026-05-17 в 11.54.15.png" />

### Удаление истории

`DELETE /chat/history`

<img alt="delete history response" src="screenshots/Снимок экрана 2026-05-17 в 11.54.34.png" />

Повторная проверка через `GET /chat/history`:

<img alt="empty history response" src="screenshots/Снимок экрана 2026-05-17 в 11.55.00.png" />

### Health check

`GET /health`

<img alt="health response" src="screenshots/Снимок экрана 2026-05-17 в 11.55.33.png" />
