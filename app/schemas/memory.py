from datetime import datetime

from pydantic import BaseModel, ConfigDict


class MemoryCreate(BaseModel):

    conversation_id: int

    content: str

    embedding: list[float]


class MemoryResponse(BaseModel):

    model_config = ConfigDict(from_attributes=True)

    id: int

    conversation_id: int

    content: str

    embedding: list[float]

    created_at: datetime


class MemoryListResponse(BaseModel):

    memories: list[MemoryResponse]
