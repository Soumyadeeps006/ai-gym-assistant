from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import func
from datetime import datetime, timedelta
from app.database.session import get_db
from app.models.user import User
from app.models.workout import WorkoutSession
from app.schemas.user import UserResponse, UserUpdate, UserStats
from app.api.auth import get_current_user
from app.utils.security import get_password_hash

router = APIRouter()

@router.get("/profile", response_model=UserResponse)
async def get_profile(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    return current_user

@router.put("/profile", response_model=UserResponse)
async def update_profile(
    user_update: UserUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Update user profile
    """
    # Update only provided fields
    update_data = user_update.model_dump(exclude_unset=True)
    
    for field, value in update_data.items():
        setattr(current_user, field, value)
    
    current_user.updated_at = datetime.utcnow()
    
    db.commit()
    db.refresh(current_user)
    
    return current_user

@router.get("/stats", response_model=UserStats)
async def get_user_stats(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Get user's workout statistics
    """
    # Get all workouts for user
    workouts = db.query(WorkoutSession).filter(
        WorkoutSession.user_id == current_user.id,
        WorkoutSession.completed == True
    ).all()
    
    total_workouts = len(workouts)
    
    # Calculate total duration (in minutes)
    total_duration = sum(w.duration for w in workouts if w.duration)
    
    # Calculate total calories
    total_calories_burned = sum(w.calories_burned for w in workouts if w.calories_burned)
    
    # Calculate average score
    scores = [w.performance_score for w in workouts if w.performance_score]
    avg_workout_score = sum(scores) / len(scores) if scores else 0
    
    # Calculate current streak
    current_streak = 0
    if workouts:
        # Sort workouts by date (newest first)
        sorted_workouts = sorted(workouts, key=lambda x: x.created_at, reverse=True)
        
        current_streak = 1
        today = datetime.utcnow().date()
        last_workout_date = sorted_workouts[0].created_at.date()
        
        # Check if last workout was today or yesterday
        if (today - last_workout_date).days <= 1:
            for i in range(1, len(sorted_workouts)):
                prev_date = sorted_workouts[i-1].created_at.date()
                curr_date = sorted_workouts[i].created_at.date()
                
                # If workouts are consecutive (within 2 days allowing rest day)
                if (prev_date - curr_date).days <= 2:
                    current_streak += 1
                else:
                    break
        else:
            current_streak = 0
    
    # Find favorite exercise
    favorite_exercise = None
    if workouts:
        exercise_counts = {}
        for w in workouts:
            exercise = w.exercise_type or "Unknown"
            exercise_counts[exercise] = exercise_counts.get(exercise, 0) + 1
        
        if exercise_counts:
            favorite_exercise = max(exercise_counts, key=exercise_counts.get)
    
    return {
        "total_workouts": total_workouts,
        "total_duration": total_duration,
        "current_streak": current_streak,
        "total_calories_burned": total_calories_burned,
        "avg_workout_score": round(avg_workout_score, 1),
        "favorite_exercise": favorite_exercise
    }

@router.delete("/account", status_code=status.HTTP_200_OK)
async def delete_account(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Delete user account
    """
    # Delete all related data (workouts, diet plans, etc.)
    # This will cascade if foreign keys are set up properly
    
    db.delete(current_user)
    db.commit()
    
    return {"message": "Account successfully deleted"}

@router.post("/change-password")
async def change_password(
    current_password: str,
    new_password: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Change user password
    """
    from app.utils.security import verify_password
    
    # Verify current password
    if not verify_password(current_password, current_user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Current password is incorrect"
        )
    
    # Validate new password
    if len(new_password) < 6:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="New password must be at least 6 characters long"
        )
    
    # Update password
    current_user.hashed_password = get_password_hash(new_password)
    current_user.updated_at = datetime.utcnow()
    
    db.commit()
    
    return {"message": "Password successfully changed"}