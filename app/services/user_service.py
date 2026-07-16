from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.repositories.user_repository import UserRepository
from app.schemas.user import UserCreate


class UserService:

    @staticmethod
    def create_user(
        db: Session,
        data: UserCreate,
    ):

        existing = UserRepository.get_by_email(
            db,
            data.email,
        )

        if existing:
            raise HTTPException(
                status_code=400,
                detail="Email already exists.",
            )

        return UserRepository.create(
            db=db,
            username=data.username,
            email=data.email,
            full_name=data.full_name,
        )

    @staticmethod
    def get_user(
        db: Session,
        user_id: int,
    ):

        user = UserRepository.get_by_id(
            db,
            user_id,
        )

        if not user:
            raise HTTPException(
                status_code=404,
                detail="User not found.",
            )

        return user

    @staticmethod
    def get_users(
        db: Session,
    ):

        return UserRepository.get_all(db)

    @staticmethod
    def delete_user(
        db: Session,
        user_id: int,
    ):

        user = UserRepository.get_by_id(
            db,
            user_id,
        )

        if not user:
            raise HTTPException(
                status_code=404,
                detail="User not found.",
            )

        UserRepository.delete(
            db,
            user,
        )
