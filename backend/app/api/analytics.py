from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from datetime import datetime, timedelta

from app.database.session import get_db
from app.models.user import User
from app.api.auth import get_current_active_user

router = APIRouter(prefix="/analytics", tags=["Analytics"])


@router.get("/weekly")
async def get_weekly_analytics(
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Get weekly analytics"""
    from app.models.workout import WorkoutSession
    from sqlalchemy import func
    
    seven_days_ago = datetime.utcnow() - timedelta(days=7)
    
    workouts = db.query(WorkoutSession).filter(
        WorkoutSession.user_id == current_user.id,
        WorkoutSession.created_at >= seven_days_ago
    ).all()
    
    return {
        "total_workouts": len(workouts),
        "total_calories": sum(w.calories_burned or 0 for w in workouts),
        "average_performance": sum(w.performance_score or 0 for w in workouts) / len(workouts) if workouts else 0
    }


@router.get("/prediction")
async def get_habit_prediction(
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Get workout habit prediction"""
    return {
        "skip_probability": 0.3,
        "recommendation": "You're doing great! Keep up the consistency."
    }


@router.get("/report")
async def get_performance_report(
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Get performance report"""
    return {
        "overall_score": 85,
        "consistency": "Good",
        "improvement": "+12%",
        "recommendations": ["Try adding variety to your workouts", "Consider increasing intensity"]
    }