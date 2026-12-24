"""Lógica de negocio y acceso a datos de usuarios."""

from app.schemas import UserOut, UserRegister, UserUpdate
from app.security import Identity


def register_user(identity: Identity, data: UserRegister) -> UserOut:
    # TODO: INSERT con role = CANDIDATE; 409 si entra_oid o email ya existen.
    raise NotImplementedError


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
