from pydantic import BaseModel
from typing import Dict, Any, List

class WeeklyStats(BaseModel):
    total_workouts: int
    total_reps: int
    total_calories: float
    average_score: float
    workouts_by_day: Dict[str, Any]

class HabitPrediction(BaseModel):
    adherence_score: float
    prediction: str
    recommendation: str

class ProgressReport(BaseModel):
    period: str
    total_workouts: int
    total_duration: int
    total_calories: float
    best_score: float
    improvement: float