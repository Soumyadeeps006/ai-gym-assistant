import sys
import os

# Add parent directory to path so we can import app modules
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.database.session import engine, SessionLocal
from app.database.base import Base

# Import all models to register them with SQLAlchemy
from app.models.user import User
from app.models.workout import Exercise, WorkoutSession
from app.models.diet_plan import DietPlan, MealLog
from app.models.chat_message import ChatMessage
from app.models.analytics import UserAnalytics

# Import seeding functions
from seed_data import seed_users, seed_exercises


def setup_database():
    """Complete database setup - creates tables and seeds data"""
    print("=" * 60)
    print("🏋️  AI Gym & Fitness Assistant - Complete Setup")
    print("=" * 60)
    
    # Step 1: Create all database tables
    print("\n📦 Creating database tables...")
    try:
        Base.metadata.create_all(bind=engine)
        print("✅ Database tables created successfully!")
        print("   • users")
        print("   • workout_sessions")
        print("   • exercises")
        print("   • diet_plans")
        print("   • meal_logs")
        print("   • chat_messages")
        print("   • user_analytics")
    except Exception as e:
        print(f"❌ Error creating tables: {e}")
        return False
    
    # Step 2: Seed initial data
    db = SessionLocal()
    try:
        # Seed users
        print("\n👥 Seeding users...")
        created_users = seed_users(db)
        user_emails = [user.email for user in created_users]
        print(f"   ✅ Seeded {len(created_users)} users")
        
        # Note about exercises
        print("\n💪 Exercises...")
        print("   ℹ️  Exercises will be created when users log workouts")
        print("   ℹ️  No pre-seeding needed")
        
        # Success message
        print("\n" + "=" * 60)
        print("✅ Setup completed successfully!")
        print("=" * 60)
        
        # Print test credentials
        print("\n📝 Test Credentials:")
        print("   • demo@gym.com / demo123")
        print("   • john@gym.com / john123")
        print("   • sarah@gym.com / sarah123")
        print("   • admin@gym.com / admin123 (admin)")
        
        # Print next steps
        print("\n🚀 Next Steps:")
        print("   1. Start backend: uvicorn app.main:app --reload")
        print("   2. Visit API docs: http://localhost:8000/docs")
        print("   3. Test login with any credentials above")
        print("   4. Start frontend: cd frontend && npm run dev")
        
        return True
        
    except Exception as e:
        print(f"\n❌ Error during setup: {e}")
        print("\nFull error details:")
        import traceback
        traceback.print_exc()
        print("\n❌ Setup failed - please check the error above")
        return False
    finally:
        db.close()


if __name__ == "__main__":
    success = setup_database()
    sys.exit(0 if success else 1)