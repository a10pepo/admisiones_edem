from fastapi import APIRouter, status

from app.schemas import UserOut, UserUpdate
from app.security import CurrentUser
from app.services import users as service

router = APIRouter(prefix="/api/users", tags=["users"])


@router.get("", response_model=list[UserOut])
def list_users(current_user: CurrentUser):
    """Lista todos los usuarios."""
    return service.list_users(current_user)


@router.get("/{user_id}", response_model=UserOut)
def get_user(user_id: int, current_user: CurrentUser):
    """Devuelve un usuario."""
    return service.get_user(current_user, user_id)


@router.put("/{user_id}", response_model=UserOut)
def update_user(user_id: int, data: UserUpdate, current_user: CurrentUser):
    """Reemplaza los datos editables de un usuario."""
    return service.update_user(current_user, user_id, data)


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(user_id: int, current_user: CurrentUser):
    """Da de baja a un usuario."""
    service.delete_user(current_user, user_id)
