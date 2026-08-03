from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.repositories.user_repository import UserRepository
from app.core.security import hash_password


class AuthService:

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
