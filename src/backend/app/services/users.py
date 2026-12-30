from app.schemas import UserOut, UserUpdate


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
