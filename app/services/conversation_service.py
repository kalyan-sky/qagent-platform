from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.repositories.conversation_repository import ConversationRepository
from app.schemas.conversation import ConversationCreate


class ConversationService:

    repository = ConversationRepository()

    @classmethod
    def create_conversation(
        cls,
        db: Session,
        data: ConversationCreate,
    ):
        return cls.repository.create(
            db=db,
            user_id=data.user_id,
        )

    @classmethod
    def get_conversation(
        cls,
        db: Session,
        conversation_id: int,
    ):
        conversation = cls.repository.get_by_id(
            db=db,
            conversation_id=conversation_id,
        )

        if conversation is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Conversation not found",
            )

        return conversation

    @classmethod
    def get_conversations(
        cls,
        db: Session,
    ):
        return cls.repository.get_all(db)

    @classmethod
    def get_user_conversations(
        cls,
        db: Session,
        user_id: int,
    ):
        return cls.repository.get_by_user(
            db=db,
            user_id=user_id,
        )

    @classmethod
    def delete_conversation(
        cls,
        db: Session,
        conversation_id: int,
    ):
        conversation = cls.repository.get_by_id(
            db=db,
            conversation_id=conversation_id,
        )

        if conversation is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Conversation not found",
            )

        cls.repository.delete(
            db=db,
            conversation=conversation,
        )
