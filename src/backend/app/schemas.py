from datetime import date
from enum import StrEnum
from typing import Annotated

from pydantic import BaseModel, EmailStr, Field, SecretStr, StringConstraints

# PostgreSQL text columns cannot store NUL characters, so reject them here.
Name = Annotated[
    str,
    StringConstraints(
        strip_whitespace=True, min_length=1, max_length=100, pattern=r"^[^\x00]+$"
    ),
]
Phone = Annotated[
    str, StringConstraints(strip_whitespace=True, pattern=r"^\+?[0-9 ()-]{6,20}$")
]


class UserRole(StrEnum):
    """Mismos valores que el enum user_role de PostgreSQL."""

    CANDIDATE = "CANDIDATE"
    ADMISSIONS = "ADMISSIONS"
    MANAGEMENT = "MANAGEMENT"
    COORDINATION = "COORDINATION"


class UserData(BaseModel):
    """Datos que puede escribir el cliente.

    role e is_active no se aceptan aquí para que nadie pueda asignarse permisos.
    """

    first_name: Name
    last_name: Name
    phone: Phone


class UserRegister(UserData):
    """Cuerpo de POST /api/auth/register."""

    email: EmailStr
    password: SecretStr = Field(min_length=8, max_length=128)


class UserUpdate(UserData):
    """Cuerpo de PUT /api/users/{user_id}: reemplaza todos los campos."""


class UserLogin(BaseModel):
    """Cuerpo de POST /api/auth/login."""

    email: EmailStr
    password: SecretStr


class Token(BaseModel):
    """Respuesta de POST /api/auth/login."""

    access_token: str
    token_type: str = "bearer"


class UserOut(BaseModel):
    """Usuario que devuelve la API (sin password_hash)."""

    user_id: int
    first_name: str
    last_name: str
    email: str
    phone: str
    role: UserRole
    is_active: bool
    registration_date: date
