from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Text, Boolean
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database.base import Base


class WorkoutSession(Base):
    """Workout session model"""
    __tablename__ = "workout_sessions"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    start_time = Column(DateTime, default=datetime.utcnow, nullable=False)
    end_time = Column(DateTime, nullable=True)
    duration_minutes = Column(Integer, nullable=True)
    total_calories = Column(Float, default=0.0)
    performance_score = Column(Float, nullable=True)
    notes = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    user = relationship("User", back_populates="workout_sessions")
    exercises = relationship("Exercise", back_populates="workout_session", cascade="all, delete-orphan")


class Exercise(Base):
    """Exercise model - individual exercises within a workout session"""
    __tablename__ = "exercises"

    id = Column(Integer, primary_key=True, index=True)
    workout_session_id = Column(Integer, ForeignKey("workout_sessions.id", ondelete="CASCADE"), nullable=True)  # <-- FIXED: Changed to nullable=True
    
    # Exercise details
    name = Column(String(100), nullable=False)  # e.g., "Push-ups", "Squats", "Bench Press"
    exercise_type = Column(String(50), nullable=False)  # e.g., "strength", "cardio", "flexibility"
    
    # Performance metrics
    sets = Column(Integer, nullable=True)
    reps = Column(Integer, nullable=True)
    weight = Column(Float, nullable=True)  # in kg
    duration_seconds = Column(Integer, nullable=True)  # for timed exercises
    distance = Column(Float, nullable=True)  # in km, for cardio
    
    # AI Analysis results
    form_score = Column(Float, nullable=True)  # 0-100
    calories_burned = Column(Float, default=0.0)
    feedback = Column(Text, nullable=True)  # AI feedback on form
    
    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    workout_session = relationship("WorkoutSession", back_populates="exercises")