import json

from sqlalchemy.orm import Session

from app.llm.embeddings import EmbeddingService
from app.repositories.memory_repository import MemoryRepository


class MemoryService:

    embedding_service = EmbeddingService()

    @classmethod
    def create_memory(
        cls,
        db: Session,
        conversation_id: int,
        content: str,
    ):

        if not content.strip():
            return

        embedding = cls.embedding_service.embed(content)

        MemoryRepository.create(
            db=db,
            conversation_id=conversation_id,
            content=content,
            embedding=embedding,
        )
