from datetime import datetime, timedelta
from app.models.user import User
from app.models.workout import Exercise
from app.utils.security import get_password_hash


def seed_users(db):
    """Seed initial users for testing"""
    users_data = [
        {
            "email": "demo@gym.com",
            "username": "demo",
            "password": "demo123",
            "full_name": "Demo User",
            "age": 25,
            "gender": "male",
            "height": 175.0,
            "weight": 70.0,
            "goal": "build_muscle",
            "target_weight": 75.0,
            "activity_level": "moderate",
        },
        {
            "email": "john@gym.com",
            "username": "john",
            "password": "john123",
            "full_name": "John Doe",
            "age": 30,
            "gender": "male",
            "height": 180.0,
            "weight": 85.0,
            "goal": "lose_weight",
            "target_weight": 75.0,
            "activity_level": "active",
        },
        {
            "email": "sarah@gym.com",
            "username": "sarah",
            "password": "sarah123",
            "full_name": "Sarah Smith",
            "age": 28,
            "gender": "female",
            "height": 165.0,
            "weight": 60.0,
            "goal": "maintain",
            "target_weight": 60.0,
            "activity_level": "moderate",
        },
        {
            "email": "admin@gym.com",
            "username": "admin",
            "password": "admin123",
            "full_name": "Admin User",
            "age": 35,
            "gender": "male",
            "height": 178.0,
            "weight": 80.0,
            "goal": "maintain",
            "target_weight": 80.0,
            "activity_level": "active",
            "is_admin": True,
        },
    ]

    created_users = []
    for user_data in users_data:
        # Check if user already exists
        existing = db.query(User).filter(User.email == user_data["email"]).first()
        if existing:
            print(f"   • User {user_data['username']} already exists, skipping...")
            created_users.append(existing)
            continue

        # Create new user
        password = user_data.pop("password")
        user = User(
            **user_data,
            hashed_password=get_password_hash(password),
        )
        
        # Calculate BMI
        height_m = user.height / 100
        user.bmi = round(user.weight / (height_m ** 2), 1)
        
        db.add(user)
        print(f"   ✅ Created user: {user.username}")
        created_users.append(user)

    db.commit()
    return created_users


def seed_exercises(db):
    """
    Exercises are tied to workout sessions.
    Users create exercises when logging workouts via the API.
    No need to pre-seed exercise templates.
    """
    print("   ℹ️  Exercise templates not needed - created during workouts")
    return []


if __name__ == "__main__":
    print("This file should be imported, not run directly.")
    print("Run scripts/setup_complete.py instead.")