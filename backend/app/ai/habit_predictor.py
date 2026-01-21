from typing import Dict, List
from datetime import datetime, timedelta

class HabitPredictor:
    def __init__(self):
        self.min_data_points = 7  # Need at least 7 days of data
    
    def predict_adherence(self, workout_history: List[Dict]) -> Dict:
        try:
            if len(workout_history) < self.min_data_points:
                return {
                    'adherence_probability': 0.5,
                    'confidence': 'low',
                    'message': 'Need more data for accurate prediction (minimum 7 days)',
                    'recommendation': 'Keep logging workouts to get personalized insights!'
                }
            
            # Calculate workout frequency
            dates = [datetime.fromisoformat(w['created_at'].replace('Z', '+00:00')) for w in workout_history]
            dates.sort()
            
            days_tracked = (dates[-1] - dates[0]).days + 1
            workout_frequency = len(workout_history) / days_tracked if days_tracked > 0 else 0
            
            # Calculate consistency (gaps between workouts)
            gaps = []
            for i in range(1, len(dates)):
                gap = (dates[i] - dates[i-1]).days
                gaps.append(gap)
            
            avg_gap = sum(gaps) / len(gaps) if gaps else 0
            
            # Calculate recent trend (last 7 vs previous 7)
            recent_workouts = len([d for d in dates if d >= datetime.now() - timedelta(days=7)])
            previous_workouts = len([d for d in dates if datetime.now() - timedelta(days=14) <= d < datetime.now() - timedelta(days=7)])
            
            trend = 'improving' if recent_workouts > previous_workouts else 'declining' if recent_workouts < previous_workouts else 'stable'
            
            # Simple scoring algorithm
            frequency_score = min(100, workout_frequency * 100)
            consistency_score = max(0, 100 - (avg_gap * 10))
            trend_score = 100 if trend == 'improving' else 50 if trend == 'stable' else 30
            
            # Weighted probability
            adherence_prob = (frequency_score * 0.4 + consistency_score * 0.4 + trend_score * 0.2) / 100
            
            # Determine confidence
            if len(workout_history) >= 30:
                confidence = 'high'
            elif len(workout_history) >= 14:
                confidence = 'medium'
            else:
                confidence = 'low'
            
            # Generate message
            if adherence_prob >= 0.75:
                message = "Excellent! You're building a strong workout habit."
                recommendation = "Keep up the momentum - you're on track!"
            elif adherence_prob >= 0.5:
                message = "Good progress! You're developing consistency."
                recommendation = "Try to maintain regular workout schedule."
            else:
                message = "Room for improvement in consistency."
                recommendation = "Set specific workout times to build the habit."
            
            return {
                'adherence_probability': round(adherence_prob, 2),
                'confidence': confidence,
                'message': message,
                'recommendation': recommendation,
                'metrics': {
                    'frequency': round(workout_frequency, 2),
                    'avg_gap_days': round(avg_gap, 1),
                    'trend': trend,
                    'total_workouts': len(workout_history),
                    'days_tracked': days_tracked
                }
            }
        except Exception as e:
            print(f"Error predicting adherence: {e}")
            return {
                'adherence_probability': 0.5,
                'confidence': 'error',
                'message': 'Could not analyze workout patterns',
                'recommendation': 'Keep tracking your workouts!'
            }
    
    def predict_next_workout(self, workout_history: List[Dict]) -> Dict:
        try:
            if len(workout_history) < 3:
                return {
                    'predicted_date': None,
                    'confidence': 'low',
                    'message': 'Need more workout history for prediction'
                }
            
            # Get workout days of week
            dates = [datetime.fromisoformat(w['created_at'].replace('Z', '+00:00')) for w in workout_history]
            days_of_week = [d.weekday() for d in dates]
            
            # Find most common workout days
            day_counts = {}
            for day in days_of_week:
                day_counts[day] = day_counts.get(day, 0) + 1
            
            most_common_day = max(day_counts, key=day_counts.get)
            
            # Calculate average gap
            dates.sort()
            gaps = [(dates[i] - dates[i-1]).days for i in range(1, len(dates))]
            avg_gap = sum(gaps) / len(gaps) if gaps else 1
            
            # Predict next workout
            last_workout = dates[-1]
            predicted_date = last_workout + timedelta(days=int(avg_gap))
            
            day_names = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
            
            return {
                'predicted_date': predicted_date.strftime('%Y-%m-%d'),
                'confidence': 'medium',
                'message': f'Based on your pattern, next workout likely on {day_names[predicted_date.weekday()]}',
                'favorite_day': day_names[most_common_day],
                'avg_gap_days': round(avg_gap, 1)
            }
        except Exception as e:
            print(f"Error predicting next workout: {e}")
            return {
                'predicted_date': None,
                'confidence': 'error',
                'message': 'Could not predict next workout'
            }
    
    def get_insights(self, workout_history: List[Dict]) -> List[str]:
        insights = []
        
        try:
            if len(workout_history) < 7:
                insights.append("Log more workouts to unlock personalized insights!")
                return insights
            
            # Time of day analysis
            workout_hours = []
            for w in workout_history:
                try:
                    dt = datetime.fromisoformat(w['created_at'].replace('Z', '+00:00'))
                    workout_hours.append(dt.hour)
                except:
                    continue
            
            if workout_hours:
                avg_hour = sum(workout_hours) / len(workout_hours)
                if avg_hour < 9:
                    insights.append("You're an early bird! Morning workouts are excellent for metabolism.")
                elif avg_hour < 17:
                    insights.append("Midday workouts help break up your day and boost afternoon energy.")
                else:
                    insights.append("Evening workouts are great for stress relief after a long day.")
            
            # Workout duration patterns
            durations = [w.get('duration', 0) for w in workout_history if w.get('duration', 0) > 0]
            if durations:
                avg_duration = sum(durations) / len(durations)
                if avg_duration < 20:
                    insights.append("Quick workouts are efficient! Consider gradually increasing duration.")
                elif avg_duration > 60:
                    insights.append("You dedicate great time to fitness! Ensure proper recovery between sessions.")
            
            # Consistency insights
            dates = [datetime.fromisoformat(w['created_at'].replace('Z', '+00:00')) for w in workout_history]
            dates.sort()
            
            current_streak = 1
            for i in range(len(dates) - 1, 0, -1):
                gap = (dates[i] - dates[i-1]).days
                if gap <= 2:  # Allow 1 rest day
                    current_streak += 1
                else:
                    break
            
            if current_streak >= 7:
                insights.append(f"Amazing {current_streak}-workout streak! Consistency is key to results.")
            elif current_streak >= 3:
                insights.append(f"Great {current_streak}-workout streak! Keep the momentum going.")
            
            # Exercise variety
            exercises = set(w.get('exercise_type', 'unknown') for w in workout_history)
            if len(exercises) >= 4:
                insights.append("Excellent exercise variety! Your balanced approach targets different muscle groups.")
            elif len(exercises) <= 2:
                insights.append("Consider adding more exercise variety to work different muscle groups.")
            
        except Exception as e:
            print(f"Error generating insights: {e}")
            insights.append("Keep tracking workouts to see insights!")
        
        return insights if insights else ["Keep up the good work!"]