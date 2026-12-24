from dataclasses import dataclass
from typing import Annotated

from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from app.schemas import UserOut

bearer = HTTPBearer(auto_error=False, description="Token de Microsoft Entra ID")


@dataclass
class Identity:
    """Identidad extraída de un token de Entra ID ya validado."""

    entra_oid: str
    email: str


def get_identity(
    credentials: Annotated[HTTPAuthorizationCredentials | None, Depends(bearer)],
) -> Identity:
    """Valida el token de Entra ID. No exige que el usuario esté registrado."""
    if credentials is None:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Falta el token")
    # TODO: validar firma, issuer, audience y caducidad; extraer oid y email.
    raise NotImplementedError


def get_current_user(
    identity: Annotated[Identity, Depends(get_identity)],
) -> UserOut:
    """Devuelve el usuario registrado y activo al que pertenece el token."""
    # TODO: buscar por entra_oid; 403 si no está registrado o está inactivo.
    raise NotImplementedError


CurrentIdentity = Annotated[Identity, Depends(get_identity)]
CurrentUser = Annotated[UserOut, Depends(get_current_user)]
