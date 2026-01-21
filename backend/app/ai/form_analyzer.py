from typing import Dict, List
from app.ai.pose_detector import PoseDetector, POSE_LANDMARKS

class FormAnalyzer:
    def __init__(self, exercise_type: str):
        self.exercise_type = exercise_type.lower()
        self.pose_detector = PoseDetector()
        self.feedback_history = []
    
    def analyze_form(self, landmarks: Dict) -> Dict:
        if self.exercise_type == "push-ups" or self.exercise_type == "pushups":
            return self._analyze_pushups(landmarks)
        elif self.exercise_type == "squats":
            return self._analyze_squats(landmarks)
        elif self.exercise_type == "lunges":
            return self._analyze_lunges(landmarks)
        elif self.exercise_type == "plank":
            return self._analyze_plank(landmarks)
        else:
            return {"score": 0, "feedback": ["Exercise type not supported"], "quality": "unknown"}
    
    def _analyze_pushups(self, landmarks: Dict) -> Dict:
        try:
            feedback = []
            score = 100
            
            # Get coordinates
            left_shoulder = self.pose_detector.get_landmark_coords(landmarks, POSE_LANDMARKS['LEFT_SHOULDER'])
            right_shoulder = self.pose_detector.get_landmark_coords(landmarks, POSE_LANDMARKS['RIGHT_SHOULDER'])
            left_hip = self.pose_detector.get_landmark_coords(landmarks, POSE_LANDMARKS['LEFT_HIP'])
            left_elbow = self.pose_detector.get_landmark_coords(landmarks, POSE_LANDMARKS['LEFT_ELBOW'])
            left_wrist = self.pose_detector.get_landmark_coords(landmarks, POSE_LANDMARKS['LEFT_WRIST'])
            
            if not all([left_shoulder, left_hip, left_elbow, left_wrist]):
                return {"score": 0, "feedback": ["Cannot detect pose"], "quality": "poor"}
            
            # Check body alignment (shoulder-hip-ankle should be straight)
            body_angle = self.pose_detector.get_angle(left_shoulder, left_hip, 
                                                      self.pose_detector.get_landmark_coords(landmarks, POSE_LANDMARKS['LEFT_ANKLE']))
            
            if body_angle < 160:
                feedback.append("Keep your body straighter - avoid sagging hips")
                score -= 20
            elif body_angle > 200:
                feedback.append("Lower your hips - don't pike up")
                score -= 15
            
            # Check elbow angle at bottom position
            elbow_angle = self.pose_detector.get_angle(left_shoulder, left_elbow, left_wrist)
            
            if elbow_angle < 70:
                feedback.append("Great depth! Going low enough")
            elif elbow_angle > 100:
                feedback.append("Try to go lower - aim for 90 degrees")
                score -= 15
            
            # Check hand position (should be shoulder-width)
            shoulder_width = abs(left_shoulder[0] - right_shoulder[0])
            hand_width = abs(left_wrist[0] - self.pose_detector.get_landmark_coords(landmarks, POSE_LANDMARKS['RIGHT_WRIST'])[0])
            
            if hand_width < shoulder_width * 0.8:
                feedback.append("Hands too narrow - widen your grip")
                score -= 10
            elif hand_width > shoulder_width * 1.5:
                feedback.append("Hands too wide - bring them closer")
                score -= 10
            
            if not feedback:
                feedback.append("Excellent form! Keep it up!")
            
            quality = "excellent" if score >= 90 else "good" if score >= 75 else "fair" if score >= 60 else "poor"
            
            return {
                "score": max(0, score),
                "feedback": feedback,
                "quality": quality,
                "angles": {
                    "body": round(body_angle, 1),
                    "elbow": round(elbow_angle, 1)
                }
            }
        except Exception as e:
            print(f"Error analyzing push-ups: {e}")
            return {"score": 0, "feedback": ["Analysis error"], "quality": "unknown"}
    
    def _analyze_squats(self, landmarks: Dict) -> Dict:
        try:
            feedback = []
            score = 100
            
            # Get coordinates
            left_hip = self.pose_detector.get_landmark_coords(landmarks, POSE_LANDMARKS['LEFT_HIP'])
            left_knee = self.pose_detector.get_landmark_coords(landmarks, POSE_LANDMARKS['LEFT_KNEE'])
            left_ankle = self.pose_detector.get_landmark_coords(landmarks, POSE_LANDMARKS['LEFT_ANKLE'])
            left_shoulder = self.pose_detector.get_landmark_coords(landmarks, POSE_LANDMARKS['LEFT_SHOULDER'])
            
            if not all([left_hip, left_knee, left_ankle, left_shoulder]):
                return {"score": 0, "feedback": ["Cannot detect pose"], "quality": "poor"}
            
            # Check knee angle (depth)
            knee_angle = self.pose_detector.get_angle(left_hip, left_knee, left_ankle)
            
            if knee_angle < 90:
                feedback.append("Great depth! Below parallel")
            elif knee_angle < 100:
                feedback.append("Good depth - try to go slightly lower")
                score -= 5
            elif knee_angle < 120:
                feedback.append("Go lower - aim for thighs parallel to ground")
                score -= 15
            else:
                feedback.append("Too shallow - squat deeper")
                score -= 25
            
            # Check knee alignment (shouldn't cave inward)
            # Simple check: knee should be roughly above ankle
            knee_ankle_distance = abs(left_knee[0] - left_ankle[0])
            if knee_ankle_distance > 0.1:
                feedback.append("Keep knees aligned over toes")
                score -= 15
            
            # Check back angle (should stay relatively upright)
            back_angle = abs(left_shoulder[1] - left_hip[1])
            if back_angle < 0.2:
                feedback.append("Keep chest up - avoid leaning too far forward")
                score -= 10
            
            if not feedback:
                feedback.append("Perfect squat form!")
            
            quality = "excellent" if score >= 90 else "good" if score >= 75 else "fair" if score >= 60 else "poor"
            
            return {
                "score": max(0, score),
                "feedback": feedback,
                "quality": quality,
                "angles": {
                    "knee": round(knee_angle, 1)
                }
            }
        except Exception as e:
            print(f"Error analyzing squats: {e}")
            return {"score": 0, "feedback": ["Analysis error"], "quality": "unknown"}
    
    def _analyze_lunges(self, landmarks: Dict) -> Dict:
        try:
            feedback = []
            score = 100
            
            # Get coordinates
            left_hip = self.pose_detector.get_landmark_coords(landmarks, POSE_LANDMARKS['LEFT_HIP'])
            left_knee = self.pose_detector.get_landmark_coords(landmarks, POSE_LANDMARKS['LEFT_KNEE'])
            left_ankle = self.pose_detector.get_landmark_coords(landmarks, POSE_LANDMARKS['LEFT_ANKLE'])
            
            if not all([left_hip, left_knee, left_ankle]):
                return {"score": 0, "feedback": ["Cannot detect pose"], "quality": "poor"}
            
            # Check front knee angle
            knee_angle = self.pose_detector.get_angle(left_hip, left_knee, left_ankle)
            
            if 85 <= knee_angle <= 95:
                feedback.append("Perfect 90-degree angle!")
            elif knee_angle < 85:
                feedback.append("Don't go too deep - front knee at 90 degrees")
                score -= 10
            elif knee_angle > 110:
                feedback.append("Go deeper - aim for 90-degree front knee")
                score -= 15
            
            # Check if knee is over ankle
            if abs(left_knee[0] - left_ankle[0]) > 0.05:
                feedback.append("Front knee shouldn't go past toes")
                score -= 15
            
            if not feedback:
                feedback.append("Excellent lunge form!")
            
            quality = "excellent" if score >= 90 else "good" if score >= 75 else "fair" if score >= 60 else "poor"
            
            return {
                "score": max(0, score),
                "feedback": feedback,
                "quality": quality,
                "angles": {
                    "knee": round(knee_angle, 1)
                }
            }
        except Exception as e:
            print(f"Error analyzing lunges: {e}")
            return {"score": 0, "feedback": ["Analysis error"], "quality": "unknown"}
    
    def _analyze_plank(self, landmarks: Dict) -> Dict:
        try:
            feedback = []
            score = 100
            
            # Get coordinates
            left_shoulder = self.pose_detector.get_landmark_coords(landmarks, POSE_LANDMARKS['LEFT_SHOULDER'])
            left_hip = self.pose_detector.get_landmark_coords(landmarks, POSE_LANDMARKS['LEFT_HIP'])
            left_ankle = self.pose_detector.get_landmark_coords(landmarks, POSE_LANDMARKS['LEFT_ANKLE'])
            
            if not all([left_shoulder, left_hip, left_ankle]):
                return {"score": 0, "feedback": ["Cannot detect pose"], "quality": "poor"}
            
            # Check body alignment
            body_angle = self.pose_detector.get_angle(left_shoulder, left_hip, left_ankle)
            
            if 170 <= body_angle <= 190:
                feedback.append("Perfect straight line!")
            elif body_angle < 160:
                feedback.append("Hips sagging - engage your core!")
                score -= 30
            elif body_angle > 200:
                feedback.append("Hips too high - lower them down")
                score -= 20
            
            # Check head position (should be neutral)
            nose_y = self.pose_detector.get_landmark_coords(landmarks, POSE_LANDMARKS['NOSE'])[1]
            shoulder_y = left_shoulder[1]
            
            if abs(nose_y - shoulder_y) > 0.15:
                feedback.append("Keep head neutral - don't look up or down")
                score -= 10
            
            if not feedback:
                feedback.append("Excellent plank form!")
            
            quality = "excellent" if score >= 90 else "good" if score >= 75 else "fair" if score >= 60 else "poor"
            
            return {
                "score": max(0, score),
                "feedback": feedback,
                "quality": quality,
                "angles": {
                    "body": round(body_angle, 1)
                }
            }
        except Exception as e:
            print(f"Error analyzing plank: {e}")
            return {"score": 0, "feedback": ["Analysis error"], "quality": "unknown"}
    
    def get_average_score(self) -> float:
        if not self.feedback_history:
            return 0.0
        return sum(f['score'] for f in self.feedback_history) / len(self.feedback_history)