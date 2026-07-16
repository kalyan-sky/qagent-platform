from sqlalchemy.orm import Session

from app.models.conversation import Conversation


class ConversationRepository:

    @staticmethod
    def create(
        db: Session,
        user_id: int,
    ) -> Conversation:

        conversation = Conversation(
            user_id=user_id,
            title="New Conversation",
        )

        db.add(conversation)
        db.commit()
        db.refresh(conversation)

        return conversation

    @staticmethod
    def get_by_id(
        db: Session,
        conversation_id: int,
    ) -> Conversation | None:

        return (
            db.query(Conversation)
            .filter(Conversation.id == conversation_id)
            .first()
        )

    @staticmethod
    def get_by_user(
        db: Session,
        user_id: int,
    ) -> list[Conversation]:

        return (
            db.query(Conversation)
            .filter(Conversation.user_id == user_id)
            .order_by(Conversation.created_at.desc())
            .all()
        )

    @staticmethod
    def get_all(
        db: Session,
    ) -> list[Conversation]:

        return (
            db.query(Conversation)
            .order_by(Conversation.created_at.desc())
            .all()
        )

    @staticmethod
    def delete(
        db: Session,
        conversation: Conversation,
    ):

        db.delete(conversation)
        db.commit()
