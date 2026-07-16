from sqlalchemy import text
from sqlalchemy.orm import Session

from app.models.memory import Memory


class MemoryRepository:

    @staticmethod
    def create(
        db: Session,
        conversation_id: int,
        content: str,
        embedding: list[float],
    ) -> Memory:

        memory = Memory(
            conversation_id=conversation_id,
            content=content,
            embedding=embedding,
        )

        db.add(memory)
        db.commit()
        db.refresh(memory)

        return memory

    @staticmethod
    def get_by_conversation(
        db: Session,
        conversation_id: int,
    ) -> list[Memory]:

        return (
            db.query(Memory)
            .filter(Memory.conversation_id == conversation_id)
            .order_by(Memory.created_at.asc())
            .all()
        )

    @staticmethod
    def vector_search(
        db: Session,
        conversation_id: int,
        embedding: list[float],
        top_k: int = 5,
    ):

        sql = text(
            """
            SELECT
                id,
                conversation_id,
                content,
                embedding,
                created_at
            FROM memories
            WHERE conversation_id = :conversation_id
            ORDER BY embedding <=> CAST(:embedding AS vector)
            LIMIT :top_k
            """
        )

        return db.execute(
            sql,
            {
                "conversation_id": conversation_id,
                "embedding": str(embedding),
                "top_k": top_k,
            },
        ).mappings().all()

    @staticmethod
    def get_all(
        db: Session,
    ):

        return (
            db.query(Memory)
            .order_by(Memory.created_at.desc())
            .all()
        )
