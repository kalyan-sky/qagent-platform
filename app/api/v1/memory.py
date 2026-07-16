from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.memory import MemoryListResponse
from app.services.memory_service import MemoryService

router = APIRouter(
    prefix="/memories",
    tags=["Memory"],
)


@router.get(
    "",
    response_model=MemoryListResponse,
)
def get_memories(
    db: Session = Depends(get_db),
):
    memories = MemoryService.get_memories(db)

    return MemoryListResponse(
        memories=memories,
    )


@router.get(
    "/conversation/{conversation_id}",
    response_model=MemoryListResponse,
)
def get_conversation_memories(
    conversation_id: int,
    db: Session = Depends(get_db),
):
    memories = MemoryService.get_conversation_memories(
        db=db,
        conversation_id=conversation_id,
    )

    return MemoryListResponse(
        memories=memories,
    )
