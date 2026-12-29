from fastapi import APIRouter, status

from app.schemas import Token, UserLogin, UserOut, UserRegister
from app.services import auth as service

router = APIRouter(prefix="/api/auth", tags=["auth"])


@router.post("/register", response_model=UserOut, status_code=status.HTTP_201_CREATED)
def register(data: UserRegister):
    """Registra un candidato con email y contraseña."""
    return service.register_user(data)


@router.post("/login", response_model=Token)
def login(data: UserLogin):
    """Inicia sesión con email y contraseña."""
    return service.login(data)
