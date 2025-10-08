from fastapi import FastAPI, Depends, HTTPException, Path
from .schemas import UserCreate, UserUpdate, User
from .database import get_users_db, save_user, get_user_by_id, update_user_by_id, delete_user_by_id, get_all_users
from typing import Annotated
from uuid import UUID

app = FastAPI(title='User API', description='CRUD API для пользователей с хранением в списке')

@app.get('/users', response_model=list[User], summary='Получить список пользователей', description='Возвращает всех пользователей. Query params: limit (кол-во), age_min (фильтр по возрасту >=).')
def list_users(
    limit: int = 10,
    age_min: int = 0
):
    """
    List: Получить список пользователей.
    Фильтрует по age >= age_min, ограничивает limit.
    """
    users = get_all_users()
    filtered = [u for u in users if u.get('age', 0) >= age_min]
    return filtered[:limit]

@app.get('/users/{user_id}', response_model=User, summary='Получить пользователя', description='Возвращает пользователя по ID. 404, если не найден.')
def get_user(
    user_id: Annotated[UUID, Path(title="ID пользователя", description="ID пользователя (UUID)")]
):
    """
    Get: Получить одну сущность.
    """
    user = get_user_by_id(str(user_id))
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return User(**user)

@app.post('/users', response_model=User, status_code=201, summary='Создать пользователя', description='Создаёт нового пользователя с UUID. Возвращает созданного.')
def create_user(
    user: UserCreate
):
    """
    Create: Создать сущность.
    """
    user_data = user.model_dump()
    save_user(user_data)
    return User(**user_data)

@app.put('/users/{user_id}', response_model=User, summary='Обновить пользователя', description='Обновляет поля пользователя. Частичное обновление. 404, если не найден.')
def update_user(
    user_id: Annotated[UUID, Path(title="ID пользователя", description="ID пользователя (UUID)")],
    user_update: UserUpdate
):
    """
    Update: Изменить данные сущности.
    """
    user = get_user_by_id(str(user_id))
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    update_data = user_update.model_dump(exclude_unset=True)
    update_user_by_id(str(user_id), update_data)
    return User(**user)

@app.delete('/users/{user_id}', status_code=204, summary='Удалить пользователя', description='Удаляет пользователя по ID. 404, если не найден.')
def delete_user(
    user_id: Annotated[UUID, Path(title="ID пользователя", description="ID пользователя (UUID)")]
):
    """
    Delete: Удалить сущность.
    """
    user = get_user_by_id(str(user_id))
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    delete_user_by_id(str(user_id))
    return None