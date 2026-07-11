from sqlalchemy.orm import Session

from app.repositories.user_repository import UserRepository
from app.schemas.user import UserCreate


class UserService:

    def __init__(self):
        self.repository = UserRepository()

    def create_user(
        self,
        db: Session,
        data: UserCreate,
    ):
        return self.repository.create(
            db=db,
            username=data.username,
            email=data.email,
            full_name=data.full_name,
        )

    def get_users(
        self,
        db: Session,
    ):
        return self.repository.get_all(db)
