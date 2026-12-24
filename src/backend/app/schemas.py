from datetime import date
from enum import StrEnum

from pydantic import BaseModel, Field


class UserRole(StrEnum):
    """Mismos valores que el enum user_role de PostgreSQL."""

    CANDIDATE = "CANDIDATE"
    ADMISSIONS = "ADMISSIONS"
    MANAGEMENT = "MANAGEMENT"
    COORDINATION = "COORDINATION"


class UserData(BaseModel):
    """Datos que puede escribir el cliente.

    entra_oid y email salen del token; role e is_active no se aceptan aquí
    para que nadie pueda asignarse permisos.
    """

    first_name: str = Field(min_length=1)
    last_name: str = Field(min_length=1)
    phone: str = Field(min_length=1)


class UserRegister(UserData):
    """Cuerpo de POST /api/auth/register."""


class UserUpdate(UserData):
    """Cuerpo de PUT /api/users/{user_id}: reemplaza todos los campos."""


class UserOut(BaseModel):
    """Usuario que devuelve la API (sin entra_oid)."""

    user_id: int
    first_name: str
    last_name: str
    email: str
    phone: str
    role: UserRole
    is_active: bool
    registration_date: date
