from typing import Dict, List, Optional
import openai
from app.config import settings

class LLMClient:
    def __init__(self):
        openai.api_key = settings.OPENAI_API_KEY
    
    async def generate_diet_plan(self, user_data: Dict) -> str:
        try:
            prompt = f"""
            Create a personalized diet plan for a user with the following details:
            - Age: {user_data.get('age')}
            - Weight: {user_data.get('weight')} kg
            - Height: {user_data.get('height')} cm
            - Goal: {user_data.get('fitness_goal')}
            - Activity Level: {user_data.get('activity_level', 'moderate')}
            - Dietary Restrictions: {user_data.get('dietary_restrictions', 'none')}
            
            Provide a detailed daily meal plan with:
            1. Breakfast, Lunch, Dinner, and 2 Snacks
            2. Calorie targets for each meal
            3. Macronutrient breakdown
            4. Shopping list
            
            Format as structured text with clear sections.
            """
            
            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are a professional nutritionist and fitness expert."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=1500,
                temperature=0.7
            )
            
            return response.choices[0].message.content
            
        except Exception as e:
            print(f"Error generating diet plan: {e}")
            return self._get_fallback_diet_plan(user_data)
    
    async def chat_response(self, message: str, context: List[Dict] = None) -> str:
        try:
            messages = [
                {"role": "system", "content": "You are an AI fitness assistant. Provide helpful, motivating advice about fitness, nutrition, and health."}
            ]
            
            # Add conversation context if available
            if context:
                for msg in context[-5:]:  # Last 5 messages for context
                    messages.append({
                        "role": msg.get("role", "user"),
                        "content": msg.get("content", "")
                    })
            
            messages.append({"role": "user", "content": message})
            
            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=messages,
                max_tokens=500,
                temperature=0.8
            )
            
            return response.choices[0].message.content
            
        except Exception as e:
            print(f"Error generating chat response: {e}")
            return "I'm having trouble connecting right now. Please try again in a moment!"
    
    async def analyze_sentiment(self, text: str) -> Dict:
        try:
            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "Analyze the sentiment of the following text. Respond with ONLY a JSON object containing 'sentiment' (positive/negative/neutral) and 'score' (0-1)."},
                    {"role": "user", "content": text}
                ],
                max_tokens=50,
                temperature=0.3
            )
            
            import json
            result = json.loads(response.choices[0].message.content)
            return result
            
        except Exception as e:
            print(f"Error analyzing sentiment: {e}")
            return {"sentiment": "neutral", "score": 0.5}
    
    def _get_fallback_diet_plan(self, user_data: Dict) -> str:
        goal = user_data.get('fitness_goal', 'maintain weight')
        weight = user_data.get('weight', 70)
        
        # Simple calorie calculation
        if 'lose' in goal.lower():
            calories = weight * 24
        elif 'gain' in goal.lower():
            calories = weight * 40
        else:
            calories = weight * 30
        
        return f"""
# Personalized Diet Plan

**Daily Calorie Target:** {calories} kcal
**Goal:** {goal}

## Breakfast (25% of calories)
- Oatmeal with fruits and nuts
- Scrambled eggs with whole wheat toast
- Greek yogurt with berries
- **Calories:** {int(calories * 0.25)} kcal

## Mid-Morning Snack (10% of calories)
- Fresh fruit or protein shake
- **Calories:** {int(calories * 0.10)} kcal

## Lunch (30% of calories)
- Grilled chicken with brown rice and vegetables
- Quinoa salad with mixed greens
- **Calories:** {int(calories * 0.30)} kcal

## Afternoon Snack (10% of calories)
- Nuts and seeds mix
- Protein bar
- **Calories:** {int(calories * 0.10)} kcal

## Dinner (25% of calories)
- Baked fish with sweet potato
- Lean beef with steamed broccoli
- **Calories:** {int(calories * 0.25)} kcal

## Macronutrient Breakdown
- Protein: 30%
- Carbohydrates: 40%
- Fats: 30%

## General Tips
- Drink 8-10 glasses of water daily
- Eat every 3-4 hours
- Avoid processed foods
- Get adequate sleep (7-9 hours)
"""

# Create a singleton instance
llm_client = LLMClient()