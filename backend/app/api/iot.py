from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
import random

from app.database.session import get_db
from app.models.user import User
from app.api.auth import get_current_active_user

router = APIRouter(prefix="/iot", tags=["IoT"])


@router.get("/equipment-status")
async def get_equipment_status(
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Get gym equipment status (simulated)"""
    equipment = [
        {"name": "Treadmill 1", "status": "available", "users": 0},
        {"name": "Treadmill 2", "status": "in_use", "users": 1},
        {"name": "Bench Press", "status": "available", "users": 0},
        {"name": "Squat Rack", "status": "in_use", "users": 2},
        {"name": "Leg Press", "status": "available", "users": 0}
    ]
    return equipment


@router.get("/heart-rate")
async def get_heart_rate(
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Get simulated heart rate data"""
    return {
        "current_bpm": random.randint(70, 150),
        "average_bpm": random.randint(80, 120),
        "max_bpm": random.randint(140, 180),
        "zone": "cardio"
    }