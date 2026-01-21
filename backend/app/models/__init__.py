# Import Base first
from app.database.base import Base

# Then import all models in dependency order
from app.models.user import User
from app.models.workout import Exercise, WorkoutSession
from app.models.diet_plan import DietPlan, MealLog
from app.models.chat_message import ChatMessage
from app.models.analytics import UserAnalytics

__all__ = [
    "Base",
    "User",
    "Exercise",
    "WorkoutSession",
    "DietPlan",
    "MealLog",
    "ChatMessage",
    "UserAnalytics"
]