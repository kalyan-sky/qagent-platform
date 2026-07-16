from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.session import get_db
#from app.llm.gemini import GeminiLLM
from app.repositories.message_repository import MessageRepository
from app.schemas.chat import ChatRequest, ChatResponse
from app.services.conversation_service import ConversationService
from app.services.memory_classifier import MemoryClassifier
from app.services.memory_service import MemoryService
#from app.services.query_classifier import QueryClassifier
#from app.services.retrieval_service import RetrievalService
from app.utils.title_generator import generate_title
from app.agent.agent import Agent

router = APIRouter(
    prefix="/chat",
    tags=["Chat"],
)

#llm = GeminiLLM()
agent = Agent()


@router.post("", response_model=ChatResponse)
def chat(
    request: ChatRequest,
    db: Session = Depends(get_db),
):
    conversation = ConversationService.get_conversation(
        db=db,
        conversation_id=request.conversation_id,
    )

    if conversation is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Conversation not found",
        )

    # Load conversation history
    history = MessageRepository.get_by_conversation(
        db=db,
        conversation_id=request.conversation_id,
    )

    history_text = [
        f"{message.role}: {message.content}"
        for message in history
    ]

    # Save user message
    MessageRepository.create(
        db=db,
        conversation_id=request.conversation_id,
        role="user",
        content=request.message,
    )

    # Store only important long-term memories
    if MemoryClassifier.should_store(request.message):
        MemoryService.create_memory(
            db=db,
            conversation_id=request.conversation_id,
            content=request.message,
        )

    # Retrieve memories only when needed
    #memories = []

#    if QueryClassifier.needs_memory(request.message):
#        memories = RetrievalService.retrieve(
#            db=db,
#            conversation_id=request.conversation_id,
#            query=request.message,
#        )

    # Generate title only for first message
    if conversation.title == "New Conversation":
        conversation.title = generate_title(
            request.message,
        )
        db.commit()
        db.refresh(conversation)

    # Generate AI response
    response = agent.run(
        db=db,
        conversation_id=request.conversation_id,
        prompt=request.message,
        history=history_text,
        #memories=memories,
    )

    # Save assistant response
    MessageRepository.create(
        db=db,
        conversation_id=request.conversation_id,
        role="assistant",
        content=response,
    )

    return ChatResponse(
        response=response,
    )
