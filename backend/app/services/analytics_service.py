from sqlalchemy.orm import Session
from datetime import datetime, timedelta
from app.models.workout import WorkoutSession
from app.services.auth_service import AuthService

class AnalyticsService:
    def __init__(self, db: Session):
        self.db = db
    
    def get_weekly_stats(self, token: str):
        auth_service = AuthService(self.db)
        user = auth_service.get_current_user(token)
        
        week_ago = datetime.utcnow() - timedelta(days=7)
        
        workouts = self.db.query(WorkoutSession).filter(
            WorkoutSession.user_id == user.id,
            WorkoutSession.created_at >= week_ago
        ).all()
        
        total_workouts = len(workouts)
        total_reps = sum(w.reps_completed or 0 for w in workouts)
        total_calories = sum(w.calories_burned or 0 for w in workouts)
        avg_score = sum(w.performance_score or 0 for w in workouts) / total_workouts if total_workouts > 0 else 0
        
        return {
            'total_workouts': total_workouts,
            'total_reps': total_reps,
            'total_calories': total_calories,
            'average_score': round(avg_score, 1),
            'workouts_by_day': self._group_by_day(workouts)
        }
    
    def _group_by_day(self, workouts):
        by_day = {}
        for workout in workouts:
            day = workout.created_at.strftime('%Y-%m-%d')
            if day not in by_day:
                by_day[day] = []
            by_day[day].append(workout)
        return by_day
    
    def predict_workout_adherence(self, token: str):
        auth_service = AuthService(self.db)
        user = auth_service.get_current_user(token)
        
        # Simple prediction based on recent activity
        week_ago = datetime.utcnow() - timedelta(days=7)
        recent_workouts = self.db.query(WorkoutSession).filter(
            WorkoutSession.user_id == user.id,
            WorkoutSession.created_at >= week_ago
        ).count()
        
        adherence_score = min((recent_workouts / 5) * 100, 100)  # 5 workouts = 100%
        
        return {
            'adherence_score': round(adherence_score, 1),
            'prediction': 'high' if adherence_score > 70 else 'medium' if adherence_score > 40 else 'low',
            'recommendation': self._get_recommendation(adherence_score)
        }
    
    def _get_recommendation(self, score):
        if score > 70:
            return "Great work! Keep up the momentum."
        elif score > 40:
            return "You're doing well. Try to be more consistent."
        else:
            return "Let's get back on track! Start with small goals."
    
    def generate_report(self, token: str, weeks: int = 4):
        auth_service = AuthService(self.db)
        user = auth_service.get_current_user(token)
        
        start_date = datetime.utcnow() - timedelta(weeks=weeks)
        
        workouts = self.db.query(WorkoutSession).filter(
            WorkoutSession.user_id == user.id,
            WorkoutSession.created_at >= start_date
        ).all()
        
        return {
            'period': f'{weeks} weeks',
            'total_workouts': len(workouts),
            'total_duration': sum(w.duration or 0 for w in workouts),
            'total_calories': sum(w.calories_burned or 0 for w in workouts),
            'best_score': max((w.performance_score or 0 for w in workouts), default=0),
            'improvement': self._calculate_improvement(workouts)
        }
    
    def _calculate_improvement(self, workouts):
        if len(workouts) < 2:
            return 0
        
        first_half = workouts[:len(workouts)//2]
        second_half = workouts[len(workouts)//2:]
        
        avg_first = sum(w.performance_score or 0 for w in first_half) / len(first_half)
        avg_second = sum(w.performance_score or 0 for w in second_half) / len(second_half)
        
        return round(((avg_second - avg_first) / avg_first) * 100, 1) if avg_first > 0 else 0