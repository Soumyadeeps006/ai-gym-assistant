from datetime import datetime, timedelta
from typing import List
from sqlalchemy.orm import Session
from app.models.user import User
from app.models.workout import WorkoutSession

class NotificationService:
    def __init__(self, db: Session):
        self.db = db
    
    def check_workout_reminders(self) -> List[dict]:
        """Check which users need workout reminders"""
        notifications = []
        
        # Get users who haven't worked out in 2 days
        two_days_ago = datetime.utcnow() - timedelta(days=2)
        
        users = self.db.query(User).filter(User.is_active == True).all()
        
        for user in users:
            last_workout = self.db.query(WorkoutSession).filter(
                WorkoutSession.user_id == user.id
            ).order_by(WorkoutSession.created_at.desc()).first()
            
            if not last_workout or last_workout.created_at < two_days_ago:
                notifications.append({
                    'user_id': user.id,
                    'email': user.email,
                    'type': 'workout_reminder',
                    'message': f"Hey {user.full_name or user.username}! Time to get moving! 💪"
                })
        
        return notifications
    
    def send_motivation_message(self, user_id: int, context: dict) -> dict:
        """Generate motivational message based on context"""
        messages = {
            'streak': [
                f"🔥 Amazing! You're on a {context.get('days', 0)}-day streak!",
                f"Keep it up! {context.get('days', 0)} days strong!",
                f"Unstoppable! {context.get('days', 0)} consecutive days!"
            ],
            'milestone': [
                f"🎉 Congratulations! You've completed {context.get('count', 0)} workouts!",
                f"Milestone achieved! {context.get('count', 0)} workouts done!",
                f"You're a champion! {context.get('count', 0)} workouts completed!"
            ],
            'comeback': [
                "Welcome back! Let's crush this workout! 💪",
                "Great to see you again! Your body missed this!",
                "Back in action! Let's make it count!"
            ]
        }
        
        import random
        message_type = context.get('type', 'comeback')
        message = random.choice(messages.get(message_type, messages['comeback']))
        
        return {
            'user_id': user_id,
            'message': message,
            'type': message_type,
            'sent_at': datetime.utcnow()
        }
    
    def get_daily_tip(self) -> str:
        """Get random daily fitness tip"""
        tips = [
            "💧 Drink at least 8 glasses of water today!",
            "🥗 Include protein in every meal for better recovery.",
            "😴 Aim for 7-9 hours of quality sleep tonight.",
            "🧘 Take 5 minutes to stretch between work sessions.",
            "🏃 A 10-minute walk can boost your mood instantly!",
            "🥤 Avoid sugary drinks - choose water or green tea.",
            "💪 Progressive overload: gradually increase your workout intensity.",
            "🎯 Set small, achievable goals for consistent progress.",
            "🍎 Prep your meals in advance for the week.",
            "🔥 High-intensity intervals burn more calories in less time!"
        ]
        
        import random
        return random.choice(tips)