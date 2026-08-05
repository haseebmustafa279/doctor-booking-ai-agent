from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.schemas.auth_schema import UserRegister, UserResponse
from app.dependencies.database import get_db
from app.services.auth_service import AuthService
from app.schemas.auth_schema import UserLogin, Token

router = APIRouter(
    prefix="/api/auth",
    tags=["Authentication"]
)


@router.post(
    "/register",
    response_model=UserResponse
)
def register(
    user: UserRegister,
    db: Session = Depends(get_db)
):

    return AuthService.register_user(
        db,
        user
    )

@router.post(
    "/login",
    response_model=Token
)
def login(
    user: UserLogin,
    db: Session = Depends(get_db)
):

    return AuthService.login_user(
        db,
        user.email,
        user.password
    )