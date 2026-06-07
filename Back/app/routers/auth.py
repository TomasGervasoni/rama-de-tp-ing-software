from fastapi import APIRouter, Depends, HTTPException, Response, status
from sqlalchemy import or_, select
from sqlalchemy.orm import Session

from app.core.security import clear_auth_cookies, set_auth_cookies, verify_password
from app.db.session import get_db
from app.deps import get_current_user
from app.models import Usuario
from app.schemas import AuthUser, LoginRequest

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/login", response_model=AuthUser)
def login(payload: LoginRequest, response: Response, db: Session = Depends(get_db)) -> Usuario:
    user = db.scalar(
        select(Usuario).where(or_(Usuario.identifier == payload.identifier, Usuario.email == payload.identifier))
    )
    if not user or not verify_password(payload.password, user.hashed_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Credenciales invalidas")
    set_auth_cookies(response, user.id)
    return user


@router.post("/logout")
def logout(response: Response) -> dict[str, str]:
    clear_auth_cookies(response)
    return {"message": "Sesion cerrada"}


@router.get("/me", response_model=AuthUser)
def me(user: Usuario = Depends(get_current_user)) -> Usuario:
    return user
