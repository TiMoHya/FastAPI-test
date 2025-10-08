from pydantic import BaseModel, Field, ConfigDict
from typing import Optional

class UserCreate(BaseModel):
    """
    Схема для создания пользователя (POST /users).
    name: Обязательное, строка.
    email: Обязательное, email-формат.
    age: Опциональное, > 0.
    """
    name: str = Field(..., min_length=1, description="Имя пользователя")
    email: str = Field(..., description="Email")
    age: Optional[int] = Field(None, ge=0, description="Возраст")

    model_config = ConfigDict(from_attributes=True)

class UserUpdate(BaseModel):
    """
    Схема для обновления пользователя (PUT /users/{id}).
    name: Опциональное.
    email: Опциональное.
    age: Опциональное.
    """
    name: Optional[str] = Field(None, min_length=1)
    email: Optional[str] = Field(None)
    age: Optional[int] = Field(None, ge=0)

    model_config = ConfigDict(from_attributes=True)

class User(BaseModel):
    """
    Схема ответа (GET /users, GET /users/{id}).
    id: UUID (генерируется).
    name, email, age: Из запроса.
    """
    id: str
    name: str
    email: str
    age: Optional[int]

    model_config = ConfigDict(from_attributes=True)