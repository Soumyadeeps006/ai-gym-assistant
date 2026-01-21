from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.database.session import get_db
from app.models.user import User
from app.models.chat_message import ChatMessage
from app.api.auth import get_current_active_user

router = APIRouter(prefix="/chat", tags=["Chat"])


@router.post("/message")
async def send_message(
    message: dict,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Send a message to the AI gym buddy"""
    # Create user message
    user_msg = ChatMessage(
        user_id=current_user.id,
        role="user",
        content=message.get("content", ""),
        sentiment="neutral"
    )
    db.add(user_msg)
    db.commit()
    
    # Simple AI response for now
    ai_response = "Thanks for your message! I'm here to help with your fitness journey."
    
    ai_msg = ChatMessage(
        user_id=current_user.id,
        role="assistant",
        content=ai_response,
        sentiment="positive"
    )
    db.add(ai_msg)
    db.commit()
    
    return {"response": ai_response, "message_id": ai_msg.id}


@router.get("/history")
async def get_chat_history(
    limit: int = 50,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Get chat history"""
    messages = db.query(ChatMessage).filter(
        ChatMessage.user_id == current_user.id
    ).order_by(ChatMessage.created_at.desc()).limit(limit).all()
    
    return [
        {
            "id": msg.id,
            "role": msg.role,
            "content": msg.content,
            "created_at": msg.created_at.isoformat()
        }
        for msg in reversed(messages)
    ]