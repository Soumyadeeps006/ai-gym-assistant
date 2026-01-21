from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional, List


# Exercise Schemas
class ExerciseBase(BaseModel):
    exercise_name: str = Field(..., min_length=1, max_length=100)
    sets: int = Field(default=0, ge=0)
    reps: int = Field(default=0, ge=0)
    weight: Optional[float] = Field(default=None, ge=0)
    duration: Optional[int] = Field(default=None, ge=0)  # in seconds
    form_score: Optional[float] = Field(default=0.0, ge=0, le=100)
    notes: Optional[str] = None


class ExerciseCreate(ExerciseBase):
    pass


class ExerciseUpdate(BaseModel):
    sets: Optional[int] = Field(default=None, ge=0)
    reps: Optional[int] = Field(default=None, ge=0)
    weight: Optional[float] = Field(default=None, ge=0)
    duration: Optional[int] = Field(default=None, ge=0)
    form_score: Optional[float] = Field(default=None, ge=0, le=100)
    notes: Optional[str] = None


class ExerciseResponse(ExerciseBase):
    id: int
    workout_id: int
    timestamp: datetime

    class Config:
        from_attributes = True


# Workout Session Schemas
class WorkoutSessionBase(BaseModel):
    workout_type: str = Field(..., min_length=1, max_length=50)


class WorkoutSessionCreate(WorkoutSessionBase):
    pass


class WorkoutSessionUpdate(BaseModel):
    workout_type: Optional[str] = Field(default=None, min_length=1, max_length=50)
    status: Optional[str] = Field(default=None, pattern="^(in_progress|completed|cancelled)$")


class WorkoutSessionResponse(WorkoutSessionBase):
    id: int
    user_id: int
    start_time: datetime
    end_time: Optional[datetime] = None
    duration: int = 0
    total_reps: int = 0
    total_sets: int = 0
    calories_burned: int = 0
    average_form_score: float = 0.0
    status: str
    exercises: List[ExerciseResponse] = []

    class Config:
        from_attributes = True


# Real-time workout update schema
class WorkoutLiveUpdate(BaseModel):
    exercise_name: str
    current_reps: int
    current_sets: int
    form_score: float
    form_feedback: Optional[str] = None


# Workout statistics
class WorkoutStats(BaseModel):
    total_workouts: int
    total_duration: int  # in minutes
    total_calories: int
    average_form_score: float
    favorite_exercise: Optional[str] = None
    current_streak: int