from typing import Literal


def calculate_bmi(weight: float, height: float) -> float:
    if height <= 0 or weight <= 0:
        return 0.0
    
    height_meters = height / 100  # Convert cm to meters
    bmi = weight / (height_meters ** 2)
    return round(bmi, 1)


def get_bmi_category(bmi: float) -> str:
    if bmi < 18.5:
        return "Underweight"
    elif 18.5 <= bmi < 25:
        return "Normal weight"
    elif 25 <= bmi < 30:
        return "Overweight"
    else:
        return "Obese"


def calculate_bmr(
    weight: float,
    height: float,
    age: int,
    gender: Literal["male", "female", "other"]
) -> float:
    if weight <= 0 or height <= 0 or age <= 0:
        return 0.0
    
    # Mifflin-St Jeor Equation
    bmr = (10 * weight) + (6.25 * height) - (5 * age)
    
    if gender.lower() == "male":
        bmr += 5
    elif gender.lower() == "female":
        bmr -= 161
    else:  # "other" - use average
        bmr -= 78  # Average of male and female adjustments
    
    return round(bmr, 0)


def calculate_tdee(
    weight: float,
    height: float,
    age: int,
    gender: Literal["male", "female", "other"],
    activity_level: Literal["sedentary", "light", "moderate", "active", "very_active"]
) -> float:
    bmr = calculate_bmr(weight, height, age, gender)
    
    # Activity multipliers
    activity_multipliers = {
        "sedentary": 1.2,      # Little or no exercise
        "light": 1.375,        # Light exercise 1-3 days/week
        "moderate": 1.55,      # Moderate exercise 3-5 days/week
        "active": 1.725,       # Hard exercise 6-7 days/week
        "very_active": 1.9     # Very hard exercise & physical job
    }
    
    multiplier = activity_multipliers.get(activity_level.lower(), 1.55)
    tdee = bmr * multiplier
    
    return round(tdee, 0)


def calculate_calorie_target(
    tdee: float,
    goal: Literal["weight_loss", "muscle_gain", "maintenance"]
) -> int:
    if goal == "weight_loss":
        # 500 calorie deficit for ~0.5kg weight loss per week
        return int(tdee - 500)
    elif goal == "muscle_gain":
        # 300-500 calorie surplus for muscle gain
        return int(tdee + 300)
    else:  # maintenance
        return int(tdee)


def calculate_macro_targets(
    calories: int,
    goal: Literal["weight_loss", "muscle_gain", "maintenance"],
    weight: float
) -> dict:
    if goal == "weight_loss":
        # High protein, moderate carbs, low fat
        protein_ratio = 0.35
        carbs_ratio = 0.40
        fats_ratio = 0.25
    elif goal == "muscle_gain":
        # High protein, high carbs, moderate fat
        protein_ratio = 0.30
        carbs_ratio = 0.45
        fats_ratio = 0.25
    else:  # maintenance
        # Balanced macros
        protein_ratio = 0.30
        carbs_ratio = 0.40
        fats_ratio = 0.30
    
    # Calculate grams (protein: 4 cal/g, carbs: 4 cal/g, fats: 9 cal/g)
    protein_grams = int((calories * protein_ratio) / 4)
    carbs_grams = int((calories * carbs_ratio) / 4)
    fats_grams = int((calories * fats_ratio) / 9)
    
    # Ensure minimum protein (2g per kg body weight for active individuals)
    min_protein = int(weight * 2)
    protein_grams = max(protein_grams, min_protein)
    
    return {
        "protein": protein_grams,
        "carbs": carbs_grams,
        "fats": fats_grams
    }


def calculate_ideal_weight(height: float, gender: Literal["male", "female", "other"]) -> dict:
    if height <= 0:
        return {"min": 0, "max": 0}
    
    height_meters = height / 100
    
    # Ideal BMI range: 18.5 - 24.9
    min_weight = round(18.5 * (height_meters ** 2), 1)
    max_weight = round(24.9 * (height_meters ** 2), 1)
    
    return {
        "min": min_weight,
        "max": max_weight
    }


def calculate_water_intake(weight: float, activity_level: str = "moderate") -> float:
    # Base: 30-35ml per kg body weight
    base_intake = weight * 0.033  # 33ml per kg
    
    # Adjust for activity level
    if activity_level in ["active", "very_active"]:
        base_intake *= 1.2  # 20% more for active individuals
    
    return round(base_intake, 1)


def estimate_body_fat_percentage(bmi: float, age: int, gender: Literal["male", "female", "other"]) -> float:
    if gender.lower() == "male":
        body_fat = (1.20 * bmi) + (0.23 * age) - 16.2
    elif gender.lower() == "female":
        body_fat = (1.20 * bmi) + (0.23 * age) - 5.4
    else:  # "other"
        # Use average of male and female formulas
        male_bf = (1.20 * bmi) + (0.23 * age) - 16.2
        female_bf = (1.20 * bmi) + (0.23 * age) - 5.4
        body_fat = (male_bf + female_bf) / 2
    
    return round(max(0, body_fat), 1)  # Ensure non-negative


def calculate_calories_burned(
    activity: str,
    duration_minutes: int,
    weight: float
) -> int:
    # MET (Metabolic Equivalent of Task) values
    met_values = {
        "push-ups": 8.0,
        "squats": 5.5,
        "pull-ups": 8.0,
        "bicep-curls": 3.0,
        "running": 9.8,
        "walking": 3.5,
        "cycling": 7.5,
        "swimming": 8.0,
        "yoga": 2.5,
        "weightlifting": 6.0,
        "hiit": 10.0
    }
    
    met = met_values.get(activity.lower(), 5.0)  # Default to 5.0 if not found
    
    # Calories = MET * weight(kg) * duration(hours)
    calories = met * weight * (duration_minutes / 60)
    
    return int(calories)