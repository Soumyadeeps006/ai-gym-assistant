from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from datetime import datetime, timedelta
import random

from ..database.session import get_db
from ..models.workout import WorkoutSession, Exercise
from ..models.user import User
from ..schemas.workout import (
    WorkoutSessionCreate,
    WorkoutSessionResponse,
    WorkoutSessionUpdate,
    ExerciseCreate,
    ExerciseResponse
)
from ..utils.security import get_current_user

router = APIRouter()


@router.post("/start", response_model=WorkoutSessionResponse)
async def start_workout(
    workout: WorkoutSessionCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Start a new workout session"""
    try:
        # Create new workout session
        db_workout = WorkoutSession(
            user_id=current_user.id,
            workout_type=workout.workout_type,
            start_time=datetime.utcnow(),
            status="in_progress"
        )
        
        db.add(db_workout)
        db.commit()
        db.refresh(db_workout)
        
        return WorkoutSessionResponse(
            id=db_workout.id,
            user_id=db_workout.user_id,
            workout_type=db_workout.workout_type,
            start_time=db_workout.start_time,
            end_time=db_workout.end_time,
            duration=0,
            total_reps=0,
            total_sets=0,
            calories_burned=0,
            average_form_score=0.0,
            status=db_workout.status,
            exercises=[]
        )
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Failed to start workout: {str(e)}")


@router.post("/{workout_id}/end", response_model=WorkoutSessionResponse)
async def end_workout(
    workout_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """End a workout session"""
    workout = db.query(WorkoutSession).filter(
        WorkoutSession.id == workout_id,
        WorkoutSession.user_id == current_user.id
    ).first()
    
    if not workout:
        raise HTTPException(status_code=404, detail="Workout session not found")
    
    if workout.status == "completed":
        raise HTTPException(status_code=400, detail="Workout already completed")
    
    # Calculate duration
    end_time = datetime.utcnow()
    duration = int((end_time - workout.start_time).total_seconds() / 60)
    
    # Get all exercises for this workout
    exercises = db.query(Exercise).filter(Exercise.workout_id == workout_id).all()
    
    # Calculate totals
    total_reps = sum(ex.reps for ex in exercises)
    total_sets = sum(ex.sets for ex in exercises)
    avg_form_score = sum(ex.form_score for ex in exercises) / len(exercises) if exercises else 0
    
    # Estimate calories (rough calculation: 5 calories per minute)
    calories_burned = duration * 5
    
    # Update workout
    workout.end_time = end_time
    workout.duration = duration
    workout.total_reps = total_reps
    workout.total_sets = total_sets
    workout.calories_burned = calories_burned
    workout.average_form_score = round(avg_form_score, 2)
    workout.status = "completed"
    
    db.commit()
    db.refresh(workout)
    
    # Convert exercises to response format
    exercise_responses = [
        ExerciseResponse(
            id=ex.id,
            workout_id=ex.workout_id,
            exercise_name=ex.exercise_name,
            sets=ex.sets,
            reps=ex.reps,
            weight=ex.weight,
            duration=ex.duration,
            form_score=ex.form_score,
            notes=ex.notes,
            timestamp=ex.timestamp
        )
        for ex in exercises
    ]
    
    return WorkoutSessionResponse(
        id=workout.id,
        user_id=workout.user_id,
        workout_type=workout.workout_type,
        start_time=workout.start_time,
        end_time=workout.end_time,
        duration=workout.duration,
        total_reps=workout.total_reps,
        total_sets=workout.total_sets,
        calories_burned=workout.calories_burned,
        average_form_score=workout.average_form_score,
        status=workout.status,
        exercises=exercise_responses
    )


@router.post("/{workout_id}/exercises", response_model=ExerciseResponse)
async def add_exercise(
    workout_id: int,
    exercise: ExerciseCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Add an exercise to a workout session"""
    # Verify workout exists and belongs to user
    workout = db.query(WorkoutSession).filter(
        WorkoutSession.id == workout_id,
        WorkoutSession.user_id == current_user.id
    ).first()
    
    if not workout:
        raise HTTPException(status_code=404, detail="Workout session not found")
    
    if workout.status == "completed":
        raise HTTPException(status_code=400, detail="Cannot add exercises to completed workout")
    
    # Create exercise
    db_exercise = Exercise(
        workout_id=workout_id,
        exercise_name=exercise.exercise_name,
        sets=exercise.sets,
        reps=exercise.reps,
        weight=exercise.weight,
        duration=exercise.duration,
        form_score=exercise.form_score or 0.0,
        notes=exercise.notes,
        timestamp=datetime.utcnow()
    )
    
    db.add(db_exercise)
    db.commit()
    db.refresh(db_exercise)
    
    return ExerciseResponse(
        id=db_exercise.id,
        workout_id=db_exercise.workout_id,
        exercise_name=db_exercise.exercise_name,
        sets=db_exercise.sets,
        reps=db_exercise.reps,
        weight=db_exercise.weight,
        duration=db_exercise.duration,
        form_score=db_exercise.form_score,
        notes=db_exercise.notes,
        timestamp=db_exercise.timestamp
    )


@router.get("/history", response_model=List[WorkoutSessionResponse])
async def get_workout_history(
    skip: int = 0,
    limit: int = 10,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get workout history for the current user"""
    workouts = db.query(WorkoutSession).filter(
        WorkoutSession.user_id == current_user.id
    ).order_by(WorkoutSession.start_time.desc()).offset(skip).limit(limit).all()
    
    result = []
    for workout in workouts:
        exercises = db.query(Exercise).filter(Exercise.workout_id == workout.id).all()
        exercise_responses = [
            ExerciseResponse(
                id=ex.id,
                workout_id=ex.workout_id,
                exercise_name=ex.exercise_name,
                sets=ex.sets,
                reps=ex.reps,
                weight=ex.weight,
                duration=ex.duration,
                form_score=ex.form_score,
                notes=ex.notes,
                timestamp=ex.timestamp
            )
            for ex in exercises
        ]
        
        result.append(WorkoutSessionResponse(
            id=workout.id,
            user_id=workout.user_id,
            workout_type=workout.workout_type,
            start_time=workout.start_time,
            end_time=workout.end_time,
            duration=workout.duration or 0,
            total_reps=workout.total_reps or 0,
            total_sets=workout.total_sets or 0,
            calories_burned=workout.calories_burned or 0,
            average_form_score=workout.average_form_score or 0.0,
            status=workout.status,
            exercises=exercise_responses
        ))
    
    return result


@router.get("/{workout_id}", response_model=WorkoutSessionResponse)
async def get_workout(
    workout_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get a specific workout session"""
    workout = db.query(WorkoutSession).filter(
        WorkoutSession.id == workout_id,
        WorkoutSession.user_id == current_user.id
    ).first()
    
    if not workout:
        raise HTTPException(status_code=404, detail="Workout session not found")
    
    exercises = db.query(Exercise).filter(Exercise.workout_id == workout_id).all()
    exercise_responses = [
        ExerciseResponse(
            id=ex.id,
            workout_id=ex.workout_id,
            exercise_name=ex.exercise_name,
            sets=ex.sets,
            reps=ex.reps,
            weight=ex.weight,
            duration=ex.duration,
            form_score=ex.form_score,
            notes=ex.notes,
            timestamp=ex.timestamp
        )
        for ex in exercises
    ]
    
    return WorkoutSessionResponse(
        id=workout.id,
        user_id=workout.user_id,
        workout_type=workout.workout_type,
        start_time=workout.start_time,
        end_time=workout.end_time,
        duration=workout.duration or 0,
        total_reps=workout.total_reps or 0,
        total_sets=workout.total_sets or 0,
        calories_burned=workout.calories_burned or 0,
        average_form_score=workout.average_form_score or 0.0,
        status=workout.status,
        exercises=exercise_responses
    )


@router.delete("/{workout_id}")
async def delete_workout(
    workout_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Delete a workout session"""
    workout = db.query(WorkoutSession).filter(
        WorkoutSession.id == workout_id,
        WorkoutSession.user_id == current_user.id
    ).first()
    
    if not workout:
        raise HTTPException(status_code=404, detail="Workout session not found")
    
    # Delete associated exercises first
    db.query(Exercise).filter(Exercise.workout_id == workout_id).delete()
    
    # Delete workout
    db.delete(workout)
    db.commit()
    
    return {"message": "Workout deleted successfully"}