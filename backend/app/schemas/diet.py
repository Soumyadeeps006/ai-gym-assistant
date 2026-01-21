from pydantic import BaseModel, Field
from datetime import datetime, date
from typing import Optional, Dict, Any


# Diet Plan Schemas
class DietPlanBase(BaseModel):
    goal: str = Field(..., pattern="^(weight_loss|muscle_gain|maintenance)$")
    dietary_preferences: Optional[str] = None


class DietPlanCreate(DietPlanBase):
    pass


class DietPlanUpdate(BaseModel):
    goal: Optional[str] = Field(default=None, pattern="^(weight_loss|muscle_gain|maintenance)$")
    dietary_preferences: Optional[str] = None
    is_active: Optional[bool] = None


class DietPlanResponse(DietPlanBase):
    id: int
    user_id: int
    target_calories: int
    target_protein: int
    target_carbs: int
    target_fats: int
    meals: Optional[Dict[str, Any]] = None  # JSON field for meal recommendations
    created_at: datetime
    is_active: bool

    class Config:
        from_attributes = True


# Meal Log Schemas
class MealLogBase(BaseModel):
    meal_name: str = Field(..., min_length=1, max_length=100)
    meal_type: str = Field(..., pattern="^(breakfast|lunch|dinner|snack)$")
    calories: int = Field(..., ge=0)
    protein: int = Field(default=0, ge=0)
    carbs: int = Field(default=0, ge=0)
    fats: int = Field(default=0, ge=0)
    notes: Optional[str] = None


class MealLogCreate(MealLogBase):
    pass


class MealLogUpdate(BaseModel):
    meal_name: Optional[str] = Field(default=None, min_length=1, max_length=100)
    meal_type: Optional[str] = Field(default=None, pattern="^(breakfast|lunch|dinner|snack)$")
    calories: Optional[int] = Field(default=None, ge=0)
    protein: Optional[int] = Field(default=None, ge=0)
    carbs: Optional[int] = Field(default=None, ge=0)
    fats: Optional[int] = Field(default=None, ge=0)
    notes: Optional[str] = None


class MealLogResponse(MealLogBase):
    id: int
    user_id: int
    logged_at: datetime
    meal_date: date

    class Config:
        from_attributes = True


# Daily Nutrition Summary Schema
class DailyNutritionSummary(BaseModel):
    """Summary of daily nutrition intake vs targets"""
    date: date
    total_calories: int = 0
    total_protein: int = 0
    total_carbs: int = 0
    total_fats: int = 0
    target_calories: int
    target_protein: int
    target_carbs: int
    target_fats: int
    meal_count: int = 0

    @property
    def calories_remaining(self) -> int:
        return self.target_calories - self.total_calories

    @property
    def protein_remaining(self) -> int:
        return self.target_protein - self.total_protein

    @property
    def carbs_remaining(self) -> int:
        return self.target_carbs - self.total_carbs

    @property
    def fats_remaining(self) -> int:
        return self.target_fats - self.total_fats

    @property
    def calories_percentage(self) -> float:
        if self.target_calories == 0:
            return 0.0
        return round((self.total_calories / self.target_calories) * 100, 1)

    @property
    def protein_percentage(self) -> float:
        if self.target_protein == 0:
            return 0.0
        return round((self.total_protein / self.target_protein) * 100, 1)

    @property
    def carbs_percentage(self) -> float:
        if self.target_carbs == 0:
            return 0.0
        return round((self.total_carbs / self.target_carbs) * 100, 1)

    @property
    def fats_percentage(self) -> float:
        if self.target_fats == 0:
            return 0.0
        return round((self.total_fats / self.target_fats) * 100, 1)

    class Config:
        from_attributes = True


# Nutrition Goals Schema
class NutritionGoals(BaseModel):
    """User's nutrition goals and targets"""
    daily_calories: int
    daily_protein: int
    daily_carbs: int
    daily_fats: int
    goal_type: str  # weight_loss, muscle_gain, maintenance


# Meal Suggestion Schema
class MealSuggestion(BaseModel):
    """AI-generated meal suggestion"""
    meal_name: str
    meal_type: str
    calories: int
    protein: int
    carbs: int
    fats: int
    ingredients: list[str]
    instructions: Optional[str] = None
    prep_time: Optional[int] = None  # in minutes