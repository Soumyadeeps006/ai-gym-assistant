from typing import Dict, List
from datetime import datetime

class PerformanceScorer:
    def __init__(self):
        self.weights = {
            'reps': 0.30,
            'form': 0.40,
            'consistency': 0.20,
            'duration': 0.10
        }
    
    def calculate_workout_score(self, workout_data: Dict) -> Dict:
        try:
            scores = {}
            
            # Rep Score (based on target vs actual)
            target_reps = workout_data.get('target_reps', 10)
            actual_reps = workout_data.get('actual_reps', 0)
            scores['reps'] = min(100, (actual_reps / target_reps) * 100) if target_reps > 0 else 0
            
            # Form Score (from form analyzer)
            scores['form'] = workout_data.get('form_score', 0)
            
            # Consistency Score (how steady were the reps)
            rep_times = workout_data.get('rep_times', [])
            if len(rep_times) > 1:
                avg_time = sum(rep_times) / len(rep_times)
                variance = sum((t - avg_time) ** 2 for t in rep_times) / len(rep_times)
                consistency = max(0, 100 - (variance * 50))
                scores['consistency'] = consistency
            else:
                scores['consistency'] = 50
            
            # Duration Score (did they complete in reasonable time)
            duration = workout_data.get('duration', 0)
            target_duration = workout_data.get('target_duration', 300)  # 5 minutes default
            if duration > 0:
                time_ratio = duration / target_duration
                if 0.8 <= time_ratio <= 1.2:
                    scores['duration'] = 100
                elif time_ratio < 0.8:
                    scores['duration'] = 80  # Too fast
                else:
                    scores['duration'] = max(50, 100 - ((time_ratio - 1.2) * 50))
            else:
                scores['duration'] = 0
            
            # Calculate weighted overall score
            overall_score = sum(
                scores.get(key, 0) * weight 
                for key, weight in self.weights.items()
            )
            
            # Determine performance level
            if overall_score >= 90:
                level = "Excellent"
                message = "Outstanding performance! Keep up the great work!"
            elif overall_score >= 75:
                level = "Good"
                message = "Great job! You're making solid progress."
            elif overall_score >= 60:
                level = "Fair"
                message = "Good effort! Focus on form and consistency."
            else:
                level = "Needs Improvement"
                message = "Keep pushing! Small improvements add up."
            
            return {
                'overall_score': round(overall_score, 1),
                'level': level,
                'message': message,
                'breakdown': {
                    'reps_score': round(scores['reps'], 1),
                    'form_score': round(scores['form'], 1),
                    'consistency_score': round(scores['consistency'], 1),
                    'duration_score': round(scores['duration'], 1)
                }
            }
        except Exception as e:
            print(f"Error calculating workout score: {e}")
            return {
                'overall_score': 0,
                'level': 'Error',
                'message': 'Could not calculate score',
                'breakdown': {}
            }
    
    def compare_to_previous(self, current_score: float, previous_scores: List[float]) -> Dict:
        try:
            if not previous_scores:
                return {
                    'improvement': 0,
                    'trend': 'new',
                    'message': 'This is your first tracked workout!'
                }
            
            avg_previous = sum(previous_scores) / len(previous_scores)
            improvement = current_score - avg_previous
            
            if improvement > 5:
                trend = 'improving'
                message = f'You improved by {improvement:.1f} points! Great progress!'
            elif improvement < -5:
                trend = 'declining'
                message = f'Down {abs(improvement):.1f} points. Keep pushing!'
            else:
                trend = 'stable'
                message = 'Maintaining your performance level.'
            
            return {
                'improvement': round(improvement, 1),
                'trend': trend,
                'message': message,
                'previous_average': round(avg_previous, 1)
            }
        except Exception as e:
            print(f"Error comparing scores: {e}")
            return {'improvement': 0, 'trend': 'error', 'message': 'Comparison failed'}
    
    def get_recommendations(self, scores: Dict) -> List[str]:
        recommendations = []
        
        breakdown = scores.get('breakdown', {})
        
        if breakdown.get('form_score', 100) < 70:
            recommendations.append("Focus on exercise form - quality over quantity!")
        
        if breakdown.get('reps_score', 100) < 70:
            recommendations.append("Try to complete more reps to reach your target.")
        
        if breakdown.get('consistency_score', 100) < 60:
            recommendations.append("Work on maintaining a steady pace throughout your workout.")
        
        if breakdown.get('duration_score', 100) < 60:
            recommendations.append("Pace yourself better - don't rush or take too long.")
        
        if not recommendations:
            recommendations.append("Keep up the excellent work!")
        
        return recommendations