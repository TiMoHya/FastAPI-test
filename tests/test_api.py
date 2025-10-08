from fastapi.testclient import TestClient
from app.main import app
from app.schemas import UserCreate, UserUpdate
from uuid import uuid4

client = TestClient(app)

def test_list_users():
    """
    Тест GET /users: Создаёт пользователей, проверяет список с query params (limit, age_min).
    """
    client.post("/users", json={"name": "Test1", "email": "test1@example.com", "age": 25})
    client.post("/users", json={"name": "Test2", "email": "test2@example.com", "age": 30})
    response = client.get("/users?limit=1&age_min=20")  # Фильтр + лимит
    assert response.status_code == 200
    users = response.json()
    assert len(users) == 1
    assert users[0]["age"] >= 20
def test_create_user():
    """
    Тест POST /users: Создаёт пользователя, проверяет ID и данные.
    """
    user_data = {"name": "Test", "email": "test@example.com", "age": 25}
    response = client.post("/users", json=user_data)
    assert response.status_code == 201
    user = response.json()
    assert user["name"] == "Test"
    assert "id" in user
    assert len(user["id"]) > 0

def test_get_user():
    """
    Тест GET /users/{id}: Создаёт, получает, проверяет 404 для несуществующего.
    """

    create_response = client.post("/users", json={"name": "GetTest", "email": "get@example.com"})
    user_id = create_response.json()["id"]

    response = client.get(f"/users/{user_id}")
    assert response.status_code == 200
    user = response.json()
    assert user["name"] == "GetTest"
    bad_id = str(uuid4())
    bad_response = client.get(f"/users/{bad_id}")
    assert bad_response.status_code == 404

def test_update_user():
    """
    Тест PUT /users/{id}: Обновляет частично, проверяет изменения.
    """

    create_response = client.post("/users", json={"name": "UpdateTest", "email": "update@example.com", "age": 20})
    user_id = create_response.json()["id"]
    update_data = {"name": "Updated", "age": 30}
    response = client.put(f"/users/{user_id}", json=update_data)
    assert response.status_code == 200
    updated = response.json()
    assert updated["name"] == "Updated"
    assert updated["age"] == 30
    assert updated["email"] == "update@example.com"

def test_delete_user():
    """
    Тест DELETE /users/{id}: Удаляет, проверяет 204 и 404 после.
    """

    create_response = client.post("/users", json={"name": "DeleteTest", "email": "delete@example.com"})
    user_id = create_response.json()["id"]
    response = client.delete(f"/users/{user_id}")
    assert response.status_code == 204
    get_response = client.get(f"/users/{user_id}")
    assert get_response.status_code == 404