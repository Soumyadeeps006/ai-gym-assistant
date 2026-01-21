from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from datetime import datetime, date
import random

from ..database.session import get_db
from ..models.diet_plan import DietPlan, MealLog
from ..models.user import User
from ..schemas.diet import (
    DietPlanCreate,
    DietPlanResponse,
    MealLogCreate,
    MealLogResponse,
    DailyNutritionSummary
)
from ..utils.security import get_current_user
from ..utils.calculations import calculate_tdee

router = APIRouter()


@router.post("/generate-plan", response_model=DietPlanResponse)
async def generate_diet_plan(
    plan_request: DietPlanCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Generate a personalized diet plan"""
    try:
        # Calculate TDEE for the user
        tdee = calculate_tdee(
            weight=current_user.weight,
            height=current_user.height,
            age=current_user.age,
            gender=current_user.gender,
            activity_level="moderate"
        )
        
        # Adjust calories based on goal
        goal = plan_request.goal.lower()
        if goal == "weight_loss":
            target_calories = int(tdee - 500)  # 500 calorie deficit
        elif goal == "muscle_gain":
            target_calories = int(tdee + 300)  # 300 calorie surplus
        else:  # maintenance
            target_calories = int(tdee)
        
        # Calculate macro distribution
        # Protein: 2g per kg body weight
        protein_grams = int(current_user.weight * 2)
        protein_calories = protein_grams * 4
        
        # Fat: 25% of total calories
        fat_calories = int(target_calories * 0.25)
        fat_grams = int(fat_calories / 9)
        
        # Carbs: remaining calories
        carb_calories = target_calories - protein_calories - fat_calories
        carb_grams = int(carb_calories / 4)
        
        # Generate meal recommendations
        meals = generate_meal_recommendations(
            target_calories,
            protein_grams,
            carb_grams,
            fat_grams,
            plan_request.dietary_preferences
        )
        
        # Create diet plan
        db_plan = DietPlan(
            user_id=current_user.id,
            goal=plan_request.goal,
            target_calories=target_calories,
            target_protein=protein_grams,
            target_carbs=carb_grams,
            target_fats=fat_grams,
            dietary_preferences=plan_request.dietary_preferences,
            meals=meals,
            created_at=datetime.utcnow(),
            is_active=True
        )
        
        # Deactivate old plans
        db.query(DietPlan).filter(
            DietPlan.user_id == current_user.id,
            DietPlan.is_active == True
        ).update({"is_active": False})
        
        db.add(db_plan)
        db.commit()
        db.refresh(db_plan)
        
        return DietPlanResponse(
            id=db_plan.id,
            user_id=db_plan.user_id,
            goal=db_plan.goal,
            target_calories=db_plan.target_calories,
            target_protein=db_plan.target_protein,
            target_carbs=db_plan.target_carbs,
            target_fats=db_plan.target_fats,
            dietary_preferences=db_plan.dietary_preferences,
            meals=db_plan.meals,
            created_at=db_plan.created_at,
            is_active=db_plan.is_active
        )
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Failed to generate diet plan: {str(e)}")


def generate_meal_recommendations(
    target_calories: int,
    protein: int,
    carbs: int,
    fats: int,
    preferences: str = None
) -> dict:
    """Generate meal recommendations based on targets"""
    
    # Divide calories across meals
    breakfast_cal = int(target_calories * 0.25)
    lunch_cal = int(target_calories * 0.35)
    dinner_cal = int(target_calories * 0.30)
    snack_cal = int(target_calories * 0.10)
    
    meals = {
        "breakfast": {
            "name": "High-Protein Breakfast",
            "calories": breakfast_cal,
            "protein": int(protein * 0.25),
            "carbs": int(carbs * 0.25),
            "fats": int(fats * 0.25),
            "foods": [
                "3 eggs (scrambled)",
                "2 slices whole wheat toast",
                "1 avocado (half)",
                "Greek yogurt"
            ]
        },
        "lunch": {
            "name": "Balanced Lunch",
            "calories": lunch_cal,
            "protein": int(protein * 0.35),
            "carbs": int(carbs * 0.35),
            "fats": int(fats * 0.35),
            "foods": [
                "Grilled chicken breast (200g)",
                "Brown rice (1 cup)",
                "Mixed vegetables",
                "Olive oil dressing"
            ]
        },
        "dinner": {
            "name": "Lean Dinner",
            "calories": dinner_cal,
            "protein": int(protein * 0.30),
            "carbs": int(carbs * 0.30),
            "fats": int(fats * 0.30),
            "foods": [
                "Salmon fillet (150g)",
                "Sweet potato",
                "Steamed broccoli",
                "Green salad"
            ]
        },
        "snacks": {
            "name": "Healthy Snacks",
            "calories": snack_cal,
            "protein": int(protein * 0.10),
            "carbs": int(carbs * 0.10),
            "fats": int(fats * 0.10),
            "foods": [
                "Almonds (30g)",
                "Apple",
                "Protein shake"
            ]
        }
    }
    
    # Adjust for dietary preferences
    if preferences and "vegetarian" in preferences.lower():
        meals["lunch"]["foods"] = [
            "Tofu stir-fry (200g)",
            "Quinoa (1 cup)",
            "Mixed vegetables",
            "Tahini sauce"
        ]
        meals["dinner"]["foods"] = [
            "Lentil curry",
            "Brown rice",
            "Roasted vegetables",
            "Green salad"
        ]
    
    return meals


@router.get("/current-plan", response_model=DietPlanResponse)
async def get_current_diet_plan(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get the user's current active diet plan"""
    plan = db.query(DietPlan).filter(
        DietPlan.user_id == current_user.id,
        DietPlan.is_active == True
    ).first()
    
    if not plan:
        raise HTTPException(status_code=404, detail="No active diet plan found")
    
    return DietPlanResponse(
        id=plan.id,
        user_id=plan.user_id,
        goal=plan.goal,
        target_calories=plan.target_calories,
        target_protein=plan.target_protein,
        target_carbs=plan.target_carbs,
        target_fats=plan.target_fats,
        dietary_preferences=plan.dietary_preferences,
        meals=plan.meals,
        created_at=plan.created_at,
        is_active=plan.is_active
    )


@router.post("/log-meal", response_model=MealLogResponse)
async def log_meal(
    meal: MealLogCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Log a meal"""
    db_meal = MealLog(
        user_id=current_user.id,
        meal_name=meal.meal_name,
        meal_type=meal.meal_type,
        calories=meal.calories,
        protein=meal.protein,
        carbs=meal.carbs,
        fats=meal.fats,
        notes=meal.notes,
        logged_at=datetime.utcnow(),
        meal_date=date.today()
    )
    
    db.add(db_meal)
    db.commit()
    db.refresh(db_meal)
    
    return MealLogResponse(
        id=db_meal.id,
        user_id=db_meal.user_id,
        meal_name=db_meal.meal_name,
        meal_type=db_meal.meal_type,
        calories=db_meal.calories,
        protein=db_meal.protein,
        carbs=db_meal.carbs,
        fats=db_meal.fats,
        notes=db_meal.notes,
        logged_at=db_meal.logged_at,
        meal_date=db_meal.meal_date
    )


@router.get("/meal-logs", response_model=List[MealLogResponse])
async def get_meal_logs(
    meal_date: date = None,
    skip: int = 0,
    limit: int = 50,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get meal logs for a specific date or all logs"""
    query = db.query(MealLog).filter(MealLog.user_id == current_user.id)
    
    if meal_date:
        query = query.filter(MealLog.meal_date == meal_date)
    
    meals = query.order_by(MealLog.logged_at.desc()).offset(skip).limit(limit).all()
    
    return [
        MealLogResponse(
            id=meal.id,
            user_id=meal.user_id,
            meal_name=meal.meal_name,
            meal_type=meal.meal_type,
            calories=meal.calories,
            protein=meal.protein,
            carbs=meal.carbs,
            fats=meal.fats,
            notes=meal.notes,
            logged_at=meal.logged_at,
            meal_date=meal.meal_date
        )
        for meal in meals
    ]


@router.get("/daily-summary", response_model=DailyNutritionSummary)
async def get_daily_nutrition_summary(
    meal_date: date = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get daily nutrition summary"""
    target_date = meal_date or date.today()
    
    # Get all meals for the date
    meals = db.query(MealLog).filter(
        MealLog.user_id == current_user.id,
        MealLog.meal_date == target_date
    ).all()
    
    # Calculate totals
    total_calories = sum(meal.calories for meal in meals)
    total_protein = sum(meal.protein for meal in meals)
    total_carbs = sum(meal.carbs for meal in meals)
    total_fats = sum(meal.fats for meal in meals)
    
    # Get target from active diet plan
    plan = db.query(DietPlan).filter(
        DietPlan.user_id == current_user.id,
        DietPlan.is_active == True
    ).first()
    
    target_calories = plan.target_calories if plan else 2000
    target_protein = plan.target_protein if plan else 150
    target_carbs = plan.target_carbs if plan else 200
    target_fats = plan.target_fats if plan else 60
    
    return DailyNutritionSummary(
        date=target_date,
        total_calories=total_calories,
        total_protein=total_protein,
        total_carbs=total_carbs,
        total_fats=total_fats,
        target_calories=target_calories,
        target_protein=target_protein,
        target_carbs=target_carbs,
        target_fats=target_fats,
        meal_count=len(meals)
    )


@router.delete("/meal-logs/{meal_id}")
async def delete_meal_log(
    meal_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Delete a meal log"""
    meal = db.query(MealLog).filter(
        MealLog.id == meal_id,
        MealLog.user_id == current_user.id
    ).first()
    
    if not meal:
        raise HTTPException(status_code=404, detail="Meal log not found")
    
    db.delete(meal)
    db.commit()
    
    return {"message": "Meal log deleted successfully"}