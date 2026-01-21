from sqlalchemy.orm import Session
from fastapi import HTTPException
from datetime import datetime
from app.models.workout import WorkoutSession
from app.ai.pose_detector import PoseDetector
from app.ai.rep_counter import RepCounter
from app.ai.performance_scorer import PerformanceScorer
from app.services.auth_service import AuthService
import cv2
import numpy as np

class WorkoutService:
    def __init__(self, db: Session):
        self.db = db
        self.pose_detector = PoseDetector()
        self.rep_counter = RepCounter()
        self.performance_scorer = PerformanceScorer()
    
    def start_session(self, workout_data, token: str):
        auth_service = AuthService(self.db)
        user = auth_service.get_current_user(token)
        
        session = WorkoutSession(
            user_id=user.id,
            exercise_type=workout_data.exercise_type,
            started_at=datetime.utcnow()
        )
        
        self.db.add(session)
        self.db.commit()
        self.db.refresh(session)
        
        return session
    
    async def process_frame(self, session_id: int, frame, token: str):
        auth_service = AuthService(self.db)
        user = auth_service.get_current_user(token)
        
        session = self.db.query(WorkoutSession).filter(
            WorkoutSession.id == session_id,
            WorkoutSession.user_id == user.id
        ).first()
        
        if not session:
            raise HTTPException(status_code=404, detail="Session not found")
        
        # Read image from upload
        contents = await frame.read()
        nparr = np.frombuffer(contents, np.uint8)
        image = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
        
        # Detect pose
        pose_result = self.pose_detector.detect_pose(image)
        
        if not pose_result['detected']:
            return {'reps': 0, 'feedback': 'No pose detected'}
        
        # Count reps based on exercise type
        if session.exercise_type == 'squats':
            result = self.rep_counter.count_squats(pose_result['landmarks'])
        elif session.exercise_type == 'pushups':
            result = self.rep_counter.count_pushups(pose_result['landmarks'])
        else:
            result = {'reps': 0, 'feedback': 'Exercise not supported'}
        
        return result
    
    def complete_session(self, session_id: int, token: str):
        auth_service = AuthService(self.db)
        user = auth_service.get_current_user(token)
        
        session = self.db.query(WorkoutSession).filter(
            WorkoutSession.id == session_id,
            WorkoutSession.user_id == user.id
        ).first()
        
        if not session:
            raise HTTPException(status_code=404, detail="Session not found")
        
        session.completed_at = datetime.utcnow()
        session.duration = int((session.completed_at - session.started_at).total_seconds())
        
        # Calculate performance score
        score_data = self.performance_scorer.calculate_workout_score(
            reps_completed=session.reps_completed or 0,
            target_reps=20,
            form_scores=[85, 90, 88],  # Mock data
            duration=session.duration
        )
        
        session.performance_score = score_data['total_score']
        session.calories_burned = score_data['calories_burned']
        
        self.db.commit()
        self.db.refresh(session)
        
        return session
    
    def get_user_history(self, token: str, skip: int = 0, limit: int = 20):
        auth_service = AuthService(self.db)
        user = auth_service.get_current_user(token)
        
        sessions = self.db.query(WorkoutSession).filter(
            WorkoutSession.user_id == user.id
        ).order_by(WorkoutSession.created_at.desc()).offset(skip).limit(limit).all()
        
        return sessions