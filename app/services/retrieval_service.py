from sqlalchemy.orm import Session

from app.llm.embeddings import EmbeddingService
from app.repositories.memory_repository import MemoryRepository


class RetrievalService:

    embedding_service = EmbeddingService()

    @classmethod
    def retrieve(
        cls,
        db: Session,
        conversation_id: int,
        query: str,
        top_k: int = 5,
    ) -> list[str]:

        query_embedding = cls.embedding_service.embed(query)

        print("\nQUERY")
        print(query)

        results = MemoryRepository.vector_search(
            db=db,
            conversation_id=conversation_id,
            embedding=query_embedding,
            top_k=top_k,
        )

        print("\nVECTOR SEARCH RESULTS")

        for row in results:
            print(row["content"])

        return [row["content"] for row in results]
