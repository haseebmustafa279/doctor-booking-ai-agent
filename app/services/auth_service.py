from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.repositories.user_repository import UserRepository
from app.core.security import hash_password, verify_password
from app.core.jwt import create_access_token


class AuthService:

    @staticmethod
    def login_user(db: Session, email: str, password: str):

        user = UserRepository.get_user_by_email(
            db,
            email
        )

        if not user:
            raise HTTPException(
                status_code=401,
                detail="Invalid email or password"
            )

        result = verify_password(
            password,
            user.password_hash
        )

        print("Password match:", result)

        if not result:
            raise HTTPException(
                status_code=401,
                detail="Invalid email or password"
            )

        access_token = create_access_token(
            {
                "sub": str(user.user_id),
                "email": user.email,
                "role": user.role
            }
        )

        return {
            "access_token": access_token,
            "token_type": "bearer"
        }

    @staticmethod
    def register_user(db: Session, user):

        existing_user = UserRepository.get_user_by_email(
            db,
            user.email
        )

        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already exists"
            )

        user_data = user.model_dump()

        user_data["password_hash"] = hash_password(
            user.password
        )

        del user_data["password"]

        created_user = UserRepository.create_user(
            db,
            user_data
        )

        return created_user