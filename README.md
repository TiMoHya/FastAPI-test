# User API (с хранением в списке)

CRUD API для пользователей на FastAPI + Pydantic. Хранение в памяти (list of dicts) — данные сохраняются во время работы сервера.

## Установка
1. pip install -r requirements.txt.
2. Запуск: uvicorn app.main:app --reload.
3. Тест: http://localhost:8000/docs (Swagger с описаниями).

## Docker
docker-compose up --build (для SQL на данный момент нет).

## Тесты
pytest tests/ -v (CRUD, query params).

## API (с описаниями в Swagger)
- GET /users?limit=5&age_min=0: Список (query params).
- GET /users/{id}: Одна сущность (404, если нет).
- POST /users: Создать (201, с ID).
- PUT /users/{id}: Обновить (частично, 404).
- DELETE /users/{id}: Удалить (204, 404).

## Хранение
List of dicts в database.py — в памяти (данные между запросами сохраняются).

## Требования
Python 3.12.