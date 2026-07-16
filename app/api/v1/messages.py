from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.message import MessageCreate, MessageResponse
from app.services.message_service import MessageService

router = APIRouter()

service = MessageService()


@router.post(
    "/messages",
    response_model=MessageResponse,
)
def create_message(
    message: MessageCreate,
    db: Session = Depends(get_db),
):
    return service.create(db, message)


@router.get(
    "/conversations/{conversation_id}/messages",
    response_model=list[MessageResponse],
)
def get_messages(
    conversation_id: int,
    db: Session = Depends(get_db),
):
    return service.get_messages(
        db,
        conversation_id,
    )
