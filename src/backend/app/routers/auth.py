from fastapi import APIRouter, status

from app.schemas import UserOut, UserRegister
from app.security import CurrentUser
from app.services import users as service

router = APIRouter(prefix="/api/auth", tags=["auth"])


@router.post("/register", response_model=UserOut, status_code=status.HTTP_201_CREATED)
def register(data: UserRegister):
    """Register a new candidate with email and password."""
    return service.register_user(data)


@router.post("/login", response_model=UserOut)
def login(current_user: CurrentUser):
    """Comprueba el token y devuelve el usuario registrado."""
    return current_user
