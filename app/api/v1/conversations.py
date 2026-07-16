from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.conversation import (
    ConversationCreate,
    ConversationResponse,
    ConversationListResponse,
)
from app.services.conversation_service import ConversationService

router = APIRouter(
    prefix="/conversations",
    tags=["Conversations"],
)


@router.post(
    "",
    response_model=ConversationResponse,
)
def create_conversation(
    request: ConversationCreate,
    db: Session = Depends(get_db),
):
    return ConversationService.create_conversation(
        db=db,
        data=request,
    )


@router.get(
    "",
    response_model=ConversationListResponse,
)
def get_conversations(
    db: Session = Depends(get_db),
):
    conversations = ConversationService.get_conversations(db)

    return ConversationListResponse(
        conversations=conversations,
    )


@router.get(
    "/{conversation_id}",
    response_model=ConversationResponse,
)
def get_conversation(
    conversation_id: int,
    db: Session = Depends(get_db),
):
    return ConversationService.get_conversation(
        db=db,
        conversation_id=conversation_id,
    )


@router.get(
    "/user/{user_id}",
    response_model=ConversationListResponse,
)
def get_user_conversations(
    user_id: int,
    db: Session = Depends(get_db),
):
    conversations = ConversationService.get_user_conversations(
        db=db,
        user_id=user_id,
    )

    return ConversationListResponse(
        conversations=conversations,
    )


@router.delete(
    "/{conversation_id}",
)
def delete_conversation(
    conversation_id: int,
    db: Session = Depends(get_db),
):
    ConversationService.delete_conversation(
        db=db,
        conversation_id=conversation_id,
    )

    return {
        "message": "Conversation deleted successfully"
    }
