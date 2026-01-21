from sqlalchemy.orm import Session
from datetime import datetime, date
from app.models.diet_plan import DietPlan, MealLog
from app.services.auth_service import AuthService
from app.ai.llm_client import LLMClient

class DietService:
    def __init__(self, db: Session):
        self.db = db
        self.llm_client = LLMClient()
    
    async def generate_plan(self, preferences: dict, token: str):
        auth_service = AuthService(self.db)
        user = auth_service.get_current_user(token)
        
        # Get user data
        user_data = {
            'age': user.age,
            'weight': user.weight,
            'height': user.height,
            'goal': user.goal,
            'activity_level': user.activity_level
        }
        
        # Generate plan using LLM
        plan_content = await self.llm_client.generate_diet_plan(user_data)
        
        # Calculate daily calories (TDEE)
        bmr = self._calculate_bmr(user)
        tdee = self._calculate_tdee(bmr, user.activity_level)
        
        # Adjust based on goal
        if user.goal == 'weight_loss':
            daily_calories = tdee - 500
        elif user.goal == 'muscle_gain':
            daily_calories = tdee + 300
        else:
            daily_calories = tdee
        
        # Create diet plan
        diet_plan = DietPlan(
            user_id=user.id,
            plan_name=f"{user.goal.replace('_', ' ').title()} Plan",
            daily_calories=int(daily_calories),
            protein=user.weight * 2,  # 2g per kg
            carbs=daily_calories * 0.4 / 4,  # 40% of calories
            fats=daily_calories * 0.3 / 9,  # 30% of calories
            meals={'plan': plan_content}
        )
        
        self.db.add(diet_plan)
        self.db.commit()
        self.db.refresh(diet_plan)
        
        return diet_plan
    
    def _calculate_bmr(self, user):
        """Calculate Basal Metabolic Rate"""
        if user.gender == 'male':
            return 10 * user.weight + 6.25 * user.height - 5 * user.age + 5
        else:
            return 10 * user.weight + 6.25 * user.height - 5 * user.age - 161
    
    def _calculate_tdee(self, bmr, activity_level):
        """Calculate Total Daily Energy Expenditure"""
        multipliers = {
            'sedentary': 1.2,
            'light': 1.375,
            'moderate': 1.55,
            'active': 1.725,
            'very_active': 1.9
        }
        return bmr * multipliers.get(activity_level, 1.2)
    
    def log_meal(self, meal_data, token: str):
        auth_service = AuthService(self.db)
        user = auth_service.get_current_user(token)
        
        meal_log = MealLog(
            user_id=user.id,
            meal_type=meal_data.meal_type,
            food_items=meal_data.food_items,
            total_calories=meal_data.total_calories,
            protein=meal_data.protein,
            carbs=meal_data.carbs,
            fats=meal_data.fats
        )
        
        self.db.add(meal_log)
        self.db.commit()
        self.db.refresh(meal_log)
        
        return meal_log
    
    def get_active_plan(self, token: str):
        auth_service = AuthService(self.db)
        user = auth_service.get_current_user(token)
        
        plan = self.db.query(DietPlan).filter(
            DietPlan.user_id == user.id,
            DietPlan.is_active == True
        ).first()
        
        return plan
    
    def get_daily_calories(self, token: str):
        auth_service = AuthService(self.db)
        user = auth_service.get_current_user(token)
        
        today = date.today()
        meals = self.db.query(MealLog).filter(
            MealLog.user_id == user.id,
            MealLog.logged_at >= datetime.combine(today, datetime.min.time())
        ).all()
        
        total_calories = sum(meal.total_calories for meal in meals)
        total_protein = sum(meal.protein for meal in meals)
        total_carbs = sum(meal.carbs for meal in meals)
        total_fats = sum(meal.fats for meal in meals)
        
        return {
            'total': total_calories,
            'protein': total_protein,
            'carbs': total_carbs,
            'fats': total_fats,
            'meals_count': len(meals)
        }