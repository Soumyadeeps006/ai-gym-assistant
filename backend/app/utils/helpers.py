from datetime import datetime, timedelta
from typing import List, Dict, Any
import json

def format_duration(seconds: int) -> str:
    if seconds < 60:
        return f"{seconds}s"
    elif seconds < 3600:
        minutes = seconds // 60
        secs = seconds % 60
        return f"{minutes}m {secs}s"
    else:
        hours = seconds // 3600
        minutes = (seconds % 3600) // 60
        return f"{hours}h {minutes}m"

def get_date_range(days: int) -> tuple[datetime, datetime]:
    end_date = datetime.utcnow()
    start_date = end_date - timedelta(days=days)
    return start_date, end_date

def calculate_streak(workout_dates: List[datetime]) -> int:
    if not workout_dates:
        return 0
    
    # Sort dates in descending order
    sorted_dates = sorted([d.date() for d in workout_dates], reverse=True)
    
    streak = 0
    current_date = datetime.utcnow().date()
    
    for workout_date in sorted_dates:
        if workout_date == current_date or workout_date == current_date - timedelta(days=streak):
            streak += 1
            current_date = workout_date
        else:
            break
    
    return streak

def group_by_date(items: List[Any], date_field: str = 'created_at') -> Dict[str, List]:
    grouped = {}
    for item in items:
        date = getattr(item, date_field).strftime('%Y-%m-%d')
        if date not in grouped:
            grouped[date] = []
        grouped[date].append(item)
    return grouped

def safe_divide(numerator: float, denominator: float, default: float = 0.0) -> float:
    try:
        return numerator / denominator if denominator != 0 else default
    except (TypeError, ZeroDivisionError):
        return default

def serialize_datetime(obj: Any) -> str:
    if isinstance(obj, datetime):
        return obj.isoformat()
    raise TypeError(f"Type {type(obj)} not serializable")