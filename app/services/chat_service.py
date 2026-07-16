from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.llm.gemini import GeminiLLM
from app.repositories.conversation_repository import ConversationRepository
from app.repositories.message_repository import MessageRepository


class ChatService:
    def __init__(self, db: Session):
        self.db = db
        self.conversation_repo = ConversationRepository(db)
        self.message_repo = MessageRepository(db)
        self.llm = GeminiLLM()

    def chat(self, conversation_id: int, message: str):

        # Check if conversation exists
        conversation = self.conversation_repo.get_by_id(conversation_id)

        if conversation is None:
            raise HTTPException(
                status_code=404,
                detail=f"Conversation {conversation_id} not found",
            )

        # Save user message
        self.message_repo.create(
            conversation_id=conversation_id,
            role="user",
            content=message,
        )

        # Fetch conversation history
        history = self.message_repo.get_by_conversation(conversation_id)

        # Generate AI response
        response = self.llm.generate(history)

        # Save assistant response
        self.message_repo.create(
            conversation_id=conversation_id,
            role="assistant",
            content=response,
        )

        return {
            "response": response
        }
