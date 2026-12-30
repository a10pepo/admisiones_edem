from fastapi import HTTPException, status
from psycopg.errors import UniqueViolation

from app.repositories import users as users_repo
from app.schemas import Token, UserLogin, UserOut, UserRegister, UserRole
from app.security import create_token, hash_password, verify_password

# Se verifica cuando el usuario no existe, para que la respuesta tarde lo mismo.
DUMMY_HASH = hash_password("dummy-password")


def register_user(data: UserRegister) -> UserOut:
    """Crea un candidato; 401 si el email ya está registrado."""
    password_hash = hash_password(data.password.get_secret_value())
    try:
        user = users_repo.create_user(data, password_hash, UserRole.CANDIDATE)
    except UniqueViolation:
        raise HTTPException(
            status.HTTP_401_UNAUTHORIZED, "Could not register the user"
        ) from None
    return UserOut(**user)


def login(data: UserLogin) -> Token:
    """Devuelve un token; el mismo 401 sea cual sea el motivo del fallo."""
    user = users_repo.get_user_by_email(data.email.lower())
    password_hash = user["password_hash"] if user else DUMMY_HASH
    password_matches = verify_password(data.password.get_secret_value(), password_hash)
    if user is None or not password_matches or not user["is_active"]:
        raise HTTPException(
            status.HTTP_401_UNAUTHORIZED,
            "Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return Token(access_token=create_token(user["user_id"]))
