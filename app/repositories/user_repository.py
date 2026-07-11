from sqlalchemy.orm import Session

from app.models.user import User


class UserRepository:

    def create(
        self,
        db: Session,
        username: str,
        email: str,
        full_name: str,
    ) -> User:

        user = User(
            username=username,
            email=email,
            full_name=full_name,
        )

        db.add(user)
        db.commit()
        db.refresh(user)

        return user

    def get_by_id(
        self,
        db: Session,
        user_id: int,
    ) -> User | None:

        return (
            db.query(User)
            .filter(User.id == user_id)
            .first()
        )

    def get_all(
        self,
        db: Session,
    ) -> list[User]:

        return db.query(User).all()
