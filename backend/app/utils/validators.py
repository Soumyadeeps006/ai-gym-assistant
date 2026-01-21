from typing import Optional
import re

def validate_email(email: str) -> bool:
    """Validate email format"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email))

def validate_password(password: str) -> tuple[bool, Optional[str]]:
    """Validate password strength"""
    if len(password) < 8:
        return False, "Password must be at least 8 characters long"
    
    if not any(c.isupper() for c in password):
        return False, "Password must contain at least one uppercase letter"
    
    if not any(c.islower() for c in password):
        return False, "Password must contain at least one lowercase letter"
    
    if not any(c.isdigit() for c in password):
        return False, "Password must contain at least one digit"
    
    return True, None

def validate_workout_data(exercise_type: str, duration: int, reps: int) -> tuple[bool, Optional[str]]:
    """Validate workout data"""
    valid_exercises = ['squats', 'pushups', 'plank', 'lunges', 'burpees']
    
    if exercise_type not in valid_exercises:
        return False, f"Invalid exercise type. Must be one of: {', '.join(valid_exercises)}"
    
    if duration < 0 or duration > 7200:  # Max 2 hours
        return False, "Duration must be between 0 and 7200 seconds"
    
    if reps < 0 or reps > 1000:
        return False, "Reps must be between 0 and 1000"
    
    return True, None

def validate_nutrition_data(calories: float, protein: float, carbs: float, fats: float) -> tuple[bool, Optional[str]]:
    """Validate nutrition data"""
    if calories < 0 or calories > 10000:
        return False, "Calories must be between 0 and 10000"
    
    if protein < 0 or protein > 500:
        return False, "Protein must be between 0 and 500g"
    
    if carbs < 0 or carbs > 1000:
        return False, "Carbs must be between 0 and 1000g"
    
    if fats < 0 or fats > 500:
        return False, "Fats must be between 0 and 500g"
    
    return True, None