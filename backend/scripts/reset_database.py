import sys
from pathlib import Path

# Add parent directory to path
sys.path.append(str(Path(__file__).parent.parent))

from app.database.session import engine
from app.database.base import Base
from app.models.user import User
from app.models.workout import WorkoutSession, Exercise
from app.models.diet_plan import DietPlan, MealLog
from app.models.chat_message import ChatMessage
from app.models.analytics import UserAnalytics


def reset_database():
    """Drop all tables and recreate them"""
    print("=" * 60)
    print("🔄 RESETTING DATABASE")
    print("=" * 60)
    
    try:
        # Drop all tables
        print("\n🗑️  Dropping all existing tables...")
        Base.metadata.drop_all(bind=engine)
        print("✅ All tables dropped successfully!")
        
        # Create all tables with new schema
        print("\n📦 Creating all tables with new schema...")
        Base.metadata.create_all(bind=engine)
        print("✅ All tables created successfully!")
        
        print("\n" + "=" * 60)
        print("✅ DATABASE RESET COMPLETE!")
        print("=" * 60)
        print("\nYou can now run: python scripts/setup_complete.py")
        print("This will seed the database with test data.")
        
    except Exception as e:
        print(f"\n❌ Error resetting database: {str(e)}")
        import traceback
        traceback.print_exc()
        return False
    
    return True


if __name__ == "__main__":
    success = reset_database()
    sys.exit(0 if success else 1)