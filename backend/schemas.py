from datetime import datetime
from typing import Literal

from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    message: str = Field(min_length=1)
    thread_id: str = Field(default="user1", min_length=1, max_length=120)


class ChatResponse(BaseModel):
    answer: str
    thread_id: str


class MessageResponse(BaseModel):
    id: int
    role: Literal["user", "assistant"]
    content: str
    created_at: datetime

    class Config:
        from_attributes = True


class SessionResponse(BaseModel):
    id: int
    thread_id: str
    title: str
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
