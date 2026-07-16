from sqlalchemy.orm import Session

from app.services.retrieval_service import RetrievalService
from app.tools.base import BaseTool


class MemoryTool(BaseTool):

    name = "memory"

    description = "Retrieve relevant memories."

    def execute(
        self,
        db: Session,
        conversation_id: int,
        query: str,
        **kwargs,
    ):

        return {
            "memories": RetrievalService.retrieve(
                db=db,
                conversation_id=conversation_id,
                query=query,
            )
        }
