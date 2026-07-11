from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.user import UserCreate, UserResponse
from app.services.user_service import UserService

router = APIRouter()

service = UserService()


@router.post("/users", response_model=UserResponse)
def create_user(
    user: UserCreate,
    db: Session = Depends(get_db),
):
    return service.create_user(db, user)


@router.get("/users", response_model=list[UserResponse])
def get_users(
    db: Session = Depends(get_db),
):
    return service.get_users(db)
