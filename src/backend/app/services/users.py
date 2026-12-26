"""Lógica de negocio y acceso a datos de usuarios."""

from fastapi import HTTPException, status
from psycopg.errors import UniqueViolation

from app.database import connect
from app.schemas import UserOut, UserRegister, UserUpdate
from app.security import hash_password


def register_user(data: UserRegister) -> UserOut:
    """Create a candidate; 409 if the email is already registered."""
    password_hash = hash_password(data.password.get_secret_value())
    try:
        with connect() as conn:
            row = conn.execute(
                """
                INSERT INTO users
                    (first_name, last_name, email, password_hash, phone, role)
                VALUES (%s, %s, %s, %s, %s, 'CANDIDATE')
                RETURNING *
                """,
                (
                    data.first_name,
                    data.last_name,
                    data.email.lower(),
                    password_hash,
                    data.phone,
                ),
            ).fetchone()
    except UniqueViolation:
        raise HTTPException(
            status.HTTP_409_CONFLICT, "Email is already registered"
        ) from None
    return UserOut(**row)


def list_users(current_user: UserOut) -> list[UserOut]:
    # TODO: 403 si es CANDIDATE; SELECT de todos los usuarios.
    raise NotImplementedError


def get_user(current_user: UserOut, user_id: int) -> UserOut:
    # TODO: 403 si es CANDIDATE y no es su propio usuario; 404 si no existe.
    raise NotImplementedError


def update_user(current_user: UserOut, user_id: int, data: UserUpdate) -> UserOut:
    # TODO: mismos permisos que get_user; UPDATE; 404 si no existe.
    raise NotImplementedError


def delete_user(current_user: UserOut, user_id: int) -> None:
    # TODO: definir permisos; baja lógica (is_active = FALSE), porque otras
    # tablas referencian users; 404 si no existe.
    raise NotImplementedError
