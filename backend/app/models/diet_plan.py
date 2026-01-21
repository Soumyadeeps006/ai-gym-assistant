from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Text, Boolean
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database.base import Base

class DietPlan(Base):
    __tablename__ = "diet_plans"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    goal = Column(String(50))  # weight_loss, muscle_gain, maintenance
    daily_calories = Column(Integer)
    protein_grams = Column(Integer)
    carbs_grams = Column(Integer)
    fats_grams = Column(Integer)
    meal_plan = Column(Text)  # JSON string with meal suggestions
    restrictions = Column(Text)  # dietary restrictions
    preferences = Column(Text)  # food preferences
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    user = relationship("User", back_populates="diet_plans")
    meal_logs = relationship("MealLog", back_populates="diet_plan", cascade="all, delete-orphan")


class MealLog(Base):
    __tablename__ = "meal_logs"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    diet_plan_id = Column(Integer, ForeignKey("diet_plans.id"), nullable=True)
    meal_type = Column(String(20))  # breakfast, lunch, dinner, snack
    food_items = Column(Text)  # JSON string
    calories = Column(Integer)
    protein = Column(Float)
    carbs = Column(Float)
    fats = Column(Float)
    logged_at = Column(DateTime, default=datetime.utcnow)
    notes = Column(Text, nullable=True)
    
    # Relationships
    user = relationship("User", back_populates="meal_logs")
    diet_plan = relationship("DietPlan", back_populates="meal_logs")