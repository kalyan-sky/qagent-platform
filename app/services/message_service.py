from sqlalchemy.orm import Session

from app.repositories.message_repository import MessageRepository
from app.schemas.message import MessageCreate


class MessageService:

    def __init__(self):
        self.repository = MessageRepository()

    def create(
        self,
        db: Session,
        data: MessageCreate,
    ):
        return self.repository.create(
            db=db,
            conversation_id=data.conversation_id,
            role=data.role,
            content=data.content,
        )

    def get_messages(
        self,
        db: Session,
        conversation_id: int,
    ):
        return self.repository.get_by_conversation(
            db,
            conversation_id,
        )
    def get_history(
        self,
        db: Session,
        conversation_id: int,
    ):
        return self.repository.get_history(
            db,
            conversation_id,
        )
