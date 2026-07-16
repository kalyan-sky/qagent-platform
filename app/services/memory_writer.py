import json

from sqlalchemy.orm import Session

from app.llm.embeddings import EmbeddingService
from app.repositories.memory_repository import MemoryRepository


class MemoryWriter:

    embedding = EmbeddingService()

    @classmethod
    def save(
        cls,
        db: Session,
        conversation_id: int,
        memories: list[str],
    ):

        for memory in memories:

            vector = cls.embedding.embed(memory)

            MemoryRepository.create(
                db=db,
                conversation_id=conversation_id,
                content=memory,
                embedding=json.dumps(vector),
            )
