from typing import List, Dict, Any, Optional
from uuid import uuid4


users_db: List[Dict[str, Any]] = []

def get_users_db() -> List[Dict[str, Any]]:
    """
    Возвращает "БД" — список для хранения пользователей.
    Данные сохраняются в памяти сервера.
    """
    return users_db

def save_user(user_data: Dict[str, Any]):
    """
    Добавляет пользователя в список.
    """
    user_data['id'] = str(uuid4())
    users_db.append(user_data)

def get_user_by_id(user_id: str) -> Optional[Dict[str, Any]]:
    """
    Получает пользователя по ID (поиск в списке).
    """
    for user in users_db:
        if user['id'] == user_id:
            return user
    return None

def update_user_by_id(user_id: str, update_data: Dict[str, Any]):
    """
    Обновляет пользователя по ID (поиск и замена в списке).
    """
    for user in users_db:
        if user['id'] == user_id:
            user.update(update_data)
            return
    raise ValueError("User not found")

def delete_user_by_id(user_id: str):
    """
    Удаляет пользователя по ID (поиск и удаление из списка).
    """
    global users_db
    users_db = [user for user in users_db if user['id'] != user_id]

def get_all_users() -> List[Dict[str, Any]]:
    """
    Возвращает весь список пользователей.
    """
    return users_db