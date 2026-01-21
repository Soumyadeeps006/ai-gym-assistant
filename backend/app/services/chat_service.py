from sqlalchemy.orm import Session
from app.models.chat_message import ChatMessage
from app.services.auth_service import AuthService
from app.ai.llm_client import LLMClient

class ChatService:
    def __init__(self, db: Session):
        self.db = db
        self.llm_client = LLMClient()
    
    async def process_message(self, message_data, token: str):
        auth_service = AuthService(self.db)
        user = auth_service.get_current_user(token)
        
        # Save user message
        user_message = ChatMessage(
            user_id=user.id,
            role='user',
            content=message_data.content,
            context_type=message_data.context_type
        )
        self.db.add(user_message)
        
        # Get context from recent messages
        recent_messages = self.db.query(ChatMessage).filter(
            ChatMessage.user_id == user.id
        ).order_by(ChatMessage.created_at.desc()).limit(5).all()
        
        # Generate AI response
        context = {
            'user_goal': user.goal,
            'recent_workouts': 'placeholder',
            'context_type': message_data.context_type
        }
        
        ai_response = await self.llm_client.generate_motivation(context)
        
        # Save AI message
        ai_message = ChatMessage(
            user_id=user.id,
            role='assistant',
            content=ai_response,
            context_type=message_data.context_type
        )
        self.db.add(ai_message)
        
        self.db.commit()
        
        return {
            'content': ai_response,
            'role': 'assistant'
        }
    
    def get_history(self, token: str, limit: int = 50):
        auth_service = AuthService(self.db)
        user = auth_service.get_current_user(token)
        
        messages = self.db.query(ChatMessage).filter(
            ChatMessage.user_id == user.id
        ).order_by(ChatMessage.created_at.asc()).limit(limit).all()
        
        return messages