from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class ChatMessageCreate(BaseModel):
    content: str
    context_type: Optional[str] = 'general'

class ChatMessageResponse(BaseModel):
    id: int
    user_id: int
    role: str
    content: str
    sentiment: Optional[str]
    context_type: Optional[str]
    created_at: datetime

    class Config:
        from_attributes = True